"""声匠 SoundSmith —— 共享数据模型与契约。

本模块是「音频引擎」与「桌面界面」之间唯一的公共契约：
两边都只依赖本文件中的数据结构，不互相导入实现模块。

作者：lead（集成方）
"""
from __future__ import annotations

from dataclasses import dataclass, asdict, fields, replace
from typing import Any, Dict, List, Optional, Tuple

APP_NAME = "声匠"
APP_NAME_EN = "SoundSmith"
APP_TAGLINE = "全能音频塑形工作台"
APP_VERSION = "1.0.0"
APP_DIR_NAME = "SoundSmith"
COPYRIGHT = "声匠 SoundSmith · Powered by FFmpeg + Rubber Band"

# ---------------------------------------------------------------------------
# 可导入的扩展名（ffmpeg 能解码的音频与视频容器；视频会自动提取音轨）
# ---------------------------------------------------------------------------
AUDIO_EXTS: List[str] = [
    ".mp3", ".wav", ".flac", ".ogg", ".oga", ".opus", ".m4a", ".m4b", ".m4r",
    ".aac", ".wma", ".aif", ".aiff", ".aifc", ".amr", ".awb", ".ac3", ".eac3",
    ".mka", ".mkv", ".mp4", ".m4v", ".mov", ".avi", ".webm", ".3gp", ".3g2",
    ".caf", ".au", ".snd", ".wv", ".tta", ".spx", ".mp2", ".mp1", ".dts",
    ".ape", ".alac", ".w64", ".rf64", ".bwf", ".voc", ".vox", ".gsm", ".sln",
    ".sbc", ".qcp", ".dv", ".mxf", ".ts", ".mts", ".m2ts", ".vob", ".wmv",
    ".flv", ".f4v", ".asf", ".rm", ".ra", ".mpg", ".mpeg", ".mpe", ".m1v",
    ".m2v", ".ogv", ".webm", ".cda", ".pcm", ".raw",
]
# 去重并保持顺序
AUDIO_EXTS = list(dict.fromkeys(AUDIO_EXTS))


def _dialog_pattern(exts: List[str]) -> str:
    return " ".join("*" + e for e in exts)


INPUT_FILETYPES: List[Tuple[str, str]] = [
    ("音频 / 视频文件", _dialog_pattern(AUDIO_EXTS)),
    ("常见音频", "*.mp3 *.wav *.flac *.ogg *.opus *.m4a *.aac *.wma *.aiff *.amr *.ac3 *.mka"),
    ("所有文件", "*.*"),
]

# ---------------------------------------------------------------------------
# 文本格式化辅助
# ---------------------------------------------------------------------------

def format_duration(seconds: float) -> str:
    """把秒数格式化为 h:mm:ss.s 或 m:ss.s。"""
    try:
        seconds = max(0.0, float(seconds))
    except (TypeError, ValueError):
        return "--:--"
    if seconds == 0:
        return "0:00"
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = seconds % 60
    if h:
        return f"{h}:{m:02d}:{s:04.1f}"
    return f"{m}:{s:04.1f}"


def format_size(num_bytes: int) -> str:
    try:
        num_bytes = max(0, int(num_bytes))
    except (TypeError, ValueError):
        return "-"
    units = ["B", "KB", "MB", "GB"]
    value = float(num_bytes)
    for unit in units:
        if value < 1024.0 or unit == units[-1]:
            if unit == "B":
                return f"{int(value)} {unit}"
            return f"{value:.1f} {unit}"
        value /= 1024.0
    return f"{value:.1f} GB"


# ---------------------------------------------------------------------------
# 音频信息
# ---------------------------------------------------------------------------
@dataclass
class AudioInfo:
    path: str = ""
    duration: float = 0.0
    sample_rate: int = 0
    channels: int = 0
    codec: str = ""
    bitrate: int = 0            # bps
    format_name: str = ""
    size: int = 0
    error: str = ""

    @property
    def is_valid(self) -> bool:
        return not self.error and self.duration > 0

    @property
    def duration_text(self) -> str:
        return format_duration(self.duration) if self.duration > 0 else "--:--"

    @property
    def channel_text(self) -> str:
        if self.channels == 1:
            return "单声道"
        if self.channels == 2:
            return "立体声"
        if self.channels > 2:
            return f"{self.channels} 声道"
        return "未知声道"

    @property
    def sample_rate_text(self) -> str:
        if not self.sample_rate:
            return "未知采样率"
        return f"{self.sample_rate / 1000:g} kHz"

    @property
    def bitrate_text(self) -> str:
        return f"{self.bitrate // 1000} kbps" if self.bitrate else "-"

    @property
    def size_text(self) -> str:
        return format_size(self.size)

    @property
    def ext(self) -> str:
        import os
        return os.path.splitext(self.path)[1].lower()

    def summary(self) -> str:
        if self.error:
            return f"无法读取：{self.error}"
        parts = [p for p in (self.codec.upper(), self.sample_rate_text,
                             self.channel_text, self.bitrate_text) if p and p != "-"]
        return " · ".join(parts)


# ---------------------------------------------------------------------------
# 处理参数
# ---------------------------------------------------------------------------
@dataclass
class ProcessSettings:
    # 音高 / 共振峰 / 速度 -------------------------------------------------
    pitch: float = 0.0          # 半音，-24..+24
    formant: float = 0.0        # 共振峰半音，-12..+12（音色/性别感）
    tempo: float = 1.0          # 速度倍率，0.25..4.0（1=原速，保留音高）
    quality: str = "quality"    # speed | quality

    # 音色 / 均衡 ---------------------------------------------------------
    eq_low: float = 0.0         # 低频搁架 100Hz，-18..+18 dB
    eq_mid: float = 0.0         # 中频 1kHz，-18..+18 dB
    eq_high: float = 0.0        # 高频搁架 8kHz，-18..+18 dB
    highpass: int = 0           # 高通 Hz，0=关闭
    lowpass: int = 0            # 低通 Hz，0=关闭
    exciter: float = 0.0        # 高频激励 0..10
    width: float = 1.0          # 立体声宽度 0..2（1=原样）
    compressor: bool = False    # 人声压缩

    # 空间 / 效果 ---------------------------------------------------------
    echo: float = 0.0           # 回声 0..1
    chorus: float = 0.0         # 合唱 0..1
    reverse: bool = False       # 倒放

    # 响度 / 淡入淡出 -----------------------------------------------------
    gain: float = 0.0           # 增益 dB，-40..+30
    normalize: bool = False     # 响度标准化（-16 LUFS）
    limiter: bool = True        # 峰值限制，防爆音
    fade_in: float = 0.0        # 秒
    fade_out: float = 0.0       # 秒

    # 裁剪 ---------------------------------------------------------------
    trim_start: float = 0.0     # 起始秒
    trim_end: float = 0.0       # 结束秒，0=到结尾

    # 输出 ---------------------------------------------------------------
    out_format: str = "same"    # "same" 或 formats 中的 key
    bitrate: int = 256          # kbps（有损）
    bit_depth: str = "16"       # 16 | 24 | 32f（无损/整型 PCM）
    sample_rate: int = 0        # 0=保持源采样率
    channels: int = 0           # 0=保持源声道，1=单声道，2=立体声
    out_dir: str = ""           # ""=与源文件同目录
    filename_pattern: str = "{name}_声匠"
    meta_title: str = ""
    meta_artist: str = ""
    meta_album: str = ""

    # ------------------------------------------------------------------
    def copy(self) -> "ProcessSettings":
        return replace(self)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Optional[Dict[str, Any]]) -> "ProcessSettings":
        obj = cls()
        if not isinstance(data, dict):
            return obj
        valid = {f.name for f in fields(cls)}
        for key, value in data.items():
            if key in valid:
                try:
                    setattr(obj, key, value)
                except Exception:
                    pass
        return obj

    @property
    def pitch_ratio(self) -> float:
        return 2.0 ** (float(self.pitch) / 12.0)

    @property
    def formant_ratio(self) -> float:
        return 2.0 ** (float(self.formant) / 12.0)

    def output_duration(self, source_duration: float) -> float:
        """估算处理后的时长（裁剪 + 变速）。"""
        start = max(0.0, float(self.trim_start or 0.0))
        end = float(self.trim_end or 0.0)
        dur = max(0.0, float(source_duration) - start)
        if end > start:
            dur = min(dur, end - start)
        speed = max(0.05, float(self.tempo or 1.0))
        return max(0.0, dur / speed)

    def sanitize(self) -> "ProcessSettings":
        """就地约束到合法范围，返回自身。"""
        def clamp(value, low, high, default=0.0):
            try:
                value = float(value)
            except (TypeError, ValueError):
                value = default
            if value != value:  # NaN
                value = default
            return max(low, min(high, value))

        self.pitch = clamp(self.pitch, -24, 24)
        self.formant = clamp(self.formant, -12, 12)
        self.tempo = clamp(self.tempo, 0.25, 4.0, 1.0)
        if self.quality not in ("speed", "quality"):
            self.quality = "quality"

        self.eq_low = clamp(self.eq_low, -18, 18)
        self.eq_mid = clamp(self.eq_mid, -18, 18)
        self.eq_high = clamp(self.eq_high, -18, 18)
        self.highpass = int(clamp(self.highpass, 0, 4000))
        self.lowpass = int(clamp(self.lowpass, 0, 20000))
        if self.highpass and self.lowpass and self.highpass >= self.lowpass - 100:
            self.highpass = max(0, self.lowpass - 200)
        self.exciter = clamp(self.exciter, 0, 10)
        self.width = clamp(self.width, 0, 2, 1.0)
        self.compressor = bool(self.compressor)

        self.echo = clamp(self.echo, 0, 1)
        self.chorus = clamp(self.chorus, 0, 1)
        self.reverse = bool(self.reverse)

        self.gain = clamp(self.gain, -40, 30)
        self.normalize = bool(self.normalize)
        self.limiter = bool(self.limiter)
        self.fade_in = clamp(self.fade_in, 0, 30)
        self.fade_out = clamp(self.fade_out, 0, 30)

        self.trim_start = clamp(self.trim_start, 0, 86400)
        self.trim_end = clamp(self.trim_end, 0, 86400)
        if self.trim_end and self.trim_end <= self.trim_start:
            self.trim_end = 0

        if not self.out_format:
            self.out_format = "same"
        self.bitrate = int(clamp(self.bitrate, 32, 512, 256))
        if self.bit_depth not in ("16", "24", "32f"):
            self.bit_depth = "16"
        self.sample_rate = int(clamp(self.sample_rate, 0, 192000))
        self.channels = int(clamp(self.channels, 0, 2))
        if not self.filename_pattern:
            self.filename_pattern = "{name}_声匠"
        return self


def settings_from_preset(name: str) -> ProcessSettings:
    """按内置预设创建一套全新参数（未指定的字段回到默认值）。"""
    settings = ProcessSettings()
    preset = PRESETS.get(name)
    if preset:
        for key, value in preset.items():
            if hasattr(settings, key):
                setattr(settings, key, value)
    return settings.sanitize()


# ---------------------------------------------------------------------------
# 内置预设（只写与默认值不同的字段）
# ---------------------------------------------------------------------------
PRESETS: Dict[str, Dict[str, Any]] = {
    "原声直出": {},
    "空灵女声": {"pitch": 2.0, "formant": 1.5, "eq_high": 2.0, "echo": 0.18,
               "normalize": True},
    "磁性男声": {"pitch": -2.0, "formant": -1.2, "eq_low": 2.0, "eq_high": -1.0,
               "compressor": True, "normalize": True},
    "甜心萝莉": {"pitch": 5.0, "formant": 3.0, "eq_high": 2.5, "eq_low": -1.0,
               "normalize": True},
    "沉稳大叔": {"pitch": -5.0, "formant": -2.5, "eq_low": 3.0, "eq_mid": -1.0,
               "normalize": True},
    "深夜电台": {"pitch": -0.5, "eq_low": 1.5, "eq_mid": 1.0, "eq_high": -2.0,
               "compressor": True, "echo": 0.12, "normalize": True},
    "电话听筒": {"highpass": 300, "lowpass": 3400, "eq_mid": 2.0,
               "compressor": True, "normalize": True},
    "复古留声机": {"pitch": -0.5, "eq_low": -3.0, "eq_mid": 2.0, "eq_high": -8.0,
                "echo": 0.2, "channels": 1, "normalize": True},
    "慢速抒情": {"tempo": 0.85, "pitch": -1.0, "echo": 0.15, "normalize": True},
    "加速电音": {"tempo": 1.15, "pitch": 2.0, "eq_low": 3.0, "eq_high": 2.0,
               "width": 1.35, "normalize": True},
    "清透人声": {"formant": 0.8, "eq_high": 1.5, "compressor": True,
               "normalize": True},
    "电影预告": {"pitch": -3.0, "tempo": 0.92, "eq_low": 4.0, "echo": 0.3,
               "width": 1.4, "normalize": True},
    "耳语呢喃": {"pitch": 0.5, "formant": 2.0, "eq_high": 3.0, "eq_low": -2.0,
               "gain": -1.0, "echo": 0.1},
}
PRESET_ORDER: List[str] = list(PRESETS.keys())

QUALITY_LABELS = {"speed": "极速（预览）", "quality": "高保真（成片）"}
QUALITY_REVERSE = {v: k for k, v in QUALITY_LABELS.items()}

DEFAULT_FILENAME_PATTERN = "{name}_声匠"
