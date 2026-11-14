# -*- coding: utf-8 -*-
"""声匠 SoundSmith —— 个性化配色对话框。

只调整界面强调色（主色 + 辅色），深色底保持不变。对话框返回一个可直接
写进 settings.json 的 appearance 字典，由主窗口负责实时应用与持久化。
"""

from __future__ import annotations

import tkinter as tk
from tkinter import colorchooser, ttk

from . import theme as T


class PaletteDialog:
    """模态配色选择器：6 套预设 + 任意自定义颜色。"""

    def __init__(self, parent, current=None):
        self.result = None
        self._parent = parent
        self._selection = None
        self._cards = {}
        current = current if isinstance(current, dict) else T.appearance()

        self.top = tk.Toplevel(parent)
        self.top.title("个性化配色 · 声匠 SoundSmith")
        self.top.configure(bg=T.BG)
        self.top.transient(parent)
        self.top.resizable(False, False)
        self.top.protocol("WM_DELETE_WINDOW", self._cancel)
        try:
            self.top.grab_set()
        except tk.TclError:
            pass

        self._build(current)
        self._center()
        try:
            self.top.focus_set()
        except tk.TclError:
            pass

    # -- 构建 ---------------------------------------------------------------
    def _build(self, current):
        header = tk.Frame(self.top, bg=T.BG)
        header.pack(fill="x", padx=20, pady=(17, 12))
        tk.Label(header, text="个性化配色", bg=T.BG, fg=T.TEXT,
                 font=T.font(15, "bold")).pack(anchor="w")
        tk.Label(header, text="挑一个喜欢的强调色，界面会立刻换色并记住选择。",
                 bg=T.BG, fg=T.MUTED, font=T.font(9)).pack(anchor="w", pady=(3, 0))

        body = tk.Frame(self.top, bg=T.PANEL)
        body.pack(fill="both", expand=True, padx=20, pady=(0, 12))

        tk.Label(body, text="预设配色", bg=T.PANEL, fg=T.TEXT,
                 font=T.font(10, "bold")).pack(anchor="w", pady=(10, 7))

        grid = tk.Frame(body, bg=T.PANEL)
        grid.pack(fill="x")
        for index, (name, colors) in enumerate(T.PALETTES.items()):
            grid.grid_columnconfigure(index % 3, weight=1)
            card = self._make_card(grid, name, colors)
            card.grid(row=index // 3, column=index % 3, sticky="nsew",
                      padx=(0 if index % 3 == 0 else 7, 0), pady=(0, 8))

        custom = tk.Frame(body, bg=T.CARD, highlightbackground=T.LINE,
                          highlightthickness=1)
        custom.pack(fill="x", pady=(4, 0))
        inner = tk.Frame(custom, bg=T.CARD)
        inner.pack(fill="x", padx=12, pady=10)

        tk.Label(inner, text="自定义颜色", bg=T.CARD, fg=T.TEXT,
                 font=T.font(9, "bold")).pack(side="left")
        self.custom_var = tk.StringVar(value=self._custom_value(current))
        self.custom_entry = ttk.Entry(inner, textvariable=self.custom_var,
                                      width=11, font=T.mono(9))
        self.custom_entry.pack(side="left", padx=(10, 6))
        self.custom_entry.bind("<KeyRelease>", lambda e: self._use_custom())
        self.custom_entry.bind("<FocusIn>", lambda e: self._use_custom())

        self.custom_preview = tk.Canvas(inner, width=48, height=24, bg=T.CARD,
                                        highlightthickness=0, bd=0,
                                        cursor="hand2")
        self.custom_preview.pack(side="left", padx=(2, 8))
        self.custom_preview.bind("<Button-1>", lambda e: self._pick_custom())

        self.btn_pick = ttk.Button(inner, text="取色…", style="Ghost.TButton",
                                   command=self._pick_custom)
        self.btn_pick.pack(side="left")

        self.custom_hint = tk.Label(inner, text="支持 #RRGGBB", bg=T.CARD,
                                    fg=T.DIM, font=T.font(8))
        self.custom_hint.pack(side="right")

        self._status = tk.Label(body, text="", bg=T.PANEL, fg=T.ERR,
                                font=T.font(8), anchor="w")
        self._status.pack(fill="x", pady=(7, 0))

        footer = tk.Frame(self.top, bg=T.PANEL)
        footer.pack(fill="x", padx=20, pady=(0, 16))
        self.btn_apply = ttk.Button(footer, text="应用配色", style="Accent.TButton",
                                    command=self._apply)
        self.btn_apply.pack(side="right")
        self.btn_cancel = ttk.Button(footer, text="取消", style="Ghost.TButton",
                                     command=self._cancel)
        self.btn_cancel.pack(side="right", padx=(0, 8))

        self._init_selection(current)
        self._paint_preview()

    def _make_card(self, parent, name, colors):
        accent, accent2 = colors
        card = tk.Frame(parent, bg=T.CARD, highlightbackground=T.LINE,
                        highlightthickness=2, cursor="hand2")
        swatch = tk.Canvas(card, width=150, height=26, bg=T.CARD,
                           highlightthickness=0, bd=0, cursor="hand2")
        swatch.pack(fill="x", padx=10, pady=(9, 5))
        swatch.create_rectangle(0, 0, 150, 18, fill=accent, outline="")
        swatch.create_rectangle(0, 18, 150, 26, fill=accent2, outline="")
        title = tk.Label(card, text=name, bg=T.CARD, fg=T.TEXT,
                         font=T.font(9, "bold"), cursor="hand2", anchor="w")
        title.pack(fill="x", padx=10)
        code = tk.Label(card, text=accent.upper(), bg=T.CARD, fg=T.DIM,
                        font=T.mono(8), cursor="hand2", anchor="w")
        code.pack(fill="x", padx=10, pady=(1, 8))
        for widget in (card, swatch, title, code):
            widget.bind("<Button-1>", lambda e, key=name: self._select_preset(key))
        self._cards[name] = (card, accent)
        return card

    def _init_selection(self, current):
        name = str(current.get("name") or "")
        accent = T.normalize_hex(current.get("accent"), "")
        preset = T.PALETTES.get(name)
        if preset and preset[0].upper() == accent:
            self._select_preset(name, repaint=False)
        elif preset:
            self._select_preset(name, repaint=False)
        else:
            self._selection = "自定义"
            self._select_card(None)
            self.custom_entry.focus_set()

    # -- 交互 ---------------------------------------------------------------
    def _select_preset(self, name, repaint=True):
        self._selection = name
        self._select_card(name)
        if repaint:
            accent = T.PALETTES[name][0]
            self.custom_var.set(accent)
            self._paint_preview()
        self._status.configure(text="")

    def _select_card(self, selected):
        for name, (card, accent) in self._cards.items():
            active = (name == selected)
            try:
                card.configure(highlightbackground=accent if active else T.LINE,
                               bg=T.CARD_HI if active else T.CARD)
                for child in card.winfo_children():
                    if isinstance(child, tk.Label):
                        child.configure(bg=T.CARD_HI if active else T.CARD)
                    elif isinstance(child, tk.Canvas):
                        child.configure(bg=T.CARD_HI if active else T.CARD)
                        # 画布底色变了，重画色块
                        child.delete("all")
                        child.create_rectangle(0, 0, 150, 18, fill=accent,
                                               outline="")
                        child.create_rectangle(
                            0, 18, 150, 26,
                            fill=T.PALETTES[name][1], outline="")
            except tk.TclError:
                pass

    def _use_custom(self):
        self._selection = "自定义"
        self._select_card(None)
        self._paint_preview()
        self._status.configure(text="")

    def _pick_custom(self):
        try:
            _rgb, value = colorchooser.askcolor(
                color=self.custom_var.get() or T.ACCENT,
                parent=self.top, title="选择强调色")
        except Exception:
            value = None
        if value:
            self.custom_var.set(str(value).upper())
            self._use_custom()

    def _paint_preview(self):
        try:
            self.custom_preview.delete("all")
        except tk.TclError:
            return
        accent = T.normalize_hex(self.custom_var.get(), "") or T.ACCENT
        self.custom_preview.create_rectangle(0, 0, 48, 24, fill=accent,
                                             outline=T.LINE)
        self.custom_preview.create_rectangle(0, 17, 48, 24,
                                             fill=T.auto_secondary(accent),
                                             outline="")

    def _custom_value(self, current):
        name = str(current.get("name") or "")
        if name in T.PALETTES:
            return T.PALETTES[name][0]
        return T.normalize_hex(current.get("accent"), T.ACCENT)

    # -- 完成 ---------------------------------------------------------------
    def _apply(self):
        if self._selection in T.PALETTES:
            accent, accent2 = T.PALETTES[self._selection]
            self.result = {"name": self._selection, "accent": accent,
                           "accent2": accent2}
        else:
            accent = T.normalize_hex(self.custom_var.get(), None)
            if accent is None:
                self._status.configure(text="颜色格式不对，请输入 #RRGGBB，例如 #37E0C4")
                self.custom_entry.focus_set()
                return
            self.result = {"name": "自定义", "accent": accent,
                           "accent2": T.auto_secondary(accent)}
        self._close()

    def _cancel(self):
        self.result = None
        self._close()

    def _close(self):
        try:
            self.top.grab_release()
        except tk.TclError:
            pass
        try:
            self.top.destroy()
        except tk.TclError:
            pass

    def _center(self):
        try:
            self.top.update_idletasks()
            width = max(620, self.top.winfo_reqwidth())
            height = max(480, self.top.winfo_reqheight())
            parent = self._parent
            x = parent.winfo_rootx() + max(0, (parent.winfo_width() - width) // 2)
            y = parent.winfo_rooty() + max(0, (parent.winfo_height() - height) // 3)
            self.top.geometry("%dx%d+%d+%d" % (width, height, x, y))
        except Exception:
            pass

    def show(self):
        """阻塞到对话框关闭，返回 appearance 字典或 None。"""
        try:
            self.top.wait_window()
        except tk.TclError:
            pass
        return self.result
