"""声匠 SoundSmith —— 端到端验收脚本（lead 使用，开发/发布均可运行）。

覆盖：所有输入容器的探测与转码、所有输出格式、变调/变速/共振峰/均衡/空间/
动态/裁剪/淡入淡出/声道与位深转换、20 秒试听、输出命名避让。

用法：python qa/acceptance.py [--quick]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audio import engine  # noqa: E402
from audio.models import ProcessSettings  # noqa: E402

INPUT_EXT = ["wav", "mp3", "flac", "ogg", "opus", "m4a", "aac", "ac3",
             "wma", "aiff", "wv", "tta", "caf", "au"]
OUTPUT_EXT = ["wav", "mp3", "flac", "ogg", "opus", "m4a", "aac", "ac3",
              "wma", "aiff", "wv", "tta", "caf", "au", "mka", "mp2", "webm",
              "mp4", "m4b", "m4r", "oga", "w64", "alac", "amr"]
FAILS = []
CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append({"name": name, "ok": bool(ok), "detail": str(detail)})
    if not ok:
        FAILS.append(f"{name}: {detail}")
    print(("  [PASS] " if ok else "  [FAIL] ") + name + (("  " + str(detail)) if detail else ""))


def run(cmd, timeout=180):
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          timeout=timeout, creationflags=0x08000000)


def make_source(path: Path, seconds=3.0):
    # 440Hz + 660Hz 混合，带轻微立体声差异，便于检查声道
    cmd = [engine.find_ffmpeg(), "-hide_banner", "-loglevel", "error", "-y",
           "-f", "lavfi", "-i", f"sine=frequency=440:sample_rate=44100:duration={seconds}",
           "-f", "lavfi", "-i", f"sine=frequency=660:sample_rate=44100:duration={seconds}",
           "-filter_complex",
           "[0:a][1:a]amix=inputs=2:normalize=0,volume=0.5[a];"
           "[a]pan=stereo|c0=c0|c1=c0,aecho=0.8:0.7:12:0.15[out]",
           "-map", "[out]", "-ac", "2", "-c:a", "pcm_s16le", str(path)]
    proc = run(cmd)
    assert proc.returncode == 0 and path.exists(), proc.stderr.decode("utf-8", "replace")[-500:]
    return path


def make_inputs(src_wav: Path, tmp: Path):
    results = {"wav": src_wav}
    for ext in INPUT_EXT:
        if ext == "wav":
            continue
        dst = tmp / f"in_{ext}.{ext}"
        args = ["-vn"]
        if ext == "amr":
            args += ["-ar", "8000", "-ac", "1", "-c:a", "libopencore_amrnb", "-b:a", "12.2k"]
        elif ext in ("mp3", "aac", "m4a", "ac3", "wma"):
            args += ["-c:a", {"mp3": "libmp3lame", "aac": "aac", "m4a": "aac",
                              "ac3": "ac3", "wma": "wmav2"}[ext], "-b:a", "160k"]
        elif ext == "opus":
            args += ["-c:a", "libopus", "-b:a", "96k"]
        elif ext == "ogg":
            args += ["-c:a", "libvorbis", "-q:a", "5"]
        elif ext == "flac":
            args += ["-c:a", "flac"]
        elif ext == "wv":
            args += ["-c:a", "wavpack"]
        elif ext == "tta":
            args += ["-c:a", "tta"]
        elif ext == "aiff":
            args += ["-c:a", "pcm_s16be"]
        elif ext == "caf":
            args += ["-c:a", "pcm_s16le"]
        elif ext == "au":
            args += ["-c:a", "pcm_s16be"]
        proc = run([engine.find_ffmpeg(), "-hide_banner", "-loglevel", "error", "-y",
                    "-i", str(src_wav), *args, str(dst)])
        if proc.returncode != 0:
            check(f"生成输入 {ext}", False, proc.stderr.decode("utf-8", "replace")[-300:])
            continue
        results[ext] = dst
    return results


def test_probe(inputs):
    print("\n[1] 输入探测")
    infos = {}
    for ext, path in inputs.items():
        try:
            info = engine.probe_audio(str(path))
            ok = info.error == "" and info.duration > 0.5 and info.sample_rate > 0
            check(f"探测 {ext}", ok, f"{info.duration_text} {info.sample_rate_text} {info.channel_text} {info.format_text}")
            infos[ext] = info
        except Exception as exc:  # noqa: BLE001
            check(f"探测 {ext}", False, f"{type(exc).__name__}: {exc}")
    return infos


def test_inputs_to_wav(inputs, infos, tmp):
    print("\n[2] 各输入容器 → wav")
    settings = ProcessSettings(out_format="wav", pitch=3.0, tempo=1.08,
                               formant=1.8, eq_low=-2, eq_mid=1.5, eq_high=1,
                               width=1.2, normalize=True, limiter=True,
                               fade_in=0.1, fade_out=0.2)
    settings.sanitize()
    for ext, path in inputs.items():
        info = infos.get(ext)
        if info is None:
            continue
        dst = tmp / f"conv_{ext}.wav"
        try:
            started = time.time()
            res = engine.process_file(str(path), str(dst), settings, info, None, None)
            got = engine.probe_audio(str(dst)) if dst.exists() else None
            ok = bool(res.get("ok")) and dst.exists() and got and got.duration > 0.5
            check(f"{ext} → wav", ok, f"{time.time()-started:.1f}s {res.get('error','')} {got.duration_text if got else ''}")
        except Exception as exc:  # noqa: BLE001
            check(f"{ext} → wav", False, f"{type(exc).__name__}: {exc}")


def test_outputs(src, info, tmp):
    print("\n[3] 输出格式矩阵")
    for ext in OUTPUT_EXT:
        dst = tmp / f"out.{ext}"
        st = ProcessSettings(out_format=ext, bitrate=160)
        st.sanitize()
        try:
            res = engine.process_file(str(src), str(dst), st, info, None, None)
            got = engine.probe_audio(str(dst)) if dst.exists() else None
            ok = bool(res.get("ok")) and dst.exists() and dst.stat().st_size > 400 and got and not got.error
            check(f"输出 {ext}", ok, f"{dst.stat().st_size if dst.exists() else 0}B {got.format_text if got else ''} {res.get('error','')}")
        except Exception as exc:  # noqa: BLE001
            check(f"输出 {ext}", False, f"{type(exc).__name__}: {exc}")


def test_settings(src, info, tmp):
    print("\n[4] 参数矩阵")
    cases = [
        ("升 12 半音", ProcessSettings(pitch=12, normalize=True)),
        ("降 12 半音", ProcessSettings(pitch=-12, normalize=True)),
        ("0.5 倍速", ProcessSettings(tempo=0.5)),
        ("2.0 倍速", ProcessSettings(tempo=2.0)),
        ("共振峰 0.6（更低沉）", ProcessSettings(formant=0.6)),
        ("共振峰 1.6（更卡通）", ProcessSettings(formant=1.6)),
        ("音高 +7 / 速度 1.15 / 共振峰 1.3", ProcessSettings(pitch=7, tempo=1.15, formant=1.3)),
        ("三段均衡 + 高通 + 低通", ProcessSettings(eq_low=4, eq_mid=-3, eq_high=3, highpass=90, lowpass=12000)),
        ("动态/限幅/增益", ProcessSettings(compressor=True, normalize=True, limiter=True, gain=3)),
        ("空间三件套", ProcessSettings(echo=0.35, chorus=0.5, width=1.6)),
        ("倒放", ProcessSettings(reverse=True)),
        ("24bit / 48k / 单声道", ProcessSettings(bit_depth=24, sample_rate="48000", channels=1)),
        ("裁剪 + 淡入淡出", ProcessSettings(trim_start=0.4, trim_end=2.2, fade_in=0.3, fade_out=0.3)),
        ("高质量模式", ProcessSettings(quality="quality", pitch=2, tempo=1.2)),
    ]
    for name, st in cases:
        st.sanitize()
        dst = tmp / ("case_" + str(abs(hash(name)) % 10**8) + ".wav")
        try:
            res = engine.process_file(str(src), str(dst), st, info, None, None)
            got = engine.probe_audio(str(dst)) if dst.exists() else None
            ok = bool(res.get("ok")) and dst.exists() and got and got.duration > 0.2
            check(name, ok, f"{got.duration_text if got else ''} {res.get('error','')}")
        except Exception as exc:  # noqa: BLE001
            check(name, False, f"{type(exc).__name__}: {exc}")


def test_preview(src, info, tmp):
    print("\n[5] 试听渲染")
    st = ProcessSettings(pitch=4, tempo=1.1, formant=1.4, eq_mid=2,
                         echo=0.2, chorus=0.3, normalize=True)
    st.sanitize()
    dst = tmp / "preview.wav"
    try:
        started = time.time()
        res = engine.render_preview(str(src), str(dst), st, info, seconds=1.5)
        got = engine.probe_audio(str(dst)) if dst.exists() else None
        ok = bool(res.get("ok")) and dst.exists() and got and 1.0 <= got.duration <= 2.5
        check("1.5 秒预览（截断）", ok, f"{time.time()-started:.2f}s 产出 {got.duration_text if got else '?'}")
    except Exception as exc:  # noqa: BLE001
        check("5 秒预览", False, f"{type(exc).__name__}: {exc}")


def test_naming(src, info, tmp):
    print("\n[6] 输出命名")
    try:
        st = ProcessSettings(out_format="mp3", out_dir=str(tmp), filename_pattern="{name}_processed")
        st.sanitize()
        a = Path(engine.make_output_path(str(src), st))
        b = Path(engine.make_output_path(str(src), st))
        c = Path(engine.make_output_path(str(src), st))
        check("重名自动避让", len({a, b, c}) == 3, f"{a.name} / {b.name} / {c.name}")
        check("扩展名正确", a.suffix == ".mp3" and b.suffix == ".mp3", str(a.suffix))
    except Exception as exc:  # noqa: BLE001
        check("输出命名", False, f"{type(exc).__name__}: {exc}")

    formats = engine.list_output_formats()
    check("输出格式清单 >= 12", len(formats) >= 12, f"{len(formats)} 项")

    peaks, duration = engine.waveform_peaks(str(src), buckets=96)
    check("波形 96 桶", len(peaks) == 96 and max(peaks) > 0.1,
          f"{len(peaks)} 桶 max={max(peaks):.2f} dur={duration:.2f}s")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="只跑核心项")
    args = parser.parse_args()
    started = time.time()
    print("=" * 70)
    print("声匠 SoundSmith 端到端验收")
    print("=" * 70)
    tmp = Path(tempfile.mkdtemp(prefix="soundsmith_accept_"))
    try:
        print(f"临时目录：{tmp}")
        version = engine.ffmpeg_version()
        check("ffmpeg 可用", bool(version), version)
        src = make_source(tmp / "source.wav", 3.0)
        inputs = make_inputs(src, tmp)
        info = engine.probe_audio(str(src))
        check("源文件探测", info.error == "", info.error or info.duration_text)

        if not args.quick:
            infos = test_probe(inputs)
            test_inputs_to_wav(inputs, infos, tmp)
        test_outputs(src, info, tmp)
        test_settings(src, info, tmp)
        test_preview(src, info, tmp)
        test_naming(src, info, tmp)
    except Exception as exc:  # noqa: BLE001
        traceback.print_exc()
        check("验收脚本自身", False, f"{type(exc).__name__}: {exc}")
    finally:
        elapsed = time.time() - started
        print("\n" + "=" * 70)
        print(f"通过 {sum(1 for c in CHECKS if c['ok'])}/{len(CHECKS)}，耗时 {elapsed:.1f}s")
        if FAILS:
            print("失败项：")
            for item in FAILS:
                print("  -", item)
        print("=" * 70)
        (tmp / "report.json").write_text(
            json.dumps({"checks": CHECKS, "fails": FAILS, "elapsed": elapsed},
                       ensure_ascii=False, indent=2), encoding="utf-8")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
