"""声匠 SoundSmith 启动入口。

支持：
    SoundSmith.exe                         打开图形界面
    SoundSmith.exe --selftest [--report r] 无界面自检（打包后仍可用）
    SoundSmith.exe --smoke-gui             构建窗口后 1.5 秒自动退出（自动化冒烟）
    SoundSmith.exe --version               版本信息
"""
from __future__ import annotations

import argparse
import ctypes
import json
import logging
import os
import sys
import tempfile
import traceback
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import List, Optional

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

APP_ID = "SoundSmith.Desktop"
APP_DIR_NAME = "SoundSmith"
LOG = logging.getLogger("soundsmith")


def app_data_dir() -> Path:
    base = os.environ.get("APPDATA") or os.environ.get("LOCALAPPDATA") or str(Path.home())
    path = Path(base) / APP_DIR_NAME
    try:
        path.mkdir(parents=True, exist_ok=True)
    except Exception:
        path = Path(tempfile.gettempdir()) / APP_DIR_NAME
        path.mkdir(parents=True, exist_ok=True)
    return path


def setup_logging(verbose: bool = False) -> Path:
    log_dir = app_data_dir() / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "app.log"
    root = logging.getLogger()
    root.setLevel(logging.DEBUG if verbose else logging.INFO)
    for handler in list(root.handlers):
        root.removeHandler(handler)
    fmt = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s: %(message)s", "%Y-%m-%d %H:%M:%S")
    try:
        fh = RotatingFileHandler(log_file, maxBytes=2 * 1024 * 1024,
                                 backupCount=3, encoding="utf-8")
        fh.setFormatter(fmt)
        root.addHandler(fh)
    except Exception:
        pass
    if sys.stderr is not None:
        sh = logging.StreamHandler()
        sh.setFormatter(fmt)
        root.addHandler(sh)
    LOG.info("=" * 68)
    LOG.info("声匠 SoundSmith 启动 · frozen=%s · python=%s",
             bool(getattr(sys, "frozen", False)), sys.version.split()[0])
    return log_file


def attach_console() -> None:
    """windowed exe 在命令行运行时，把 stdout/stderr 接回父控制台。"""
    if sys.stdout is not None and sys.stderr is not None:
        return
    try:
        kernel32 = ctypes.windll.kernel32
        if kernel32.AttachConsole(-1) == 0:
            kernel32.AllocConsole()
        sys.stdout = open("CONOUT$", "w", encoding="utf-8", buffering=1)
        sys.stderr = open("CONOUT$", "w", encoding="utf-8", buffering=1)
    except Exception:
        # 没有控制台时退化为写报告文件
        pass


def set_dpi_awareness() -> None:
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass


def set_app_user_model_id() -> None:
    try:
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_ID)
    except Exception:
        pass


def show_error(title: str, message: str) -> None:
    if sys.stdout is None and sys.stderr is None:
        return
    try:
        import tkinter as tk
        from tkinter import messagebox
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror(title, message)
        root.destroy()
    except Exception:
        LOG.error("%s: %s", title, message)


def write_report(path: str, payload: dict) -> None:
    try:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(payload, ensure_ascii=False, indent=2,
                                      default=str), encoding="utf-8")
        print(f"报告已写入：{target}")
    except Exception as exc:  # noqa: BLE001
        print(f"报告写入失败：{exc}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="SoundSmith", description="声匠 SoundSmith · 全能音频塑形工作台")
    parser.add_argument("--version", action="store_true", help="显示版本并退出")
    parser.add_argument("--selftest", action="store_true", help="运行无界面自检")
    parser.add_argument("--report", default="", help="自检报告 JSON 路径")
    parser.add_argument("--keep-temp", action="store_true", help="自检保留临时文件")
    parser.add_argument("--smoke-gui", action="store_true", help="GUI 冒烟后自动退出")
    parser.add_argument("--smoke-seconds", type=float, default=1.5,
                        help="GUI 冒烟停留秒数")
    parser.add_argument("--verbose", action="store_true", help="输出调试日志")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    cli_mode = args.version or args.selftest or args.smoke_gui
    if cli_mode:
        attach_console()
        try:
            if hasattr(sys.stdout, "reconfigure"):
                sys.stdout.reconfigure(encoding="utf-8", errors="replace")
            if hasattr(sys.stderr, "reconfigure"):
                sys.stderr.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    log_file = setup_logging(args.verbose)
    set_dpi_awareness()
    set_app_user_model_id()

    if args.version:
        from audio.models import APP_NAME, APP_NAME_EN, APP_VERSION
        print(f"{APP_NAME} {APP_NAME_EN} v{APP_VERSION}")
        print("Powered by FFmpeg + Rubber Band")
        return 0

    if args.selftest:
        report_path = args.report or str(Path.cwd() / "selftest_report.json")
        try:
            from audio.selftest import run_selftest
            report = run_selftest(report_path if args.report else None,
                                  keep_temp=args.keep_temp)
            report["log"] = str(log_file)
            write_report(report_path, report)
            print(json.dumps(report, ensure_ascii=False, indent=2, default=str))
            return 0 if report.get("ok") else 1
        except Exception as exc:  # noqa: BLE001
            LOG.exception("自检崩溃")
            payload = {"ok": False, "errors": [f"{type(exc).__name__}: {exc}"],
                       "traceback": traceback.format_exc(), "log": str(log_file)}
            write_report(report_path, payload)
            print(json.dumps(payload, ensure_ascii=False, indent=2, default=str))
            return 1

    if args.smoke_gui:
        smoke_report = Path(tempfile.gettempdir()) / APP_DIR_NAME / "smoke_report.json"
        try:
            from ui.app import run_app
            run_app(smoke_seconds=max(0.3, args.smoke_seconds))
            payload = {"ok": True, "seconds": args.smoke_seconds, "log": str(log_file)}
            write_report(str(smoke_report), payload)
            return 0
        except Exception as exc:  # noqa: BLE001
            LOG.exception("GUI 冒烟失败")
            payload = {"ok": False, "error": f"{type(exc).__name__}: {exc}",
                       "traceback": traceback.format_exc(), "log": str(log_file)}
            write_report(str(smoke_report), payload)
            print(json.dumps(payload, ensure_ascii=False, indent=2))
            return 1

    # 正常启动 GUI
    def excepthook(exc_type, exc_value, exc_tb):
        text = "".join(traceback.format_exception(exc_type, exc_value, exc_tb))
        LOG.error("未捕获异常：\n%s", text)
        if not cli_mode:
            show_error("声匠遇到问题",
                       f"程序发生未处理的错误：\n{exc_value}\n\n日志：{log_file}")

    sys.excepthook = excepthook
    try:
        from ui.app import run_app
        run_app()
        return 0
    except Exception as exc:  # noqa: BLE001
        LOG.exception("启动失败")
        show_error("声匠启动失败",
                   f"{type(exc).__name__}: {exc}\n\n请查看日志：{log_file}")
        return 1


if __name__ == "__main__":
    import multiprocessing
    multiprocessing.freeze_support()
    sys.exit(main())
