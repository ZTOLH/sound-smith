# -*- mode: python ; coding: utf-8 -*-
"""声匠 SoundSmith · PyInstaller 打包配置（单文件 / 无控制台窗口）。

用法（在仓库根目录执行）：
    python -m PyInstaller --noconfirm --clean --distpath dist --workpath build/pyinstaller build/SoundSmith.spec

产物：dist\\SoundSmith.exe
  - 内置 tools\\ffmpeg.exe（约 121 MB，解包到临时目录根下，运行时由 audio/engine.py 的
    find_ffmpeg() 通过 sys._MEIPASS 找到）；
  - 内置 tools\\rubberband\\rubberband-r3.exe 与 sndfile.dll（独立共振峰调节，R3 引擎，
    运行时位于 _MEIPASS/rubberband/，由 find_rubberband() 找到）；
  - 内置 assets\\app.ico；
  - 运行时零第三方 Python 依赖（只用标准库 + tkinter），因此排除 numpy / Pillow / pytest 等。
"""
from __future__ import annotations

import os

# PyInstaller 执行 spec 时会注入 SPEC 全局变量；单独用 python 打开时做兜底。
_SPEC = globals().get("SPEC") or os.path.abspath(__file__)
SPEC_DIR = os.path.dirname(os.path.abspath(_SPEC))
ROOT = os.path.dirname(SPEC_DIR)

APP_NAME = "SoundSmith"
ENTRY = os.path.join(ROOT, "main.py")
ICON = os.path.join(ROOT, "assets", "app.ico")
VERSION_FILE = os.path.join(SPEC_DIR, "version_info.txt")
FFMPEG = os.path.join(ROOT, "tools", "ffmpeg.exe")
RUBBERBAND_DIR = os.path.join(ROOT, "tools", "rubberband")
RUBBERBAND_EXE = os.path.join(RUBBERBAND_DIR, "rubberband-r3.exe")
SNDFILE_DLL = os.path.join(RUBBERBAND_DIR, "sndfile.dll")
RUBBERBAND_COPYING = os.path.join(RUBBERBAND_DIR, "COPYING.txt")

for _required in (ENTRY, ICON, VERSION_FILE, FFMPEG, RUBBERBAND_EXE, SNDFILE_DLL, RUBBERBAND_COPYING):
    if not os.path.isfile(_required):
        raise SystemExit("打包所需文件缺失：" + _required)

# 运行时不需要的构建机依赖 / 可选 GUI 框架，全部排除，避免体积膨胀与误打包。
EXCLUDES = [
    "numpy", "PIL", "Pillow",
    "scipy", "pandas", "matplotlib", "librosa", "soundfile", "pydub",
    "sounddevice", "pyaudio", "pygame", "comtypes",
    "pytest", "_pytest", "pluggy", "iniconfig",
    "setuptools", "pkg_resources", "pip", "wheel",
    "IPython", "jupyter", "notebook", "sphinx", "docutils",
    "PyQt5", "PyQt6", "PySide2", "PySide6", "wx", "gi", "cairo",
]

a = Analysis(
    [ENTRY],
    pathex=[ROOT],
    binaries=[(FFMPEG, ".")],          # -> _MEIPASS/ffmpeg.exe
    datas=[
        (ICON, "assets"),              # -> _MEIPASS/assets/app.ico
        (RUBBERBAND_EXE, "rubberband"),
        (SNDFILE_DLL, "rubberband"),
        (RUBBERBAND_COPYING, "rubberband"),
    ],                                 # -> _MEIPASS/rubberband/*
    hiddenimports=[],                  # 标准库 + tkinter 全部可静态分析，无需额外隐藏导入
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=EXCLUDES,
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name=APP_NAME,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,                     # 窗口程序，不弹黑色控制台
    disable_windowed_traceback=False,  # 未捕获异常时仍弹出提示，便于用户反馈
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=ICON,
    version=VERSION_FILE,
)
