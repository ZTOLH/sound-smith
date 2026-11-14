"""声匠 SoundSmith —— 自绘控件：卡片、滑杆、开关、分段控件、滚动区、波形、Logo。

全部基于 tkinter / ttk 标准库，不依赖任何第三方库。
"""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from . import theme as T


# ---------------------------------------------------------------------------
# 通用绘制辅助
# ---------------------------------------------------------------------------
def round_rect(canvas, x1, y1, x2, y2, radius=10, **kwargs):
    """在 Canvas 上画一个圆角矩形（多边形平滑近似）。"""
    radius = max(0, min(radius, (x2 - x1) / 2.0, (y2 - y1) / 2.0))
    r = radius
    points = [
        x1 + r, y1, x2 - r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y1 + r,
        x2, y2 - r, x2, y2 - r, x2, y2, x2 - r, y2, x2 - r, y2,
        x1 + r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y2 - r,
        x1, y1 + r, x1, y1 + r, x1, y1, x1 + r, y1,
    ]
    return canvas.create_polygon(points, smooth=True, **kwargs)


def fmt_seconds(seconds) -> str:
    """把秒数格式化为 m:ss.s / h:mm:ss。"""
    try:
        seconds = max(0.0, float(seconds))
    except (TypeError, ValueError):
        return "--:--"
    if seconds >= 3600:
        return "%d:%02d:%02d" % (int(seconds // 3600),
                                 int((seconds % 3600) // 60),
                                 int(seconds % 60))
    return "%d:%04.1f" % (int(seconds // 60), seconds % 60)


# ---------------------------------------------------------------------------
# 分组卡片
# ---------------------------------------------------------------------------
class SectionCard(tk.Frame):
    """带标题的深色卡片；参数控件放进 .body。"""

    def __init__(self, master, title, subtitle="", accent=None, **kwargs):
        if accent is None:
            accent = T.ACCENT
        kwargs.setdefault("bg", T.CARD)
        super().__init__(master, highlightbackground=T.LINE, highlightthickness=1,
                         bd=0, **kwargs)
        head = tk.Frame(self, bg=T.CARD)
        head.pack(fill="x", padx=14, pady=(12, 0))

        # 记住这个卡片的强调条属于主色还是辅色：换配色时跟着主题走；
        # 警告色/灰色卡片则保持固定语义色。
        if str(accent).upper() == str(T.ACCENT).upper():
            self._tone = "accent"
        elif str(accent).upper() == str(T.ACCENT2).upper():
            self._tone = "accent2"
        else:
            self._tone = "fixed"

        mark = tk.Canvas(head, width=3, height=15, bg=T.CARD, highlightthickness=0, bd=0)
        self._mark = mark
        self._mark_item = mark.create_rectangle(0, 1, 3, 14, fill=accent, outline="")
        mark.pack(side="left", padx=(0, 9))

        tk.Label(head, text=title, bg=T.CARD, fg=T.TEXT,
                 font=T.font(11, "bold")).pack(side="left")
        if subtitle:
            tk.Label(head, text=subtitle, bg=T.CARD, fg=T.DIM,
                     font=T.font(9)).pack(side="left", padx=(9, 0), pady=(1, 0))

        self.body = tk.Frame(self, bg=T.CARD)
        self.body.pack(fill="both", expand=True, padx=14, pady=(10, 14))
        self.head = head

    def apply_theme(self) -> None:
        """主题切换后刷新强调条颜色。"""
        if self._tone == "accent":
            color = T.ACCENT
        elif self._tone == "accent2":
            color = T.ACCENT2
        else:
            return
        try:
            self._mark.itemconfigure(self._mark_item, fill=color)
        except tk.TclError:
            pass


# ---------------------------------------------------------------------------
# 滑杆 + 数值输入框
# ---------------------------------------------------------------------------
class ParamSlider(tk.Frame):
    """一行参数：名称 + 自绘滑杆 + 精确数值输入框 + 单位。

    滑杆范围（lo..hi）与输入框范围（entry_lo..entry_hi）可以不同：
    拖拽只能在滑杆范围内，但输入框可输入更宽的值（如音高 ±24）。
    """

    HEIGHT = 24
    PAD = 9

    def __init__(self, master, label, lo, hi, value=0.0,
                 entry_lo=None, entry_hi=None, step=0.1, decimals=1,
                 unit="", on_change=None, label_width=7, bg=T.CARD):
        super().__init__(master, bg=bg)
        self._lo = float(lo)
        self._hi = float(hi)
        self._elo = float(lo if entry_lo is None else entry_lo)
        self._ehi = float(hi if entry_hi is None else entry_hi)
        self._step = float(step) if step else 0.1
        self._dec = int(decimals)
        self._bg = bg
        self._on_change = on_change
        self._enabled = True
        self._dragging = False
        self._hover = False
        self._value = self._quantize(float(value))

        self._var = tk.StringVar(value=self._fmt(self._value))

        tk.Label(self, text=label, bg=bg, fg=T.MUTED, font=T.font(9),
                 width=label_width, anchor="w").pack(side="left")
        self._unit_lbl = tk.Label(self, text=unit, bg=bg, fg=T.DIM, font=T.font(8),
                                  width=4, anchor="w")
        self._unit_lbl.pack(side="right")
        self._entry = tk.Entry(
            self, textvariable=self._var, width=6, justify="center",
            bg=T.FIELD, fg=T.TEXT, insertbackground=T.ACCENT, relief="flat",
            font=T.font(9), highlightthickness=1,
            highlightbackground=T.LINE, highlightcolor=T.ACCENT,
            disabledbackground=T.PANEL, disabledforeground=T.DIM,
        )
        self._entry.pack(side="right", padx=(4, 4), pady=4)

        self.canvas = tk.Canvas(self, height=self.HEIGHT, bg=bg,
                                highlightthickness=0, bd=0, cursor="hand2")
        self.canvas.pack(side="left", fill="x", expand=True, padx=(4, 0))

        self.canvas.bind("<Configure>", lambda e: self._draw())
        self.canvas.bind("<Button-1>", self._on_press)
        self.canvas.bind("<B1-Motion>", self._on_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_release)
        self.canvas.bind("<Enter>", lambda e: self._set_hover(True))
        self.canvas.bind("<Leave>", lambda e: self._set_hover(False))
        for seq in ("<Return>", "<KP_Enter>", "<FocusOut>"):
            self._entry.bind(seq, self._commit_entry)
        self._entry.bind("<Up>", lambda e: self._nudge(self._step))
        self._entry.bind("<Down>", lambda e: self._nudge(-self._step))

    # -- 对外 ---------------------------------------------------------------
    def get(self) -> float:
        return self._value

    def set(self, value, notify: bool = False) -> None:
        self._set_value(value, notify=notify)

    def set_enabled(self, enabled: bool) -> None:
        self._enabled = bool(enabled)
        try:
            self._entry.configure(state="normal" if enabled else "disabled")
            self.canvas.configure(cursor="hand2" if enabled else "arrow")
        except tk.TclError:
            pass
        self._draw()

    def apply_theme(self) -> None:
        """主题切换后刷新输入框光标与滑杆颜色。"""
        try:
            self._entry.configure(insertbackground=T.ACCENT,
                                  highlightcolor=T.ACCENT)
        except tk.TclError:
            pass
        self._draw()

    # -- 内部 ---------------------------------------------------------------
    def _fmt(self, value) -> str:
        try:
            return ("%." + str(self._dec) + "f") % float(value)
        except (TypeError, ValueError):
            return "0"

    def _quantize(self, value) -> float:
        try:
            value = float(value)
        except (TypeError, ValueError):
            value = 0.0
        value = max(self._elo, min(self._ehi, value))
        value = round(value / self._step) * self._step
        return round(value, self._dec) if self._dec > 0 else float(int(round(value)))

    def _set_value(self, value, notify: bool = True) -> None:
        new = self._quantize(value)
        changed = abs(new - self._value) > 1e-9
        self._value = new
        text = self._fmt(new)
        if self._var.get() != text:
            self._var.set(text)
        self._draw()
        if notify and changed and callable(self._on_change):
            self._on_change(new)

    def _set_hover(self, flag: bool) -> None:
        self._hover = bool(flag)
        self._draw()

    def _on_press(self, event) -> None:
        if not self._enabled:
            return
        self._dragging = True
        self._apply_x(event.x)

    def _on_drag(self, event) -> None:
        if not self._enabled or not self._dragging:
            return
        self._apply_x(event.x)

    def _on_release(self, event) -> None:
        if not self._dragging:
            return
        self._dragging = False
        self._apply_x(event.x)
        self._draw()

    def _apply_x(self, x) -> None:
        width = max(1, self.canvas.winfo_width())
        x1, x2 = self.PAD, max(self.PAD + 1, width - self.PAD)
        frac = (float(x) - x1) / float(max(1, x2 - x1))
        frac = max(0.0, min(1.0, frac))
        self._set_value(self._lo + frac * (self._hi - self._lo), notify=True)

    def _nudge(self, delta) -> str:
        if self._enabled:
            self._set_value(self._value + delta, notify=True)
        return "break"

    def _commit_entry(self, event=None) -> str:
        raw = str(self._var.get()).strip().replace("，", ".").replace(",", ".")
        try:
            value = float(raw)
        except (TypeError, ValueError):
            self._var.set(self._fmt(self._value))
            return "break"
        self._set_value(value, notify=True)
        self._var.set(self._fmt(self._value))
        return "break"

    def _draw(self) -> None:
        canvas = self.canvas
        try:
            canvas.delete("all")
            width = canvas.winfo_width()
        except tk.TclError:
            return
        if width <= 8:
            return
        height = self.HEIGHT
        cy = height / 2.0
        x1, x2 = self.PAD, width - self.PAD
        span = max(1, x2 - x1)
        rng = self._hi - self._lo
        frac = 0.0 if rng <= 0 else (self._value - self._lo) / rng
        frac = max(0.0, min(1.0, frac))
        px = x1 + span * frac

        active = self._enabled
        track = "#22304A" if not active else ("#26374F" if (self._hover or self._dragging) else "#20304A")

        # 零点刻度
        if self._lo < 0 < self._hi:
            zx = x1 + span * ((0.0 - self._lo) / rng)
            canvas.create_line(zx, cy - 7, zx, cy + 7, fill="#33455E", width=1)

        canvas.create_line(x1, cy, x2, cy, fill=track, width=4, capstyle="round")
        if px > x1 + 0.5:
            canvas.create_line(x1, cy, px, cy,
                               fill=T.ACCENT if active else T.DIM,
                               width=4, capstyle="round")

        knob_r = 7 if (self._dragging or self._hover) else 6
        fill = T.ACCENT if self._dragging else (T.TEXT if active else T.DIM)
        canvas.create_oval(px - knob_r - 1.5, cy - knob_r - 1.5,
                           px + knob_r + 1.5, cy + knob_r + 1.5,
                           fill="", outline=T.ACCENT if active else T.LINE, width=1)
        canvas.create_oval(px - knob_r, cy - knob_r, px + knob_r, cy + knob_r,
                           fill=fill, outline="")


# ---------------------------------------------------------------------------
# 开关
# ---------------------------------------------------------------------------
class ToggleSwitch(tk.Frame):
    """左侧文字 + 右侧胶囊开关。"""

    def __init__(self, master, label, value=False, on_change=None, desc="",
                 bg=T.CARD):
        super().__init__(master, bg=bg)
        self._bg = bg
        self._value = bool(value)
        self._on_change = on_change
        self._hover = False

        self.canvas = tk.Canvas(self, width=40, height=22, bg=bg,
                                highlightthickness=0, bd=0, cursor="hand2")
        self.canvas.pack(side="right")
        tk.Label(self, text=label, bg=bg, fg=T.TEXT,
                 font=T.font(9)).pack(side="left")
        if desc:
            tk.Label(self, text=desc, bg=bg, fg=T.DIM, font=T.font(8)).pack(
                side="left", padx=(8, 0))
        self.canvas.bind("<Button-1>", self._toggle)
        self.canvas.bind("<Enter>", lambda e: self._set_hover(True))
        self.canvas.bind("<Leave>", lambda e: self._set_hover(False))
        self._draw()

    def get(self) -> bool:
        return self._value

    def set(self, value, notify: bool = False) -> None:
        value = bool(value)
        changed = value != self._value
        self._value = value
        self._draw()
        if notify and changed and callable(self._on_change):
            self._on_change(value)

    def apply_theme(self) -> None:
        self._draw()

    def _set_hover(self, flag) -> None:
        self._hover = bool(flag)
        self._draw()

    def _toggle(self, event=None) -> None:
        self.set(not self._value, notify=True)

    def _draw(self) -> None:
        canvas = self.canvas
        try:
            canvas.delete("all")
        except tk.TclError:
            return
        on = self._value
        track = T.ACCENT if on else ("#2C3C55" if self._hover else "#243147")
        round_rect(canvas, 1, 2, 39, 20, 9, fill=track, outline="")
        cx = 29 if on else 11
        fill = T.ON_ACCENT if on else (T.MUTED if self._hover else "#6E7F99")
        canvas.create_oval(cx - 7, 4, cx + 7, 18, fill=fill, outline="")


# ---------------------------------------------------------------------------
# 分段控件
# ---------------------------------------------------------------------------
class SegmentedControl(tk.Frame):
    """几个互斥的小按钮，用于音质档位一类枚举。"""

    def __init__(self, master, options, key=None, on_change=None, bg=T.CARD):
        super().__init__(master, bg=bg)
        self._bg = bg
        self._on_change = on_change
        self._labels = {}
        self._key = None
        for opt_key, text in options:
            lbl = tk.Label(self, text=text, bg=T.FIELD, fg=T.MUTED, font=T.font(9),
                           padx=12, pady=4, cursor="hand2",
                           highlightthickness=1, highlightbackground=T.LINE)
            lbl.pack(side="left", padx=(0, 5))
            lbl.bind("<Button-1>", lambda e, k=opt_key: self.set(k, notify=True))
            self._labels[opt_key] = lbl
        self.set(key if key in self._labels else next(iter(self._labels), None))

    def get(self):
        return self._key

    def apply_theme(self) -> None:
        self.set(self._key)

    def set(self, key, notify: bool = False) -> None:
        if key not in self._labels:
            return
        changed = key != self._key
        self._key = key
        for k, lbl in self._labels.items():
            selected = (k == key)
            lbl.configure(
                bg=T.ACCENT if selected else T.FIELD,
                fg=T.ON_ACCENT if selected else T.MUTED,
                highlightbackground=T.ACCENT if selected else T.LINE,
            )
        if notify and changed and callable(self._on_change):
            self._on_change(key)


# ---------------------------------------------------------------------------
# 滚动区
# ---------------------------------------------------------------------------
class ScrollArea(tk.Frame):
    """Canvas + Frame 的组合滚动区，内容放 .inner。"""

    def __init__(self, master, bg=T.PANEL, **kwargs):
        super().__init__(master, bg=bg, **kwargs)
        self._bg = bg
        self.canvas = tk.Canvas(self, bg=bg, highlightthickness=0, bd=0)
        self.vsb = ttk.Scrollbar(self, orient="vertical",
                                 command=self.canvas.yview,
                                 style="Vertical.TScrollbar")
        self.canvas.configure(yscrollcommand=self._on_scroll_set)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.vsb.pack(side="right", fill="y", padx=(2, 0))

        self.inner = tk.Frame(self.canvas, bg=bg)
        self._win = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")
        self.inner.bind("<Configure>", self._on_inner_configure)
        self.canvas.bind("<Configure>", self._on_canvas_configure)
        self.canvas.bind_all("<MouseWheel>", self._on_wheel, add="+")

    # -- 内部 ---------------------------------------------------------------
    def _on_scroll_set(self, first, last):
        try:
            self.vsb.set(first, last)
        except tk.TclError:
            pass

    def _on_inner_configure(self, event=None):
        try:
            self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        except tk.TclError:
            pass

    def _on_canvas_configure(self, event):
        try:
            self.canvas.itemconfigure(self._win, width=event.width)
        except tk.TclError:
            pass

    def _on_wheel(self, event):
        try:
            widget = self.winfo_containing(event.x_root, event.y_root)
        except tk.TclError:
            return
        node = widget
        inside = False
        while node is not None:
            if node is self:
                inside = True
                break
            node = getattr(node, "master", None)
        if not inside:
            return
        try:
            first, last = self.canvas.yview()
        except tk.TclError:
            return
        if first <= 0.0 and last >= 1.0:
            return
        step = -1 if getattr(event, "delta", 0) > 0 else 1
        try:
            self.canvas.yview_scroll(step * 3, "units")
        except tk.TclError:
            pass

    def scroll_to_top(self) -> None:
        try:
            self.canvas.yview_moveto(0.0)
        except tk.TclError:
            pass


# ---------------------------------------------------------------------------
# 下拉框行 / 文本输入行
# ---------------------------------------------------------------------------
class ChoiceRow(tk.Frame):
    """左侧标签 + 右侧只读下拉框；options 为 [(key, label), ...]。"""

    def __init__(self, master, label, options, key=None, on_change=None,
                 width=20, label_width=8, bg=T.CARD):
        super().__init__(master, bg=bg)
        self._bg = bg
        self._choices = list(options)
        self._keys = [k for k, _ in self._choices]
        self._labels = [str(text) for _, text in self._choices]
        self._on_change = on_change

        tk.Label(self, text=label, bg=bg, fg=T.MUTED, font=T.font(9),
                 width=label_width, anchor="w").pack(side="left")
        self._var = tk.StringVar(value=self._label_for(key))
        self.box = ttk.Combobox(self, textvariable=self._var, values=self._labels,
                                width=width, state="readonly", font=T.font(9))
        self.box.pack(side="left", padx=(4, 0))
        self.box.bind("<<ComboboxSelected>>", self._on_pick)

    def _label_for(self, key):
        if key in self._keys:
            return self._labels[self._keys.index(key)]
        return self._labels[0] if self._labels else ""

    def _on_pick(self, event=None):
        key = self.get_key()
        if callable(self._on_change):
            self._on_change(key)

    def get_key(self):
        text = self._var.get()
        if text in self._labels:
            return self._keys[self._labels.index(text)]
        return self._keys[0] if self._keys else None

    def set_key(self, key):
        self._var.set(self._label_for(key))

    def set_options(self, options, key=None):
        """整体替换选项列表，尽量保留当前选中项。"""
        current = key if key is not None else self.get_key()
        self._choices = list(options)
        self._keys = [k for k, _ in self._choices]
        self._labels = [str(text) for _, text in self._choices]
        try:
            self.box.configure(values=self._labels)
        except tk.TclError:
            return
        self.set_key(current)

    def set_enabled(self, enabled: bool) -> None:
        try:
            self.box.configure(state="readonly" if enabled else "disabled")
        except tk.TclError:
            pass


class EntryRow(tk.Frame):
    """左侧标签 + 文本输入框（可带一个附加按钮）。"""

    def __init__(self, master, label, value="", on_change=None,
                 width=24, label_width=8, button=None, bg=T.CARD,
                 placeholder=""):
        super().__init__(master, bg=bg)
        self._bg = bg
        self._on_change = on_change
        self._placeholder = placeholder
        self._last = str(value or "")

        tk.Label(self, text=label, bg=bg, fg=T.MUTED, font=T.font(9),
                 width=label_width, anchor="w").pack(side="left")
        if button is not None:
            text, command = button
            ttk.Button(self, text=text, style="Ghost.TButton",
                       command=command).pack(side="right", padx=(6, 0))
        self.var = tk.StringVar(value=self._last)
        self.entry = ttk.Entry(self, textvariable=self.var, font=T.font(9),
                               width=width)
        self.entry.pack(side="left", fill="x", expand=True, padx=(4, 0))
        for seq in ("<Return>", "<KP_Enter>", "<FocusOut>"):
            self.entry.bind(seq, self._commit)

    def _commit(self, event=None):
        text = str(self.var.get()).strip()
        if text != self._last:
            self._last = text
            if callable(self._on_change):
                self._on_change(text)
        return None

    def get(self) -> str:
        return str(self.var.get()).strip()

    def set(self, value) -> None:
        self._last = str(value or "")
        try:
            self.var.set(self._last)
        except tk.TclError:
            pass

    def set_enabled(self, enabled: bool) -> None:
        try:
            self.entry.configure(state="normal" if enabled else "disabled")
        except tk.TclError:
            pass


# ---------------------------------------------------------------------------
# 品牌 Logo
# ---------------------------------------------------------------------------
class LogoCanvas(tk.Canvas):
    """深色圆角底 + 薄荷波形柱的品牌标识。"""

    def __init__(self, master, size=40, bg=T.BG):
        super().__init__(master, width=size, height=size, bg=bg,
                         highlightthickness=0, bd=0)
        self._size = size
        self.bind("<Configure>", lambda e: self.redraw())
        self.after(30, self.redraw)

    def redraw(self) -> None:
        try:
            self.delete("all")
        except tk.TclError:
            return
        size = self._size
        round_rect(self, 1, 1, size - 1, size - 1, 11, fill=T.CARD_HI,
                   outline=T.LINE, width=1)
        heights = (0.34, 0.62, 0.94, 0.70, 0.42)
        bar_w, gap = 3, 3
        total = len(heights) * bar_w + (len(heights) - 1) * gap
        x = (size - total) / 2.0 + bar_w / 2.0
        mid = size / 2.0
        span = (size - 14) / 2.0
        for index, ratio in enumerate(heights):
            half = span * ratio
            color = T.ACCENT if index % 2 == 0 else T.ACCENT_LIGHT
            if index == 2:
                color = T.ACCENT2
            self.create_line(x, mid - half, x, mid + half, fill=color,
                             width=bar_w, capstyle="round")
            x += bar_w + gap

    def apply_theme(self) -> None:
        self.redraw()


# ---------------------------------------------------------------------------
# 波形显示
# ---------------------------------------------------------------------------
class WaveformCanvas(tk.Canvas):
    """真实峰值柱状波形 + 时间刻度，自带空状态提示。"""

    TOP_PAD = 8
    BOTTOM_PAD = 18

    def __init__(self, master, height=104, bg=T.FIELD):
        super().__init__(master, height=height, bg=bg, bd=0,
                         highlightthickness=1, highlightbackground=T.LINE)
        self._bg = bg
        self._peaks = []
        self._duration = 0.0
        self._message = "选择文件后在此显示波形"
        self._message_kind = "muted"
        self._conf_job = None
        self._caption = ""
        self.bind("<Configure>", self._on_configure)

    # -- 对外 ---------------------------------------------------------------
    def set_peaks(self, peaks, duration, caption="") -> None:
        try:
            self._peaks = [float(p) for p in (peaks or [])]
        except (TypeError, ValueError):
            self._peaks = []
        self._duration = float(duration or 0.0)
        self._caption = caption or ""
        self._message = ""
        self.redraw()

    def set_message(self, text, kind="muted") -> None:
        self._peaks = []
        self._duration = 0.0
        self._caption = ""
        self._message = text or ""
        self._message_kind = kind
        self.redraw()

    def apply_theme(self) -> None:
        self.redraw()

    def redraw(self) -> None:
        self._conf_job = None
        try:
            self.delete("all")
            width = self.winfo_width()
            height = self.winfo_height()
        except tk.TclError:
            return
        if width < 30 or height < 30:
            return

        if not self._peaks:
            self._draw_empty(width, height)
            return

        x1, x2 = 10, width - 10
        y1, y2 = self.TOP_PAD, height - self.BOTTOM_PAD
        if y2 - y1 < 6:
            return
        mid = (y1 + y2) / 2.0
        half = (y2 - y1) / 2.0
        span = max(1, x2 - x1)

        # 底纹：中心线与分格
        self.create_line(x1, mid, x2, mid, fill="#16222F", width=1)
        divisions = 6
        for i in range(1, divisions):
            gx = x1 + span * i / divisions
            self.create_line(gx, y1, gx, y2, fill="#131C28", width=1)
            label = fmt_seconds(self._duration * i / divisions)
            self.create_text(gx, height - 9, text=label, fill="#4E5D75",
                             font=T.font(7), anchor="center")
        self.create_text(x1, height - 9, text="0:00", fill="#4E5D75",
                         font=T.font(7), anchor="w")
        if self._duration > 0:
            self.create_text(x2, height - 9, text=fmt_seconds(self._duration),
                             fill="#4E5D75", font=T.font(7), anchor="e")

        bars = max(24, int(span / 3.2))
        # 波形观感归一化：素材本身偏轻时放大显示（相对形状不变），
        # 避免真实峰值只有 0.2 时画出一条看不到起伏的直线。
        peak_max = max(self._peaks) if self._peaks else 0.0
        gain = 1.0
        if 0.0 < peak_max < 0.92:
            gain = min(3.6, 0.92 / peak_max)
        amps = [min(1.0, value * gain) for value in _resample(self._peaks, bars)]
        bar_w = span / float(bars)
        bright = T.ACCENT
        middle = T.lerp_color(T.ACCENT, T.FIELD, 0.34)
        deep = T.lerp_color(T.ACCENT, T.FIELD, 0.68)
        for index, amp in enumerate(amps):
            amp = max(0.0, min(1.0, amp))
            bar_h = max(1.2, amp * half)
            left = x1 + index * bar_w + bar_w * 0.16
            right = left + max(1.0, bar_w * 0.68)
            third = bar_h / 3.0
            # 由内向外三段渐变
            self.create_rectangle(left, mid - third, right, mid, fill=deep,
                                  outline="")
            self.create_rectangle(left, mid - third * 2, right, mid - third,
                                  fill=middle, outline="")
            self.create_rectangle(left, mid - bar_h, right, mid - third * 2,
                                  fill=bright, outline="")
            self.create_rectangle(left, mid, right, mid + third, fill=deep,
                                  outline="")
            self.create_rectangle(left, mid + third, right, mid + third * 2,
                                  fill=middle, outline="")
            self.create_rectangle(left, mid + third * 2, right, mid + bar_h,
                                  fill=bright, outline="")

        if self._caption:
            # 文件信息浮在波形右上角：先画深色底衬，避免文字叠在波形柱上看不清。
            text_id = self.create_text(x2 - 6, y1 + 3, text=self._caption,
                                       anchor="ne", fill="#93A7C4",
                                       font=T.font(8))
            bbox = self.bbox(text_id)
            if bbox:
                self.create_rectangle(bbox[0] - 5, bbox[1] - 2,
                                      bbox[2] + 5, bbox[3] + 2,
                                      fill="#0A1018", outline="")
                self.tag_raise(text_id)

    def _draw_empty(self, width, height) -> None:
        color = {"error": T.ERR, "warn": T.WARN}.get(self._message_kind, "#4E5D75")
        self.create_line(12, height // 2, width - 12, height // 2,
                         fill="#141E2A", width=1)
        self.create_text(width / 2.0, height / 2.0 - 2, text=self._message,
                         fill=color, font=T.font(10))

    def _on_configure(self, event=None) -> None:
        if self._conf_job is not None:
            try:
                self.after_cancel(self._conf_job)
            except tk.TclError:
                pass
        self._conf_job = self.after(130, self.redraw)


def _resample(peaks, count):
    """把任意长度的峰值列表按“分段取最大值”重采样到 count 个点。"""
    total = len(peaks)
    if total == 0:
        return [0.0] * count
    if total == count:
        return list(peaks)
    out = []
    for i in range(count):
        start = int(i * total / count)
        end = int((i + 1) * total / count)
        if end <= start:
            end = start + 1
        chunk = peaks[start:min(end, total)]
        out.append(max(chunk) if chunk else 0.0)
    return out
