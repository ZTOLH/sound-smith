# 第三方组件与许可声明（NOTICE）

本文件适用于 **声匠 SoundSmith 1.0.0** 的发布包（`release\SoundSmith.exe` 及其附带文档）。

声匠 SoundSmith 是一个 Windows 桌面音频处理工具。程序主体使用 **Python 标准库 + Tcl/Tk** 编写，音频解码、编码、混音与大部分滤镜处理交给随包分发的独立可执行程序 **FFmpeg**；高保真变速、变调与独立共振峰移动则交给随包分发的 **Rubber Band R3 命令行工具**。发布包内不包含任何第三方 Python 包。

---

## 1. 本程序

- 名称：声匠 SoundSmith（SoundSmith）
- 版本：1.0.0
- 类型：Windows 64 位单文件桌面应用
- 版权：Copyright © 2026 声匠 SoundSmith 项目

本程序自身的代码与资源（不含下列第三方组件）版权归项目开发者所有。你可以自由使用本程序处理自己拥有权利的音频素材；对程序本体的再分发，请保留本 NOTICE 与 `LICENSES\` 目录，并遵守第三节“再分发注意事项”。

应用图标 `assets/app.ico` 由项目脚本 `build/make_icon.py` 生成，版权归本项目，可随程序一同分发。

---

## 2. 随包分发的第三方程序

### 2.1 FFmpeg（主要组件）

| 项目 | 内容 |
| --- | --- |
| 组件 | FFmpeg（ffmpeg.exe，静态构建） |
| 版本 | N-114212-gf5441e441f-20240316（2024-03-16 构建） |
| 构建选项 | `--enable-gpl --enable-version3`，含 librubberband、libmp3lame、libvorbis、libopus、libspeex、libopencore_amrnb、FLAC、AAC、AC-3、WMA v2 等 |
| 许可 | **GNU General Public License v3.0（GPLv3）** |
| 官网 | <https://ffmpeg.org/> |
| 源码 | <https://ffmpeg.org/download.html> · <https://git.ffmpeg.org/ffmpeg.git> |
| 许可全文 | <https://www.gnu.org/licenses/gpl-3.0.html> |

说明：

- 由于该构建启用了 `--enable-gpl` 与 `--enable-version3`，整个 ffmpeg.exe 以 **GPLv3** 分发。
- 本程序**没有修改 FFmpeg 源码**，仅通过命令行以**独立子进程**方式调用 ffmpeg.exe 完成解码、编码与滤镜处理。
- 随包分发的 ffmpeg.exe 二进制对应的源代码，可从上述官方地址获取；如需与所分发二进制**完全一致**的源码，请按版本号 `N-114212-gf5441e441f` 检出对应提交。
- FFmpeg 是独立程序；本程序与 FFmpeg 之间通过进程边界与命令行参数交互，属于聚合分发。

### 2.2 Rubber Band Library（独立 R3 命令行工具）

| 项目 | 内容 |
| --- | --- |
| 组件 | Rubber Band Library R3 命令行工具（rubberband-r3.exe）及其依赖 libsndfile（sndfile.dll） |
| 版本 | Rubber Band 4.0.0（R3 引擎），官方 Windows GPL 可执行包 |
| 用途 | 高保真变速、变调，以及**独立共振峰（formant）移动** |
| 许可 | **GPLv2 或更高版本**（GPLv2+）；亦有商业授权可选 |
| 官网 | <https://breakfastquay.com/rubberband/> |
| 源码 | <https://github.com/breakfastquay/rubberband> |
| 许可全文 | 随包 `LICENSES/RubberBand-COPYING.txt`，或 <https://www.gnu.org/licenses/old-licenses/gpl-2.0.html> |

说明：

- FFmpeg 内置的 librubberband 滤镜强制以实时模式运行，无法在保持音高的同时独立移动共振峰；因此本程序额外随包分发官方 R3 命令行工具，在“共振峰 ≠ 0”时通过**临时 WAV 文件 + 独立子进程**完成两级处理。
- `rubberband-r3.exe` 与 `sndfile.dll` 均未修改，来自官方发布包 `rubberband-4.0.0-gpl-executable-windows`。
- 该目录下的 `COPYING.txt` 是 Rubber Band / libsndfile 相关 GPL 条款的随附文本，再分发时请务必保留。
- Rubber Band 由 Breakfast Quay 开发；libsndfile 由 Erik de Castro Lopo 等人开发，采用 LGPL-2.1+（本包中的 DLL 为随官方包分发的构建）。

### 2.3 FFmpeg 构建中包含的其他库

该 ffmpeg.exe 静态链接了多个第三方库，它们各自遵循自己的许可（以下为常见组件，完整列表以 FFmpeg 构建配置为准）：

| 组件 | 用途 | 许可（参考） |
| --- | --- | --- |
| libmp3lame（LAME） | MP3 编码 | LGPL-2.0 |
| libvorbis | Ogg Vorbis 编码 | BSD-3-Clause |
| libopus | Opus 编解码 | BSD-3-Clause |
| libspeex | Speex 编解码 | BSD-3-Clause |
| libopencore_amrnb | AMR-NB 编码 | Apache-2.0 |
| libFLAC / libwavpack / TTA | 无损编解码 | BSD 类许可 |
| zlib | 压缩 | zlib License |

这些库均以静态方式链接进 ffmpeg.exe，其许可文本与源码可从各项目官网及 FFmpeg 官方源码包获取。**再分发 ffmpeg.exe 时，必须同时遵守 GPLv3 与上述各库的许可要求。**

---

## 3. 构建与运行环境（不随发布包分发的源码依赖）

发布包内的 exe 由 PyInstaller 打包，已嵌入 Python 运行时与 Tcl/Tk。以下组件在**构建期**使用：

| 组件 | 版本 | 用途 | 许可 |
| --- | --- | --- | --- |
| Python | 3.12.9 | 运行时（已打包进 exe） | PSF License 2.0 |
| Tcl/Tk | Python 自带 | 图形界面（已打包进 exe） | BSD 风格许可 |
| PyInstaller | 6.22.3 | 打包为单文件 exe | GPLv2+，附 bootloader 例外条款（打包产物不受 GPL 约束） |
| Pillow | 13.0.0 | 生成应用图标（仅构建期） | HPND |
| numpy | 2.5.4 | 测试样本分析（仅测试） | BSD-3-Clause |
| pytest | 9.2.0 | 自动化测试（仅测试） | MIT |

Python 标准库中内含的第三方组件（如 zlib、OpenSSL、libffi、SQLite、bzip2、lzma 等）遵循各自许可，详见 Python 安装目录下的 `LICENSE.txt` 与 <https://docs.python.org/3/license.html>。

PyInstaller 的 bootloader 例外条款明确：使用 PyInstaller 打包的程序**不会**因此被要求以 GPL 发布。

---

## 4. 再分发注意事项

如果你把 `release\SoundSmith.exe`（或自行构建的 `dist\SoundSmith.exe`）提供给他人，请做到：

1. **随附本 NOTICE 文件**（或等价的第三方许可声明）。
2. **说明 FFmpeg 以 GPLv3 分发**，并提供获取其源代码的方式：
   - <https://ffmpeg.org/download.html>
   - 构建版本：`N-114212-gf5441e441f`（2024-03-16 静态构建）
3. **说明 Rubber Band R3 以 GPLv2+ 分发**，随包保留 `LICENSES/RubberBand-COPYING.txt`，并提供源码：
   - <https://github.com/breakfastquay/rubberband>
   - 版本：Rubber Band 4.0.0（R3 引擎，官方 Windows GPL 包）
4. **不得对 GPL 组件添加额外限制**：不得声称 ffmpeg.exe 或 rubberband-r3.exe 为专有软件，不得阻止接收者获取其源代码。
5. 若修改了 FFmpeg / Rubber Band 源码或以不同方式链接 GPL 库，需按相应 GPL 版本提供完整源代码。
6. 本程序通过独立进程调用 FFmpeg 与 Rubber Band，未与它们静态链接，也未修改其源码；它们的 GPL 义务不自动扩展到本程序自身代码。
7. 若仅**自行使用**（不对外分发），则无需履行再分发义务。

> 以上为对相关开源许可的通俗说明，不构成法律意见。正式商业分发前，建议核对 FFmpeg 官方许可页面 <https://ffmpeg.org/legal.html> 与各库的完整许可文本。

---

## 5. 免责声明

本程序按“现状”提供，不附带任何明示或暗示的担保。使用本程序处理音频时，请确保你对素材拥有相应权利；因使用本程序造成的任何直接或间接损失，开发者不承担责任。

处理前建议保留原始文件：本程序默认不会覆盖已有文件（重名自动追加 `(1)`），但输出目录与文件名仍由用户控制。

---

## 6. 相关链接

- FFmpeg 项目：<https://ffmpeg.org/>
- FFmpeg 许可与法律信息：<https://ffmpeg.org/legal.html>
- GPLv3 全文：<https://www.gnu.org/licenses/gpl-3.0.html>
- Rubber Band Library：<https://breakfastquay.com/rubberband/>
- Rubber Band 源码：<https://github.com/breakfastquay/rubberband>
- libsndfile：<https://libsndfile.github.io/libsndfile/>
- Python 许可：<https://docs.python.org/3/license.html>
- PyInstaller：<https://pyinstaller.org/>
