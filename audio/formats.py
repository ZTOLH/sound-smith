"""声匠 SoundSmith —— 输出格式注册表。

本模块是「界面」与「引擎」共享的纯数据层，只依赖 Python 标准库，
不启动 ffmpeg、不读取音频文件，因此可以在任何线程里快速调用。

公开对象
--------
OUTPUT_FORMATS      : tuple[FormatSpec, ...]  全部可选输出格式（same 永远第一）
FORMAT_BY_KEY       : dict[str, FormatSpec]   key -> 格式描述
SAME_RULES          : dict[str, SameRule]     源扩展名 -> "same" 的落盘规则
list_output_formats : () -> list[dict]        给界面用的精简字典列表
resolve_target      : (ProcessSettings, src, info) -> OutputTarget
resolve_extension   : (ProcessSettings, src) -> str   只求扩展名（不探测）

设计约定
--------
* FormatSpec.ext / SameRule.ext / OutputTarget.ext 都 **不带前导点**，
  界面显示时自行拼 "."；这样测试与界面都不必反复剥点。
* 所有编码器、封装器名称都以本机实际 ffmpeg（tools/ffmpeg.exe）为准：
  mp3 -> libmp3lame，ogg/oga -> libvorbis，opus/webm -> libopus，
  m4a/m4b/m4r/alac -> ipod 封装（带 faststart），wma -> wmav2/asf，
  amr -> libopencore_amrnb（固定 8000 Hz 单声道 12.2 kbps）。
* 无损格式的位深通过 codec_* / sample_fmt_* 两级映射表达：
  PCM 类改编码器（pcm_s16le / pcm_s24le / pcm_f32le …），
  FLAC/ALAC/WavPack/TTA 类改 -sample_fmt。
  注意本机 WavPack 编码器不接受 s16 / s32，必须用 s16p / s32p。
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

__all__ = [
    "FormatSpec",
    "SameRule",
    "OutputTarget",
    "OUTPUT_FORMATS",
    "FORMAT_BY_KEY",
    "SAME_RULES",
    "list_output_formats",
    "resolve_target",
    "resolve_extension",
    "same_extension",
]

# ---------------------------------------------------------------------------
# 采样率 / 码率取值表（来自各编码器约束）
# ---------------------------------------------------------------------------
MP3_RATES: Tuple[int, ...] = (8000, 11025, 12000, 16000, 22050, 24000,
                              32000, 44100, 48000)
MP2_RATES: Tuple[int, ...] = (16000, 22050, 24000, 32000, 44100, 48000)
AAC_RATES: Tuple[int, ...] = (8000, 11025, 12000, 16000, 22050, 24000,
                              32000, 44100, 48000, 64000, 88200, 96000)
OPUS_RATES: Tuple[int, ...] = (8000, 12000, 16000, 24000, 48000)
WMA_RATES: Tuple[int, ...] = (8000, 11025, 12000, 16000, 22050, 24000,
                              32000, 44100, 48000)
AC3_RATES: Tuple[int, ...] = (32000, 44100, 48000)

MP3_BITRATES: Tuple[int, ...] = (32, 40, 48, 56, 64, 80, 96, 112, 128,
                                 160, 192, 224, 256, 320)
MP2_BITRATES: Tuple[int, ...] = (32, 48, 56, 64, 80, 96, 112, 128, 160,
                                 192, 224, 256, 320, 384)
AC3_BITRATES: Tuple[int, ...] = (32, 40, 48, 56, 64, 80, 96, 112, 128,
                                 160, 192, 224, 256, 320, 384, 448, 512,
                                 576, 640)


# ---------------------------------------------------------------------------
# 数据结构
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class FormatSpec:
    """一种输出格式的完整编码参数。"""

    key: str                      # 唯一标识，写入 ProcessSettings.out_format
    label: str                    # 界面显示名
    ext: str                      # 扩展名，不含点
    lossy: bool                   # 是否有损
    supports_bitdepth: bool       # 是否支持 16/24/32f 位深选择
    desc: str                     # 一句话说明
    codec: str                    # ffmpeg 编码器（16 位 / 默认）
    muxer: str                    # ffmpeg 封装器（-f 参数）
    codec_24: str = ""            # 24 位时替换的编码器，空=沿用 codec
    codec_32f: str = ""           # 32f 时替换的编码器，空=沿用 codec
    sample_fmt_16: str = ""       # -sample_fmt（16 位），空=不传
    sample_fmt_24: str = ""
    sample_fmt_32f: str = ""
    min_bitrate: int = 32
    max_bitrate: int = 512
    bitrates: Tuple[int, ...] = ()   # 有损编码器允许的离散码率
    rates: Tuple[int, ...] = ()      # 允许的离散采样率，空=8k..192k 任意
    forced_rate: int = 0             # 强制采样率（Opus/AMR）
    channels: int = 0                # 强制声道数（AMR=1）
    fixed_bitrate: str = ""          # 固定码率字符串（AMR "12.2k"）
    extra: Tuple[str, ...] = ()      # 额外输出参数（faststart/id3 版本）


@dataclass(frozen=True)
class SameRule:
    """out_format="same" 时，源扩展名对应的落盘规则。"""

    spec_key: str                  # 引用 OUTPUT_FORMATS 里的编码规格
    ext: str = ""                  # 强制输出扩展名；空=沿用源扩展名
    muxer: str = ""                # 覆盖封装器；空=沿用规格
    extra: Tuple[str, ...] = ()    # 追加输出参数


@dataclass(frozen=True)
class OutputTarget:
    """一次转码最终要落盘的目标参数（引擎直接消费）。"""

    key: str
    ext: str
    codec: str
    muxer: str
    lossy: bool
    supports_bitdepth: bool
    bitrate: str                   # ffmpeg -b:a 的取值，如 "256k"；无损为 ""
    sample_rate: int
    channels: int
    sample_fmt: str                # -sample_fmt，空=不传
    extra: Tuple[str, ...]
    bit_depth: str


# ---------------------------------------------------------------------------
# 格式清单（same 必须排第一）
# ---------------------------------------------------------------------------
OUTPUT_FORMATS: Tuple[FormatSpec, ...] = (
    FormatSpec(
        key="same", label="与原文件相同", ext="", lossy=False,
        supports_bitdepth=False,
        desc="保持源文件的容器与扩展名；视频文件只导出其中的音轨",
        codec="", muxer="",
    ),
    FormatSpec(
        key="mp3", label="MP3", ext="mp3", lossy=True,
        supports_bitdepth=False,
        desc="兼容性最好，适合试听、分享与车载播放",
        codec="libmp3lame", muxer="mp3",
        max_bitrate=320, bitrates=MP3_BITRATES, rates=MP3_RATES,
        extra=("-id3v2_version", "3"),
    ),
    FormatSpec(
        key="wav", label="WAV", ext="wav", lossy=False,
        supports_bitdepth=True,
        desc="无损未压缩，兼容性最好，文件最大",
        codec="pcm_s16le", muxer="wav",
        codec_24="pcm_s24le", codec_32f="pcm_f32le",
    ),
    FormatSpec(
        key="flac", label="FLAC", ext="flac", lossy=False,
        supports_bitdepth=True,
        desc="无损压缩，体积约为 WAV 的一半",
        codec="flac", muxer="flac",
        sample_fmt_16="s16", sample_fmt_24="s32", sample_fmt_32f="s32",
    ),
    FormatSpec(
        key="ogg", label="OGG Vorbis", ext="ogg", lossy=True,
        supports_bitdepth=False,
        desc="开源有损格式，中小码率下听感自然",
        codec="libvorbis", muxer="ogg", max_bitrate=512,
    ),
    FormatSpec(
        key="opus", label="Opus", ext="opus", lossy=True,
        supports_bitdepth=False,
        desc="低码率高音质，适合语音与网络分发",
        codec="libopus", muxer="opus", max_bitrate=512,
        rates=OPUS_RATES, forced_rate=48000,
    ),
    FormatSpec(
        key="m4a", label="M4A (AAC)", ext="m4a", lossy=True,
        supports_bitdepth=False,
        desc="AAC 音频，苹果/安卓与网页都通用",
        codec="aac", muxer="ipod", max_bitrate=512, rates=AAC_RATES,
        extra=("-movflags", "+faststart"),
    ),
    FormatSpec(
        key="aac", label="AAC (ADTS)", ext="aac", lossy=True,
        supports_bitdepth=False,
        desc="裸 AAC 流，编码/封装开销最小",
        codec="aac", muxer="adts", max_bitrate=512, rates=AAC_RATES,
    ),
    FormatSpec(
        key="wma", label="WMA", ext="wma", lossy=True,
        supports_bitdepth=False,
        desc="Windows 生态兼容格式",
        codec="wmav2", muxer="asf", max_bitrate=512, rates=WMA_RATES,
    ),
    FormatSpec(
        key="aiff", label="AIFF", ext="aiff", lossy=False,
        supports_bitdepth=True,
        desc="苹果无损未压缩格式",
        codec="pcm_s16be", muxer="aiff",
        codec_24="pcm_s24be", codec_32f="pcm_f32be",
    ),
    FormatSpec(
        key="amr", label="AMR 语音", ext="amr", lossy=True,
        supports_bitdepth=False,
        desc="电话音质，固定 8000 Hz 单声道 12.2 kbps",
        codec="libopencore_amrnb", muxer="amr",
        min_bitrate=12, max_bitrate=13, rates=(8000,), forced_rate=8000,
        channels=1, fixed_bitrate="12.2k",
    ),
    FormatSpec(
        key="ac3", label="AC-3", ext="ac3", lossy=True,
        supports_bitdepth=False,
        desc="家庭影院/视频常用环绕音频编码",
        codec="ac3", muxer="ac3", max_bitrate=640,
        bitrates=AC3_BITRATES, rates=AC3_RATES,
    ),
    FormatSpec(
        key="mka", label="MKA (FLAC)", ext="mka", lossy=False,
        supports_bitdepth=True,
        desc="Matroska 音频容器，内封 FLAC 无损",
        codec="flac", muxer="matroska",
        sample_fmt_16="s16", sample_fmt_24="s32", sample_fmt_32f="s32",
    ),
    FormatSpec(
        key="mp2", label="MP2", ext="mp2", lossy=True,
        supports_bitdepth=False,
        desc="广播/视频制作常用的 MPEG-1 Layer II",
        codec="mp2", muxer="mp2", max_bitrate=384,
        bitrates=MP2_BITRATES, rates=MP2_RATES,
    ),
    FormatSpec(
        key="wv", label="WavPack", ext="wv", lossy=False,
        supports_bitdepth=True,
        desc="无损压缩，支持混合模式与高解析音频",
        codec="wavpack", muxer="wv",
        sample_fmt_16="s16p", sample_fmt_24="s32p", sample_fmt_32f="s32p",
    ),
    FormatSpec(
        key="tta", label="TTA", ext="tta", lossy=False,
        supports_bitdepth=True,
        desc="轻量无损压缩，解码开销极低",
        codec="tta", muxer="tta",
        sample_fmt_16="s16", sample_fmt_24="s32", sample_fmt_32f="s32",
    ),
    FormatSpec(
        key="caf", label="CAF", ext="caf", lossy=False,
        supports_bitdepth=True,
        desc="苹果 Core Audio 容器，支持长时录音",
        codec="pcm_s16le", muxer="caf",
        codec_24="pcm_s24le", codec_32f="pcm_f32le",
    ),
    FormatSpec(
        key="au", label="AU", ext="au", lossy=False,
        supports_bitdepth=True,
        desc="Sun/Unix 经典音频格式",
        codec="pcm_s16be", muxer="au",
        codec_24="pcm_s24be", codec_32f="pcm_f32be",
    ),
    FormatSpec(
        key="webm", label="WebM (Opus)", ext="webm", lossy=True,
        supports_bitdepth=False,
        desc="网页视频常用容器，内封 Opus 音轨",
        codec="libopus", muxer="webm", max_bitrate=512,
        rates=OPUS_RATES, forced_rate=48000,
    ),
    FormatSpec(
        key="mp4", label="MP4 (AAC)", ext="mp4", lossy=True,
        supports_bitdepth=False,
        desc="通用视频容器，只封装 AAC 音轨",
        codec="aac", muxer="mp4", max_bitrate=512, rates=AAC_RATES,
        extra=("-movflags", "+faststart"),
    ),
    FormatSpec(
        key="m4b", label="M4B 有声书", ext="m4b", lossy=True,
        supports_bitdepth=False,
        desc="有声书/播客容器，支持章节与书签",
        codec="aac", muxer="ipod", max_bitrate=512, rates=AAC_RATES,
        extra=("-movflags", "+faststart"),
    ),
    FormatSpec(
        key="m4r", label="M4R 铃声", ext="m4r", lossy=True,
        supports_bitdepth=False,
        desc="iPhone 铃声容器（AAC）",
        codec="aac", muxer="ipod", max_bitrate=512, rates=AAC_RATES,
        extra=("-movflags", "+faststart"),
    ),
    FormatSpec(
        key="oga", label="OGG Vorbis (.oga)", ext="oga", lossy=True,
        supports_bitdepth=False,
        desc="纯音频 OGG 扩展名，兼容部分老播放器",
        codec="libvorbis", muxer="ogg", max_bitrate=512,
    ),
    FormatSpec(
        key="w64", label="W64", ext="w64", lossy=False,
        supports_bitdepth=True,
        desc="Sony Wave64，突破 WAV 4 GB 限制",
        codec="pcm_s16le", muxer="w64",
        codec_24="pcm_s24le", codec_32f="pcm_f32le",
    ),
    FormatSpec(
        key="alac", label="ALAC", ext="m4a", lossy=False,
        supports_bitdepth=True,
        desc="苹果无损压缩，iPhone/Mac 原生支持",
        codec="alac", muxer="ipod",
        sample_fmt_16="s16p", sample_fmt_24="s32p", sample_fmt_32f="s32p",
        extra=("-movflags", "+faststart"),
    ),
)

FORMAT_BY_KEY: Dict[str, FormatSpec] = {spec.key: spec for spec in OUTPUT_FORMATS}


# ---------------------------------------------------------------------------
# "same" 落盘规则
# ---------------------------------------------------------------------------
# 说明：音频容器沿用源扩展名；视频容器只导出音轨，因此选用该容器
# 常见且本机 ffmpeg 可编码的音频编码器（mp4->AAC、webm->Opus、
# mkv->FLAC、avi->MP3、ts->MP2、vob->AC-3…）。少数“只能解码不能编码”
# 的格式（ape/dts/spx/rm/voc…）改存为等价的可写格式，避免生成假文件。
SAME_RULES: Dict[str, SameRule] = {
    # 纯音频容器：保持源扩展名
    ".mp3": SameRule("mp3"),
    ".wav": SameRule("wav"),
    ".rf64": SameRule("wav"),
    ".bwf": SameRule("wav"),
    ".flac": SameRule("flac"),
    ".ogg": SameRule("ogg"),
    ".oga": SameRule("oga"),
    ".opus": SameRule("opus"),
    ".m4a": SameRule("m4a"),
    ".m4b": SameRule("m4b"),
    ".m4r": SameRule("m4r"),
    ".aac": SameRule("aac"),
    ".wma": SameRule("wma"),
    ".asf": SameRule("wma"),
    ".aif": SameRule("aiff"),
    ".aiff": SameRule("aiff"),
    ".aifc": SameRule("aiff"),
    ".amr": SameRule("amr"),
    ".awb": SameRule("amr", ext="amr"),
    ".ac3": SameRule("ac3"),
    ".eac3": SameRule("ac3", ext="ac3"),
    ".mka": SameRule("mka"),
    ".mp2": SameRule("mp2"),
    ".mp1": SameRule("mp2", ext="mp2"),
    ".wv": SameRule("wv"),
    ".tta": SameRule("tta"),
    ".caf": SameRule("caf"),
    ".au": SameRule("au"),
    ".snd": SameRule("au", ext="au"),
    ".w64": SameRule("w64"),
    ".alac": SameRule("alac", ext="alac"),
    # 视频容器：只导出音频
    ".mp4": SameRule("mp4"),
    ".m4v": SameRule("mp4", ext="m4v"),
    ".mov": SameRule("mp4", ext="mov"),
    ".mkv": SameRule("mka", ext="mkv", muxer="matroska"),
    ".webm": SameRule("webm"),
    ".avi": SameRule("mp3", ext="avi", muxer="avi"),
    ".ts": SameRule("mp2", ext="ts", muxer="mpegts"),
    ".mts": SameRule("mp2", ext="mts", muxer="mpegts"),
    ".m2ts": SameRule("mp2", ext="m2ts", muxer="mpegts"),
    ".mpg": SameRule("mp2", ext="mpg", muxer="mpeg"),
    ".mpeg": SameRule("mp2", ext="mpeg", muxer="mpeg"),
    ".mpe": SameRule("mp2", ext="mpe", muxer="mpeg"),
    ".m1v": SameRule("mp2", ext="mpg", muxer="mpeg"),
    ".m2v": SameRule("mp2", ext="mpg", muxer="mpeg"),
    ".vob": SameRule("ac3", ext="vob", muxer="vob"),
    ".wmv": SameRule("wma", ext="wmv", muxer="asf"),
    ".flv": SameRule("aac", ext="flv", muxer="flv"),
    ".f4v": SameRule("aac", ext="f4v", muxer="flv"),
    ".3gp": SameRule("aac", ext="3gp", muxer="3gp"),
    ".3g2": SameRule("aac", ext="3g2", muxer="3gp"),
    ".ogv": SameRule("ogg", ext="ogv", muxer="ogg"),
    # 只能解码、本机没有编码器的格式：改存为等价可写格式
    ".ape": SameRule("flac", ext="flac"),
    ".dts": SameRule("flac", ext="flac"),
    ".spx": SameRule("opus", ext="opus"),
    ".rm": SameRule("wav", ext="wav"),
    ".ra": SameRule("wav", ext="wav"),
    ".voc": SameRule("wav", ext="wav"),
    ".vox": SameRule("wav", ext="wav"),
    ".gsm": SameRule("wav", ext="wav"),
    ".sln": SameRule("wav", ext="wav"),
    ".sbc": SameRule("wav", ext="wav"),
    ".qcp": SameRule("wav", ext="wav"),
    ".cda": SameRule("wav", ext="wav"),
    ".pcm": SameRule("wav", ext="wav"),
    ".raw": SameRule("wav", ext="wav"),
    ".dv": SameRule("wav", ext="wav"),
    ".mxf": SameRule("wav", ext="wav"),
}

_DEFAULT_SAME_RULE = SameRule("mp3", ext="mp3")


# ---------------------------------------------------------------------------
# 辅助函数
# ---------------------------------------------------------------------------
def _ext_of(path: str) -> str:
    """返回小写源扩展名（含点）；无扩展名返回空串。"""
    return os.path.splitext(os.path.basename(str(path or "")))[1].lower()


def same_extension(source_path: str) -> str:
    """给出 same 模式最终会使用的输出扩展名（不含点）。"""
    ext = _ext_of(source_path)
    rule = SAME_RULES.get(ext)
    if rule is None:
        return _DEFAULT_SAME_RULE.ext
    return rule.ext or ext.lstrip(".") or "mp3"


def resolve_extension(settings: "ProcessSettingsLike", source_path: str) -> str:
    """只解析扩展名，不探测音频、不启动 ffmpeg。

    供 make_output_path 这类高频、纯路径操作使用。
    """
    key = str(getattr(settings, "out_format", "") or "same").strip().lower()
    if key == "same":
        return same_extension(source_path)
    spec = FORMAT_BY_KEY.get(key)
    if spec is None:
        raise KeyError(key)
    return spec.ext


def _pick_rate(requested: int, spec: FormatSpec) -> int:
    """在编码器允许的采样率中挑一个最接近 requested 的值。"""
    if spec.forced_rate:
        return spec.forced_rate
    value = int(requested or 0) or 44100
    if spec.rates:
        if value in spec.rates:
            return value
        return min(spec.rates, key=lambda rate: (abs(rate - value), rate))
    return max(8000, min(192000, value))


def _pick_bitrate(requested: int, spec: FormatSpec, channels: int = 0) -> str:
    """返回 ffmpeg -b:a 需要的字符串；无损格式返回空串。

    libvorbis 对单声道/立体声有硬性码率上限（实测本机 ffmpeg：单声道
    256k 起、立体声 512k 起编码器初始化失败），这里提前收敛到安全值。
    """
    if spec.fixed_bitrate:
        return spec.fixed_bitrate
    if not spec.lossy:
        return ""
    value = int(requested or 0) or 256
    value = max(spec.min_bitrate, min(spec.max_bitrate, value))
    if spec.bitrates:
        value = min(spec.bitrates, key=lambda rate: (abs(rate - value), rate))
    if spec.codec == "libvorbis":
        value = min(value, 224 if int(channels or 0) <= 1 else 448)
    return "%dk" % value


def _depth_codec(spec: FormatSpec, bit_depth: str) -> str:
    if bit_depth == "24" and spec.codec_24:
        return spec.codec_24
    if bit_depth == "32f" and spec.codec_32f:
        return spec.codec_32f
    return spec.codec


def _depth_sample_fmt(spec: FormatSpec, bit_depth: str) -> str:
    if bit_depth == "24":
        return spec.sample_fmt_24 or spec.sample_fmt_16
    if bit_depth == "32f":
        return spec.sample_fmt_32f or spec.sample_fmt_24 or spec.sample_fmt_16
    return spec.sample_fmt_16


def _target_from_spec(
    spec: FormatSpec,
    *,
    ext: str,
    muxer: str,
    extra: Tuple[str, ...],
    bit_depth: str,
    sample_rate: int,
    channels: int,
    bitrate: str,
) -> OutputTarget:
    return OutputTarget(
        key=spec.key,
        ext=ext,
        codec=_depth_codec(spec, bit_depth),
        muxer=muxer,
        lossy=spec.lossy,
        supports_bitdepth=spec.supports_bitdepth,
        bitrate=bitrate,
        sample_rate=sample_rate,
        channels=channels,
        sample_fmt=_depth_sample_fmt(spec, bit_depth),
        extra=extra,
        bit_depth=bit_depth,
    )


def _source_channels(info: Optional[object]) -> int:
    try:
        value = int(getattr(info, "channels", 0) or 0)
    except (TypeError, ValueError):
        value = 0
    return value if 1 <= value <= 8 else 0


def _source_rate(info: Optional[object]) -> int:
    try:
        value = int(getattr(info, "sample_rate", 0) or 0)
    except (TypeError, ValueError):
        value = 0
    return value if 8000 <= value <= 192000 else 0


def _source_bitrate_kbps(info: Optional[object]) -> int:
    try:
        value = int(getattr(info, "bitrate", 0) or 0) // 1000
    except (TypeError, ValueError):
        value = 0
    return value if 32 <= value <= 512 else 0


def _guess_depth(info: Optional[object]) -> str:
    """从探测到的 codec 字符串猜源位深，用于 same 模式尽量保持原精度。"""
    text = str(getattr(info, "codec", "") or "").lower()
    if "f32" in text or "f64" in text:
        return "32f"
    if "s24" in text or "s32" in text or "24 bit" in text:
        return "24"
    return "16"


def resolve_target(
    settings: "ProcessSettingsLike",
    source_path: str,
    info: Optional[object] = None,
) -> OutputTarget:
    """解析一次转码的全部落盘参数。

    settings.out_format 为 "same" 时按源扩展名选择规则；否则查表。
    未知格式 key 抛 KeyError，由引擎翻译成中文错误。
    """
    key = str(getattr(settings, "out_format", "") or "same").strip().lower()
    requested_rate = int(getattr(settings, "sample_rate", 0) or 0)
    requested_channels = int(getattr(settings, "channels", 0) or 0)
    requested_depth = str(getattr(settings, "bit_depth", "16") or "16")
    if requested_depth not in ("16", "24", "32f"):
        requested_depth = "16"
    requested_bitrate = int(getattr(settings, "bitrate", 256) or 256)

    if key == "same":
        src_ext = _ext_of(source_path)
        rule = SAME_RULES.get(src_ext)
        if rule is None:
            rule = _DEFAULT_SAME_RULE
        spec = FORMAT_BY_KEY[rule.spec_key]
        out_ext = (rule.ext or src_ext.lstrip(".") or spec.ext).lower()
        muxer = rule.muxer or spec.muxer
        extra = rule.extra or spec.extra
        # same 模式：保留源采样率/声道/位深，除非用户显式指定
        rate = _pick_rate(requested_rate or _source_rate(info) or 44100, spec)
        channels = spec.channels or requested_channels or _source_channels(info) or 2
        if spec.supports_bitdepth:
            depth = requested_depth if requested_depth != "16" else _guess_depth(info)
        else:
            depth = "16"
        if spec.lossy:
            bitrate = _pick_bitrate(
                _source_bitrate_kbps(info) or requested_bitrate, spec, channels)
        else:
            bitrate = ""
        return _target_from_spec(
            spec, ext=out_ext, muxer=muxer, extra=extra, bit_depth=depth,
            sample_rate=rate, channels=channels, bitrate=bitrate,
        )

    spec = FORMAT_BY_KEY.get(key)
    if spec is None:
        raise KeyError(key)
    rate = _pick_rate(requested_rate or _source_rate(info) or 44100, spec)
    channels = spec.channels or requested_channels or _source_channels(info) or 2
    depth = requested_depth if spec.supports_bitdepth else "16"
    bitrate = _pick_bitrate(requested_bitrate, spec, channels)
    return _target_from_spec(
        spec, ext=spec.ext, muxer=spec.muxer, extra=spec.extra,
        bit_depth=depth, sample_rate=rate, channels=channels,
        bitrate=bitrate,
    )


def list_output_formats() -> List[Dict[str, object]]:
    """给界面/测试用的精简格式表；第一项永远是 key="same"。"""
    result: List[Dict[str, object]] = []
    for spec in OUTPUT_FORMATS:
        result.append({
            "key": spec.key,
            "label": spec.label,
            "ext": spec.ext,
            "lossy": spec.lossy,
            "supports_bitdepth": spec.supports_bitdepth,
            "desc": spec.desc,
        })
    return result


class ProcessSettingsLike:  # pragma: no cover - 仅用于类型标注的可读性
    """ProcessSettings 的协议占位（运行期不做任何检查）。"""

    out_format: str
    bitrate: int
    bit_depth: str
    sample_rate: int
    channels: int
