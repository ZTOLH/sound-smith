"""声匠 SoundSmith —— 无界面自检（--selftest 使用）。

只用标准库，验证打包后的 ffmpeg 是否可用，以及引擎的关键链路：
探测 / 波形 / 变调 / 变速 / 多格式输出 / 预览 / 取消。
"""
from __future__ import annotations

import array
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import wave
from pathlib import Path
from typing import Any, Dict, List, Optional

from .models import AudioInfo, ProcessSettings, format_duration

TOL = 0.12


def _run(cmd: List[str], timeout: float = 120) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        timeout=timeout, creationflags=0x08000000,
    )


def _make_tone(ffmpeg: str, path: Path, seconds: float = 2.0,
               frequency: int = 440) -> None:
    cmd = [
        ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
        "-f", "lavfi", "-i",
        f"sine=frequency={frequency}:sample_rate=44100:duration={seconds}",
        "-ac", "2", "-c:a", "pcm_s16le", str(path),
    ]
    proc = _run(cmd)
    if proc.returncode != 0 or not path.exists():
        raise RuntimeError("生成测试音频失败：" + proc.stderr.decode("utf-8", "replace")[-400:])


def _make_vowel(path: Path, seconds: float = 1.6,
                f0: float = 150.0, sr: int = 44100) -> None:
    """纯标准库合成带 700/1200/2600Hz 共振峰的元音，用于验证频谱移动。"""
    count = int(sr * seconds)
    values: List[float] = []
    top = 0.0
    for index in range(count):
        t = index / float(sr)
        value = 0.0
        for harmonic in range(1, 45):
            freq = harmonic * f0
            if freq > 8000.0:
                break
            gain = 0.8
            for center, bandwidth in ((700.0, 130.0), (1200.0, 160.0), (2600.0, 220.0)):
                gain += 2.5 * math.exp(-0.5 * ((freq - center) / bandwidth) ** 2)
            value += gain * math.sin(2.0 * math.pi * freq * t)
        values.append(value)
        if abs(value) > top:
            top = abs(value)
    scale = 32767.0 * 0.8 / top if top else 1.0
    samples = array.array("h", (int(max(-32767.0, min(32767.0, v * scale))) for v in values))
    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(sr)
        handle.writeframes(samples.tobytes())


def _spectral_centroid(info: Dict[str, Any],
                       low: float = 200.0, high: float = 4000.0) -> float:
    """用 Goertzel 在 200–4000Hz 上估算频谱重心（纯标准库）。"""
    mono = info["mono"]
    sr = info["sr"]
    if not mono or sr <= 0:
        return 0.0
    span = min(8192, len(mono))
    start = max(0, (len(mono) - span) // 2)
    frame = mono[start:start + span]
    freqs: List[float] = []
    freq = low
    while freq <= high:
        freqs.append(freq)
        freq += 50.0
    total = 0.0
    weighted = 0.0
    n = len(frame)
    for freq in freqs:
        omega = 2.0 * math.pi * freq / sr
        coeff = 2.0 * math.cos(omega)
        s1 = 0.0
        s2 = 0.0
        for index, raw in enumerate(frame):
            window = 0.5 - 0.5 * math.cos(2.0 * math.pi * index / max(1, n - 1))
            s0 = coeff * s1 - s2 + raw * window
            s2 = s1
            s1 = s0
        power = max(0.0, s1 * s1 + s2 * s2 - coeff * s1 * s2)
        total += power
        weighted += power * freq
    return weighted / total if total > 1e-9 else 0.0


def _wav_info(path: Path) -> Dict[str, Any]:
    with wave.open(str(path), "rb") as f:
        sr = f.getframerate()
        ch = f.getnchannels()
        width = f.getsampwidth()
        frames = f.getnframes()
        raw = f.readframes(frames)
    if width == 2:
        dtype = "h"
        scale = 32768.0
    elif width == 4:
        dtype = "i"
        scale = 2147483648.0
    else:
        raise RuntimeError(f"不支持的自检位深：{width * 8} bit")
    samples = array.array(dtype)
    samples.frombytes(raw[: len(raw) - (len(raw) % (width * ch))])
    if ch > 1:
        mono = [sum(samples[i:i + ch]) / ch for i in range(0, len(samples), ch)]
    else:
        mono = list(samples)
    duration = frames / float(sr) if sr else 0.0
    return {"sr": sr, "ch": ch, "frames": frames, "duration": duration,
            "mono": mono, "scale": scale}


def _zero_cross_freq(info: Dict[str, Any]) -> float:
    mono = info["mono"]
    if not mono or info["duration"] <= 0:
        return 0.0
    crossings = 0
    prev = mono[0] >= 0
    for value in mono[1:]:
        cur = value >= 0
        if cur != prev:
            crossings += 1
            prev = cur
    return crossings / 2.0 / info["duration"]


def _rms(info: Dict[str, Any]) -> float:
    mono = info["mono"]
    if not mono:
        return 0.0
    return math.sqrt(sum((v / info["scale"]) ** 2 for v in mono) / len(mono))


def run_selftest(report_path: Optional[str] = None,
                 keep_temp: bool = False) -> Dict[str, Any]:
    from . import engine  # 延迟导入，便于给出清晰错误

    started = time.time()
    temp_root = Path(tempfile.mkdtemp(prefix="soundsmith_selftest_"))
    checks: List[Dict[str, Any]] = []
    report: Dict[str, Any] = {
        "app": "SoundSmith", "version": "1.0.0", "frozen": bool(getattr(sys, "frozen", False)),
        "python": sys.version.split()[0], "temp": str(temp_root),
        "checks": checks, "ok": False, "errors": [],
    }

    def check(name: str, func) -> Any:
        try:
            detail = func()
            checks.append({"name": name, "ok": True, "detail": detail})
            return detail
        except Exception as exc:  # noqa: BLE001
            checks.append({"name": name, "ok": False, "detail": f"{type(exc).__name__}: {exc}"})
            report["errors"].append(f"{name}: {type(exc).__name__}: {exc}")
            return None

    try:
        ffmpeg = str(engine.find_ffmpeg())
        report["ffmpeg"] = ffmpeg
        report["ffmpeg_version"] = engine.ffmpeg_version()
        report["rubberband"] = engine.find_rubberband() or ""
        tone = temp_root / "tone.wav"
        _make_tone(ffmpeg, tone, 2.0)

        check("ffmpeg 可用", lambda: report["ffmpeg_version"])

        def rubberband_check():
            path = engine.find_rubberband()
            assert path, "未找到 Rubber Band R3（tools\\rubberband\\rubberband-r3.exe）"
            return path
        check("Rubber Band R3", rubberband_check)

        info = None
        def probe():
            nonlocal info
            info = engine.probe_audio(str(tone))
            assert info.error == "", f"探测失败：{info.error}"
            assert abs(info.duration - 2.0) < TOL, f"时长异常：{info.duration}"
            assert info.sample_rate == 44100, f"采样率异常：{info.sample_rate}"
            assert info.channels == 2, f"声道异常：{info.channels}"
            return f"{info.duration_text} / {info.sample_rate_text} / {info.channel_text}"
        check("探测音频", probe)

        def peaks():
            values, duration = engine.waveform_peaks(str(tone), buckets=64)
            assert len(values) == 64, f"波形桶数 {len(values)}"
            assert abs(duration - 2.0) < TOL, f"波形时长 {duration}"
            assert max(values) > 0.2, "波形幅度过小"
            return f"{len(values)} 桶, max={max(values):.2f}, duration={duration:.2f}s"
        check("波形峰值", peaks)

        def pitch():
            out = temp_root / "pitch.wav"
            st = ProcessSettings(pitch=12.0, limiter=False)
            st.sanitize()
            res = engine.process_file(str(tone), str(out), st, info, None, None)
            assert res.get("ok"), f"处理失败：{res}"
            wi = _wav_info(out)
            freq = _zero_cross_freq(wi)
            assert abs(freq - 880) < 25, f"实测 {freq:.1f} Hz，期望约 880 Hz"
            return f"{freq:.1f} Hz (期望 880)"
        check("音高 +12 半音", pitch)

        def tempo():
            out = temp_root / "tempo.wav"
            st = ProcessSettings(tempo=1.5, limiter=False)
            st.sanitize()
            res = engine.process_file(str(tone), str(out), st, info, None, None)
            assert res.get("ok"), f"处理失败：{res}"
            dur = _wav_info(out)["duration"]
            assert abs(dur - 2.0 / 1.5) < TOL, f"时长 {dur:.2f}s，期望 {2.0/1.5:.2f}s"
            return f"{dur:.2f}s (期望 {2.0/1.5:.2f}s)"
        check("速度 1.5x", tempo)

        def formant():
            vowel = temp_root / "vowel.wav"
            _make_vowel(vowel, seconds=1.6)
            base = _spectral_centroid(_wav_info(vowel))
            details = []
            for semitones in (12.0, -12.0):
                out = temp_root / ("formant_%+.0f.wav" % semitones)
                st = ProcessSettings(formant=semitones, limiter=False)
                st.sanitize()
                res = engine.process_file(str(vowel), str(out), st, None, None, None)
                assert res.get("ok"), f"处理失败：{res}"
                wi = _wav_info(out)
                assert abs(wi["duration"] - 1.6) < TOL, f"共振峰调节改变了时长：{wi['duration']:.2f}s"
                moved = _spectral_centroid(wi)
                if semitones > 0:
                    assert moved > base * 1.10, \
                        f"共振峰 +12 未抬高频谱：{base:.0f} -> {moved:.0f}Hz"
                else:
                    assert moved < base * 0.90, \
                        f"共振峰 -12 未压低频谱：{base:.0f} -> {moved:.0f}Hz"
                details.append(f"{semitones:+.0f}: {base:.0f}->{moved:.0f}Hz")
            return "；".join(details)
        check("独立共振峰", formant)

        def preview():
            out = temp_root / "preview.wav"
            st = ProcessSettings(pitch=2.0, formant=1.0, echo=0.2, normalize=True)
            st.sanitize()
            res = engine.render_preview(str(tone), str(out), st, info, seconds=1.2)
            assert res.get("ok"), f"预览失败：{res}"
            wi = _wav_info(out)
            assert 0.8 < wi["duration"] < 1.8, f"预览时长 {wi['duration']:.2f}s"
            assert wi["sr"] == 44100 and wi["ch"] == 2, "预览应为 44.1k 立体声"
            return f"{wi['duration']:.2f}s / {wi['sr']} Hz / {wi['ch']} ch"
        check("20 秒试听渲染", preview)

        def formats():
            done = []
            for key in ("mp3", "flac", "ogg", "m4a", "opus"):
                st = ProcessSettings(out_format=key, bitrate=128, limiter=False)
                st.sanitize()
                dst = temp_root / f"out_{key}.{key}"
                res = engine.process_file(str(tone), str(dst), st, info, None, None)
                assert res.get("ok"), f"{key} 失败：{res}"
                assert dst.exists() and dst.stat().st_size > 512, f"{key} 输出过小"
                got = engine.probe_audio(str(dst))
                assert not got.error, f"{key} 无法探测：{got.error}"
                assert got.duration > 0.5, f"{key} 时长异常"
                done.append(key)
            return ", ".join(done)
        check("多格式输出", formats)

        def cancel():
            long_tone = temp_root / "long.wav"
            # 30 秒纯复制只需 0.1s，取消来不及生效；用 120 秒 + 重共振峰链路，
            # 确保 ffmpeg 在 0.6s 时仍在工作（实测约 3s+）。
            _make_tone(ffmpeg, long_tone, 120.0)
            long_info = engine.probe_audio(str(long_tone))
            out = temp_root / "cancelled.wav"
            ev = threading.Event()
            box: Dict[str, Any] = {}

            def work():
                try:
                    st = ProcessSettings(formant=12.0, limiter=False)
                    st.sanitize()
                    box["res"] = engine.process_file(
                        str(long_tone), str(out), st, long_info, None, ev)
                except Exception as exc:  # noqa: BLE001
                    box["error"] = exc

            thread = threading.Thread(target=work, daemon=True)
            thread.start()
            time.sleep(0.6)
            ev.set()
            thread.join(timeout=20)
            assert not thread.is_alive(), "取消后线程仍在运行"
            assert "error" not in box, f"取消失败：{box['error']}"
            assert box.get("res", {}).get("cancelled") is True, f"未返回 cancelled：{box.get('res')}"
            assert not out.exists(), "取消后半成品未清理"
            return "0.6s 内取消成功，半成品已清理"
        check("取消处理", cancel)

        def output_path():
            st = ProcessSettings(out_format="mp3", out_dir=str(temp_root))
            st.sanitize()
            p1 = Path(engine.make_output_path(str(tone), st))
            p1.write_bytes(b"x")
            p2 = Path(engine.make_output_path(str(tone), st))
            assert p1 != p2, "重名未避让"
            assert p2.suffix.lower() == ".mp3", f"扩展名异常：{p2.suffix}"
            return p2.name
        check("输出命名", output_path)

    except Exception as exc:  # noqa: BLE001
        report["errors"].append(f"致命错误：{type(exc).__name__}: {exc}")
    finally:
        report["ok"] = bool(checks) and all(c["ok"] for c in checks) and not report["errors"]
        report["elapsed"] = round(time.time() - started, 2)
        if not keep_temp:
            shutil.rmtree(temp_root, ignore_errors=True)
            report.pop("temp", None)
        if report_path:
            try:
                Path(report_path).write_text(
                    json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
            except Exception as exc:  # noqa: BLE001
                report["errors"].append(f"写入报告失败：{exc}")
                report["ok"] = False
        return report
