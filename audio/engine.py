"""声匠 SoundSmith —— 音频处理引擎。

本模块把 ffmpeg 封装成界面可以直接使用的同步 API：

    find_ffmpeg() / ffmpeg_version()   定位内置 ffmpeg 并取版本
    probe_audio(path)                  只读探测音频/视频文件
    waveform_peaks(path, buckets)      生成波形峰值
    list_output_formats()              输出格式清单（见 formats.py）
    make_output_path(src, settings)    按模板生成不冲突的输出路径
    process_file(src, dst, settings)   完整滤镜链转码
    render_preview(src, dst, settings) 生成 44.1 kHz 立体声 WAV 预览

线程模型
--------
本模块不保存任何“当前任务”状态：每次调用都独立启动一个 ffmpeg 子进程，
进度回调发生在独立的读取线程中，取消通过 threading.Event 轮询。
调用方应在工作线程里执行这些函数，不要阻塞 Tk 主线程。

ffmpeg 调用约定（PROJECT.md 第 4 节）
------------------------------------
* 统一使用 -hide_banner -nostdin -loglevel error -y，并抑制 Windows 控制台窗口；
* 进度使用 -progress pipe:1 -nostats，解析 out_time_us / out_time_ms；
* 取消先 terminate，等待 3 秒仍未退出再 kill，并删除写了一半的输出文件；
* 所有错误都翻译成中文 EngineError，界面可以直接展示。
"""
from __future__ import annotations

import array
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

from . import formats as _formats
from .models import (
    DEFAULT_FILENAME_PATTERN,
    AudioInfo,
    ProcessSettings,
    format_duration,
    format_size,
)

__all__ = [
    "EngineError",
    "FFmpegNotFound",
    "find_ffmpeg",
    "ffmpeg_version",
    "find_rubberband",
    "rubberband_available",
    "probe",
    "probe_audio",
    "waveform_peaks",
    "list_output_formats",
    "make_output_path",
    "process_file",
    "render_preview",
    "format_duration",
    "format_size",
]

ProgressCallback = Callable[[float, str], None]

# Windows 下隐藏 ffmpeg 控制台窗口；POSIX 上必须为 0。
_CREATE_NO_WINDOW = 0x08000000 if os.name == "nt" else 0
_BASE_FLAGS: Tuple[str, ...] = (
    "-hide_banner", "-nostdin", "-loglevel", "error", "-y",
)
_AUDIO_WORK_RATE = 4000          # 波形分析采样率
_SAMPLE_BYTES = 2                # s16le

# 输出路径的“短期占用”表：同一次会话里连续调用 make_output_path 时，
# 即使文件还没真正创建，也必须给出不同路径（验收脚本会连续调用三次）。
_RESERVED_LOCK = threading.Lock()
_RESERVED_PATHS: Dict[str, float] = {}
_RESERVED_TTL = 600.0
_RESERVED_LIMIT = 8192

_ILLEGAL_FILENAME = re.compile(r'[<>:"/\\|?*\x00-\x1f]')
_RESERVED_NAMES = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}
_FORMAT_LABELS = {
    "wav": "WAV",
    "mp3": "MP3",
    "flac": "FLAC",
    "ogg": "OGG",
    "mov,mp4,m4a,3gp,3g2,mj2": "MP4",
    "matroska,webm": "MKV",
    "asf": "ASF",
    "aiff": "AIFF",
    "au": "AU",
    "caf": "CAF",
    "amr": "AMR",
    "ac3": "AC-3",
    "wv": "WavPack",
    "tta": "TTA",
    "mp2": "MP2",
    "aac": "AAC",
    "opus": "Opus",
    "w64": "W64",
    "avi": "AVI",
}


class EngineError(Exception):
    """音频引擎的通用错误；message 为可直接展示的中文。"""


class FFmpegNotFound(EngineError):
    """找不到 ffmpeg 可执行文件。"""


# ---------------------------------------------------------------------------
# ffmpeg 定位与版本
# ---------------------------------------------------------------------------
def find_ffmpeg() -> str:
    """按约定顺序定位 ffmpeg，返回真实存在的可执行文件路径字符串。

    顺序：SOUNDSMITH_FFMPEG 环境变量 -> PyInstaller 解包目录 -> 主程序同级
    -> 主程序同级 tools/ -> 项目 tools/ -> PATH。
    """
    candidates: List[Path] = []
    seen: set = set()

    def add(candidate: object) -> None:
        if not candidate:
            return
        try:
            path = Path(str(candidate))
        except (TypeError, ValueError, OSError):
            return
        try:
            key = os.path.normcase(os.path.abspath(str(path)))
        except OSError:
            key = str(path)
        if key in seen:
            return
        seen.add(key)
        candidates.append(path)

    add(os.environ.get("SOUNDSMITH_FFMPEG", "").strip())
    add(getattr(sys, "_MEIPASS", ""))
    if getattr(sys, "_MEIPASS", ""):
        add(Path(sys._MEIPASS) / "ffmpeg.exe")  # type: ignore[attr-defined]
    exe_dir = Path(sys.executable).resolve().parent
    add(exe_dir / "ffmpeg.exe")
    add(exe_dir / "tools" / "ffmpeg.exe")
    project_root = Path(__file__).resolve().parent.parent
    add(project_root / "tools" / "ffmpeg.exe")
    add(project_root / "ffmpeg.exe")
    add(shutil.which("ffmpeg"))

    for path in candidates:
        try:
            if path.is_file():
                return str(path)
        except OSError:
            continue
    raise FFmpegNotFound(
        "未找到 ffmpeg.exe：请确认 tools\\ffmpeg.exe 存在，"
        "或设置环境变量 SOUNDSMITH_FFMPEG 指向可执行文件")


def ffmpeg_version() -> str:
    """返回 ffmpeg 的版本首行（例如 ffmpeg version 6.1.1）。"""
    exe = find_ffmpeg()
    try:
        proc = subprocess.run(
            [str(exe), "-hide_banner", "-version"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            creationflags=_CREATE_NO_WINDOW, timeout=15,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        raise EngineError("无法启动 ffmpeg：%s" % exc) from exc
    text = proc.stdout.decode("utf-8", "replace").strip()
    if not text:
        return "未知版本"
    return text.splitlines()[0].strip()


def find_rubberband() -> Optional[str]:
    """定位 Rubber Band R3 命令行（formant 独立调节必需），找不到返回 None。

    顺序：SOUNDSMITH_RUBBERBAND 环境变量 -> PyInstaller 解包目录 -> 主程序同级
    tools/rubberband -> 项目 tools/rubberband -> PATH。
    """
    candidates: List[Path] = []
    seen: set = set()

    def add(candidate: object) -> None:
        if not candidate:
            return
        try:
            path = Path(str(candidate))
        except (TypeError, ValueError, OSError):
            return
        try:
            key = os.path.normcase(os.path.abspath(str(path)))
        except OSError:
            key = str(path)
        if key in seen:
            return
        seen.add(key)
        candidates.append(path)

    env = os.environ.get("SOUNDSMITH_RUBBERBAND", "").strip()
    add(env)
    base = getattr(sys, "_MEIPASS", "")
    if base:
        add(Path(base) / "rubberband" / "rubberband-r3.exe")
        add(Path(base) / "rubberband-r3.exe")
    exe_dir = Path(sys.executable).resolve().parent
    add(exe_dir / "tools" / "rubberband" / "rubberband-r3.exe")
    add(exe_dir / "rubberband" / "rubberband-r3.exe")
    project_root = Path(__file__).resolve().parent.parent
    add(project_root / "tools" / "rubberband" / "rubberband-r3.exe")
    add(shutil.which("rubberband-r3"))

    for path in candidates:
        try:
            if path.is_file():
                return str(path)
        except OSError:
            continue
    return None


def rubberband_available() -> bool:
    """是否找到可用的 Rubber Band R3 命令行。"""
    return find_rubberband() is not None


# ---------------------------------------------------------------------------
# 探测
# ---------------------------------------------------------------------------
def _search_int(pattern: str, text: str, default: int = 0) -> int:
    match = re.search(pattern, text, re.IGNORECASE)
    if not match:
        return default
    try:
        return int(match.group(1))
    except (TypeError, ValueError, IndexError):
        return default


def _parse_duration(text: str) -> float:
    match = re.search(r"Duration:\s*(\d+):(\d{2}):(\d{2}(?:\.\d+)?)", text)
    if not match:
        return 0.0
    try:
        return (int(match.group(1)) * 3600 + int(match.group(2)) * 60
                + float(match.group(3)))
    except (TypeError, ValueError):
        return 0.0


def _parse_format_name(text: str) -> str:
    match = re.search(r"Input #\d+,\s*(.+?),\s*from\s+'", text)
    if not match:
        return ""
    return match.group(1).split(",")[0].strip()


def _audio_stream_line(text: str) -> str:
    for line in text.splitlines():
        if "Stream #" in line and "Audio:" in line:
            return line.strip()
    return ""


def _parse_channels(line: str) -> int:
    match = re.search(r",\s*(mono|stereo)\b", line, re.IGNORECASE)
    if match:
        return 1 if match.group(1).lower() == "mono" else 2
    match = re.search(r",\s*(\d)\.(\d)(?:\([^)]*\))?\s*,", line)
    if match:
        try:
            return int(match.group(1)) + int(match.group(2))
        except ValueError:
            return 0
    match = re.search(r",\s*(\d+)\s+channels?\b", line, re.IGNORECASE)
    if match:
        return int(match.group(1))
    return 0


def _parse_codec(line: str) -> str:
    match = re.search(r"Audio:\s*([A-Za-z0-9_.-]+)", line)
    return match.group(1) if match else ""


def _pretty_format(format_name: str) -> str:
    key = (format_name or "").split(",")[0].strip().lower()
    if key in _FORMAT_LABELS:
        return _FORMAT_LABELS[key]
    return key.upper() if key else ""


def _measure_duration(exe: Path, src: str) -> float:
    """容器没有 Duration 时（例如 ADTS），解码一遍统计真实时长。

    用 -progress pipe:1 读取 out_time_us，避免 -loglevel info 产生海量日志。
    """
    cmd = [
        str(exe), *_BASE_FLAGS, "-i", src, "-map", "0:a:0",
        "-progress", "pipe:1", "-nostats", "-f", "null", "-",
    ]
    try:
        proc = subprocess.run(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            creationflags=_CREATE_NO_WINDOW, timeout=600,
        )
    except (OSError, subprocess.SubprocessError):
        return 0.0
    last_us = 0
    for raw in proc.stdout.decode("utf-8", "replace").splitlines():
        line = raw.strip()
        if line.startswith("out_time_us=") or line.startswith("out_time_ms="):
            value = line.split("=", 1)[1].strip()
            try:
                last_us = int(value)
            except ValueError:
                continue
    return max(0.0, last_us / 1_000_000.0)


def probe_audio(path: str) -> AudioInfo:
    """探测音频/视频文件，永不抛“文件坏”类异常。

    视频文件取第一条音频流；失败时在 AudioInfo.error 中返回中文原因。
    """
    src = str(path or "")
    base = os.path.basename(src) or src
    if not src or not os.path.isfile(src):
        return AudioInfo(path=src, error="文件不存在：%s" % base)

    try:
        size = int(os.path.getsize(src))
    except OSError:
        size = 0

    try:
        exe = find_ffmpeg()
    except FFmpegNotFound as exc:
        return AudioInfo(path=src, size=size, error=str(exc))

    cmd = [str(exe), "-hide_banner", "-nostdin", "-i", src]
    try:
        proc = subprocess.run(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            creationflags=_CREATE_NO_WINDOW, timeout=60,
        )
    except subprocess.TimeoutExpired:
        return AudioInfo(path=src, size=size, error="读取音频超时，文件可能过大")
    except OSError as exc:
        return AudioInfo(path=src, size=size, error="无法启动 ffmpeg：%s" % exc)

    text = proc.stderr.decode("utf-8", "replace")
    line = _audio_stream_line(text)
    format_name = _parse_format_name(text)
    duration = _parse_duration(text)

    if not line:
        if "Input #0" in text:
            return AudioInfo(path=src, duration=duration, size=size,
                             format_name=format_name, error="文件中没有音频流")
        return AudioInfo(path=src, size=size, format_name=format_name,
                         error="文件损坏或格式不受支持")

    codec = _parse_codec(line)
    sample_rate = _search_int(r"(\d+)\s*Hz", line)
    channels = _parse_channels(line)
    bitrate = _search_int(r"(\d+)\s*kb/s", line)
    if not bitrate:
        bitrate = _search_int(r"bitrate:\s*(\d+)\s*kb/s", text)
    bitrate *= 1000

    if duration <= 0:
        duration = _measure_duration(exe, src)

    info = AudioInfo(
        path=os.path.abspath(src),
        duration=float(duration),
        sample_rate=sample_rate,
        channels=channels,
        codec=codec,
        bitrate=bitrate,
        format_name=format_name,
        size=size,
    )
    # 兼容验收脚本：models.AudioInfo 没有 format_text 字段，但展示层需要。
    try:
        setattr(info, "format_text", _pretty_format(format_name))
    except Exception:  # noqa: BLE001 - 纯展示属性，失败不影响功能
        pass
    return info


# ---------------------------------------------------------------------------
# 波形
# ---------------------------------------------------------------------------
def _drain_stream(stream, box: List[bytes]) -> None:
    try:
        box.append(stream.read())
    except Exception:  # noqa: BLE001 - 读线程不能抛
        pass


def probe(path: str) -> AudioInfo:
    """probe_audio 的短别名（GUI 与新代码可直接调用）。"""
    return probe_audio(path)


def waveform_peaks(path: str, buckets: int = 900) -> Tuple[List[float], float]:
    """解码为 4 kHz 单声道，返回 (归一化峰值列表, 精确时长秒数)。

    峰值按 buckets 分桶取绝对值最大值，再整体归一化到 0..1。
    时长按实际解码样本数 / 4000 计算，不依赖容器头。
    """
    src = str(path or "")
    if not src or not os.path.isfile(src):
        raise EngineError("文件不存在：%s" % (os.path.basename(src) or src))
    try:
        count = int(buckets)
    except (TypeError, ValueError):
        count = 900
    count = max(1, min(count, 16384))

    exe = find_ffmpeg()
    cmd = [
        str(exe), *_BASE_FLAGS, "-i", src, "-map", "0:a:0",
        "-ac", "1", "-ar", str(_AUDIO_WORK_RATE), "-f", "s16le", "-",
    ]
    try:
        proc = subprocess.Popen(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            creationflags=_CREATE_NO_WINDOW,
        )
    except OSError as exc:
        raise EngineError("无法启动 ffmpeg：%s" % exc) from exc

    info = probe_audio(src)
    hint = info.duration if (info.error == "" and info.duration > 0) else 0.0
    expected = int(round(hint * _AUDIO_WORK_RATE)) if hint > 0 else 0

    peaks = [0.0] * count
    segments: List[int] = []
    seg_max = 0
    seg_count = 0
    total = 0
    pending = b""
    stderr_box: List[bytes] = []
    err_thread = threading.Thread(
        target=_drain_stream, args=(proc.stderr, stderr_box), daemon=True)
    err_thread.start()

    try:
        assert proc.stdout is not None
        while True:
            chunk = proc.stdout.read(65536)
            if not chunk:
                break
            data = pending + chunk
            usable = len(data) - (len(data) % _SAMPLE_BYTES)
            pending = data[usable:]
            if usable <= 0:
                continue
            samples = array.array("h")
            samples.frombytes(data[:usable])
            for value in samples:
                amplitude = -value if value < 0 else value
                if expected > 0:
                    index = total * count // expected
                    if index >= count:
                        index = count - 1
                    if amplitude > peaks[index]:
                        peaks[index] = float(amplitude)
                else:
                    if amplitude > seg_max:
                        seg_max = amplitude
                    seg_count += 1
                    if seg_count >= 40:
                        segments.append(seg_max)
                        seg_max = 0
                        seg_count = 0
                total += 1
    finally:
        try:
            proc.stdout.close()  # type: ignore[union-attr]
        except Exception:  # noqa: BLE001
            pass
        if proc.poll() is None:
            try:
                proc.terminate()
                proc.wait(timeout=3)
            except Exception:  # noqa: BLE001
                try:
                    proc.kill()
                except Exception:  # noqa: BLE001
                    pass
        err_thread.join(timeout=5.0)

    if expected <= 0:
        if seg_count:
            segments.append(seg_max)
        n = len(segments)
        if n:
            for index, value in enumerate(segments):
                bucket = index * count // n
                if bucket >= count:
                    bucket = count - 1
                if value > peaks[bucket]:
                    peaks[bucket] = float(value)

    if total <= 0:
        detail = b"".join(stderr_box).decode("utf-8", "replace").strip()
        raise EngineError("波形解析失败：%s" % (detail or "没有可解码的音频数据"))

    top = max(peaks) if peaks else 0.0
    if top > 0:
        peaks = [min(1.0, max(0.0, value / top)) for value in peaks]
    return peaks, total / float(_AUDIO_WORK_RATE)


# ---------------------------------------------------------------------------
# 滤镜链
# ---------------------------------------------------------------------------
def _fmt(value: float) -> str:
    """稳定格式化数字：最多 4 位小数，绝不使用科学计数法。"""
    try:
        number = float(value)
    except (TypeError, ValueError):
        return "0"
    if number != number or number in (float("inf"), float("-inf")):
        return "0"
    text = ("%.4f" % number).rstrip("0").rstrip(".")
    if text in ("", "-0"):
        return "0"
    return text


def _near(value: float, target: float = 1.0, eps: float = 1e-6) -> bool:
    return abs(float(value) - target) < eps


def _rubberband_chain(settings: ProcessSettings) -> List[str]:
    """ffmpeg 内置 rubberband 滤镜：只负责音高与速度（formant=0 的路径）。

    注意：ffmpeg 的 rubberband 滤镜在 libavfilter/af_rubberband.c 中固定启用
    RubberBandOptionProcessRealTime，formant=preserved 无法像离线模式那样独立
    保留包络，因此不能用来移动共振峰。共振峰由 Rubber Band R3 命令行两级
    处理（见 _process_formant），这里只保留普通变调/变速。
    """
    pitch = float(settings.pitch or 0.0)
    tempo = float(settings.tempo or 1.0)
    tempo = max(0.01, min(100.0, tempo))
    pitch_ratio = 2.0 ** (pitch / 12.0)
    quality = "quality" if str(settings.quality or "quality") == "quality" else "speed"
    pitchq = "pitchq=%s" % quality

    if _near(pitch_ratio) and _near(tempo):
        return []
    return [
        "rubberband=tempo=%s:pitch=%s:formant=preserved:%s"
        % (_fmt(tempo), _fmt(pitch_ratio), pitchq)
    ]


def _pre_filter_parts(settings: ProcessSettings) -> List[str]:
    """共振峰处理前：裁剪与倒放（R3 CLI 之前完成）。"""
    parts: List[str] = []

    start = float(settings.trim_start or 0.0)
    end = float(settings.trim_end or 0.0)
    if start > 0 or end > start:
        if start > 0 and end > start:
            parts.append("atrim=start=%s:end=%s" % (_fmt(start), _fmt(end)))
        elif start > 0:
            parts.append("atrim=start=%s" % _fmt(start))
        else:
            parts.append("atrim=end=%s" % _fmt(end))
        parts.append("asetpts=PTS-STARTPTS")

    if settings.reverse:
        parts.append("areverse")
    return parts


def _post_filter_parts(settings: ProcessSettings, out_duration: float) -> List[str]:
    """音色/空间/响度/淡入淡出等后置滤镜；共振峰路径中位于 R3 之后。"""
    parts: List[str] = []

    highpass = float(settings.highpass or 0.0)
    lowpass = float(settings.lowpass or 0.0)
    if highpass > 0:
        parts.append("highpass=f=%s" % _fmt(highpass))
    if lowpass > 0:
        parts.append("lowpass=f=%s" % _fmt(lowpass))

    eq_low = float(settings.eq_low or 0.0)
    eq_mid = float(settings.eq_mid or 0.0)
    eq_high = float(settings.eq_high or 0.0)
    if eq_low:
        parts.append("bass=g=%s:f=120" % _fmt(eq_low))
    if eq_mid:
        parts.append("equalizer=f=1000:width_type=q:width=1:g=%s" % _fmt(eq_mid))
    if eq_high:
        parts.append("treble=g=%s:f=6000" % _fmt(eq_high))

    exciter = float(settings.exciter or 0.0)
    if exciter > 0:
        parts.append(
            "aexciter=amount=%s:drive=8.5:freq=7000:ceil=16000" % _fmt(exciter))

    width = float(settings.width if settings.width is not None else 1.0)
    if not _near(width, 1.0, 1e-3):
        parts.append("aformat=channel_layouts=stereo")
        parts.append("extrastereo=m=%s" % _fmt(width))

    if settings.compressor:
        parts.append(
            "acompressor=threshold=0.15:ratio=3:attack=15:release=250:makeup=1.3")

    echo = float(settings.echo or 0.0)
    if echo > 0:
        delay = int(round(180 + 120 * min(1.0, echo)))
        decay = 0.2 + 0.4 * min(1.0, echo)
        parts.append(
            "aecho=in_gain=0.85:out_gain=0.9:delays=%d:decays=%s"
            % (delay, _fmt(decay)))

    if float(settings.chorus or 0.0) > 0:
        parts.append(
            "chorus=in_gain=0.7:out_gain=0.8:delays=50|60:decays=0.4|0.32:"
            "speeds=0.25|0.4:depths=2|1.3")

    gain = float(settings.gain or 0.0)
    if gain:
        parts.append("volume=%sdB" % _fmt(gain))

    if settings.normalize:
        parts.append("loudnorm=I=-16:TP=-1.5:LRA=11")
    if settings.limiter:
        parts.append("alimiter=limit=0.95")

    fade_in = float(settings.fade_in or 0.0)
    fade_out = float(settings.fade_out or 0.0)
    if fade_in > 0:
        parts.append("afade=t=in:st=0:d=%s" % _fmt(fade_in))
    if fade_out > 0 and out_duration > 0:
        duration = min(fade_out, out_duration)
        begin = max(0.0, out_duration - fade_out)
        parts.append("afade=t=out:st=%s:d=%s" % (_fmt(begin), _fmt(duration)))

    return parts


def _join_filters(parts: List[str]) -> str:
    return ",".join(parts) if parts else "anull"


def _build_audio_filters(settings: ProcessSettings, out_duration: float) -> str:
    """普通路径：裁剪/倒放 -> ffmpeg rubberband 变调变速 -> 后置音色。"""
    return _join_filters(
        _pre_filter_parts(settings)
        + _rubberband_chain(settings)
        + _post_filter_parts(settings, out_duration))


# ---------------------------------------------------------------------------
# 子进程执行 / 进度 / 取消
# ---------------------------------------------------------------------------
def _notify(callback: Optional[ProgressCallback], percent: float, label: str) -> None:
    if callback is None:
        return
    try:
        callback(float(percent), str(label))
    except Exception:  # noqa: BLE001 - 界面回调异常不能中断转码
        pass


def _pump_progress(
    stream,
    total_seconds: float,
    callback: Optional[ProgressCallback],
) -> None:
    """读取 -progress pipe:1 的键值流，换算百分比并回调。"""
    if stream is None:
        return
    try:
        for raw in iter(stream.readline, b""):
            line = raw.decode("utf-8", "replace").strip()
            if not line or "=" not in line:
                continue
            key, _, value = line.partition("=")
            if key not in ("out_time_us", "out_time_ms"):
                continue
            value = value.strip()
            if not value or value.upper() == "N/A":
                continue
            try:
                microseconds = int(value)
            except ValueError:
                continue
            if total_seconds > 0:
                percent = microseconds / 1_000_000.0 / total_seconds * 100.0
                percent = max(0.0, min(99.0, percent))
            else:
                percent = -1.0
            _notify(callback, percent, "转码中")
    except Exception:  # noqa: BLE001 - 读线程不能抛
        pass


def _terminate(proc: subprocess.Popen) -> None:
    try:
        proc.terminate()
    except OSError:
        pass
    try:
        proc.wait(timeout=3.0)
        return
    except subprocess.TimeoutExpired:
        pass
    try:
        proc.kill()
    except OSError:
        pass
    try:
        proc.wait(timeout=3.0)
    except subprocess.TimeoutExpired:
        pass


def _run_ffmpeg(
    cmd: List[str],
    total_seconds: float,
    on_progress: Optional[ProgressCallback],
    cancel_event: Optional[threading.Event],
) -> Tuple[int, str, bool]:
    """执行 ffmpeg，返回 (返回码, stderr 文本, 是否被取消)。"""
    try:
        proc = subprocess.Popen(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            creationflags=_CREATE_NO_WINDOW,
        )
    except OSError as exc:
        raise EngineError("无法启动 ffmpeg：%s" % exc) from exc

    stderr_box: List[bytes] = []
    err_thread = threading.Thread(
        target=_drain_stream, args=(proc.stderr, stderr_box), daemon=True)
    err_thread.start()
    out_thread = threading.Thread(
        target=_pump_progress,
        args=(proc.stdout, total_seconds, on_progress), daemon=True)
    out_thread.start()

    cancelled = False
    while proc.poll() is None:
        if cancel_event is not None and cancel_event.is_set():
            cancelled = True
            _terminate(proc)
            break
        time.sleep(0.05)

    out_thread.join(timeout=5.0)
    err_thread.join(timeout=5.0)
    if proc.poll() is None:
        _terminate(proc)
    try:
        returncode = int(proc.returncode if proc.returncode is not None else -1)
    except (TypeError, ValueError):
        returncode = -1
    stderr_text = b"".join(stderr_box).decode("utf-8", "replace")
    return returncode, stderr_text, cancelled


def _describe_ffmpeg_error(stderr_text: str, target: _formats.OutputTarget,
                           returncode: int) -> str:
    """把 ffmpeg 的英文错误翻译成界面可读的中文。"""
    lines = [line.strip() for line in stderr_text.splitlines() if line.strip()]
    detail = ""
    for line in reversed(lines):
        cleaned = re.sub(r"^\[[^\]]*\]\s*", "", line).strip()
        low = cleaned.lower()
        if not cleaned or low.startswith("conversion failed"):
            continue
        detail = cleaned
        break
    low = detail.lower()

    if "unknown encoder" in low or "encoder not found" in low \
            or "could not find encoder" in low:
        return "编码失败：当前 ffmpeg 不支持 %s 编码器" % target.codec
    if "permission denied" in low or "access is denied" in low \
            or "being used by another process" in low:
        return "输出文件被占用，请关闭后重试"
    if "no space left" in low or "disk full" in low:
        return "磁盘空间不足，无法写入输出文件"
    if "invalid data found" in low or "could not find codec parameters" in low:
        return "无法读取音频：文件不存在或格式不受支持"
    if "does not contain any stream" in low or "no audio" in low:
        return "文件中没有音频流"
    if "error while opening encoder" in low \
            or "error initializing output stream" in low:
        return "编码失败：%s" % (detail or target.codec)
    if detail:
        return "转码失败：%s" % detail[:300]
    return "转码失败：ffmpeg 返回错误（退出码 %d）" % returncode


def _remove_file(path: str) -> None:
    try:
        if os.path.isfile(path):
            os.remove(path)
    except OSError:
        pass


# ---------------------------------------------------------------------------
# 输出路径
# ---------------------------------------------------------------------------
def _prune_reservations(now: float) -> None:
    expired = [key for key, stamp in _RESERVED_PATHS.items()
               if now - stamp > _RESERVED_TTL]
    for key in expired:
        _RESERVED_PATHS.pop(key, None)


def _is_taken(path: str) -> bool:
    try:
        if os.path.exists(path):
            return True
    except OSError:
        return True
    now = time.time()
    key = os.path.normcase(os.path.abspath(path))
    with _RESERVED_LOCK:
        stamp = _RESERVED_PATHS.get(key)
        if stamp is None:
            return False
        if now - stamp > _RESERVED_TTL:
            _RESERVED_PATHS.pop(key, None)
            return False
        return True


def _release_path(path: str) -> None:
    """释放 make_output_path 的短期占用（process_file 接管后调用）。"""
    try:
        key = os.path.normcase(os.path.abspath(path))
    except OSError:
        return
    with _RESERVED_LOCK:
        _RESERVED_PATHS.pop(key, None)


def _reserve_path(path: str) -> None:
    now = time.time()
    key = os.path.normcase(os.path.abspath(path))
    with _RESERVED_LOCK:
        if len(_RESERVED_PATHS) >= _RESERVED_LIMIT:
            _prune_reservations(now)
            if len(_RESERVED_PATHS) >= _RESERVED_LIMIT:
                oldest = sorted(_RESERVED_PATHS.items(), key=lambda pair: pair[1])
                for key_to_drop, _ in oldest[:len(_RESERVED_PATHS) - _RESERVED_LIMIT + 1]:
                    _RESERVED_PATHS.pop(key_to_drop, None)
        _RESERVED_PATHS[key] = now


def _sanitize_filename(name: str, fallback: str) -> str:
    cleaned = _ILLEGAL_FILENAME.sub("_", str(name or ""))
    cleaned = re.sub(r"\s+", " ", cleaned).strip().strip(".")
    if not cleaned:
        cleaned = _ILLEGAL_FILENAME.sub("_", str(fallback or "")).strip() or "音频"
    stem = os.path.splitext(cleaned)[0].upper()
    if stem in _RESERVED_NAMES:
        cleaned = "_" + cleaned
    if len(cleaned) > 180:
        cleaned = cleaned[:180].rstrip(" .")
    return cleaned or "音频"


def _render_pattern(pattern: str, values: Dict[str, object], fallback: str) -> str:
    try:
        rendered = str(pattern).format(**values)
    except (KeyError, IndexError, ValueError):
        rendered = str(pattern)
        for key, value in values.items():
            rendered = rendered.replace("{%s}" % key, str(value))
        rendered = re.sub(r"\{[^{}]*\}", "", rendered)
    return _sanitize_filename(rendered, fallback)


def make_output_path(src: str, settings: ProcessSettings, index: int = 1) -> str:
    """按模板生成输出路径：自动建目录、替换非法字符、重名追加 (1)。

    只计算路径，不创建文件；同一批任务连续调用时会占用路径，
    避免多个任务抢同一个文件名。返回绝对路径字符串。
    """
    source = str(src or "")
    if not source:
        raise EngineError("源文件路径为空")
    config = settings.copy() if hasattr(settings, "copy") else settings
    try:
        config.sanitize()  # type: ignore[union-attr]
    except Exception:  # noqa: BLE001 - 极旧版本可能没有 sanitize
        pass

    try:
        ext = _formats.resolve_extension(config, source)  # type: ignore[arg-type]
    except KeyError:
        raise EngineError("未知输出格式：%s" % getattr(config, "out_format", "")) from None

    out_dir = str(getattr(config, "out_dir", "") or "").strip()
    if not out_dir:
        out_dir = os.path.dirname(os.path.abspath(source))
    else:
        out_dir = os.path.abspath(out_dir)
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        raise EngineError("无法创建输出目录：%s" % exc) from exc

    base_name = os.path.basename(source)
    source_stem = os.path.splitext(base_name)[0] or "音频"
    pattern = str(getattr(config, "filename_pattern", "") or "").strip()
    if not pattern:
        pattern = DEFAULT_FILENAME_PATTERN
    try:
        index_value = max(1, int(index))
    except (TypeError, ValueError):
        index_value = 1
    values: Dict[str, object] = {
        "name": source_stem,
        "index": index_value,
        "date": time.strftime("%Y%m%d"),
        "pitch": float(getattr(config, "pitch", 0.0) or 0.0),
        "tempo": float(getattr(config, "tempo", 1.0) or 1.0),
    }
    stem = _render_pattern(pattern, values, source_stem)
    suffix = "." + ext if ext else ""

    candidate = os.path.join(out_dir, stem + suffix)
    counter = 1
    while _is_taken(candidate):
        if counter > 9999:
            raise EngineError("同名文件过多，请清理输出目录后重试")
        candidate = os.path.join(out_dir, "%s (%d)%s" % (stem, counter, suffix))
        counter += 1
    _reserve_path(candidate)
    return os.path.abspath(candidate)


# ---------------------------------------------------------------------------
# 转码主流程
# ---------------------------------------------------------------------------
def _output_args(target: _formats.OutputTarget,
                 settings: ProcessSettings) -> List[str]:
    args: List[str] = ["-ar", str(target.sample_rate), "-ac", str(target.channels),
                       "-c:a", target.codec]
    if target.sample_fmt:
        args.extend(["-sample_fmt", target.sample_fmt])
    if target.bitrate:
        args.extend(["-b:a", target.bitrate])
    args.extend(list(target.extra))
    return args


def _metadata_args(settings: ProcessSettings) -> List[str]:
    args: List[str] = []
    for tag, value in (("title", settings.meta_title),
                       ("artist", settings.meta_artist),
                       ("album", settings.meta_album)):
        text = str(value or "").replace("\r", " ").replace("\n", " ").strip()
        if text:
            args.extend(["-metadata", "%s=%s" % (tag, text)])
    return args


# ---------------------------------------------------------------------------
# 独立共振峰（Rubber Band R3 命令行）
# ---------------------------------------------------------------------------
def _run_rubberband(
    cmd: List[str],
    cancel_event: Optional[threading.Event],
) -> Tuple[int, str, bool]:
    """执行 Rubber Band，返回 (返回码, stderr, 是否取消)。"""
    try:
        proc = subprocess.Popen(
            cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
            creationflags=_CREATE_NO_WINDOW,
        )
    except OSError as exc:
        raise EngineError("无法启动 Rubber Band：%s" % exc) from exc

    stderr_box: List[bytes] = []
    err_thread = threading.Thread(
        target=_drain_stream, args=(proc.stderr, stderr_box), daemon=True)
    err_thread.start()

    cancelled = False
    while proc.poll() is None:
        if cancel_event is not None and cancel_event.is_set():
            cancelled = True
            _terminate(proc)
            break
        time.sleep(0.05)

    err_thread.join(timeout=5.0)
    if proc.poll() is None:
        _terminate(proc)
    try:
        returncode = int(proc.returncode if proc.returncode is not None else -1)
    except (TypeError, ValueError):
        returncode = -1
    return returncode, b"".join(stderr_box).decode("utf-8", "replace"), cancelled


def _rubberband_error(stderr_text: str, returncode: int) -> str:
    lines = [line.strip() for line in stderr_text.splitlines() if line.strip()]
    detail = lines[-1] if lines else ""
    low = detail.lower()
    if "sndfile" in low or "libsndfile" in low:
        return "共振峰处理组件不完整：缺少 sndfile.dll，请重新安装"
    if "failed to open" in low or "could not open" in low:
        return "共振峰处理无法读取音频：%s" % detail[:200]
    if detail:
        return "共振峰处理失败：%s" % detail[:300]
    return "共振峰处理失败（Rubber Band 退出码 %d）" % returncode


def _rubberband_stage(
    exe: str,
    src: str,
    dst: str,
    pitch: float,
    tempo: Optional[float],
    preserve_formant: bool,
    cancel_event: Optional[threading.Event],
) -> bool:
    """执行一级 R3 处理；返回 True 表示被取消。"""
    cmd: List[str] = [str(exe), "-q", "-3", "-p", _fmt(pitch)]
    if tempo is not None:
        cmd.extend(["-T", _fmt(tempo)])
    if preserve_formant:
        cmd.append("-F")
    cmd.extend([str(src), str(dst)])

    returncode, stderr_text, cancelled = _run_rubberband(cmd, cancel_event)
    if cancelled:
        return True
    if returncode != 0 or not os.path.isfile(dst) or os.path.getsize(dst) <= 0:
        _remove_file(dst)
        raise EngineError(_rubberband_error(stderr_text, returncode))
    return False


def _process_formant(
    source: str,
    output: str,
    settings: ProcessSettings,
    info: AudioInfo,
    target: _formats.OutputTarget,
    out_duration: float,
    on_progress: Optional[ProgressCallback],
    cancel_event: Optional[threading.Event],
    started: float,
) -> Dict[str, object]:
    """共振峰独立调节：解码 -> R3 两级 -> ffmpeg 后置滤镜与编码。

    公式（P=音高半音，F=共振峰半音，T=速度倍率）：
      stage1: -p F -T T      音高/共振峰同时到 F，时长 /T；
      stage2: -p (P-F) -F    把音高拉回 P，同时保留 stage1 的共振峰。
    """
    rubber = find_rubberband()
    if not rubber:
        raise EngineError(
            "未找到共振峰处理组件 rubberband-r3.exe："
            "请确认 tools\\rubberband\\ 完整，或设置 SOUNDSMITH_RUBBERBAND")

    ffmpeg = find_ffmpeg()
    tempdir = tempfile.mkdtemp(prefix="soundsmith_rb_")
    stage0 = os.path.join(tempdir, "stage0.wav")
    stage1 = os.path.join(tempdir, "stage1.wav")
    stage2 = os.path.join(tempdir, "stage2.wav")
    dst_existed = os.path.exists(output)

    def cancelled_result() -> Dict[str, object]:
        _remove_file(output)
        return {"ok": False, "cancelled": True, "error": "已取消"}

    sample_rate = int(info.sample_rate or 44100)
    channels = int(info.channels or 2)
    if sample_rate < 8000:
        sample_rate = 44100
    if channels < 1:
        channels = 2
    channels = min(channels, 8)

    try:
        _notify(on_progress, 2.0, "解码音频…")
        decode_cmd: List[str] = [
            str(ffmpeg), *_BASE_FLAGS,
            "-i", source,
            "-map", "0:a:0", "-vn", "-sn", "-dn",
            "-filter:a", _join_filters(_pre_filter_parts(settings)),
            "-c:a", "pcm_s24le",
            "-ar", str(sample_rate), "-ac", str(channels),
            "-f", "wav", stage0,
        ]
        returncode, stderr_text, cancelled = _run_ffmpeg(
            decode_cmd, 0.0, None, cancel_event)
        if cancelled:
            return cancelled_result()
        if returncode != 0 or not os.path.isfile(stage0) \
                or os.path.getsize(stage0) <= 0:
            raise EngineError(_describe_ffmpeg_error(stderr_text, target, returncode))

        formant = float(settings.formant or 0.0)
        pitch = float(settings.pitch or 0.0)
        tempo = max(0.01, min(100.0, float(settings.tempo or 1.0)))

        _notify(on_progress, 15.0, "移动共振峰…")
        if _rubberband_stage(
                rubber, stage0, stage1, formant, tempo, False, cancel_event):
            return cancelled_result()

        current = stage1
        restore = pitch - formant
        if abs(restore) > 0.01:
            _notify(on_progress, 45.0, "还原音高…")
            if _rubberband_stage(
                    rubber, current, stage2, restore, None, True, cancel_event):
                return cancelled_result()
            current = stage2

        _notify(on_progress, 65.0, "应用音色与编码…")
        post_filters = _join_filters(_post_filter_parts(settings, out_duration))
        command: List[str] = [
            str(ffmpeg), *_BASE_FLAGS,
            "-i", current,
            "-map", "0:a:0", "-vn", "-sn", "-dn",
            "-filter:a", post_filters,
            "-progress", "pipe:1", "-nostats",
            *_output_args(target, settings),
            "-map_metadata", "-1",
            *_metadata_args(settings),
            "-f", target.muxer,
            output,
        ]

        def scaled_progress(percent: float, label: str) -> None:
            if percent < 0:
                _notify(on_progress, -1.0, label)
            else:
                _notify(on_progress, 65.0 + max(0.0, min(99.0, percent)) * 0.34,
                        label)

        returncode, stderr_text, cancelled = _run_ffmpeg(
            command, out_duration, scaled_progress, cancel_event)
        if cancelled:
            return cancelled_result()
        if returncode != 0 or not os.path.isfile(output) \
                or os.path.getsize(output) <= 0:
            if not dst_existed:
                _remove_file(output)
            raise EngineError(_describe_ffmpeg_error(stderr_text, target, returncode))

        try:
            size = int(os.path.getsize(output))
        except OSError:
            size = 0
        measured = probe_audio(output)
        if measured.error == "" and measured.duration > 0:
            duration = float(measured.duration)
        else:
            duration = out_duration
        _notify(on_progress, 100.0, "完成")
        return {
            "ok": True,
            "cancelled": False,
            "error": "",
            "output": output,
            "elapsed": time.time() - started,
            "size": size,
            "duration": duration,
        }
    finally:
        shutil.rmtree(tempdir, ignore_errors=True)


def process_file(
    src: str,
    dst: str,
    settings: ProcessSettings,
    info: Optional[AudioInfo] = None,
    on_progress: Optional[ProgressCallback] = None,
    cancel_event: Optional[threading.Event] = None,
) -> Dict[str, object]:
    """按设置把 src 转码到 dst。

    成功返回 {"ok": True, "cancelled": False, "error": "",
              "output": dst, "elapsed": 秒, "size": 字节, "duration": 输出时长}；
    取消时返回 {"ok": False, "cancelled": True, "error": "已取消"} 并清理半成品；
    失败抛 EngineError（中文、可操作的消息）。
    """
    started = time.time()
    source = str(src or "")
    output = str(dst or "")
    if not source or not os.path.isfile(source):
        raise EngineError("文件不存在：%s" % (os.path.basename(source) or source))
    if not output:
        raise EngineError("输出路径为空")
    if os.path.normcase(os.path.abspath(source)) == os.path.normcase(os.path.abspath(output)):
        raise EngineError("输出文件不能与源文件相同，请换一个文件名")
    if cancel_event is not None and cancel_event.is_set():
        _remove_file(output)
        return {"ok": False, "cancelled": True, "error": "已取消"}

    if info is None:
        info = probe_audio(source)
    if info is None or info.error:
        reason = info.error if info is not None else "未知错误"
        raise EngineError("无法读取音频：%s" % reason)

    config = settings.copy() if hasattr(settings, "copy") else settings
    try:
        config.sanitize()  # type: ignore[union-attr]
    except Exception:  # noqa: BLE001
        pass

    try:
        target = _formats.resolve_target(config, source, info)  # type: ignore[arg-type]
    except KeyError:
        raise EngineError("未知输出格式：%s" % getattr(config, "out_format", "")) from None

    try:
        os.makedirs(os.path.dirname(os.path.abspath(output)), exist_ok=True)
    except OSError as exc:
        raise EngineError("无法创建输出目录：%s" % exc) from exc
    _release_path(output)  # 路径已交给本次转码，避免取消后重试被误判为重名

    source_duration = float(info.duration or 0.0)
    try:
        out_duration = float(config.output_duration(source_duration))  # type: ignore[union-attr]
    except Exception:  # noqa: BLE001
        out_duration = 0.0
    if out_duration < 0:
        out_duration = 0.0

    dst_existed = os.path.exists(output)
    if abs(float(getattr(config, "formant", 0.0) or 0.0)) > 1e-6:
        _notify(on_progress, 0.0 if out_duration > 0 else -1.0, "开始处理…")
        try:
            return _process_formant(
                source, output, config, info, target, out_duration,
                on_progress, cancel_event, started)  # type: ignore[arg-type]
        except EngineError:
            if not dst_existed:
                _remove_file(output)
            raise

    filters = _build_audio_filters(config, out_duration)  # type: ignore[arg-type]
    exe = find_ffmpeg()
    command: List[str] = [
        str(exe), *_BASE_FLAGS,
        "-i", source,
        "-map", "0:a:0", "-vn", "-sn", "-dn",
        "-filter:a", filters,
        "-progress", "pipe:1", "-nostats",
        *_output_args(target, config),  # type: ignore[arg-type]
        "-map_metadata", "-1",
        *_metadata_args(config),  # type: ignore[arg-type]
        "-f", target.muxer,
        output,
    ]

    _notify(on_progress, 0.0 if out_duration > 0 else -1.0, "开始处理…")
    try:
        returncode, stderr_text, cancelled = _run_ffmpeg(
            command, out_duration, on_progress, cancel_event)
    except EngineError:
        if not dst_existed:
            _remove_file(output)
        raise

    if cancelled:
        _remove_file(output)
        return {"ok": False, "cancelled": True, "error": "已取消"}

    if returncode != 0 or not os.path.isfile(output) or os.path.getsize(output) <= 0:
        if not dst_existed:
            _remove_file(output)
        raise EngineError(_describe_ffmpeg_error(stderr_text, target, returncode))

    try:
        size = int(os.path.getsize(output))
    except OSError:
        size = 0
    measured = probe_audio(output)
    if measured.error == "" and measured.duration > 0:
        duration = float(measured.duration)
    else:
        duration = out_duration

    _notify(on_progress, 100.0, "完成")
    return {
        "ok": True,
        "cancelled": False,
        "error": "",
        "output": output,
        "elapsed": time.time() - started,
        "size": size,
        "duration": duration,
    }


def render_preview(
    src: str,
    dst_wav: str,
    settings: ProcessSettings,
    info: Optional[AudioInfo] = None,
    seconds: float = 20.0,
    on_progress: Optional[ProgressCallback] = None,
    cancel_event: Optional[threading.Event] = None,
) -> Dict[str, object]:
    """生成 44.1 kHz 立体声 WAV 预览，最多 seconds 秒。

    seconds 超过源时长时不强行拉长；截断时自动跳过淡出，
    避免预览尾部被“淡出”吃掉。
    """
    if info is None:
        info = probe_audio(src)
    if info is None or info.error:
        raise EngineError("无法读取音频：%s" % (info.error if info else "未知错误"))

    preview = settings.copy() if hasattr(settings, "copy") else settings
    try:
        preview.sanitize()  # type: ignore[union-attr]
    except Exception:  # noqa: BLE001
        pass
    preview.out_format = "wav"
    preview.bit_depth = "16"
    preview.sample_rate = 44100
    preview.channels = 2
    preview.bitrate = 256
    preview.out_dir = ""
    preview.filename_pattern = ""
    preview.meta_title = ""
    preview.meta_artist = ""
    preview.meta_album = ""

    try:
        limit = float(seconds) if seconds else 20.0
    except (TypeError, ValueError):
        limit = 20.0
    if limit <= 0:
        limit = 20.0

    source_duration = float(info.duration or 0.0)
    start = float(preview.trim_start or 0.0)
    if source_duration > 0 and start >= source_duration:
        raise EngineError("裁剪起点超出音频时长")
    try:
        planned = float(preview.output_duration(source_duration))
    except Exception:  # noqa: BLE001
        planned = source_duration

    if source_duration <= 0 or planned <= 0 or planned > limit + 1e-6:
        tempo = max(0.05, float(preview.tempo or 1.0))
        preview.trim_end = start + limit * tempo
        if source_duration > 0:
            preview.trim_end = min(source_duration, preview.trim_end)
        preview.fade_out = 0.0
        if preview.trim_end <= start + 1e-6:
            raise EngineError("裁剪区间为空，无法生成预览")

    return process_file(
        src, dst_wav, preview, info=info,
        on_progress=on_progress, cancel_event=cancel_event,
    )


# ---------------------------------------------------------------------------
# 格式清单（薄封装，方便引擎模块单一入口）
# ---------------------------------------------------------------------------
def list_output_formats() -> List[Dict[str, object]]:
    """返回全部输出格式（same 永远第一），字段见 formats.FormatSpec。"""
    return _formats.list_output_formats()
