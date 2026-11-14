# 声匠 SoundSmith · 内部构建规范（所有协作智能体必读）

## 0. 一句话目标
做一个 Windows 桌面 .exe：导入任意音频（甚至视频，自动取音轨），可视化调节 **音高 / 共振峰(音色) / 速度 / 均衡 / 空间效果 / 响度**，批量输出为任意常见格式。纯 Python 标准库 + tkinter 界面，音频处理全部交给随包分发的 **静态 ffmpeg（含 librubberband）**。最终交付单文件 SoundSmith.exe。

## 1. 环境事实（已实测，勿重复怀疑）
- 工作目录：E:\.CS\sound_studio
- Python 3.12.9；已安装 PyInstaller 6.22.3、numpy 2.5.4、pytest、pillow（构建机用，运行时不依赖）
- 静态 ffmpeg：tools\ffmpeg.exe（121 MB，GPL，含 librubberband / libmp3lame / libvorbis / libopus / flac / wavpack / tta / aac / ac3 / wmav2 / libopencore_amrnb / libspeex）
- 没有 ffprobe 随包；**只用 ffmpeg 解析元信息**，不要依赖 ffprobe、numpy、Pillow、librosa、pydub、soundfile。
- 实测：rubberband 的 tempo=2 表示 **2 倍速**（3 秒变 1.5 秒）；pitch=2 表示升高八度（440→880 Hz），时长基本不变。
- 共振峰独立调节用两级 rubberband（已实测有效）：
  1) rubberband=tempo=T:pitch=F:formant=shifted（音高与共振峰一起 ×F）
  2) rubberband=pitch=P/F:formant=preserved（音高回到目标 P，共振峰保持 ×F）
  F=1 时只需一级 rubberband=tempo=T:pitch=P:formant=preserved。
- 本机 PowerShell 是默认 shell；Python 子进程请用 CREATE_NO_WINDOW=0x08000000。
- 运行时禁止联网、禁止写注册表。

## 2. 文件树与所有权（严格遵守，禁止越界修改）
~~~
sound_studio/
  main.py                 # lead
  audio/
    __init__.py           # lead
    models.py             # lead（共享契约，已完成，勿改）
    engine.py             # dsp 智能体
    formats.py            # dsp 智能体
    selftest.py           # lead
  ui/
    __init__.py           # lead
    app.py                # gui 智能体（必须提供 run_app）
    theme.py              # gui 智能体
    widgets.py            # gui 智能体（可省略）
    palette_dialog.py     # gui 智能体（个性化配色弹窗）
    dnd.py                # gui 智能体（Windows 拖放）
  assets/app.ico          # release 智能体
  build/                  # release 智能体
  tests/                  # release 智能体
  tools/ffmpeg.exe        # lead（已放好）
  README.md               # release 智能体
  LICENSES/               # release 智能体
  _scratch/<agent>/       # 各智能体自己的临时脚本，交付前可保留但不得被引用
~~~
- 只改自己拥有的文件。需要改别人的文件时，发消息给 lead，不要动手。
- 交付代码不得 import 第三方库（tkinter、ctypes、winsound 可用；numpy 仅测试可用）。

## 3. 共享契约（audio/models.py 已实现，直接 import）
字段清单见文件本身。关键 API：
- APP_NAME, APP_NAME_EN, APP_TAGLINE, APP_VERSION, APP_DIR_NAME, COPYRIGHT
- AUDIO_EXTS, INPUT_FILETYPES
- AudioInfo(path,duration,sample_rate,channels,codec,bitrate,format_name,size,error)，属性 duration_text / channel_text / sample_rate_text / bitrate_text / size_text / summary()
- ProcessSettings（全部参数见文件），方法 copy() / to_dict() / from_dict() / sanitize() / output_duration(src_duration)，属性 pitch_ratio / formant_ratio
- format_duration(seconds), format_size(bytes)
- PRESETS: dict[str, dict]，PRESET_ORDER: list[str]
- settings_from_preset(name) -> ProcessSettings
- QUALITY_LABELS，DEFAULT_FILENAME_PATTERN = "{name}_声匠"

## 4. 引擎 API（audio/engine.py 必须逐字实现）
~~~python
class EngineError(Exception): ...
class FFmpegNotFound(EngineError): ...
def find_ffmpeg() -> str
def ffmpeg_version() -> str
def probe_audio(path: str) -> AudioInfo
def waveform_peaks(path: str, buckets: int = 900) -> tuple[list[float], float]
def list_output_formats() -> list[dict]
    # 每项 {"key","label","ext","lossy","supports_bitdepth","desc"}，第一项 key="same"
def make_output_path(src: str, settings: ProcessSettings, index: int = 1) -> str
def process_file(src, dst, settings, info=None, on_progress=None, cancel_event=None) -> dict
    # 成功 {"ok": True, "output": dst, "elapsed": float, "size": int, "duration": float}
    # 取消 {"ok": False, "cancelled": True}
    # 失败抛 EngineError（中文、可操作）
def render_preview(src, dst_wav, settings, info=None, seconds=20.0,
                   on_progress=None, cancel_event=None) -> dict
def format_duration(seconds) -> str
def format_size(num_bytes) -> str
~~~
- on_progress(percent, label)：percent 0–100；未知时长传 -1。在 worker 线程调用，界面自己切回主线程。
- 所有 ffmpeg 调用：-hide_banner -nostdin -loglevel error -y，creationflags=0x08000000，stdout/stderr 用 PIPE。
- 进度：-progress pipe:1 -nostats，解析 out_time_us= / out_time_ms= 与 progress=end。
- 取消：轮询 cancel_event，terminate→等待→kill，删除半成品，返回 cancelled。
- probe_audio：解析 ffmpeg -i 的 stderr（Duration、Audio 流、Hz、声道、kb/s）；视频取第一条音频流；失败返回 AudioInfo(error=...) 而不是抛异常；文件不存在也走 error。
- waveform_peaks：-map 0:a:0 -ac 1 -ar 4000 -f s16le - 流式读取，分桶取 max(abs)；归一化；同时用样本数算精确时长。
- find_ffmpeg 顺序：环境变量 SOUNDSMITH_FFMPEG → 打包资源目录（sys._MEIPASS/ffmpeg.exe）→ exe 同级 ffmpeg.exe → 项目 tools/ffmpeg.exe → PATH。找不到抛 FFmpegNotFound。
- 输出格式 same：沿用源扩展名；视频容器（mp4/mov/mkv/webm/avi 等）用合适的音频编码（aac/opus/flac/mp3），不能输出纯视频。
- 有损格式支持 bitrate；无损支持位深；AMR 固定 8000Hz 单声道 12.2k；Speex 16000Hz 单声道；AAC/MP4 加 -movflags +faststart；MP3 加 -id3v2_version 3。
- 输出路径：扩展名由格式 key 决定；文件名模板支持 {name} {index} {date} {pitch} {tempo}；非法字符替换 _；已存在自动加 (1)；out_dir 为空则源目录；自动建目录。
- 输出时长 = settings.output_duration(info.duration)；淡出起点 = 输出时长 - fade_out；时长未知/预览截断时跳过淡出并继续。
- 统一加 alimiter=limit=0.95（若 limiter），loudnorm=I=-16:TP=-1.5:LRA=11（若 normalize）。
- 滤镜链顺序：裁剪→倒放→rubberband(音高/共振峰/速度)→高通/低通→低/中/高 EQ→激励→立体声宽度→压缩→回声→合唱→增益→loudnorm→limiter→淡入/淡出；空链用 anull。
- 立体声宽度 extrastereo=m=width 只对立体声有效；单声道输入先 aformat=channel_layouts=stereo 再处理，输出仍按用户声道设置。
- 中文错误示例：无法读取音频：文件不存在或格式不受支持 / 编码失败：当前 ffmpeg 不支持 xxx 编码器 / 输出文件被占用，请关闭后重试。
- 线程安全：不修改全局状态；每次调用独立 subprocess。

## 5. 界面要求（ui/app.py，入口 run_app(smoke_seconds: float | None = None) -> None）
### 视觉
- 深色专业音频工作站风格，禁止默认灰白 ttk。
- 调色板：背景 #0B0E14，面板 #111621，卡片 #161E2B，描边 #263247，正文 #E8EEF9，次要 #8C9AB2，警示 #FFC857，错误 #FF6B81；强调色可切换 6 套预设（薄荷 #37E0C4、海蓝 #4FB6FF、紫罗兰 #B08CFF、落日橙 #FFA24D、玫红 #FF7AA8、森林 #7BD88F）或任意 #RRGGBB，深色底固定，实时生效并持久化。
- 字体：Microsoft YaHei UI（Fallback Segoe UI）；全局 FONT_SCALE=1.28；标题 23pt，区块标题 13pt 加粗，正文 12–13pt。
- 圆角用 Canvas 或留白+描边模拟；卡片间距 10–14；默认 1400×900，最小 1180×700，可缩放。
- 顶部品牌栏：Canvas 绘制波形 Logo + “声匠 SoundSmith” + 副标题 + 预设下拉 + 保存预设/配色/重置按钮。
- 中部左侧文件队列（宽约 430）：Treeview 列 文件名/时长/格式/大小/状态，支持多选、删除、清空、添加文件、添加文件夹；空白时显示拖放提示。
- 中部右侧参数区可滚动（Canvas+Frame+滚轮），分组卡片：
  1) 音高与速度：音高滑杆(-12..12, 步进0.1, 输入框可到±24)、共振峰滑杆(-8..8, 输入框±12)、速度滑杆(0.5..2.0, 输入框0.25..4.0)、音质档位；
  2) 音色与均衡：低/中/高 EQ 三滑杆(-12..12)、高通(0..2000)、低通(0..20000)、激励(0..10)、立体声宽度(0..2)、人声压缩开关；
  3) 空间与效果：回声(0..1)、合唱(0..1)、倒放开关、淡入(0..10s)、淡出(0..10s)；
  4) 响度：增益(-24..+24dB)、响度标准化开关、限幅开关；
  5) 输出：格式下拉（来自 list_output_formats）、码率、位深、采样率、声道、输出目录、文件名模板、标题/艺术家/专辑；
  6) 高级：裁剪起点/终点（秒）。
  滑杆旁必须有精确数值输入框，双向同步；所有值改动即时更新当前 settings 并把预设显示为“自定义”。
- 底部：输出位置快捷条（路径 / 选择… / 打开 / 同目录 / 倒放开关）、波形 Canvas（高度 100–120，强调色渐变柱状 + 时间刻度）、文件信息行；按钮：▶ 试听(20秒) / ■ 停止 / 开始处理 / 取消；进度条；状态文字；日志按钮。
- 个性化配色：顶部“配色”打开 PaletteDialog；6 套预设 + 自定义 #RRGGBB；应用后调用 theme.apply_appearance + T.setup 重装 ttk，并递归调用各控件 apply_theme()，再保存 settings.json 的 appearance。
- 波形：选中文件后后台调用 waveform_peaks，绘制；窗口缩放时重绘（防抖）；失败显示“无法生成波形”。
- 试听：后台 render_preview 成临时 WAV（44.1k 立体声），用 winsound 异步播放；再点停止；转圈/禁用按钮；关闭窗口时停止并清理临时目录。另提供“原声试听”（同样 20 秒，不经处理）。
- 处理：后台线程按队列顺序处理；每文件更新 Treeview 状态（等待/处理中 xx%/完成/失败/已取消）；实时进度；结束后汇总对话框；失败文件可在日志看到 ffmpeg 错误；支持取消当前并终止后续。
- 设置持久化：%APPDATA%\SoundSmith\settings.json（窗口尺寸+最近设置+最近目录+外观 appearance）与 presets.json（自定义预设）；启动时在 Tk() 之前恢复 appearance。保存预设弹窗输入名称；预设下拉包含“自定义”与 PRESET_ORDER。
- 日志窗口：Toplevel + 深色 Text，显示时间、文件、命令摘要、错误；可复制。
- 文件拖放：ui/dnd.py 用 ctypes 实现 Windows WM_DROPFILES（DragAcceptFiles + SetWindowLongPtrW 子类化），失败时静默降级，绝不能崩；也支持“添加文件/文件夹”按钮。
- 稳健性：引擎缺失/ffmpeg 缺失时界面仍能启动并给出清晰提示；空队列点处理给提示；处理中禁止改队列；所有异常弹窗+日志，不闪退。
- run_app(smoke_seconds=1.0) 供自动化冒烟：创建完整窗口，1 秒后自动销毁并返回，不进入人工交互。

## 6. 打包与文档（release 智能体）
- assets/app.ico：深色圆角底 + 薄荷波形柱，含 16/32/48/64/128/256 尺寸；用构建机 Pillow 生成，脚本放 build/make_icon.py。
- build/SoundSmith.spec：onefile、windowed、icon、version 信息、tools/ffmpeg.exe → 根目录、assets/app.ico → assets/；排除 numpy/PIL/pytest 等；名称 SoundSmith。
- build/build.ps1：清理、pytest、PyInstaller、复制到 release\SoundSmith.exe，并打印大小与 SHA256。
- tests/：pytest，覆盖 probe、8 种格式输出、音高 440→880、tempo 2.0 时长减半、共振峰频谱重心变化、取消、输出路径冲突、预览 WAV。测试样本用 ffmpeg lavfi 生成到 tests/_tmp（不入库）。
- README.md：中文用户手册（功能、快速上手、格式表、预设、技巧、常见问题、SmartScreen 说明、GPL/ffmpeg 声明、源码构建）。
- LICENSES/NOTICE.md：ffmpeg GPL、Rubber Band GPL、本工具声明。
- 最终 exe 由 release 智能体在 lead 通知“引擎+界面已就绪”后构建；构建前必须通过 pytest 与 python main.py --selftest。

## 7. 验收（lead 负责最终复核）
1. python -m pytest -q 全绿。
2. python main.py --selftest 通过（含打包后 exe）。
3. 处理 10 种输入/输出格式，全部可被 ffmpeg 解码，时长/采样率正确。
4. 440Hz 正弦 +12 半音 → 约 880Hz；tempo=2 → 时长减半；formant +12 → 频谱重心上升；loudnorm 后响度合理。
5. GUI 冒烟 python main.py --smoke-gui 无异常。
6. dist/SoundSmith.exe --selftest 通过，--smoke-gui 通过，双击可正常打开。
7. exe 单文件、双击即用、无需安装 Python/ffmpeg。

## 8. 沟通
- 每个智能体先读本文件与 audio/models.py，再在团队任务板领取自己的任务（team_task_get → team_task_update action=claim）。
- 卡住或需跨文件修改，立刻 send_message 给 lead；不要静默改别人文件。
- 完成后运行自测，team_task_update action=complete，并把“改了哪些文件 + 测试命令/结果 + 已知限制”发给 lead。
