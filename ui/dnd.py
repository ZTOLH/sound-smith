"""Windows 文件拖放（WM_DROPFILES）支持。

用 ctypes 完成 DragAcceptFiles + 子类化窗口过程；任何一步失败都静默降级，
绝不让异常冒到界面层，也不影响“添加文件 / 添加文件夹”按钮。

线程/重入安全：窗口过程运行在 Tk 处理消息的时机里，绝不能在 WndProc 内部
调用 Tcl（实测在 update() 派发 WM_DROPFILES 时调用 widget.after 会触发
Python 3.12 的 "PyEval_RestoreThread ... GIL is released" 致命错误）。
因此 WndProc 只把路径放进纯 Python 队列，由主线程的 after 轮询派发。
"""

from __future__ import annotations

import ctypes
import sys

WM_DROPFILES = 0x0233
GWLP_WNDPROC = -4
POLL_MS = 40  # 拖放结果轮询间隔：只做一次 list 判空，开销可忽略

# 保持回调引用，避免 Python 对象被回收后 Windows 调用野指针导致崩溃
_keep_alive = []
_installed = {}


def available() -> bool:
    """当前平台是否支持。"""
    return sys.platform == "win32"


def enable_drop(widget, callback) -> bool:
    """让 widget 所在的顶级窗口接受文件拖放；成功返回 True。

    callback 收到一个 list[str]（绝对路径），在主线程、由 after 轮询派发。
    """
    if sys.platform != "win32":
        return False
    try:
        hwnd = _hwnd(widget)
    except Exception:
        return False
    if not hwnd or hwnd in _installed:
        return bool(hwnd)

    try:
        from ctypes import wintypes

        user32 = ctypes.windll.user32
        shell32 = ctypes.windll.shell32

        shell32.DragAcceptFiles.argtypes = [wintypes.HWND, wintypes.BOOL]
        shell32.DragAcceptFiles.restype = None
        shell32.DragAcceptFiles(wintypes.HWND(hwnd), True)

        # 64 位必须声明 HDROP 为 HANDLE（指针宽度）；否则 ctypes 按 C int 截断
        # 句柄 → DragFinish 释放错误内存，堆损坏后在下一次 Tk 事件循环里崩溃。
        shell32.DragFinish.argtypes = [wintypes.HANDLE]
        shell32.DragFinish.restype = None

        lresult = ctypes.c_ssize_t
        wndproc_cls = ctypes.WINFUNCTYPE(
            lresult, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM
        )

        set_long = getattr(user32, "SetWindowLongPtrW", None)
        if set_long is None:
            set_long = user32.SetWindowLongW
        set_long.restype = ctypes.c_void_p
        set_long.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_void_p]

        call_proc = user32.CallWindowProcW
        call_proc.restype = lresult
        call_proc.argtypes = [ctypes.c_void_p, wintypes.HWND, wintypes.UINT,
                              wintypes.WPARAM, wintypes.LPARAM]

        box = {"queue": [], "job": None}

        def _handler(h, msg, wparam, lparam, _old=[None]):
            # 只做 ctypes 取路径 + 入队；这里出现任何 Tcl 调用都可能致命。
            try:
                if msg == WM_DROPFILES:
                    paths = []
                    try:
                        paths = _query_files(shell32, wparam)
                    finally:
                        try:
                            shell32.DragFinish(wparam)
                        except Exception:
                            pass
                    if paths:
                        box["queue"].append(list(paths))
                return call_proc(_old[0], h, msg, wparam, lparam)
            except Exception:
                try:
                    return call_proc(_old[0], h, msg, wparam, lparam)
                except Exception:
                    return 0

        def _drain():
            try:
                while box["queue"]:
                    paths = box["queue"].pop(0)
                    _safe_call(callback, paths)
            except Exception:
                pass
            finally:
                try:
                    box["job"] = widget.after(POLL_MS, _drain)
                except Exception:
                    box["job"] = None

        proc = wndproc_cls(_handler)
        old = set_long(hwnd, GWLP_WNDPROC, ctypes.cast(proc, ctypes.c_void_p))
        if not old:
            # 取不到旧过程就不冒险，直接放弃（拖放失效但程序安全）
            shell32.DragAcceptFiles(wintypes.HWND(hwnd), False)
            return False
        _handler.__defaults__[0][0] = old
        _keep_alive.append(proc)
        _keep_alive.append(_handler)
        _installed[hwnd] = (proc, old, box)
        box["job"] = widget.after(POLL_MS, _drain)
        return True
    except Exception:
        return False


def disable_drop(widget) -> None:
    """取消拖放（窗口销毁前可调用，失败静默）。"""
    if sys.platform != "win32":
        return
    try:
        hwnd = _hwnd(widget)
    except Exception:
        hwnd = 0
    entry = _installed.pop(hwnd, None) if hwnd else None
    if entry is not None:
        box = entry[2]
        job = box.get("job")
        if job is not None:
            try:
                widget.after_cancel(job)
            except Exception:
                pass
            box["job"] = None
    try:
        if hwnd:
            ctypes.windll.shell32.DragAcceptFiles(hwnd, False)
    except Exception:
        pass


def _safe_call(callback, paths) -> None:
    try:
        callback(paths)
    except Exception:
        pass


def _query_files(shell32, hdrop):
    from ctypes import wintypes

    shell32.DragQueryFileW.argtypes = [wintypes.HANDLE, wintypes.UINT,
                                       wintypes.LPWSTR, wintypes.UINT]
    shell32.DragQueryFileW.restype = wintypes.UINT
    try:
        count = int(shell32.DragQueryFileW(hdrop, 0xFFFFFFFF, None, 0))
    except Exception:
        return []
    if count <= 0:
        return []
    paths = []
    for index in range(count):
        try:
            need = int(shell32.DragQueryFileW(hdrop, index, None, 0))
        except Exception:
            continue
        size = max(260, need + 1)
        buf = ctypes.create_unicode_buffer(size)
        got = shell32.DragQueryFileW(hdrop, index, buf, size)
        if got and buf.value:
            paths.append(buf.value)
    return paths


def _hwnd(widget) -> int:
    from ctypes import wintypes

    try:
        widget.update_idletasks()
    except Exception:
        pass
    hwnd = int(widget.winfo_id())
    try:
        parent = int(ctypes.windll.user32.GetParent(wintypes.HWND(hwnd)) or 0)
    except Exception:
        parent = 0
    return parent or hwnd
