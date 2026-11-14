"""声匠 SoundSmith —— 桌面界面主程序。

所有音频处理都通过 audio.engine 的公开接口完成，本模块不含任何 DSP 逻辑。
耗时操作（探测、波形、试听渲染、正式处理）全部在后台线程执行，
主线程只消费事件队列，由 root.after 事件泵刷新界面，绝不阻塞 UI。
"""

from __future__ import annotations

import json
import os
import queue
import shutil
import sys
import tempfile
import threading
import time
import traceback

import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog, ttk

try:
    import winsound
except Exception:  # 非 Windows 或精简运行环境
    winsound = None

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from audio import models as M  # noqa: E402

from . import dnd  # noqa: E402
from . import theme as T  # noqa: E402
from . import widgets as W  # noqa: E402
from .palette_dialog import PaletteDialog  # noqa: E402


# ---------------------------------------------------------------------------
# 引擎句柄（懒加载，导入失败不影响界面启动）
# ---------------------------------------------------------------------------
_ENGINE = None
_ENGINE_ERROR = ""


def engine_module():
    """返回 audio.engine 模块；不可用时返回 None（不抛异常）。"""
    global _ENGINE, _ENGINE_ERROR
    if _ENGINE is not None:
        return _ENGINE
    try:
        from audio import engine as module  # 延迟导入：引擎可能尚未就绪
        _ENGINE = module
        _ENGINE_ERROR = ""
    except Exception as exc:  # ImportError / SyntaxError / 依赖缺失
        _ENGINE = None
        _ENGINE_ERROR = "%s: %s" % (type(exc).__name__, exc)
    return _ENGINE


def engine_error():
    return _ENGINE_ERROR


# ---------------------------------------------------------------------------
# 常量与工具
# ---------------------------------------------------------------------------
CUSTOM_PRESET = "自定义"

FALLBACK_FORMATS = [
    {"key": "same", "label": "与原文件相同", "ext": "", "lossy": False, "supports_bitdepth": False},
    {"key": "mp3", "label": "MP3", "ext": "mp3", "lossy": True, "supports_bitdepth": False},
    {"key": "aac", "label": "AAC", "ext": "m4a", "lossy": True, "supports_bitdepth": False},
    {"key": "ogg", "label": "OGG", "ext": "ogg", "lossy": True, "supports_bitdepth": False},
    {"key": "opus", "label": "Opus", "ext": "opus", "lossy": True, "supports_bitdepth": False},
    {"key": "wav", "label": "WAV", "ext": "wav", "lossy": False, "supports_bitdepth": True},
    {"key": "flac", "label": "FLAC", "ext": "flac", "lossy": False, "supports_bitdepth": True},
    {"key": "wma", "label": "WMA", "ext": "wma", "lossy": True, "supports_bitdepth": False},
]

BITRATE_OPTIONS = [
    ("32", "32 kbps"), ("48", "48 kbps"), ("64", "64 kbps"), ("96", "96 kbps"),
    ("128", "128 kbps"), ("160", "160 kbps"), ("192", "192 kbps"),
    ("224", "224 kbps"), ("256", "256 kbps"), ("320", "320 kbps"),
]

BITDEPTH_OPTIONS = [
    ("16", "16 位整数"), ("24", "24 位整数"), ("32f", "32 位浮点"),
]

SAMPLE_RATE_OPTIONS = [
    ("0", "保持源采样率"), ("44100", "44.1 kHz"), ("48000", "48 kHz"),
    ("96000", "96 kHz"), ("22050", "22.05 kHz"), ("16000", "16 kHz"),
    ("8000", "8 kHz"),
]

CHANNEL_OPTIONS = [
    ("0", "保持源声道"), ("2", "立体声"), ("1", "单声道"),
]


def _appdata_dir():
    """%APPDATA%/SoundSmith，失败时退到临时目录。"""
    base = (os.environ.get("APPDATA")
            or os.environ.get("XDG_CONFIG_HOME")
            or os.path.expanduser("~"))
    path = os.path.join(base, M.APP_DIR_NAME)
    try:
        os.makedirs(path, exist_ok=True)
        return path
    except Exception:
        fallback = os.path.join(tempfile.gettempdir(), M.APP_DIR_NAME)
        try:
            os.makedirs(fallback, exist_ok=True)
            return fallback
        except Exception:
            return tempfile.gettempdir()


def _read_json(path):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except Exception:
        return None


def _write_json(path, data):
    try:
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        temp = path + ".tmp"
        with open(temp, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
        os.replace(temp, path)
        return True
    except Exception:
        return False


def _shorten_path(path, limit=64):
    """把过长的路径压缩成“开头…结尾”，保证关键目录名可见。"""
    text = str(path or "")
    if len(text) <= limit:
        return text
    head = max(8, (limit - 1) * 45 // 100)
    tail = max(8, limit - 1 - head)
    return text[:head] + "…" + text[-tail:]


def _walk_audio(root_dir):
    """递归收集音频文件（最多 2000 个）。"""
    found = []
    try:
        for dirpath, dirnames, filenames in os.walk(root_dir):
            dirnames[:] = [name for name in dirnames if not name.startswith(".")]
            for name in filenames:
                if name.startswith("."):
                    continue
                try:
                    if os.path.splitext(name)[1].lower() in M.AUDIO_EXTS:
                        found.append(os.path.join(dirpath, name))
                except Exception:
                    continue
                if len(found) >= 2000:
                    return found
    except Exception:
        pass
    return found


# ---------------------------------------------------------------------------
# 队列条目
# ---------------------------------------------------------------------------
class QueueItem:
    """文件队列中的一项。"""

    __slots__ = ("id", "path", "name", "ext", "size", "info",
                 "state", "tag", "progress", "output")

    def __init__(self, item_id, path):
        self.id = item_id
        self.path = path
        self.name = os.path.basename(path) or path
        ext = os.path.splitext(self.name)[1]
        self.ext = ext.replace(".", "").upper() or "-"
        try:
            self.size = os.path.getsize(path)
        except Exception:
            self.size = 0
        self.info = None
        self.state = "读取中"
        self.tag = "wait"
        self.progress = 0.0
        self.output = ""


# ---------------------------------------------------------------------------
# 主界面
# ---------------------------------------------------------------------------
class SoundSmithApp:
    """声匠主窗口。"""

    def __init__(self):
        self._closing = False
        self._smoke_mode = False
        self._syncing = False
        self._engine_ok = False
        self._processing = False
        self._cancel_event = threading.Event()
        self._preview_cancel = threading.Event()
        self._preview_busy = False
        self._playing = ""
        self._play_timer = None

        self._events = queue.SimpleQueue()
        self._probe_q = queue.Queue()
        self._items = {}
        self._order = []
        self._next_id = 1
        self._wave_token = 0
        self._wave_job = None
        self._pump_job = None
        self._temp_dir = ""
        self._batch_total = 0
        self._batch_done = 0
        self._batch_started = 0.0

        self._log_file = None
        self._log_win = None
        self._log_text = None
        self._log_lines = []

        self.settings = M.ProcessSettings()
        self.current_preset = "原声直出"
        self.presets_custom = {}
        self.last_dir = ""
        self._formats = list(FALLBACK_FORMATS)
        self._preset_values = []
        self._appdir = _appdata_dir()
        self._default_geometry = (1280, 820, 0, 0)
        # 配色必须在 Tk() 之前恢复：卡片/按钮在构建时就会读取 T.* 调色板。
        self.appearance = self._load_saved_appearance()
        self._status_kind = "muted"

        self.root = tk.Tk()
        self.root.title("声匠 SoundSmith  ·  " + M.APP_TAGLINE)
        self.root.configure(bg=T.BG)
        T.setup(self.root)

        self._build_window()
        self._build_ui()
        self._load_state()
        self._sync_all()
        self._refresh_preset_values()
        self._set_preset_display(self.current_preset)

        self._pump_job = self.root.after(60, self._pump)
        self._start_probe_worker()
        self._check_engine_async()

        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.root.bind("<Control-o>", lambda e: self.on_add_files())
        self.root.bind("<Control-O>", lambda e: self.on_add_files())
        self.root.bind("<Escape>", lambda e: self.on_stop())

        self.root.update_idletasks()
        try:
            dnd.enable_drop(self.root, self._on_drop_paths)
        except Exception:
            pass
        self._refresh_queue_meta()
        self._set_status("就绪 · 把音频文件拖进窗口，或点击「＋ 文件」添加", "muted")

    def _load_saved_appearance(self):
        """启动时先恢复配色（settings.json 不存在时保持默认薄荷）。"""
        data = _read_json(os.path.join(self._appdir, "settings.json"))
        appearance = data.get("appearance") if isinstance(data, dict) else None
        return T.apply_appearance(appearance)

    # -- 窗口 ---------------------------------------------------------------
    def _build_window(self):
        root = self.root
        root.minsize(1180, 700)
        try:
            screen_w = root.winfo_screenwidth()
            screen_h = root.winfo_screenheight()
        except Exception:
            screen_w, screen_h = 1280, 820
        # 字号已整体放大（theme.FONT_SCALE），窗口默认也给足空间，
        # 避免右栏参数卡与底部控制条被挤压；小屏仍按屏幕尺寸回退。
        width = min(1400, max(1180, screen_w - 80))
        height = min(900, max(700, screen_h - 120))
        x = max(0, (screen_w - width) // 2)
        y = max(0, (screen_h - height) // 2 - 20)
        self._default_geometry = (width, height, x, y)
        try:
            root.geometry("%dx%d+%d+%d" % (width, height, x, y))
        except Exception:
            root.geometry("1280x820")

    # -- 布局 ---------------------------------------------------------------
    def _build_ui(self):
        self.root.grid_rowconfigure(2, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        self._build_brand()
        self._build_warning()
        self._build_body()
        self._build_bottom()

    def _build_brand(self):
        bar = tk.Frame(self.root, bg=T.BG)
        bar.grid(row=0, column=0, sticky="ew")
        inner = tk.Frame(bar, bg=T.BG)
        inner.pack(fill="x", padx=14, pady=(11, 9))

        left = tk.Frame(inner, bg=T.BG)
        left.pack(side="left")
        self.logo = W.LogoCanvas(left, 42, bg=T.BG)
        self.logo.pack(side="left", padx=(0, 11))
        title_box = tk.Frame(left, bg=T.BG)
        title_box.pack(side="left")
        tk.Label(title_box, text="声匠 SoundSmith", bg=T.BG, fg=T.TEXT,
                 font=T.font(18, "bold")).pack(anchor="w")
        tk.Label(title_box, text="%s · v%s" % (M.APP_TAGLINE, M.APP_VERSION),
                 bg=T.BG, fg=T.MUTED, font=T.font(9)).pack(anchor="w")

        right = tk.Frame(inner, bg=T.BG)
        right.pack(side="right")

        self.engine_chip = tk.Label(right, text="●  正在检测引擎…", bg=T.CARD,
                                    fg=T.DIM, font=T.font(8), padx=10, pady=3)
        self.engine_chip.pack(side="right", padx=(10, 0))

        self.btn_reset = ttk.Button(right, text="重置参数", style="Ghost.TButton",
                                    command=self.on_reset)
        self.btn_reset.pack(side="right", padx=(8, 0))
        self.btn_palette = ttk.Button(right, text="配色", style="Ghost.TButton",
                                      command=self.on_choose_palette)
        self.btn_palette.pack(side="right", padx=(8, 0))
        self.btn_save_preset = ttk.Button(right, text="保存预设", style="Ghost.TButton",
                                          command=self.on_save_preset)
        self.btn_save_preset.pack(side="right", padx=(8, 0))
        tk.Label(right, text="预设", bg=T.BG, fg=T.MUTED,
                 font=T.font(9)).pack(side="right", padx=(0, 6))
        self.preset_var = tk.StringVar(value="原声直出")
        self.preset_box = ttk.Combobox(right, textvariable=self.preset_var,
                                       state="readonly", width=13, font=T.font(9))
        self.preset_box.pack(side="right")
        self.preset_box.bind("<<ComboboxSelected>>", self.on_preset_selected)

    def _build_warning(self):
        self.warn_bar = tk.Frame(self.root, bg="#2A2110")
        self.warn_bar.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 2))
        self.warn_lbl = tk.Label(self.warn_bar, text="", bg="#2A2110", fg=T.WARN,
                                 font=T.font(9), anchor="w", justify="left",
                                 wraplength=1180, padx=8, pady=5)
        self.warn_lbl.pack(fill="x")
        self.warn_bar.grid_remove()

    def _build_body(self):
        body = tk.Frame(self.root, bg=T.BG)
        body.grid(row=2, column=0, sticky="nsew", padx=12, pady=(8, 10))
        body.grid_rowconfigure(0, weight=1)
        body.grid_columnconfigure(1, weight=1)
        self._build_queue(body)
        self._build_params(body)

    def _build_queue(self, parent):
        box = tk.Frame(parent, bg=T.PANEL, width=430,
                       highlightbackground=T.LINE, highlightthickness=1)
        box.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        box.grid_propagate(False)
        box.grid_rowconfigure(2, weight=1)
        box.grid_columnconfigure(0, weight=1)

        head = tk.Frame(box, bg=T.PANEL)
        head.grid(row=0, column=0, sticky="ew", padx=14, pady=(12, 8))
        tk.Label(head, text="文件队列", bg=T.PANEL, fg=T.TEXT,
                 font=T.font(11, "bold")).pack(side="left")
        self.queue_count = tk.Label(head, text="0 个文件", bg=T.PANEL, fg=T.DIM,
                                    font=T.font(8))
        self.queue_count.pack(side="right")

        # 工具行用 grid 四列（权重 3:4:2:2）而不是 pack：
        # ttk 按钮默认请求宽 11 字符（约 107px），四个按钮 pack 时总需求 > 面板宽，
        # 最右侧被压缩成 9px（“移除”曾几乎不可见）。grid + width=1 + sticky="ew"
        # 让按钮跟随列宽伸缩，1280 与 1100 最小宽度下都完整可见。
        tools = tk.Frame(box, bg=T.PANEL)
        tools.grid(row=1, column=0, sticky="ew", padx=14, pady=(0, 8))
        tools.grid_columnconfigure(0, weight=3, uniform="qtools")
        tools.grid_columnconfigure(1, weight=4, uniform="qtools")
        tools.grid_columnconfigure(2, weight=2, uniform="qtools")
        tools.grid_columnconfigure(3, weight=2, uniform="qtools")
        self.btn_add = ttk.Button(tools, text="＋ 文件", style="Soft.TButton",
                                  width=1, command=self.on_add_files)
        self.btn_add.grid(row=0, column=0, sticky="ew", padx=(0, 5))
        self.btn_adddir = ttk.Button(tools, text="＋ 文件夹", style="Soft.TButton",
                                     width=1, command=self.on_add_folder)
        self.btn_adddir.grid(row=0, column=1, sticky="ew", padx=(0, 6))
        self.btn_remove = ttk.Button(tools, text="移除", style="Ghost.TButton",
                                     width=1, command=self.on_remove)
        self.btn_remove.grid(row=0, column=2, sticky="ew", padx=(0, 5))
        self.btn_clear = ttk.Button(tools, text="清空", style="Ghost.TButton",
                                    width=1, command=self.on_clear)
        self.btn_clear.grid(row=0, column=3, sticky="ew")

        wrap = tk.Frame(box, bg=T.PANEL)
        wrap.grid(row=2, column=0, sticky="nsew", padx=(14, 8), pady=(0, 4))
        wrap.grid_rowconfigure(0, weight=1)
        wrap.grid_columnconfigure(0, weight=1)

        columns = ("name", "dur", "fmt", "size", "state")
        self.tree = ttk.Treeview(wrap, columns=columns, show="headings",
                                 selectmode="extended", style="Queue.Treeview")
        # 列宽合计 390 < 可用宽度（面板 430 - 内边距 - 滚动条），
        # 字号放大后同步加宽，否则 344.6 KB / 0:04.0 会被截断。
        # 只有文件名伸缩；状态列固定，避免被挤出可视区。
        specs = (
            ("name", "文件名", 160, "w"),
            ("dur", "时长", 62, "e"),
            ("fmt", "格式", 44, "center"),
            ("size", "大小", 72, "e"),
            ("state", "状态", 52, "center"),
        )
        for column, text, width, anchor in specs:
            self.tree.heading(column, text=text, anchor=anchor)
            self.tree.column(column, width=width, minwidth=30, anchor=anchor,
                             stretch=(column == "name"))
        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb = ttk.Scrollbar(wrap, orient="vertical", command=self.tree.yview,
                            style="Vertical.TScrollbar")
        self.tree.configure(yscrollcommand=vsb.set)
        vsb.grid(row=0, column=1, sticky="ns", padx=(2, 0))

        self._configure_queue_tags()

        self.tree.bind("<<TreeviewSelect>>", self._on_select)
        self.tree.bind("<Double-1>", self._on_row_double)

        self.empty_hint = tk.Label(
            wrap, text="把音频文件拖到这里\n或点击「＋ 文件」添加",
            bg=T.PANEL, fg="#43516A", font=T.font(10), justify="center")

        foot = tk.Frame(box, bg=T.PANEL)
        foot.grid(row=3, column=0, sticky="ew", padx=14, pady=(0, 11))
        self.queue_total = tk.Label(foot, text="总时长 --:--", bg=T.PANEL,
                                    fg=T.DIM, font=T.font(8))
        self.queue_total.pack(side="left")
        tk.Label(foot, text="双击试听 · 支持拖放", bg=T.PANEL, fg="#3E4A5E",
                 font=T.font(8)).pack(side="right")

    def _card(self, parent, title, subtitle="", accent=None):
        card = W.SectionCard(parent, title, subtitle, accent=accent)
        card.pack(fill="x", padx=14, pady=(0, 11))
        return card

    def _slider(self, parent, field, label, lo, hi, step, decimals,
                unit="", entry_lo=None, entry_hi=None):
        slider = W.ParamSlider(
            parent, label, lo, hi, value=getattr(self.settings, field, 0),
            entry_lo=entry_lo, entry_hi=entry_hi, step=step, decimals=decimals,
            unit=unit, on_change=lambda value, name=field: self._on_slider(name, value))
        slider.pack(fill="x", pady=1)
        return slider

    def _build_params(self, parent):
        right = tk.Frame(parent, bg=T.PANEL, highlightbackground=T.LINE,
                         highlightthickness=1)
        right.grid(row=0, column=1, sticky="nsew")
        right.grid_rowconfigure(1, weight=1)
        right.grid_columnconfigure(0, weight=1)

        strip = tk.Frame(right, bg=T.PANEL)
        strip.grid(row=0, column=0, sticky="ew", padx=14, pady=(11, 7))
        tk.Label(strip, text="参数调节", bg=T.PANEL, fg=T.TEXT,
                 font=T.font(11, "bold")).pack(side="left")
        self.preset_chip = tk.Label(strip, text="预设：原声直出", bg=T.CARD,
                                    fg=T.ACCENT, font=T.font(8), padx=9, pady=2)
        self.preset_chip.pack(side="left", padx=(10, 0))
        self.hint_var = tk.StringVar(value="")
        tk.Label(strip, textvariable=self.hint_var, bg=T.PANEL, fg=T.DIM,
                 font=T.font(8)).pack(side="right")

        self.scroll = W.ScrollArea(right, bg=T.PANEL)
        self.scroll.grid(row=1, column=0, sticky="nsew", padx=(2, 5), pady=(0, 4))
        holder = self.scroll.inner

        # 1) 音高与速度
        card = self._card(holder, "音高与速度", "变调不变速 / 变速不变调", T.ACCENT)
        self.sl_pitch = self._slider(card.body, "pitch", "音高", -12, 12, 0.1, 1,
                                     "半音", -24, 24)
        self.sl_formant = self._slider(card.body, "formant", "共振峰", -12, 12, 0.1, 1,
                                       "半音", -12, 12)
        self.sl_tempo = self._slider(card.body, "tempo", "速度", 0.25, 4.0, 0.01, 2,
                                     "倍速", 0.25, 4.0)
        line = tk.Frame(card.body, bg=T.CARD)
        line.pack(fill="x", pady=(9, 1))
        tk.Label(line, text="音质档位", bg=T.CARD, fg=T.MUTED, font=T.font(9),
                 width=7, anchor="w").pack(side="left")
        self.seg_quality = W.SegmentedControl(
            line, [(key, str(text)) for key, text in M.QUALITY_LABELS.items()],
            key=self.settings.quality, on_change=self._on_quality)
        self.seg_quality.pack(side="left")

        # 2) 音色与均衡
        card = self._card(holder, "音色与均衡", "明暗、厚薄与空间感", T.ACCENT2)
        self.sl_low = self._slider(card.body, "eq_low", "低频", -12, 12, 0.5, 1,
                                   "dB", -18, 18)
        self.sl_mid = self._slider(card.body, "eq_mid", "中频", -12, 12, 0.5, 1,
                                   "dB", -18, 18)
        self.sl_high = self._slider(card.body, "eq_high", "高频", -12, 12, 0.5, 1,
                                    "dB", -18, 18)
        self.sl_hp = self._slider(card.body, "highpass", "低切", 0, 4000, 10, 0, "Hz")
        self.sl_lp = self._slider(card.body, "lowpass", "高切", 0, 20000, 100, 0, "Hz")
        self.sl_exciter = self._slider(card.body, "exciter", "激励", 0, 10, 0.1, 1)
        self.sl_width = self._slider(card.body, "width", "立体声", 0, 2, 0.01, 2, "倍")
        self.tg_comp = W.ToggleSwitch(card.body, "动态压缩", value=self.settings.compressor,
                                      desc="压低峰值、抬升细节",
                                      on_change=lambda v: self._on_toggle("compressor", v))
        self.tg_comp.pack(fill="x", pady=(8, 0))

        # 3) 空间与效果
        card = self._card(holder, "空间与效果", "回声、合唱、倒放与淡入淡出", T.ACCENT)
        self.sl_echo = self._slider(card.body, "echo", "回声", 0, 1, 0.01, 2)
        self.sl_chorus = self._slider(card.body, "chorus", "合唱", 0, 1, 0.01, 2)
        self.tg_reverse = W.ToggleSwitch(card.body, "倒放", value=self.settings.reverse,
                                         desc="整段音频反向播放",
                                         on_change=lambda v: self._on_toggle("reverse", v))
        self.tg_reverse.pack(fill="x", pady=(8, 2))
        self.sl_fade_in = self._slider(card.body, "fade_in", "淡入", 0, 15, 0.1, 1, "秒")
        self.sl_fade_out = self._slider(card.body, "fade_out", "淡出", 0, 15, 0.1, 1, "秒")

        # 4) 响度与动态
        card = self._card(holder, "响度与动态", "统一音量、保护峰值", T.WARN)
        self.sl_gain = self._slider(card.body, "gain", "增益", -12, 12, 0.5, 1,
                                    "dB", -40, 30)
        self.tg_norm = W.ToggleSwitch(card.body, "响度标准化", value=self.settings.normalize,
                                      desc="对齐常见流媒体响度",
                                      on_change=lambda v: self._on_toggle("normalize", v))
        self.tg_norm.pack(fill="x", pady=(8, 2))
        self.tg_limit = W.ToggleSwitch(card.body, "峰值限幅", value=self.settings.limiter,
                                       desc="防止削波失真",
                                       on_change=lambda v: self._on_toggle("limiter", v))
        self.tg_limit.pack(fill="x", pady=(2, 0))

        # 5) 输出设置
        card = self._card(holder, "输出设置", "格式、编码与文件命名", T.ACCENT2)
        self.format_row = W.ChoiceRow(
            card.body, "格式", self._format_options(), key=self.settings.out_format,
            on_change=lambda key: self._on_choice("out_format", key), width=22)
        self.format_row.pack(fill="x", pady=2)
        self.bitrate_row = W.ChoiceRow(
            card.body, "码率", list(BITRATE_OPTIONS), key=str(self.settings.bitrate),
            on_change=lambda key: self._on_choice("bitrate", key), width=22)
        self.bitrate_row.pack(fill="x", pady=2)
        self.depth_row = W.ChoiceRow(
            card.body, "位深", list(BITDEPTH_OPTIONS), key=str(self.settings.bit_depth),
            on_change=lambda key: self._on_choice("bit_depth", key), width=22)
        self.depth_row.pack(fill="x", pady=2)
        self.rate_row = W.ChoiceRow(
            card.body, "采样率", list(SAMPLE_RATE_OPTIONS), key=str(self.settings.sample_rate),
            on_change=lambda key: self._on_choice("sample_rate", key), width=22)
        self.rate_row.pack(fill="x", pady=2)
        self.channel_row = W.ChoiceRow(
            card.body, "声道", list(CHANNEL_OPTIONS), key=str(self.settings.channels),
            on_change=lambda key: self._on_choice("channels", key), width=22)
        self.channel_row.pack(fill="x", pady=2)
        self.dir_row = W.EntryRow(
            card.body, "输出目录", self.settings.out_dir,
            on_change=lambda v: self._on_text("out_dir", v), width=20,
            button=("浏览…", self._pick_out_dir))
        self.dir_row.pack(fill="x", pady=(8, 2))
        self.pattern_row = W.EntryRow(
            card.body, "文件名", self.settings.filename_pattern,
            on_change=lambda v: self._on_text("filename_pattern", v), width=20)
        self.pattern_row.pack(fill="x", pady=2)
        self.pattern_hint = tk.Label(card.body, text="", bg=T.CARD, fg=T.DIM,
                                     font=T.font(8), anchor="w")
        self.pattern_hint.pack(fill="x")
        self.meta_title = W.EntryRow(
            card.body, "标题", self.settings.meta_title,
            on_change=lambda v: self._on_text("meta_title", v), width=20)
        self.meta_title.pack(fill="x", pady=2)
        self.meta_artist = W.EntryRow(
            card.body, "艺术家", self.settings.meta_artist,
            on_change=lambda v: self._on_text("meta_artist", v), width=20)
        self.meta_artist.pack(fill="x", pady=2)
        self.meta_album = W.EntryRow(
            card.body, "专辑", self.settings.meta_album,
            on_change=lambda v: self._on_text("meta_album", v), width=20)
        self.meta_album.pack(fill="x", pady=2)

        # 6) 裁剪与高级
        card = self._card(holder, "裁剪与高级", "只导出需要的片段", T.MUTED)
        self.sl_trim_start = self._slider(card.body, "trim_start", "起点", 0, 300,
                                          0.1, 1, "秒")
        self.sl_trim_end = self._slider(card.body, "trim_end", "终点", 0, 300,
                                        0.1, 1, "秒")
        tk.Label(card.body, text="终点填 0 表示到结尾；起止均按源文件时间计算。",
                 bg=T.CARD, fg=T.DIM, font=T.font(8), anchor="w",
                 justify="left").pack(fill="x", pady=(6, 0))

        tk.Frame(holder, bg=T.PANEL, height=2).pack(fill="x")

    def _configure_queue_tags(self):
        """队列状态色跟随当前主题（换配色后需要重新调用）。"""
        try:
            for tag, color in (("wait", T.MUTED), ("busy", T.ACCENT),
                               ("done", T.OK), ("fail", T.ERR),
                               ("cancel", T.WARN)):
                self.tree.tag_configure(tag, foreground=color)
        except tk.TclError:
            pass

    def _build_bottom(self):
        bottom = tk.Frame(self.root, bg=T.PANEL, highlightbackground=T.LINE,
                          highlightthickness=1)
        bottom.grid(row=3, column=0, sticky="ew", padx=12, pady=(0, 12))
        inner = tk.Frame(bottom, bg=T.PANEL)
        inner.pack(fill="both", expand=True, padx=12, pady=(8, 10))

        self._build_quickbar(inner)

        self.wave = W.WaveformCanvas(inner, height=104, bg=T.FIELD)
        self.wave.pack(fill="x")

        info = tk.Frame(inner, bg=T.PANEL)
        info.pack(fill="x", pady=(6, 4))
        self.info_var = tk.StringVar(value="未选择文件")
        tk.Label(info, textvariable=self.info_var, bg=T.PANEL, fg=T.MUTED,
                 font=T.font(9), anchor="w").pack(side="left")
        self.estimate_var = tk.StringVar(value="")
        tk.Label(info, textvariable=self.estimate_var, bg=T.PANEL, fg=T.DIM,
                 font=T.font(9)).pack(side="right")

        status = tk.Frame(inner, bg=T.PANEL)
        status.pack(fill="x", pady=(0, 6))
        self.status_var = tk.StringVar(value="就绪")
        self.status_lbl = tk.Label(status, textvariable=self.status_var, bg=T.PANEL,
                                   fg=T.MUTED, font=T.font(9), anchor="w")
        self.status_lbl.pack(side="left")
        self.btn_log = ttk.Button(status, text="日志", style="Link.TButton",
                                  command=self.open_log)
        self.btn_log.pack(side="right")

        row = tk.Frame(inner, bg=T.PANEL)
        row.pack(fill="x")
        self.btn_preview = ttk.Button(row, text="▶  试听 20 秒", style="Soft.TButton",
                                      command=self.on_preview)
        self.btn_preview.pack(side="left")
        self.btn_raw = ttk.Button(row, text="原声试听", style="Ghost.TButton",
                                  command=self.on_preview_raw)
        self.btn_raw.pack(side="left", padx=(6, 0))
        self.btn_stop = ttk.Button(row, text="■  停止", style="Ghost.TButton",
                                   command=self.on_stop)
        self.btn_stop.pack(side="left", padx=(6, 0))
        tk.Frame(row, width=1, height=20, bg=T.LINE).pack(side="left", padx=12, pady=3)
        self.btn_run = ttk.Button(row, text="开始处理", style="Accent.TButton",
                                  command=self.on_process)
        self.btn_run.pack(side="left")
        self.btn_cancel = ttk.Button(row, text="取消", style="Danger.TButton",
                                     command=self.on_cancel, state="disabled")
        self.btn_cancel.pack(side="left", padx=(8, 0))

        self.progress = ttk.Progressbar(row, style="Accent.Horizontal.TProgressbar",
                                        mode="determinate", maximum=100.0, value=0.0)
        self.progress.pack(side="left", fill="x", expand=True, padx=(16, 8))
        self.progress_pct = tk.Label(row, text="0%", bg=T.PANEL, fg=T.DIM,
                                     font=T.mono(9), width=5, anchor="e")
        self.progress_pct.pack(side="left")

        self._refresh_out_dir_label()
        self._refresh_reverse_button()

    def _build_quickbar(self, parent):
        """底部常驻的“输出位置 / 倒放”快捷条，避免用户翻到参数区才能找到。"""
        bar = tk.Frame(parent, bg=T.PANEL)
        bar.pack(fill="x", pady=(0, 6))

        tk.Label(bar, text="输出位置", bg=T.PANEL, fg=T.MUTED,
                 font=T.font(9)).pack(side="left")

        # 先 pack 右侧按钮，再让路径标签吃掉剩余宽度，窄窗口也不会被挤掉。
        self.btn_reverse_quick = ttk.Button(
            bar, text="倒放：关", style="Ghost.TButton",
            command=self._toggle_reverse_quick)
        self.btn_reverse_quick.pack(side="right", padx=(10, 0))
        tk.Label(bar, text="效果", bg=T.PANEL, fg=T.DIM,
                 font=T.font(8)).pack(side="right", padx=(10, 6))

        btn_same = ttk.Button(bar, text="同目录", style="Ghost.TButton",
                              width=7, command=self._use_source_dir)
        btn_same.pack(side="right", padx=(6, 0))
        btn_open = ttk.Button(bar, text="打开", style="Ghost.TButton",
                              width=5, command=self._open_out_dir)
        btn_open.pack(side="right", padx=(6, 0))
        btn_pick = ttk.Button(bar, text="选择…", style="Soft.TButton",
                              width=7, command=self._pick_out_dir)
        btn_pick.pack(side="right", padx=(6, 0))

        self.out_dir_var = tk.StringVar(value="")
        self.out_dir_lbl = tk.Label(
            bar, textvariable=self.out_dir_var, bg=T.FIELD, fg=T.ACCENT,
            font=T.font(8), anchor="w", padx=9, pady=2, cursor="hand2",
            highlightbackground=T.LINE, highlightthickness=1)
        self.out_dir_lbl.pack(side="left", fill="x", expand=True, padx=(9, 6))
        self.out_dir_lbl.bind("<Button-1>", lambda e: self._pick_out_dir())

    # -- 状态与提示 ---------------------------------------------------------
    def _set_status(self, text, kind="muted"):
        colors = {"muted": T.MUTED, "ok": T.OK, "busy": T.ACCENT,
                  "warn": T.WARN, "error": T.ERR}
        self._status_kind = kind if kind in colors else "muted"
        try:
            self.status_var.set(str(text))
            self.status_lbl.configure(fg=colors.get(kind, T.MUTED))
        except tk.TclError:
            pass

    def _set_progress(self, value):
        try:
            percent = max(0.0, min(100.0, float(value)))
            self.progress.configure(value=percent)
            label = self.progress_pct
            if percent <= 0.0:
                label.configure(text="0%", fg=T.DIM)
            elif percent >= 99.95:
                label.configure(text="100%", fg=T.OK)
            else:
                label.configure(text="%d%%" % int(round(percent)), fg=T.ACCENT)
        except Exception:
            pass

    def _alert(self, title, message, kind="info"):
        self._log("[%s] %s" % (title, message))
        if self._smoke_mode:
            return
        try:
            if kind == "error":
                messagebox.showerror(title, message, parent=self.root)
            elif kind == "warn":
                messagebox.showwarning(title, message, parent=self.root)
            else:
                messagebox.showinfo(title, message, parent=self.root)
        except Exception:
            pass

    # -- 日志 ---------------------------------------------------------------
    def _log(self, text):
        line = "%s %s" % (time.strftime("[%H:%M:%S]"), text)
        self._log_lines.append(line)
        if len(self._log_lines) > 500:
            del self._log_lines[:100]
        if self._log_file is not None:
            try:
                self._log_file.write(line + "\n")
                self._log_file.flush()
            except Exception:
                self._log_file = None
        text_widget = self._log_text
        if text_widget is None:
            return
        try:
            if not text_widget.winfo_exists():
                self._log_text = None
                return
            text_widget.configure(state="normal")
            text_widget.insert("end", line + "\n")
            text_widget.see("end")
            text_widget.configure(state="disabled")
        except Exception:
            self._log_text = None

    def open_log(self):
        if self._log_win is not None:
            try:
                if self._log_win.winfo_exists():
                    self._log_win.deiconify()
                    self._log_win.lift()
                    return
            except Exception:
                pass
            self._log_win = None
            self._log_text = None
        try:
            win = tk.Toplevel(self.root)
        except Exception:
            return
        self._log_win = win
        win.title("声匠 · 运行日志")
        win.configure(bg=T.BG)
        win.geometry("780x430")
        win.transient(self.root)

        bar = tk.Frame(win, bg=T.PANEL)
        bar.pack(fill="x")
        ttk.Button(bar, text="复制全部", style="Ghost.TButton",
                   command=self._copy_log).pack(side="left", padx=(10, 6), pady=8)
        ttk.Button(bar, text="清空", style="Ghost.TButton",
                   command=self._clear_log).pack(side="left", pady=8)
        ttk.Button(bar, text="关闭", style="Ghost.TButton",
                   command=win.withdraw).pack(side="right", padx=10, pady=8)
        ttk.Button(bar, text="打开日志文件", style="Ghost.TButton",
                   command=self._open_log_file).pack(side="right", padx=(0, 6), pady=8)

        wrap = tk.Frame(win, bg=T.BG)
        wrap.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        text = tk.Text(wrap, bg=T.FIELD, fg="#B6C4DA", insertbackground=T.ACCENT,
                       relief="flat", font=T.mono(9), wrap="word", bd=0,
                       padx=10, pady=8, highlightthickness=1,
                       highlightbackground=T.LINE)
        text.pack(side="left", fill="both", expand=True)
        vsb = ttk.Scrollbar(wrap, orient="vertical", command=text.yview,
                            style="Vertical.TScrollbar")
        text.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y", padx=(2, 0))
        self._log_text = text
        for line in self._log_lines:
            text.insert("end", line + "\n")
        text.configure(state="disabled")
        text.see("end")
        win.protocol("WM_DELETE_WINDOW", win.withdraw)

    def _copy_log(self):
        if self._log_text is None:
            return
        try:
            content = self._log_text.get("1.0", "end").strip()
            self.root.clipboard_clear()
            self.root.clipboard_append(content)
            self._set_status("日志已复制到剪贴板", "ok")
        except Exception as exc:
            self._set_status("复制失败：%s" % exc, "error")

    def _clear_log(self):
        del self._log_lines[:]
        if self._log_text is not None:
            try:
                self._log_text.configure(state="normal")
                self._log_text.delete("1.0", "end")
                self._log_text.configure(state="disabled")
            except Exception:
                pass

    def _log_path(self):
        return os.path.join(self._appdir, "sound_smith.log")

    def _open_log_file(self):
        path = self._log_path()
        self._log("日志文件：%s" % path)
        if self._smoke_mode:
            return
        try:
            if not os.path.isfile(path):
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write("\n".join(self._log_lines) + "\n")
            os.startfile(path)  # type: ignore[attr-defined]
        except Exception as exc:
            self._alert("无法打开日志文件", "%s\n\n%s" % (path, exc), "warn")

    # -- 参数联动 -----------------------------------------------------------
    def _on_slider(self, field, value):
        if self._syncing:
            return
        try:
            if field in ("highpass", "lowpass"):
                value = int(round(float(value)))
            setattr(self.settings, field, value)
        except Exception:
            return
        self._mark_custom()
        self._update_hints()

    def _on_toggle(self, field, value):
        if self._syncing:
            return
        try:
            setattr(self.settings, field, bool(value))
        except Exception:
            return
        self._mark_custom()
        self._update_hints()
        if field == "reverse":
            self._refresh_reverse_button()

    def _on_choice(self, field, key):
        if self._syncing or key is None:
            return
        value = key
        if field in ("bitrate", "sample_rate", "channels"):
            try:
                value = int(key)
            except (TypeError, ValueError):
                return
        try:
            setattr(self.settings, field, value)
        except Exception:
            return
        if field == "out_format":
            self._update_format_controls()
        self._mark_custom()
        self._update_hints()

    def _on_quality(self, key):
        self._on_choice("quality", key)

    def _on_text(self, field, value):
        if self._syncing:
            return
        text = str(value or "")
        try:
            setattr(self.settings, field, text)
        except Exception:
            return
        if field == "out_dir" and text and os.path.isdir(text):
            self.last_dir = text
        self._mark_custom()
        self._update_hints()
        if field == "out_dir":
            self._refresh_out_dir_label()

    def _mark_custom(self):
        if self._syncing:
            return
        if self.current_preset != CUSTOM_PRESET:
            self.current_preset = CUSTOM_PRESET
            self._set_preset_display(CUSTOM_PRESET)
        self._refresh_estimate()

    def _set_preset_display(self, name):
        self._syncing = True
        try:
            self.preset_var.set(name)
            self.preset_chip.configure(text="预设：%s" % name)
        except Exception:
            pass
        finally:
            self._syncing = False

    def _refresh_preset_values(self):
        names = [CUSTOM_PRESET] + list(M.PRESET_ORDER)
        for name in sorted(self.presets_custom):
            if name not in names:
                names.append(name)
        self._preset_values = names
        try:
            self.preset_box.configure(values=names)
        except tk.TclError:
            pass

    def _sync_all(self):
        self._syncing = True
        try:
            s = self.settings
            self.sl_pitch.set(s.pitch)
            self.sl_formant.set(s.formant)
            self.sl_tempo.set(s.tempo)
            self.seg_quality.set(s.quality)
            self.sl_low.set(s.eq_low)
            self.sl_mid.set(s.eq_mid)
            self.sl_high.set(s.eq_high)
            self.sl_hp.set(s.highpass)
            self.sl_lp.set(s.lowpass)
            self.sl_exciter.set(s.exciter)
            self.sl_width.set(s.width)
            self.tg_comp.set(s.compressor)
            self.sl_echo.set(s.echo)
            self.sl_chorus.set(s.chorus)
            self.tg_reverse.set(s.reverse)
            self.sl_fade_in.set(s.fade_in)
            self.sl_fade_out.set(s.fade_out)
            self.sl_gain.set(s.gain)
            self.tg_norm.set(s.normalize)
            self.tg_limit.set(s.limiter)
            self.format_row.set_key(s.out_format)
            self.bitrate_row.set_key(str(s.bitrate))
            self.depth_row.set_key(str(s.bit_depth))
            self.rate_row.set_key(str(s.sample_rate))
            self.channel_row.set_key(str(s.channels))
            self.dir_row.set(s.out_dir)
            self.pattern_row.set(s.filename_pattern or M.DEFAULT_FILENAME_PATTERN)
            self.meta_title.set(s.meta_title)
            self.meta_artist.set(s.meta_artist)
            self.meta_album.set(s.meta_album)
            self.sl_trim_start.set(s.trim_start)
            self.sl_trim_end.set(s.trim_end)
        except Exception:
            self._log("参数同步异常：\n" + traceback.format_exc())
        finally:
            self._syncing = False
        self._update_format_controls()
        self._update_hints()
        self._refresh_out_dir_label()
        self._refresh_reverse_button()

    def _update_format_controls(self):
        key = self.settings.out_format
        info = None
        for item in self._formats:
            if item.get("key") == key:
                info = item
                break
        try:
            if info is not None and key != "same":
                self.bitrate_row.set_enabled(bool(info.get("lossy")))
                self.depth_row.set_enabled(bool(info.get("supports_bitdepth")))
            else:
                self.bitrate_row.set_enabled(True)
                self.depth_row.set_enabled(True)
        except Exception:
            pass

    def _update_hints(self):
        try:
            s = self.settings
            self.hint_var.set("音高 ×%.2f    共振峰 ×%.2f    速度 ×%.2f"
                              % (2 ** (float(s.pitch) / 12.0),
                                 2 ** (float(s.formant) / 12.0),
                                 float(s.tempo)))
        except Exception:
            try:
                self.hint_var.set("")
            except Exception:
                pass
        self._refresh_estimate()
        self._update_pattern_preview()

    # -- 个性化配色 ---------------------------------------------------------
    def on_choose_palette(self):
        if self._closing:
            return
        try:
            result = PaletteDialog(self.root, self.appearance).show()
        except Exception:
            self._log("打开配色窗口失败：\n" + traceback.format_exc())
            self._alert("无法打开配色窗口", "配色窗口初始化失败，请查看日志。", "error")
            return
        if result:
            self._apply_appearance(result)

    def _apply_appearance(self, result):
        """实时换色：重装 ttk 样式，再让自绘控件按新调色板重画。"""
        try:
            self.appearance = T.apply_appearance(result)
            T.setup(self.root)
            self.root.configure(bg=T.BG)
        except Exception:
            self._log("应用配色失败：\n" + traceback.format_exc())
            self._alert("配色应用失败", "界面仍保持原配色，请查看日志。", "warn")
            return
        self._restyle_widgets(self.root)
        self._configure_queue_tags()
        try:
            self.preset_chip.configure(fg=T.ACCENT)
        except tk.TclError:
            pass
        self._refresh_out_dir_label()
        self._refresh_reverse_button()
        name = self.appearance.get("name") or "自定义"
        self._set_status("配色已切换：%s" % name, "ok")
        try:
            self._set_progress(float(self.progress["value"]))
        except Exception:
            pass
        self._save_state()
        self._log("配色切换为 %s（%s / %s）" %
                  (name, self.appearance.get("accent"), self.appearance.get("accent2")))

    def _restyle_widgets(self, widget):
        """递归调用自绘控件的 apply_theme()；普通 ttk 控件由 T.setup 负责。"""
        try:
            children = widget.winfo_children()
        except tk.TclError:
            return
        for child in children:
            apply_theme = getattr(child, "apply_theme", None)
            if callable(apply_theme):
                try:
                    apply_theme()
                except Exception:
                    self._log("刷新控件配色失败：\n" + traceback.format_exc())
            self._restyle_widgets(child)

    def _format_options(self):
        options = []
        for item in self._formats:
            key = str(item.get("key") or "")
            if not key:
                continue
            label = str(item.get("label") or key.upper())
            ext = str(item.get("ext") or "")
            options.append((key, "%s  (.%s)" % (label, ext) if ext else label))
        if not options:
            options = [(str(item["key"]), str(item["label"])) for item in FALLBACK_FORMATS]
        return options

    def _set_formats(self, formats):
        cleaned = []
        for item in formats or []:
            if isinstance(item, dict) and item.get("key"):
                cleaned.append(item)
        if not cleaned:
            return
        self._formats = cleaned
        try:
            self.format_row.set_options(self._format_options(),
                                        key=self.settings.out_format)
        except Exception:
            pass
        self._update_format_controls()
        self._update_pattern_preview()

    def _update_pattern_preview(self):
        widget = getattr(self, "pattern_hint", None)
        if widget is None:
            return
        pattern = self.settings.filename_pattern or M.DEFAULT_FILENAME_PATTERN
        item = self._selected_item()
        base = os.path.splitext(item.name)[0] if item is not None else "示例音频"
        ext = ""
        for info in self._formats:
            if info.get("key") == self.settings.out_format:
                if info.get("ext"):
                    ext = "." + str(info["ext"])
                break
        if not ext and item is not None:
            ext = os.path.splitext(item.name)[1]
        try:
            text = (pattern
                    .replace("{name}", base)
                    .replace("{index}", "1")
                    .replace("{date}", time.strftime("%Y%m%d"))
                    .replace("{pitch}", "%+.1f" % float(self.settings.pitch))
                    .replace("{tempo}", "%.2f" % float(self.settings.tempo)))
        except Exception:
            text = base
        try:
            widget.configure(text="示例：%s%s" % (text, ext))
        except tk.TclError:
            pass

    def _refresh_estimate(self):
        try:
            self.estimate_var.set("")
        except tk.TclError:
            return
        item = self._selected_item()
        if item is None or item.info is None:
            return
        if getattr(item.info, "error", ""):
            return
        try:
            source = float(item.info.duration or 0.0)
        except Exception:
            return
        if source <= 0:
            return
        try:
            output = float(self.settings.output_duration(source))
        except Exception:
            return
        if output <= 0:
            return
        try:
            self.estimate_var.set("预计输出 " + M.format_duration(output))
        except Exception:
            pass

    # -- 预设 ---------------------------------------------------------------
    def on_preset_selected(self, event=None):
        if self._syncing:
            return
        name = self.preset_var.get()
        if name == CUSTOM_PRESET:
            self.current_preset = CUSTOM_PRESET
            self._set_preset_display(CUSTOM_PRESET)
            return
        if name in M.PRESETS:
            try:
                base = M.settings_from_preset(name)
            except Exception as exc:
                self._log("应用预设失败：%s" % exc)
                self._set_preset_display(self.current_preset)
                return
            self._apply_settings(base, keep_output=True)
        elif name in self.presets_custom:
            try:
                base = M.ProcessSettings.from_dict(self.presets_custom[name])
                base.sanitize()
            except Exception as exc:
                self._log("应用自定义预设失败：%s" % exc)
                self._set_preset_display(self.current_preset)
                return
            self._apply_settings(base, keep_output=False)
        else:
            self._set_preset_display(self.current_preset)
            return
        self.current_preset = name
        self._set_preset_display(name)
        self._set_status("已应用预设：%s" % name, "ok")
        self._log("应用预设：%s" % name)

    def _apply_settings(self, base, keep_output=True):
        if keep_output:
            try:
                base.out_dir = self.settings.out_dir
                base.filename_pattern = (self.settings.filename_pattern
                                         or M.DEFAULT_FILENAME_PATTERN)
            except Exception:
                pass
        self.settings = base
        self._sync_all()

    def on_save_preset(self):
        try:
            name = simpledialog.askstring("保存预设", "给当前参数起个名字：",
                                          parent=self.root)
        except Exception:
            name = None
        if not name:
            return
        name = str(name).strip()
        if not name:
            return
        if name in M.PRESETS:
            self._alert("名称重复", "「%s」是内置预设名，请换一个。" % name, "warn")
            return
        if name == CUSTOM_PRESET:
            self._alert("名称无效", "「自定义」是保留名称，请换一个。", "warn")
            return
        self.presets_custom[name] = self.settings.to_dict()
        if not self._save_presets_file():
            self._alert("保存失败", "无法写入预设文件：\n%s"
                        % os.path.join(self._appdir, "presets.json"), "error")
            return
        self._refresh_preset_values()
        self.current_preset = name
        self._set_preset_display(name)
        self._set_status("已保存预设「%s」" % name, "ok")
        self._log("保存自定义预设：%s" % name)

    def _save_presets_file(self):
        return _write_json(os.path.join(self._appdir, "presets.json"),
                           self.presets_custom)

    def on_reset(self):
        if self._processing:
            self._set_status("处理中无法重置参数", "warn")
            return
        if not self._smoke_mode:
            try:
                if not messagebox.askyesno("重置参数", "把所有参数恢复为默认值？",
                                           parent=self.root):
                    return
            except Exception:
                pass
        self.settings = M.ProcessSettings()
        self.current_preset = "原声直出"
        self._sync_all()
        self._set_preset_display("原声直出")
        self._set_status("参数已重置为默认值", "ok")
        self._log("重置参数为默认值")

    # -- 队列 ---------------------------------------------------------------
    def _dialog_dir(self, preferred=""):
        for candidate in (preferred, self.last_dir, self.settings.out_dir,
                          os.path.expanduser("~")):
            try:
                if candidate and os.path.isdir(candidate):
                    return candidate
            except Exception:
                continue
        return os.path.expanduser("~")

    def on_add_files(self):
        if self._processing:
            self._set_status("处理中无法添加文件", "warn")
            return
        try:
            paths = filedialog.askopenfilenames(
                parent=self.root, title="添加音频文件",
                initialdir=self._dialog_dir(), filetypes=M.INPUT_FILETYPES)
        except Exception as exc:
            self._log("打开文件对话框失败：%s" % exc)
            return
        paths = list(paths or [])
        if not paths:
            return
        try:
            folder = os.path.dirname(os.path.abspath(paths[0]))
            if os.path.isdir(folder):
                self.last_dir = folder
        except Exception:
            pass
        self._add_paths(paths)

    def on_add_folder(self):
        if self._processing:
            self._set_status("处理中无法添加文件", "warn")
            return
        try:
            path = filedialog.askdirectory(parent=self.root, title="添加文件夹（含子文件夹）",
                                           initialdir=self._dialog_dir())
        except Exception as exc:
            self._log("打开文件夹对话框失败：%s" % exc)
            return
        if not path:
            return
        self.last_dir = path
        self._set_status("正在扫描文件夹…", "busy")
        self._add_paths([path])

    def _pick_out_dir(self):
        """输出设置里的「浏览…」：选择输出目录。"""
        try:
            path = filedialog.askdirectory(parent=self.root, title="选择输出目录",
                                           initialdir=self._dialog_dir())
        except Exception as exc:
            self._log("打开目录对话框失败：%s" % exc)
            return
        if not path:
            return
        self._apply_out_dir(path)

    def _apply_out_dir(self, path):
        """统一入口：参数卡里的目录框、底部快捷条都走这里。"""
        path = str(path or "").strip()
        if path:
            try:
                path = os.path.abspath(os.path.expanduser(path))
            except Exception:
                pass
        self.settings.out_dir = path
        if path:
            self.last_dir = path
        try:
            self.dir_row.set(path)
        except Exception:
            pass
        self._refresh_out_dir_label()
        self._mark_custom()
        self._log("输出目录：" + (path or "与源文件同目录"))
        self._set_status("输出位置：" + (path or "与源文件同目录"), "ok")

    def _refresh_out_dir_label(self):
        try:
            path = str(self.settings.out_dir or "").strip()
        except Exception:
            path = ""
        try:
            if path:
                self.out_dir_var.set(_shorten_path(path, 64))
                self.out_dir_lbl.configure(fg=T.ACCENT)
            else:
                self.out_dir_var.set("与源文件同目录（点击选择）")
                self.out_dir_lbl.configure(fg=T.MUTED)
        except (AttributeError, tk.TclError):
            pass

    def _refresh_reverse_button(self):
        try:
            on = bool(self.settings.reverse)
            self.btn_reverse_quick.configure(
                text=("倒放：开" if on else "倒放：关"),
                style=("Soft.TButton" if on else "Ghost.TButton"))
        except (AttributeError, tk.TclError):
            pass

    def _toggle_reverse_quick(self):
        value = not bool(self.settings.reverse)
        self._on_toggle("reverse", value)
        try:
            self.tg_reverse.set(value)
        except Exception:
            pass

    def _use_source_dir(self):
        self._apply_out_dir("")

    def _open_out_dir(self):
        path = str(self.settings.out_dir or "").strip()
        if not path:
            path = self._current_source_dir()
        if not path:
            self._set_status("还没有可打开的输出目录，请先选择或添加音频", "warn")
            return
        if not os.path.isdir(path):
            self._set_status("输出目录还不存在，开始处理时会自动创建", "warn")
            return
        if self._smoke_mode:
            return
        try:
            os.startfile(path)  # type: ignore[attr-defined]
        except Exception as exc:
            self._alert("无法打开输出目录", "%s\n\n%s" % (path, exc), "warn")

    def _current_source_dir(self):
        """优先当前选中文件，其次队列首个文件所在的目录。"""
        item = self._selected_item()
        if item is None and self._order:
            item = self._items.get(self._order[0])
        if item is None:
            return ""
        try:
            return os.path.dirname(os.path.abspath(item.path))
        except Exception:
            return ""

    def _on_drop_paths(self, paths):
        try:
            self._add_paths(list(paths or []))
        except Exception:
            pass

    def _add_paths(self, paths):
        if self._closing:
            return
        if self._processing:
            self._set_status("处理中无法修改队列", "warn")
            return
        files = []
        skipped = 0
        for raw in paths or []:
            try:
                path = os.path.abspath(str(raw).strip().strip('"'))
            except Exception:
                skipped += 1
                continue
            if not path or not os.path.exists(path):
                skipped += 1
                continue
            if os.path.isdir(path):
                found = _walk_audio(path)
                if found:
                    files.extend(found)
                else:
                    skipped += 1
            elif os.path.splitext(path)[1].lower() in M.AUDIO_EXTS:
                files.append(path)
            else:
                skipped += 1

        existing = set()
        for item_id in self._order:
            item = self._items.get(item_id)
            if item is not None:
                existing.add(os.path.normcase(os.path.abspath(item.path)))

        added = 0
        for path in files:
            key = os.path.normcase(os.path.abspath(path))
            if key in existing:
                continue
            existing.add(key)
            item = QueueItem(self._next_id, path)
            self._next_id += 1
            try:
                self.tree.insert("", "end", iid=str(item.id),
                                 values=self._row_values(item),
                                 tags=(item.tag,))
            except tk.TclError:
                continue
            self._items[item.id] = item
            self._order.append(item.id)
            self._probe_q.put((item.id, path))
            added += 1

        self._refresh_queue_meta()
        if added:
            self._log("加入队列 %d 个文件%s" % (added,
                      ("，跳过 %d 个" % skipped) if skipped else ""))
            self._set_status("已添加 %d 个文件" % added, "ok")
            if not self.tree.selection() and self._order:
                first = str(self._order[0])
                try:
                    self.tree.selection_set(first)
                    self.tree.focus(first)
                    self.tree.see(first)
                except tk.TclError:
                    pass
        elif skipped:
            self._set_status("没有可用的音频文件（跳过 %d 项）" % skipped, "warn")

    def on_remove(self):
        if self._processing:
            self._set_status("处理中无法修改队列", "warn")
            return
        selection = list(self.tree.selection())
        if not selection:
            return
        removed = 0
        for iid in selection:
            try:
                item_id = int(iid)
            except Exception:
                continue
            item = self._items.pop(item_id, None)
            if item is None:
                continue
            try:
                self._order.remove(item_id)
            except ValueError:
                pass
            try:
                self.tree.delete(iid)
            except tk.TclError:
                pass
            removed += 1
        self._refresh_queue_meta()
        if self._order:
            first = str(self._order[0])
            try:
                self.tree.selection_set(first)
                self.tree.focus(first)
            except tk.TclError:
                pass
        else:
            self._clear_detail()
        if removed:
            self._log("移除 %d 个文件" % removed)
            self._set_status("已移除 %d 个文件" % removed, "muted")

    def on_clear(self):
        if self._processing:
            self._set_status("处理中无法修改队列", "warn")
            return
        if not self._order:
            return
        count = len(self._order)
        self._items.clear()
        del self._order[:]
        try:
            self.tree.delete(*self.tree.get_children())
        except tk.TclError:
            pass
        self._refresh_queue_meta()
        self._clear_detail()
        self._log("清空队列：%d 个文件" % count)
        self._set_status("已清空队列（%d 个文件）" % count, "muted")

    def _clear_detail(self):
        try:
            self.info_var.set("未选择文件")
            self.estimate_var.set("")
            self.wave.set_message("选择文件后在此显示波形")
        except Exception:
            pass
        self._wave_token += 1

    def _row_values(self, item):
        info = item.info
        if info is not None and not getattr(info, "error", "") and info.duration:
            duration = info.duration_text
        else:
            duration = "--:--"
        size = M.format_size(info.size if info is not None and info.size else item.size)
        state = "%d%%" % int(round(item.progress)) if item.state == "处理中" else item.state
        return (item.name, duration, item.ext, size, state)

    def _refresh_row(self, item):
        iid = str(item.id)
        try:
            if not self.tree.exists(iid):
                return
            self.tree.item(iid, values=self._row_values(item), tags=(item.tag,))
        except tk.TclError:
            pass

    def _refresh_queue_meta(self):
        count = len(self._order)
        try:
            self.queue_count.configure(text="%d 个文件" % count)
        except tk.TclError:
            pass
        total = 0.0
        for item_id in self._order:
            item = self._items.get(item_id)
            info = item.info if item is not None else None
            if info is None or getattr(info, "error", ""):
                continue
            try:
                total += float(info.duration or 0.0)
            except Exception:
                continue
        try:
            self.queue_total.configure(
                text=("总时长 " + M.format_duration(total)) if total > 0 else "总时长 --:--")
        except tk.TclError:
            pass
        try:
            if count == 0:
                self.empty_hint.place(relx=0.5, rely=0.46, anchor="center")
            else:
                self.empty_hint.place_forget()
        except tk.TclError:
            pass

    def _selected_item(self):
        try:
            selection = self.tree.selection()
        except tk.TclError:
            return None
        if not selection:
            return None
        try:
            return self._items.get(int(selection[0]))
        except Exception:
            return None

    def _on_select(self, event=None):
        if self._closing:
            return
        item = self._selected_item()
        if item is None:
            self._clear_detail()
            return
        self._update_info_line(item)
        self._schedule_waveform(item)

    def _on_row_double(self, event):
        iid = self.tree.identify_row(event.y)
        if not iid:
            return
        try:
            self.tree.selection_set(iid)
            self.tree.focus(iid)
        except tk.TclError:
            return
        try:
            item = self._items.get(int(iid))
        except (TypeError, ValueError):
            item = None
        # 已处理完成的条目：双击打开输出所在文件夹；否则双击试听
        if item is not None and item.output and os.path.isfile(item.output):
            self._reveal_output(item)
            return
        self.on_preview()

    def _reveal_output(self, item):
        """在资源管理器中打开已生成文件所在目录。"""
        path = str(item.output or "")
        if not path or not os.path.isfile(path):
            self._set_status("输出文件不存在", "warn")
            return
        if self._smoke_mode:
            self._log("（冒烟模式）输出文件：%s" % path)
            return
        folder = os.path.dirname(path) or "."
        try:
            os.startfile(folder)
            self._set_status("已打开输出目录：%s" % folder, "ok")
        except Exception as exc:
            self._log("打开输出目录失败：%s" % exc)

    def _update_info_line(self, item):
        info = item.info
        try:
            if info is not None and not getattr(info, "error", ""):
                parts = [item.name]
                if info.duration:
                    parts.append("时长 " + info.duration_text)
                if getattr(info, "sample_rate", 0):
                    parts.append(info.sample_rate_text)
                if getattr(info, "channels", 0):
                    parts.append(info.channel_text)
                if getattr(info, "codec", ""):
                    parts.append(str(info.codec))
                if getattr(info, "bitrate", 0):
                    parts.append(info.bitrate_text)
                if getattr(info, "size", 0):
                    parts.append(info.size_text)
                self.info_var.set("  ·  ".join(str(p) for p in parts))
            elif info is not None:
                self.info_var.set("%s  ·  无法读取：%s"
                                  % (item.name, getattr(info, "error", "")))
            else:
                self.info_var.set("%s  ·  读取中…" % item.name)
        except Exception:
            pass
        self._refresh_estimate()
        self._update_pattern_preview()

    # -- 后台线程 -----------------------------------------------------------
    def _start_probe_worker(self):
        thread = threading.Thread(target=self._probe_worker,
                                  name="sound-ss-probe", daemon=True)
        thread.start()

    def _probe_worker(self):
        while True:
            try:
                task = self._probe_q.get()
            except Exception:
                return
            if not task or task[0] is None:
                return
            item_id, path = task
            module = engine_module()
            if module is None:
                self._events.put(("probe", item_id,
                                  _make_error_info(path, engine_error() or "音频引擎未就绪")))
                continue
            try:
                info = module.probe_audio(path)
            except Exception as exc:
                info = _make_error_info(path, str(exc) or type(exc).__name__)
            self._events.put(("probe", item_id, info))

    def _check_engine_async(self):
        def work():
            module = engine_module()
            if module is None:
                self._events.put(("engine", False,
                                  engine_error() or "audio.engine 未加载", []))
                return
            try:
                path = module.find_ffmpeg()
            except Exception as exc:
                self._events.put(("engine", False, "未找到 ffmpeg（%s）" % exc, []))
                return
            version = ""
            try:
                version = str(module.ffmpeg_version())
            except Exception:
                version = ""
            formats = []
            try:
                formats = list(module.list_output_formats() or [])
            except Exception:
                formats = []
            detail = version or os.path.basename(str(path or "")) or "ffmpeg"
            self._events.put(("engine", True, detail, formats))

        threading.Thread(target=work, name="sound-ss-engine", daemon=True).start()

    # -- 事件泵 -------------------------------------------------------------
    def _pump(self):
        self._pump_job = None
        if self._closing:
            return
        drained = 0
        while drained < 400:
            try:
                event = self._events.get_nowait()
            except queue.Empty:
                break
            drained += 1
            try:
                self._dispatch(event)
            except Exception:
                self._log("界面事件处理异常：\n" + traceback.format_exc())
        if self._closing:
            return
        try:
            self._pump_job = self.root.after(60, self._pump)
        except tk.TclError:
            self._pump_job = None

    def _dispatch(self, event):
        kind = event[0]
        if kind == "log":
            self._log(event[1])
        elif kind == "probe":
            self._handle_probe(event[1], event[2])
        elif kind == "waveform":
            self._handle_waveform(*event[1:])
        elif kind == "engine":
            self._handle_engine(*event[1:])
        elif kind == "item_state":
            self._handle_item_state(*event[1:])
        elif kind == "item_progress":
            self._handle_item_progress(*event[1:])
        elif kind == "file_start":
            self._handle_file_start(*event[1:])
        elif kind == "file_done":
            self._handle_file_done(*event[1:])
        elif kind == "batch_done":
            self._handle_batch_done(event[1])
        elif kind == "preview_progress":
            self._handle_preview_progress(event[1])
        elif kind == "preview_ready":
            self._handle_preview_ready(*event[1:])
        elif kind == "preview_failed":
            self._handle_preview_failed(event[1])

    def _handle_engine(self, ok, detail, formats):
        self._engine_ok = bool(ok)
        try:
            if ok:
                self.engine_chip.configure(text="●  引擎就绪", fg=T.OK)
                self.warn_bar.grid_remove()
                self._set_status("引擎就绪 · %s" % detail, "ok")
                self._log("音频引擎就绪：%s" % detail)
                self._set_formats(formats)
                self._reprobe_failed()
            else:
                self.engine_chip.configure(text="●  引擎未就绪", fg=T.ERR)
                self.warn_lbl.configure(
                    text="⚠  未检测到可用的音频引擎 / ffmpeg：%s"
                         "　你仍然可以浏览文件、调整参数并保存预设，"
                         "但试听、波形与正式处理需要引擎就绪后重启程序。" % detail)
                self.warn_bar.grid()
                self._set_status("引擎未就绪 · 界面功能可用，音频功能待引擎就绪", "error")
                self._log("音频引擎不可用：%s" % detail)
        except tk.TclError:
            pass

    def _reprobe_failed(self):
        stale = []
        for item_id in self._order:
            item = self._items.get(item_id)
            if item is None:
                continue
            info = item.info
            if info is None or getattr(info, "error", ""):
                stale.append(item)
        for item in stale:
            item.state = "读取中"
            item.tag = "wait"
            self._refresh_row(item)
            self._probe_q.put((item.id, item.path))

    def _handle_probe(self, item_id, info):
        item = self._items.get(item_id)
        if item is None:
            return
        item.info = info
        error = getattr(info, "error", "") if info is not None else "读取失败"
        if info is None or error:
            item.state = "无法读取"
            item.tag = "fail"
            if error:
                self._log("无法读取 %s：%s" % (item.name, error))
        else:
            item.state = "等待"
            item.tag = "wait"
        self._refresh_row(item)
        self._refresh_queue_meta()
        selected = self._selected_item()
        if selected is not None and selected.id == item.id:
            self._update_info_line(item)

    # -- 波形 ---------------------------------------------------------------
    def _schedule_waveform(self, item):
        if self._wave_job is not None:
            try:
                self.root.after_cancel(self._wave_job)
            except Exception:
                pass
            self._wave_job = None
        self._wave_token += 1
        token = self._wave_token
        try:
            self.wave.set_message("正在生成波形…")
        except Exception:
            pass
        try:
            self._wave_job = self.root.after(
                140, lambda: self._request_waveform(item, token))
        except tk.TclError:
            self._wave_job = None

    def _request_waveform(self, item, token):
        self._wave_job = None
        if self._closing or token != self._wave_token:
            return
        module = engine_module()
        path = item.path
        name = item.name
        if module is None:
            try:
                self.wave.set_message("音频引擎未就绪，无法生成波形", "warn")
            except Exception:
                pass
            return
        if item.info is not None and getattr(item.info, "error", ""):
            try:
                self.wave.set_message("无法生成波形：%s" % item.info.error, "warn")
            except Exception:
                pass
            return

        def work():
            try:
                peaks, duration = module.waveform_peaks(path, 900)
                self._events.put(("waveform", token, peaks, duration, name, ""))
            except Exception as exc:
                self._events.put(("waveform", token, [], 0.0, name,
                                  str(exc) or type(exc).__name__))

        threading.Thread(target=work, name="sound-ss-wave", daemon=True).start()

    def _handle_waveform(self, token, peaks, duration, caption, error):
        if self._closing or token != self._wave_token:
            return
        try:
            if error:
                self.wave.set_message("无法生成波形：%s" % error, "warn")
                return
            if not peaks:
                self.wave.set_message("没有可用的波形数据", "warn")
                return
            self.wave.set_peaks(peaks, duration, caption=caption)
        except Exception:
            pass

    # -- 试听 ---------------------------------------------------------------
    def on_preview(self):
        self._start_preview(raw=False)

    def on_preview_raw(self):
        self._start_preview(raw=True)

    def _ensure_temp_dir(self):
        if self._temp_dir and os.path.isdir(self._temp_dir):
            return self._temp_dir
        path = tempfile.mkdtemp(prefix="SoundSmith_", dir=tempfile.gettempdir())
        self._temp_dir = path
        return path

    def _reset_preview_dir(self):
        path = self._ensure_temp_dir()
        try:
            for name in os.listdir(path):
                if name.startswith("preview_") and name.endswith(".wav"):
                    try:
                        os.remove(os.path.join(path, name))
                    except Exception:
                        pass
        except Exception:
            pass
        return path

    def _set_preview_buttons(self, busy):
        state = "disabled" if busy else "normal"
        for button in (self.btn_preview, self.btn_raw):
            try:
                button.configure(state=state)
            except tk.TclError:
                pass

    def _start_preview(self, raw=False):
        if self._preview_busy:
            self._set_status("正在生成试听片段，请稍候…", "busy")
            return
        item = self._selected_item()
        if item is None:
            self._alert("未选择文件", "请先在左侧文件队列里选中一个文件。", "info")
            return
        if item.info is not None and getattr(item.info, "error", ""):
            self._alert("文件无法读取", str(item.info.error), "error")
            return
        if winsound is None:
            self._alert("无法播放", "当前环境不支持音频播放（winsound 不可用）。", "error")
            return
        module = engine_module()
        if module is None:
            self._alert("引擎未就绪",
                        "音频引擎不可用，暂时无法试听：\n%s" % (engine_error() or "audio.engine 未加载"),
                        "error")
            return

        self._stop_playback()
        try:
            folder = self._reset_preview_dir()
        except Exception as exc:
            self._alert("无法创建临时目录", str(exc), "error")
            return
        wav = os.path.join(folder, "preview_%d_%s.wav"
                           % (int(time.time() * 1000), "raw" if raw else "fx"))
        if raw:
            preview_settings = M.ProcessSettings()
            preview_settings.sanitize()
        else:
            preview_settings = self.settings.copy()
            preview_settings.sanitize()
        info = item.info
        path = item.path
        seconds = 20.0
        cancel = threading.Event()
        self._preview_cancel = cancel
        self._preview_busy = True
        self._set_preview_buttons(True)
        self._set_status("正在渲染试听片段（%.0f 秒）…" % seconds, "busy")
        if not self._processing:
            self._set_progress(0)

        def work():
            try:
                result = module.render_preview(
                    path, wav, preview_settings, info=info, seconds=seconds,
                    on_progress=lambda percent, label="": self._events.put(
                        ("preview_progress", percent)),
                    cancel_event=cancel)
            except Exception as exc:
                self._events.put(("preview_failed", str(exc) or type(exc).__name__))
                return
            if isinstance(result, dict) and result.get("cancelled"):
                self._events.put(("preview_failed", "已取消"))
                return
            clip = seconds
            if isinstance(result, dict):
                try:
                    clip = float(result.get("duration") or seconds)
                except (TypeError, ValueError):
                    clip = seconds
            self._events.put(("preview_ready", wav, clip, bool(raw)))

        threading.Thread(target=work, name="sound-ss-preview", daemon=True).start()

    def _handle_preview_progress(self, percent):
        if self._processing:
            return
        try:
            if percent is not None and float(percent) >= 0:
                self._set_progress(float(percent))
        except Exception:
            pass

    def _handle_preview_ready(self, path, seconds, raw):
        self._preview_busy = False
        self._set_preview_buttons(False)
        if not self._processing:
            self._set_progress(0)
        if not os.path.isfile(path):
            self._handle_preview_failed("试听文件生成失败：%s" % path)
            return
        self._play_wav(path, seconds, "原声试听" if raw else "效果试听")

    def _handle_preview_failed(self, message):
        self._preview_busy = False
        self._set_preview_buttons(False)
        if not self._processing:
            self._set_progress(0)
        if message == "已取消":
            self._set_status("试听已取消", "muted")
            return
        self._log("试听失败：%s" % message)
        self._set_status("试听失败", "error")
        self._alert("试听失败", str(message), "error")

    def _play_wav(self, path, seconds, kind):
        if winsound is None:
            return
        self._stop_playback()
        try:
            winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC
                               | winsound.SND_NODEFAULT)
        except Exception as exc:
            self._set_status("播放失败：%s" % exc, "error")
            self._alert("播放失败", str(exc), "error")
            return
        self._playing = path
        try:
            delay = int(max(1.0, float(seconds)) * 1000) + 400
            self._play_timer = self.root.after(delay, self._finish_play)
        except tk.TclError:
            self._play_timer = None
        self._set_status("%s中（%.0f 秒）…" % (kind, max(1.0, float(seconds))), "ok")

    def _finish_play(self):
        self._play_timer = None
        self._playing = ""
        if not self._processing and not self._preview_busy:
            self._set_progress(0)
        self._set_status("就绪", "muted")

    def _stop_playback(self):
        if self._play_timer is not None:
            try:
                self.root.after_cancel(self._play_timer)
            except Exception:
                pass
            self._play_timer = None
        if winsound is not None:
            try:
                winsound.PlaySound(None, winsound.SND_ASYNC)
            except Exception:
                pass
        self._playing = ""

    def on_stop(self):
        if self._preview_busy:
            try:
                self._preview_cancel.set()
            except Exception:
                pass
        stopped = bool(self._playing) or self._preview_busy
        self._stop_playback()
        if not self._processing:
            self._set_progress(0)
        self._set_status("已停止播放" if stopped else "就绪", "muted")

    # -- 处理 ---------------------------------------------------------------
    def on_process(self):
        if self._processing:
            return
        if not self._order:
            self._alert("队列为空", "请先添加要处理的音频文件。", "info")
            return
        module = engine_module()
        jobs = []
        skipped = 0
        for item_id in self._order:
            item = self._items.get(item_id)
            if item is None:
                continue
            if item.info is not None and getattr(item.info, "error", ""):
                skipped += 1
                item.state = "无法读取"
                item.tag = "fail"
                self._refresh_row(item)
                continue
            jobs.append((item.id, item.path, item.info))
        if not jobs:
            self._alert("没有可处理的文件",
                        "队列中的文件都无法读取。\n请确认 ffmpeg 可用，或换用其它文件。",
                        "warn")
            return
        if module is None:
            self._alert("引擎未就绪",
                        "音频引擎不可用，暂时无法处理：\n%s\n\n"
                        "界面仍可正常使用；引擎就绪后重启程序即可。"
                        % (engine_error() or "audio.engine 未加载"), "error")
            return

        out_dir = str(self.settings.out_dir or "").strip()
        if out_dir and not os.path.isdir(out_dir):
            if self._smoke_mode:
                try:
                    os.makedirs(out_dir, exist_ok=True)
                except Exception:
                    self._alert("无法创建目录", out_dir, "error")
                    return
            else:
                try:
                    create = messagebox.askyesno(
                        "目录不存在", "输出目录不存在：\n%s\n\n要现在创建它吗？" % out_dir,
                        parent=self.root)
                except Exception:
                    create = False
                if not create:
                    return
                try:
                    os.makedirs(out_dir, exist_ok=True)
                except Exception as exc:
                    self._alert("无法创建目录", str(exc), "error")
                    return

        self.settings.sanitize()
        self._sync_all()
        settings = self.settings.copy()
        self._cancel_event = threading.Event()
        self._batch_total = len(jobs)
        self._batch_done = 0
        self._batch_started = time.time()
        self._set_processing(True)
        self._set_progress(0)
        self._set_status("准备处理 %d 个文件…" % len(jobs), "busy")
        self._log("-" * 52)
        self._log("开始批量处理：%d 个文件%s"
                  % (len(jobs), ("，跳过 %d 个无法读取" % skipped) if skipped else ""))
        self._log("参数：" + self._settings_summary())
        self._log("输出目录：" + (out_dir or "与原文件相同"))
        thread = threading.Thread(target=self._process_worker, args=(jobs, settings),
                                  name="sound-ss-process", daemon=True)
        thread.start()

    def _settings_summary(self):
        s = self.settings
        bits = []
        try:
            bits.append("音高 %+.1f" % float(s.pitch))
            bits.append("共振峰 %+.1f" % float(s.formant))
            bits.append("速度 ×%.2f" % float(s.tempo))
            if s.compressor:
                bits.append("压缩")
            if float(s.echo) > 0.001:
                bits.append("回声 %.2f" % float(s.echo))
            if float(s.chorus) > 0.001:
                bits.append("合唱 %.2f" % float(s.chorus))
            if s.reverse:
                bits.append("倒放")
            if abs(float(s.gain)) > 0.001:
                bits.append("增益 %+.1f dB" % float(s.gain))
            if s.normalize:
                bits.append("响度标准化")
            if s.limiter:
                bits.append("限幅")
            if float(s.fade_in) > 0.001 or float(s.fade_out) > 0.001:
                bits.append("淡入 %.1f / 淡出 %.1f" % (float(s.fade_in), float(s.fade_out)))
            bits.append("格式 %s" % s.out_format)
            if str(s.out_format) not in ("same", "wav", "flac", "aiff"):
                bits.append("%d kbps" % int(s.bitrate))
        except Exception:
            pass
        return " · ".join(bits)

    def _process_worker(self, jobs, settings):
        module = engine_module()
        total = len(jobs)
        ok = fail = cancelled = 0
        outputs = []
        errors = []
        for position, job in enumerate(jobs, start=1):
            item_id, path, info = job
            name = os.path.basename(path)
            if self._cancel_event.is_set():
                cancelled += 1
                self._events.put(("item_state", item_id, "已取消", "cancel"))
                continue
            self._events.put(("item_state", item_id, "处理中", "busy"))
            self._events.put(("file_start", item_id, position, total, name))
            output_path = ""
            try:
                if module is None:
                    raise RuntimeError(engine_error() or "音频引擎不可用")
                target = module.make_output_path(path, settings, index=position)
                if not target:
                    raise RuntimeError("引擎未能生成输出路径")
                self._events.put(("log", "输出 → %s" % target))
                result = module.process_file(
                    path, target, settings, info=info,
                    on_progress=(lambda percent, label="", _id=item_id:
                                 self._events.put(("item_progress", _id, percent))),
                    cancel_event=self._cancel_event)
            except Exception as exc:
                fail += 1
                message = str(exc) or type(exc).__name__
                errors.append("%s：%s" % (name, message))
                self._events.put(("item_state", item_id, "失败", "fail"))
                self._events.put(("log", "失败：%s —— %s" % (name, message)))
                self._events.put(("file_done", item_id, ""))
                continue
            if isinstance(result, dict) and result.get("cancelled"):
                cancelled += 1
                self._events.put(("item_state", item_id, "已取消", "cancel"))
                self._events.put(("log", "已取消：%s" % name))
            elif isinstance(result, dict) and result.get("ok"):
                ok += 1
                output = str(result.get("output") or target)
                output_path = output
                outputs.append(output)
                self._events.put(("item_state", item_id, "完成", "done"))
                elapsed = 0.0
                try:
                    elapsed = float(result.get("elapsed") or 0.0)
                except (TypeError, ValueError):
                    elapsed = 0.0
                self._events.put(("log", "完成：%s → %s（%.1f 秒）"
                                  % (name, os.path.basename(output), elapsed)))
            else:
                fail += 1
                errors.append("%s：引擎未返回结果" % name)
                self._events.put(("item_state", item_id, "失败", "fail"))
                self._events.put(("log", "失败：%s —— 引擎未返回结果" % name))
            self._events.put(("file_done", item_id, output_path))
        self._events.put(("batch_done", {"ok": ok, "fail": fail, "cancelled": cancelled,
                                         "total": total, "outputs": outputs,
                                         "errors": errors}))

    def _set_processing(self, flag):
        self._processing = bool(flag)
        state = "disabled" if flag else "normal"
        for button in (self.btn_run, self.btn_add, self.btn_adddir,
                       self.btn_remove, self.btn_clear,
                       self.btn_save_preset, self.btn_reset):
            try:
                button.configure(state=state)
            except tk.TclError:
                pass
        try:
            self.btn_run.configure(text="处理中…" if flag else "开始处理")
        except tk.TclError:
            pass
        try:
            self.btn_cancel.configure(state="normal" if flag else "disabled",
                                      text="取消")
        except tk.TclError:
            pass

    def _handle_item_state(self, item_id, text, tag):
        item = self._items.get(item_id)
        if item is None:
            return
        item.state = text
        item.tag = tag
        if text != "处理中":
            item.progress = 0.0
        self._refresh_row(item)

    def _handle_item_progress(self, item_id, percent):
        item = self._items.get(item_id)
        if item is None:
            return
        try:
            value = float(percent)
        except (TypeError, ValueError):
            return
        if value < 0:
            return
        item.progress = max(0.0, min(100.0, value))
        if item.state != "处理中":
            item.state = "处理中"
            item.tag = "busy"
        self._refresh_row(item)
        if self._batch_total > 0:
            overall = (self._batch_done + item.progress / 100.0) / float(self._batch_total)
            self._set_progress(overall * 100.0)
            self._set_status("处理中 %d/%d：%s · %d%%"
                             % (min(self._batch_done + 1, self._batch_total),
                                self._batch_total, item.name, int(item.progress)), "busy")

    def _handle_file_start(self, item_id, index, total, name):
        self._batch_total = max(1, int(total))
        self._set_status("正在处理 %d/%d：%s" % (index, self._batch_total, name), "busy")
        self._set_progress(self._batch_done / float(self._batch_total) * 100.0)
        self._log("开始处理 [%d/%d] %s" % (index, self._batch_total, name))

    def _handle_file_done(self, item_id, output=""):
        self._batch_done += 1
        if self._batch_total > 0:
            self._set_progress(self._batch_done / float(self._batch_total) * 100.0)
        item = self._items.get(item_id)
        if item is not None and output:
            item.output = str(output)

    def _handle_batch_done(self, summary):
        self._processing = False
        self._set_processing(False)
        ok = int(summary.get("ok") or 0)
        fail = int(summary.get("fail") or 0)
        cancelled = int(summary.get("cancelled") or 0)
        total = int(summary.get("total") or 0)
        elapsed = max(0.0, time.time() - self._batch_started)
        outputs = summary.get("outputs") or []
        errors = summary.get("errors") or []
        if cancelled and ok == 0 and fail == 0:
            self._set_progress(0)
            self._set_status("已取消处理", "warn")
        elif cancelled:
            self._set_progress(100 if ok else 0)
            parts = []
            if ok:
                parts.append("成功 %d" % ok)
            parts.append("取消 %d" % cancelled)
            if fail:
                parts.append("失败 %d" % fail)
            self._set_status("处理结束：%s · 用时 %.1f 秒"
                             % (" · ".join(parts), elapsed), "warn")
        elif fail:
            self._set_progress(100 if ok else 0)
            self._set_status("处理结束：成功 %d · 失败 %d · 用时 %.1f 秒"
                             % (ok, fail, elapsed), "error")
        else:
            self._set_progress(100)
            self._set_status("处理完成：%d 个文件 · 用时 %.1f 秒" % (ok, elapsed), "ok")
        self._log("批次结束：共 %d，成功 %d，失败 %d，取消 %d，用时 %.1f 秒"
                  % (total, ok, fail, cancelled, elapsed))
        if errors:
            for line in errors[:20]:
                self._log("   ✗ " + str(line))
        if ok and outputs:
            folder = os.path.dirname(outputs[0]) or ""
            self._log("输出目录：%s" % folder)
            if not self._smoke_mode:
                self._alert("处理完成",
                            "已生成 %d 个文件。\n\n输出目录：\n%s" % (len(outputs), folder),
                            "info")
        elif fail and not self._smoke_mode:
            self._alert("有文件处理失败",
                        "失败 %d 个。\n\n详情可点击右下角「日志」查看。" % fail, "warn")

    def on_cancel(self):
        if not self._processing:
            return
        self._cancel_event.set()
        try:
            self.btn_cancel.configure(state="disabled", text="取消中…")
        except tk.TclError:
            pass
        self._set_status("正在取消，请稍候…", "warn")
        self._log("用户请求取消当前批次")

    # -- 持久化 -------------------------------------------------------------
    def _load_state(self):
        data = _read_json(os.path.join(self._appdir, "settings.json"))
        if isinstance(data, dict):
            window = data.get("window")
            if isinstance(window, dict):
                self._apply_saved_geometry(window)
            try:
                saved = data.get("settings")
                if isinstance(saved, dict):
                    self.settings = M.ProcessSettings.from_dict(saved)
                    self.settings.sanitize()
            except Exception:
                self.settings = M.ProcessSettings()
            last_dir = data.get("last_dir")
            if isinstance(last_dir, str) and os.path.isdir(last_dir):
                self.last_dir = last_dir
            preset = data.get("preset")
            if isinstance(preset, str) and preset:
                self.current_preset = preset
        custom = _read_json(os.path.join(self._appdir, "presets.json"))
        if isinstance(custom, dict):
            self.presets_custom = {str(key): value for key, value in custom.items()
                                   if isinstance(value, dict)}

    def _apply_saved_geometry(self, window):
        try:
            width = int(window.get("width") or 0)
            height = int(window.get("height") or 0)
        except (TypeError, ValueError):
            return
        if width < 1100 or height < 700:
            return
        try:
            screen_w = self.root.winfo_screenwidth()
            screen_h = self.root.winfo_screenheight()
        except Exception:
            return
        width = min(width, screen_w)
        height = min(height, screen_h)
        x = window.get("x")
        y = window.get("y")
        try:
            x = int(x)
            y = int(y)
        except (TypeError, ValueError):
            x = y = None
        try:
            if x is not None and y is not None and 0 <= x <= screen_w - 200 and 0 <= y <= screen_h - 200:
                self.root.geometry("%dx%d+%d+%d" % (width, height, x, y))
            else:
                self.root.geometry("%dx%d" % (width, height))
        except Exception:
            pass

    def _save_state(self):
        try:
            width = int(self.root.winfo_width())
            height = int(self.root.winfo_height())
            x = int(self.root.winfo_x())
            y = int(self.root.winfo_y())
            if width < 400 or height < 300:
                raise ValueError("window not mapped")
            geometry = {"width": width, "height": height, "x": x, "y": y}
        except Exception:
            default = self._default_geometry
            geometry = {"width": default[0], "height": default[1],
                        "x": default[2], "y": default[3]}
        payload = {
            "app": M.APP_NAME_EN,
            "version": M.APP_VERSION,
            "saved_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "window": geometry,
            "settings": self.settings.to_dict(),
            "last_dir": self.last_dir,
            "preset": self.current_preset,
            "appearance": self.appearance,
        }
        _write_json(os.path.join(self._appdir, "settings.json"), payload)

    # -- 关闭 ---------------------------------------------------------------
    def _smoke_quit(self):
        self._log("冒烟测试结束，自动关闭窗口")
        self._on_close()

    def _cleanup_temp(self):
        path = self._temp_dir
        self._temp_dir = ""
        if not path:
            return
        try:
            shutil.rmtree(path, ignore_errors=True)
        except Exception:
            pass

    def _on_close(self):
        if self._closing:
            return
        if self._processing and not self._smoke_mode:
            try:
                if not messagebox.askyesno("正在处理",
                                           "当前仍在处理音频，退出会中断任务。\n确定要退出吗？",
                                           parent=self.root):
                    return
            except Exception:
                pass
        self._closing = True
        try:
            self._cancel_event.set()
        except Exception:
            pass
        try:
            self._preview_cancel.set()
        except Exception:
            pass
        try:
            self._stop_playback()
        except Exception:
            pass
        try:
            self._save_state()
        except Exception:
            pass
        for job in (self._pump_job, self._wave_job):
            if job is not None:
                try:
                    self.root.after_cancel(job)
                except Exception:
                    pass
        self._pump_job = None
        self._wave_job = None
        try:
            dnd.disable_drop(self.root)
        except Exception:
            pass
        if self._log_file is not None:
            try:
                self._log_file.close()
            except Exception:
                pass
            self._log_file = None
        try:
            self._cleanup_temp()
        except Exception:
            pass
        try:
            self.root.destroy()
        except Exception:
            pass


def _make_error_info(path, message):
    try:
        return M.AudioInfo(path=path, error=str(message))
    except Exception:
        return None


# ---------------------------------------------------------------------------
# 入口
# ---------------------------------------------------------------------------
def run_app(smoke_seconds=None):
    """启动声匠界面。

    smoke_seconds: 传入正数时在指定秒数后自动关闭（用于无头冒烟测试）。
    """
    app = SoundSmithApp()
    app._smoke_mode = smoke_seconds is not None
    if smoke_seconds is not None:
        try:
            delay = max(120, int(float(smoke_seconds) * 1000))
        except Exception:
            delay = 1200
        try:
            app.root.after(delay, app._smoke_quit)
        except Exception:
            pass
    try:
        app.root.mainloop()
    finally:
        try:
            app._on_close()
        except Exception:
            pass


if __name__ == "__main__":
    run_app()
