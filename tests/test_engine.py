# -*- coding: utf-8 -*-
"""声匠 SoundSmith · 音频引擎集成测试（pytest）。

覆盖范围（见 PROJECT.md 第 4 / 7 节）：
  * find_ffmpeg / ffmpeg_version、错误类型层次
  * probe_audio：正常音频、视频取音轨、文件不存在走 error
  * list_output_formats：same 打头、≥8 种、字段完整
  * 所有非 same 输出格式：真实转码后能被 ffmpeg 独立解码、时长正确
  * 音高 +12 半音：440 Hz -> 约 880 Hz，时长不变
  * 速度 tempo=2.0：时长减半且音高不变
  * 共振峰 +12：频谱重心上升、时长不变
  * 取消：cancel_event 触发后返回 cancelled 且不留半成品
  * make_output_path：扩展名、目录自动创建、重名加 (1)、模板占位符
  * render_preview：可解码 WAV、44.1 kHz、按 seconds 截断
  * waveform_peaks：桶数量、归一化、精确时长

样本全部用 ffmpeg lavfi（正弦/视频）与 numpy 合成（谐波人声元音）生成到
tests/_tmp，测试结束后删除；设置环境变量 SOUNDSMITH_KEEP_TEST_TMP=1 可保留现场。

运行：python -m pytest -q
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import threading
import wave
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audio import engine  # noqa: E402
from audio.models import ProcessSettings  # noqa: E402

# 每次 pytest 进程独立目录：多个智能体/构建并行跑测试时不互相删样本。
TMP = Path(tempfile.mkdtemp(prefix="soundsmith_tests_"))
KEEP_TMP = bool(os.environ.get("SOUNDSMITH_KEEP_TEST_TMP"))
CREATE_NO_WINDOW = 0x08000000
SR = 44100


# ---------------------------------------------------------------------------
# 基础工具
# ---------------------------------------------------------------------------
@pytest.fixture(scope="session", autouse=True)
def _workspace():
    """每个测试进程独立的样本目录，结束后清理（并行运行也安全）。"""
    TMP.mkdir(parents=True, exist_ok=True)
    yield TMP
    if not KEEP_TMP:
        shutil.rmtree(TMP, ignore_errors=True)


def _ffmpeg() -> str:
    return engine.find_ffmpeg()


def _run_ffmpeg(args) -> subprocess.CompletedProcess:
    cmd = [_ffmpeg(), "-hide_banner", "-nostdin", "-loglevel", "error", "-y", *args]
    return subprocess.run(cmd, capture_output=True, check=True, creationflags=CREATE_NO_WINDOW)


def _decode(path, sr: int = SR):
    """用 ffmpeg 独立解码为单声道 float32，不依赖输出容器/位深的具体编码。"""
    proc = subprocess.run(
        [_ffmpeg(), "-hide_banner", "-nostdin", "-loglevel", "error", "-i", str(path),
         "-map", "0:a:0", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
        capture_output=True, check=True, creationflags=CREATE_NO_WINDOW,
    )
    samples = np.frombuffer(proc.stdout, dtype="<f4").astype(np.float64)
    assert samples.size > 0, "解码结果为空：%s" % path
    return samples, sr


def _assert_decodable(path):
    """不经过引擎，直接用 ffmpeg 验证输出文件可解码。"""
    proc = subprocess.run(
        [_ffmpeg(), "-hide_banner", "-nostdin", "-loglevel", "error", "-i", str(path),
         "-map", "0:a:0", "-f", "null", "-"],
        capture_output=True, creationflags=CREATE_NO_WINDOW,
    )
    detail = proc.stderr.decode("utf-8", "replace")[-1200:]
    assert proc.returncode == 0, "输出无法被 ffmpeg 解码：%s\n%s" % (path, detail)


def _dominant_freq(samples, sr: int) -> float:
    windowed = samples * np.hanning(len(samples))
    spec = np.abs(np.fft.rfft(windowed))
    freqs = np.fft.rfftfreq(len(samples), 1.0 / sr)
    spec[freqs < 30.0] = 0.0
    return float(freqs[int(np.argmax(spec))])


def _fundamental(samples, sr: int, low: float = 50.0, high: float = 500.0) -> float:
    """自相关基频估计；对含强共振峰的元音比“最大 FFT 峰”可靠。"""
    n = min(len(samples), int(sr * 1.0))
    start = max(0, (len(samples) - n) // 2)
    x = samples[start:start + n].astype(np.float64)
    x = x - x.mean()
    nfft = 1 << (2 * n - 1).bit_length()
    spectrum = np.fft.rfft(x, nfft)
    corr = np.fft.irfft(np.abs(spectrum) ** 2, nfft)[:n]
    lo = max(1, int(sr / high))
    hi = min(len(corr) - 2, int(sr / low))
    lag = lo + int(np.argmax(corr[lo:hi]))
    a, b, c = corr[lag - 1], corr[lag], corr[lag + 1]
    denom = a - 2.0 * b + c
    if abs(denom) > 1e-12:
        lag = lag + 0.5 * (a - c) / denom
    return float(sr / lag)


def _centroid(samples, sr: int, low: float = 200.0, high: float = 4000.0) -> float:
    # 用功率加权而不是幅度加权：Rubber Band 输出有极低电平的宽带残差，
    # 幅度谱在长 FFT 下会被大量噪声频点抬高，导致“共振峰下移”被测成上移。
    windowed = samples * np.hanning(len(samples))
    power = np.abs(np.fft.rfft(windowed)) ** 2
    freqs = np.fft.rfftfreq(len(samples), 1.0 / sr)
    mask = (freqs >= low) & (freqs <= high)
    return float((power[mask] * freqs[mask]).sum() / max(power[mask].sum(), 1e-12))


# ---------------------------------------------------------------------------
# 测试样本（ffmpeg lavfi / numpy 合成）
# ---------------------------------------------------------------------------
@pytest.fixture(scope="session")
def tone_440(_workspace) -> Path:
    """3 秒 440 Hz 单声道正弦波（16-bit PCM WAV）。"""
    dst = _workspace / "tone_440.wav"
    _run_ffmpeg(["-f", "lavfi", "-i", "sine=frequency=440:sample_rate=44100:duration=3.0",
                 "-ac", "1", "-c:a", "pcm_s16le", str(dst)])
    return dst


@pytest.fixture(scope="session")
def long_tone(_workspace) -> Path:
    """40 秒样本，用于取消测试（保证 ffmpeg 有足够处理时间）。"""
    dst = _workspace / "long_tone.wav"
    _run_ffmpeg(["-f", "lavfi", "-i", "sine=frequency=330:sample_rate=44100:duration=40.0",
                 "-ac", "1", "-c:a", "pcm_s16le", str(dst)])
    return dst


@pytest.fixture(scope="session")
def vowel(_workspace) -> Path:
    """150 Hz 谐波堆叠 + 700/1200/2600 Hz 共振峰，用于共振峰测试。"""
    dst = _workspace / "vowel.wav"
    count = int(SR * 3.0)
    t = np.arange(count) / SR
    f0 = 150.0
    signal = np.zeros(count)
    for harmonic in range(1, 60):
        freq = harmonic * f0
        if freq > 18000.0:
            break
        gain = 1.0
        for center, bandwidth in ((700.0, 130.0), (1200.0, 160.0), (2600.0, 220.0)):
            gain += 2.5 * np.exp(-0.5 * ((freq - center) / bandwidth) ** 2)
        signal += gain * np.sin(2.0 * np.pi * freq * t)
    signal = signal / max(float(np.max(np.abs(signal))), 1e-9) * 0.8
    with wave.open(str(dst), "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(SR)
        handle.writeframes((signal * 32767.0).astype("<i2").tobytes())
    return dst


@pytest.fixture(scope="session")
def video_sample(_workspace) -> Path:
    """1.5 秒 mp4（mpeg4 视频 + aac 音频），验证视频自动取音轨。"""
    dst = _workspace / "clip.mp4"
    _run_ffmpeg(["-f", "lavfi", "-i", "color=c=black:s=320x240:r=15:d=1.5",
                 "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=44100:duration=1.5",
                 "-shortest", "-c:v", "mpeg4", "-c:a", "aac", "-b:a", "96k", str(dst)])
    return dst


# ---------------------------------------------------------------------------
# 格式清单（在收集阶段读取；失败时由 test_list_output_formats 给出可读错误）
# ---------------------------------------------------------------------------
def _load_formats():
    try:
        items = engine.list_output_formats()
    except Exception:  # noqa: BLE001 - 收集阶段不能炸，交给专项测试报错
        return [], {}
    ordered = [item for item in items if isinstance(item, dict) and item.get("key")]
    return ([str(item["key"]) for item in ordered if item["key"] != "same"],
            {str(item["key"]): item for item in ordered})


FORMAT_KEYS, FORMAT_BY_KEY = _load_formats()


# ---------------------------------------------------------------------------
# 引擎基础能力
# ---------------------------------------------------------------------------
def test_engine_error_types():
    assert issubclass(engine.EngineError, Exception)
    assert issubclass(engine.FFmpegNotFound, engine.EngineError)


def test_find_ffmpeg_and_version():
    path = Path(engine.find_ffmpeg())
    assert path.is_file(), "find_ffmpeg() 必须返回真实存在的 ffmpeg 可执行文件"
    assert path.name.lower() == "ffmpeg.exe"
    assert engine.ffmpeg_version().strip(), "ffmpeg_version() 不应为空"


def test_find_rubberband():
    path = engine.find_rubberband()
    assert path, "find_rubberband() 必须找到 tools/rubberband/rubberband-r3.exe"
    assert Path(path).is_file(), path
    assert engine.rubberband_available() is True


def test_probe_audio(tone_440):
    info = engine.probe_audio(str(tone_440))
    assert info.error == "", info.error
    assert info.is_valid
    assert abs(info.duration - 3.0) <= 0.1, info.duration
    assert info.sample_rate == SR, info.sample_rate
    assert info.channels == 1, info.channels
    assert "pcm" in info.codec.lower(), info.codec
    assert info.size == tone_440.stat().st_size
    assert "44.1" in info.sample_rate_text
    assert info.summary()


def test_probe_missing_file_returns_error(_workspace):
    info = engine.probe_audio(str(_workspace / "no_such_file.wav"))
    assert info.error, "不存在的文件应在 AudioInfo.error 中报告，而不是抛异常"
    assert not info.is_valid


def test_probe_video_extracts_audio(video_sample):
    info = engine.probe_audio(str(video_sample))
    assert info.error == "", info.error
    assert abs(info.duration - 1.5) <= 0.3, info.duration
    assert info.channels in (1, 2), info.channels
    assert info.codec, "视频文件也应解析出音频编码"


def test_waveform_peaks(tone_440):
    peaks, duration = engine.waveform_peaks(str(tone_440), buckets=128)
    assert len(peaks) == 128, "波形峰值数量应等于 buckets"
    assert all(0.0 <= float(value) <= 1.0 for value in peaks), "峰值应归一化到 0..1"
    assert max(peaks) > 0.5, "440 Hz 满幅正弦应产生明显峰值"
    assert abs(duration - 3.0) <= 0.15, duration


# ---------------------------------------------------------------------------
# 输出格式
# ---------------------------------------------------------------------------
def test_list_output_formats():
    formats = engine.list_output_formats()
    assert isinstance(formats, list) and formats, "输出格式列表不能为空"
    assert formats[0]["key"] == "same", "第一项必须是 key=same（沿用源格式）"
    keys = [str(item["key"]) for item in formats]
    assert len(keys) == len(set(keys)), "格式 key 不能重复：%s" % keys
    assert {"wav", "mp3", "flac"} <= set(keys), "缺少常用输出格式：%s" % keys
    assert len([key for key in keys if key != "same"]) >= 8, "可用输出格式应不少于 8 种：%s" % keys
    for item in formats:
        assert {"key", "label", "ext", "lossy", "supports_bitdepth", "desc"} <= set(item), item
        assert item["label"] and item["desc"], item
        assert item["lossy"] in (True, False), item
        assert item["supports_bitdepth"] in (True, False), item
        if item["key"] != "same":
            ext = str(item["ext"]).lstrip(".").lower()
            assert ext and "." not in ext, item


@pytest.mark.parametrize("fmt_key", FORMAT_KEYS, ids=FORMAT_KEYS or None)
def test_output_format(fmt_key, tone_440):
    """每种输出格式都真实转码一次，并用 ffmpeg 独立解码验证。"""
    info = engine.probe_audio(str(tone_440))
    assert info.is_valid
    settings = ProcessSettings(out_format=fmt_key)
    settings.out_dir = str(TMP / "formats" / fmt_key)
    settings.filename_pattern = "{name}_" + fmt_key
    dst = engine.make_output_path(str(tone_440), settings, index=1)
    Path(dst).parent.mkdir(parents=True, exist_ok=True)

    result = engine.process_file(str(tone_440), dst, settings, info=info)
    assert result.get("ok") is True, "格式 %s 处理失败：%r" % (fmt_key, result)
    out_path = Path(result["output"])
    assert out_path.is_file() and out_path.stat().st_size > 512, "%s 输出文件为空" % fmt_key
    expected_ext = "." + str(FORMAT_BY_KEY[fmt_key]["ext"]).lstrip(".").lower()
    assert out_path.suffix.lower() == expected_ext, out_path
    assert result["size"] == out_path.stat().st_size
    _assert_decodable(out_path)

    out_info = engine.probe_audio(str(out_path))
    assert out_info.error == "", "%s 输出无法 probe：%s" % (fmt_key, out_info.error)
    expected = settings.output_duration(info.duration)
    assert abs(out_info.duration - expected) <= max(0.3, expected * 0.08), (
        "%s 输出时长异常：%.2fs（期望约 %.2fs）" % (fmt_key, out_info.duration, expected))
    assert abs(float(result["duration"]) - expected) <= max(0.35, expected * 0.1), result


def test_output_same_keeps_source_container(tone_440):
    settings = ProcessSettings(out_format="same", out_dir=str(TMP / "same"))
    info = engine.probe_audio(str(tone_440))
    dst = engine.make_output_path(str(tone_440), settings, index=1)
    result = engine.process_file(str(tone_440), dst, settings, info=info)
    assert result.get("ok") is True, result
    assert Path(result["output"]).suffix.lower() == ".wav"


# ---------------------------------------------------------------------------
# 变调 / 变速 / 共振峰
# ---------------------------------------------------------------------------
def test_pitch_octave_up(tone_440):
    settings = ProcessSettings(pitch=12.0)
    settings.out_dir = str(TMP / "pitch")
    info = engine.probe_audio(str(tone_440))
    dst = engine.make_output_path(str(tone_440), settings, index=1)
    Path(dst).parent.mkdir(parents=True, exist_ok=True)

    result = engine.process_file(str(tone_440), dst, settings, info=info)
    assert result.get("ok") is True, result
    samples, sr = _decode(result["output"])
    freq = _dominant_freq(samples, sr)
    assert abs(freq - 880.0) / 880.0 <= 0.04, "音高 +12 半音应约 880 Hz，实测 %.1f Hz" % freq
    assert abs(len(samples) / sr - 3.0) <= 0.25, "变调不应改变时长"


def test_tempo_double_halves_duration(tone_440):
    settings = ProcessSettings(tempo=2.0)
    settings.out_dir = str(TMP / "tempo")
    info = engine.probe_audio(str(tone_440))
    dst = engine.make_output_path(str(tone_440), settings, index=1)
    Path(dst).parent.mkdir(parents=True, exist_ok=True)

    result = engine.process_file(str(tone_440), dst, settings, info=info)
    assert result.get("ok") is True, result
    out_info = engine.probe_audio(result["output"])
    assert out_info.error == ""
    assert abs(out_info.duration - 1.5) <= 0.15, "tempo=2 应把 3 秒变 1.5 秒，实测 %.2fs" % out_info.duration
    assert abs(float(result["duration"]) - 1.5) <= 0.2, result
    samples, sr = _decode(result["output"])
    assert abs(_dominant_freq(samples, sr) - 440.0) / 440.0 <= 0.04, "变速不应改变音高"


def test_reverse_flips_ramp():
    """倒放：3 秒线性渐强应变成渐弱（前 0.5 秒明显大于后 0.5 秒）。"""
    source = TMP / "ramp_reverse.wav"
    _run_ffmpeg(["-f", "lavfi", "-i",
                 "aevalsrc=0.5*t/3:d=3:s=44100", "-ac", "1",
                 "-c:a", "pcm_s16le", str(source)])
    settings = ProcessSettings(reverse=True, out_format="wav")
    settings.out_dir = str(TMP / "reverse")
    info = engine.probe_audio(str(source))
    assert info.is_valid
    dst = engine.make_output_path(str(source), settings, index=1)
    Path(dst).parent.mkdir(parents=True, exist_ok=True)

    result = engine.process_file(str(source), dst, settings, info=info)
    assert result.get("ok") is True, result
    samples, sr = _decode(result["output"])
    head = samples[:int(sr * 0.5)]
    tail = samples[-int(sr * 0.5):]
    head_level = float(np.abs(head).mean())
    tail_level = float(np.abs(tail).mean())
    assert head_level > tail_level * 1.8, (
        "倒放后应由强变弱，实测前 %.4f / 后 %.4f" % (head_level, tail_level))


def test_formant_shift_raises_centroid(vowel):
    source_samples, sr = _decode(vowel)
    before = _centroid(source_samples, sr)

    settings = ProcessSettings(formant=12.0)
    settings.out_dir = str(TMP / "formant")
    info = engine.probe_audio(str(vowel))
    dst = engine.make_output_path(str(vowel), settings, index=1)
    Path(dst).parent.mkdir(parents=True, exist_ok=True)

    result = engine.process_file(str(vowel), dst, settings, info=info)
    assert result.get("ok") is True, result
    out_samples, out_sr = _decode(result["output"])
    after = _centroid(out_samples, out_sr)
    assert after > before * 1.10, "共振峰 +12 应使频谱重心明显上升：%.0f -> %.0f Hz" % (before, after)
    assert abs(len(out_samples) / out_sr - 3.0) <= 0.3, "共振峰调节不应改变时长"


def test_formant_shift_lowers_centroid(vowel):
    source_samples, sr = _decode(vowel)
    before = _centroid(source_samples, sr)

    settings = ProcessSettings(formant=-12.0)
    settings.out_dir = str(TMP / "formant_down")
    info = engine.probe_audio(str(vowel))
    dst = engine.make_output_path(str(vowel), settings, index=1)
    Path(dst).parent.mkdir(parents=True, exist_ok=True)

    result = engine.process_file(str(vowel), dst, settings, info=info)
    assert result.get("ok") is True, result
    out_samples, out_sr = _decode(result["output"])
    after = _centroid(out_samples, out_sr)
    assert after < before * 0.90, "共振峰 -12 应使频谱重心明显下降：%.0f -> %.0f Hz" % (before, after)
    assert abs(len(out_samples) / out_sr - 3.0) <= 0.3, "共振峰调节不应改变时长"


def test_formant_with_pitch_and_tempo(vowel):
    """共振峰、音高、速度同时变化时三者必须互不干扰。"""
    source_samples, sr = _decode(vowel)
    before = _centroid(source_samples, sr)

    settings = ProcessSettings(pitch=5.0, formant=7.0, tempo=1.5, limiter=False)
    settings.out_dir = str(TMP / "formant_combo")
    info = engine.probe_audio(str(vowel))
    dst = engine.make_output_path(str(vowel), settings, index=1)
    Path(dst).parent.mkdir(parents=True, exist_ok=True)

    result = engine.process_file(str(vowel), dst, settings, info=info)
    assert result.get("ok") is True, result
    out_samples, out_sr = _decode(result["output"])
    # 源 f0=150Hz，+5 半音 ≈ 200.5Hz；时长 3.0/1.5 = 2.0s。
    freq = _fundamental(out_samples, out_sr)
    assert abs(freq - 200.5) / 200.5 <= 0.05, "音高 +5 应约 200.5Hz，实测 %.1f Hz" % freq
    assert abs(len(out_samples) / out_sr - 2.0) <= 0.2, "时长应为 2.0s"
    after = _centroid(out_samples, out_sr)
    assert after > before * 1.10, "共振峰 +7 应使频谱重心上升：%.0f -> %.0f Hz" % (before, after)


# ---------------------------------------------------------------------------
# 取消 / 错误处理
# ---------------------------------------------------------------------------
def test_cancel_stops_processing(long_tone):
    """处理中触发 cancel_event：应返回 cancelled、不留半成品。"""
    settings = ProcessSettings(tempo=4.0, quality="quality")
    settings.out_dir = str(TMP / "cancel")
    dst = TMP / "cancel" / "cancelled.wav"
    dst.parent.mkdir(parents=True, exist_ok=True)

    cancel_event = threading.Event()
    timer = threading.Timer(0.3, cancel_event.set)
    timer.start()
    try:
        result = engine.process_file(str(long_tone), str(dst), settings, cancel_event=cancel_event)
    finally:
        timer.cancel()

    assert isinstance(result, dict), result
    assert result.get("ok") is False, result
    assert result.get("cancelled") is True, result
    assert not dst.exists() or dst.stat().st_size == 0, "取消后不应残留半成品输出"


def test_bad_input_raises_engine_error(_workspace):
    bad = _workspace / "bad_audio.wav"
    bad.write_bytes(b"RIFF....not really audio data")
    dst = _workspace / "bad_audio_out.wav"
    with pytest.raises(engine.EngineError):
        engine.process_file(str(bad), str(dst), ProcessSettings())


# ---------------------------------------------------------------------------
# 输出路径
# ---------------------------------------------------------------------------
def test_make_output_path_pattern_and_extension(tone_440):
    settings = ProcessSettings(
        out_format="mp3",
        filename_pattern="{name}_{index}_{pitch}_{tempo}_声匠",
        pitch=3.0,
        tempo=1.25,
    )
    path = Path(engine.make_output_path(str(tone_440), settings, index=2))
    assert path.suffix.lower() == ".mp3"
    assert path.parent == tone_440.parent, "未指定 out_dir 时应输出到源文件目录"
    assert path.stem.startswith("tone_440_2_"), path.stem
    assert "_声匠" in path.stem, path.stem


def test_make_output_path_creates_dir_and_avoids_overwrite(tone_440):
    out_dir = TMP / "nested" / "deeper"
    settings = ProcessSettings(out_format="wav", out_dir=str(out_dir))
    first = Path(engine.make_output_path(str(tone_440), settings, index=1))
    assert out_dir.is_dir(), "make_output_path 应自动创建输出目录"
    assert first.parent == out_dir
    assert not first.exists()

    first.write_bytes(b"dummy")
    second = Path(engine.make_output_path(str(tone_440), settings, index=1))
    assert second != first, "同名文件已存在时必须换一个名字"
    assert not second.exists()
    assert "(1)" in second.name, "重名应按约定追加 (1)：%s" % second.name


def test_make_output_path_illegal_chars(tone_440):
    """文件名模板里的 Windows 非法字符必须被替换成 _，且不能变成子目录。"""
    settings = ProcessSettings(
        out_format="wav",
        out_dir=str(TMP / "illegal"),
        filename_pattern="{name}<>:" + '"' + "|?*",
    )
    path = Path(engine.make_output_path(str(tone_440), settings, index=1))
    assert path.suffix.lower() == ".wav"
    assert path.parent == TMP / "illegal", "非法字符替换后不应跑到子目录：%s" % path
    for char in '<>:"/\\|?*':
        assert char not in path.name, "文件名模板中的非法字符应被替换：%s" % path.name


# ---------------------------------------------------------------------------
# 预览
# ---------------------------------------------------------------------------
def test_render_preview(tone_440):
    settings = ProcessSettings(pitch=3.0, formant=1.0)
    dst = TMP / "preview" / "preview.wav"
    dst.parent.mkdir(parents=True, exist_ok=True)
    progress = []

    def on_progress(percent, label):
        progress.append((percent, label))

    result = engine.render_preview(str(tone_440), str(dst), settings, seconds=1.5, on_progress=on_progress)
    assert result.get("ok") is True, result
    assert dst.is_file() and dst.stat().st_size > 1024
    _assert_decodable(dst)

    out_info = engine.probe_audio(str(dst))
    assert out_info.error == ""
    assert abs(out_info.duration - 1.5) <= 0.3, "预览应按 seconds 截断：%.2fs" % out_info.duration
    assert progress, "render_preview 应至少回调一次进度"
    assert all(-1 <= percent <= 100 for percent, _ in progress), progress

    # seconds 超过源时长时，预览长度不应超过源文件
    result_long = engine.render_preview(str(tone_440), str(dst), settings, seconds=60.0)
    assert result_long.get("ok") is True, result_long
    long_info = engine.probe_audio(str(dst))
    assert 2.5 <= long_info.duration <= 3.5, long_info.duration
