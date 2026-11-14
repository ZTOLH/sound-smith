"""声匠 SoundSmith —— 打包产物验收（lead / release 共用）。

用法：python qa/verify_exe.py [--exe dist/SoundSmith.exe] [--skip-smoke]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_EXE = ROOT / "dist" / "SoundSmith.exe"
FAILS = []


def check(name, ok, detail=""):
    print(("  [PASS] " if ok else "  [FAIL] ") + name + (("  " + str(detail)) if detail else ""))
    if not ok:
        FAILS.append(f"{name}: {detail}")


def run_exe(exe: Path, args, timeout=600):
    started = time.time()
    proc = subprocess.run([str(exe), *args], stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, timeout=timeout,
                          creationflags=0x08000000)
    return proc, time.time() - started


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--exe", default=str(DEFAULT_EXE))
    parser.add_argument("--skip-smoke", action="store_true")
    parser.add_argument("--skip-selftest", action="store_true")
    args = parser.parse_args()
    exe = Path(args.exe).resolve()
    print("=" * 70)
    print("声匠 SoundSmith 打包产物验收")
    print(f"EXE: {exe}")
    print("=" * 70)

    check("exe 存在", exe.is_file(), str(exe))
    if not exe.is_file():
        return 1
    size_mb = exe.stat().st_size / 1024 / 1024
    check("exe 体积合理（>40MB，含内嵌 ffmpeg）", size_mb > 40, f"{size_mb:.1f} MB")
    sha = hashlib.sha256(exe.read_bytes()).hexdigest()
    print(f"  SHA256: {sha}")

    tmp = Path(tempfile.mkdtemp(prefix="soundsmith_exe_"))
    report = tmp / "selftest.json"

    if not args.skip_selftest:
        proc, elapsed = run_exe(exe, ["--selftest", "--report", str(report)])
        print(f"  selftest 退出码 {proc.returncode}，耗时 {elapsed:.1f}s")
        payload = {}
        if report.exists():
            try:
                payload = json.loads(report.read_text(encoding="utf-8"))
            except Exception as exc:  # noqa: BLE001
                print("  报告解析失败:", exc)
        check("exe 自检通过", proc.returncode == 0 and payload.get("ok") is True,
              f"exit={proc.returncode} ok={payload.get('ok')} errors={payload.get('errors')}")
        for item in payload.get("checks", []):
            check("  " + item.get("name", "?"), item.get("ok") is True, item.get("detail", ""))
        if not payload:
            print("  stdout:", proc.stdout.decode("utf-8", "replace")[-800:])
            print("  stderr:", proc.stderr.decode("utf-8", "replace")[-800:])

    if not args.skip_smoke:
        smoke_report = Path(tempfile.gettempdir()) / "SoundSmith" / "smoke_report.json"
        if smoke_report.exists():
            smoke_report.unlink()
        proc, elapsed = run_exe(exe, ["--smoke-gui", "--smoke-seconds", "1.5"])
        payload = {}
        if smoke_report.exists():
            try:
                payload = json.loads(smoke_report.read_text(encoding="utf-8"))
            except Exception:
                pass
        check("GUI 冒烟启动", proc.returncode == 0 and payload.get("ok") is True,
              f"exit={proc.returncode} ok={payload.get('ok')} 启动+退出 {elapsed:.1f}s")
        check("启动速度 < 30s", elapsed < 30, f"{elapsed:.1f}s")
        if proc.returncode != 0:
            print("  stdout:", proc.stdout.decode("utf-8", "replace")[-800:])
            print("  stderr:", proc.stderr.decode("utf-8", "replace")[-800:])

    print("\n" + "=" * 70)
    if FAILS:
        print(f"验收失败 {len(FAILS)} 项：")
        for item in FAILS:
            print("  -", item)
    else:
        print("全部通过。")
    print("=" * 70)
    (tmp / "verify.json").write_text(json.dumps(
        {"exe": str(exe), "sha256": sha, "size": exe.stat().st_size,
         "fails": FAILS}, ensure_ascii=False, indent=2), encoding="utf-8")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
