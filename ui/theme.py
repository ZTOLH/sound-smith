"""声匠 SoundSmith —— 深色主题：调色板、字体与 ttk 样式定义。

界面所有颜色与字体都从这里取，方便统一风格；本模块不含任何业务逻辑。
"""

from __future__ import annotations

import colorsys
import tkinter as tk
from tkinter import ttk

# ---------------------------------------------------------------------------
# 调色板（PROJECT.md 第 5 节规定）
# ---------------------------------------------------------------------------
BG = "#0B0E14"          # 窗口底色
PANEL = "#111621"       # 面板
CARD = "#161E2B"        # 卡片
CARD_HI = "#1B2433"     # 悬浮 / 按钮
FIELD = "#0E141F"       # 输入框 / 波形底
LINE = "#263247"        # 描边
LINE_SOFT = "#1D2735"   # 更淡的描边
TEXT = "#E8EEF9"        # 正文
MUTED = "#8C9AB2"       # 次要文字
DIM = "#5D6B82"         # 更弱的文字
DEFAULT_PALETTE = "薄荷"

#: 可选的强调色方案。深色底保持不变，只替换强调色与它的派生色。
#: 名称 -> (主色, 辅色)
PALETTES = {
    "薄荷": ("#37E0C4", "#7C9CFF"),
    "海蓝": ("#4FB6FF", "#8A7CFF"),
    "紫罗兰": ("#B08CFF", "#FF8FD0"),
    "落日橙": ("#FFA24D", "#FF7A7A"),
    "玫红": ("#FF7AA8", "#FFC46B"),
    "森林": ("#7BD88F", "#C6E06A"),
}

ACCENT = PALETTES[DEFAULT_PALETTE][0]   # 主色：薄荷
ACCENT2 = PALETTES[DEFAULT_PALETTE][1]  # 辅色：蓝紫
ACCENT_DIM = "#1FA995"
ACCENT_DEEP = "#0E2E2A"
ACCENT_LIGHT = "#5CF3DE"
ACCENT_SOFT = "#18323A"
ACCENT_SOFT_BORDER = "#1F4A46"
ON_ACCENT = "#04211C"   # 强调色上的文字/图形颜色
_current_palette = DEFAULT_PALETTE

WARN = "#FFC857"        # 警示
ERR = "#FF6B81"         # 错误
OK = "#4ADE80"          # 成功

_FAMILY = "Microsoft YaHei UI"
_MONO_FAMILY = "Consolas"
_ready = False

# 全局字号倍率：界面按 9–10pt 设计，实际显示偏小；统一放大到 1.28 倍，
# 所有字体都经 font()/mono() 出口，无需逐个控件改字号。
FONT_SCALE = 1.28


def _scaled(size: int) -> int:
    return max(7, int(round(float(size) * FONT_SCALE)))


def font(size: int = 10, weight: str = "normal"):
    """返回 tkinter 字体元组（字号强制为整数，避免 Tk 解析异常）。"""
    return (_FAMILY, _scaled(size), weight)


def mono(size: int = 9, weight: str = "normal"):
    return (_MONO_FAMILY, _scaled(size), weight)


def family() -> str:
    return _FAMILY


def lerp_color(color_a: str, color_b: str, t: float) -> str:
    """在两色之间线性插值，t=0 取 a、t=1 取 b。"""
    try:
        t = max(0.0, min(1.0, float(t)))
    except (TypeError, ValueError):
        t = 0.0
    try:
        a = color_a.lstrip("#")
        b = color_b.lstrip("#")
        ca = tuple(int(a[i:i + 2], 16) for i in (0, 2, 4))
        cb = tuple(int(b[i:i + 2], 16) for i in (0, 2, 4))
    except (ValueError, IndexError):
        return color_a
    mixed = [int(round(ca[i] + (cb[i] - ca[i]) * t)) for i in range(3)]
    return "#%02X%02X%02X" % tuple(max(0, min(255, v)) for v in mixed)


def normalize_hex(value, fallback=None):
    """把 #RGB / #RRGGBB 规范成 #RRGGBB；非法值返回 fallback。"""
    if isinstance(value, str):
        text = value.strip()
        if text.startswith("#"):
            text = text[1:]
        if len(text) == 3:
            text = "".join(ch * 2 for ch in text)
        if len(text) == 6:
            try:
                int(text, 16)
            except ValueError:
                return fallback
            return "#" + text.upper()
    return fallback


def contrast_text(color: str) -> str:
    """在给定底色上返回可读的文字色（深色底用白字，亮色底用近黑字）。"""
    color = normalize_hex(color, "#000000")
    r = int(color[1:3], 16) / 255.0
    g = int(color[3:5], 16) / 255.0
    b = int(color[5:7], 16) / 255.0
    luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return "#08110F" if luminance > 0.42 else "#FFFFFF"


def auto_secondary(accent: str) -> str:
    """给自定义主色自动配一个协调的辅色（色相偏移 + 提亮）。"""
    accent = normalize_hex(accent, PALETTES[DEFAULT_PALETTE][0])
    r = int(accent[1:3], 16) / 255.0
    g = int(accent[3:5], 16) / 255.0
    b = int(accent[5:7], 16) / 255.0
    h, lightness, saturation = colorsys.rgb_to_hls(r, g, b)
    hue = (h + 0.11) % 1.0
    lightness = min(0.80, max(0.62, lightness + 0.08))
    saturation = min(1.0, max(0.55, saturation))
    r, g, b = colorsys.hls_to_rgb(hue, lightness, saturation)
    return "#%02X%02X%02X" % (int(round(r * 255)), int(round(g * 255)),
                              int(round(b * 255)))


def _derive() -> None:
    """根据当前主色/辅色重算所有派生色。"""
    global ACCENT_DIM, ACCENT_DEEP, ACCENT_LIGHT
    global ACCENT_SOFT, ACCENT_SOFT_BORDER, ON_ACCENT
    ACCENT_DIM = lerp_color(ACCENT, BG, 0.28)
    ACCENT_DEEP = lerp_color(ACCENT, BG, 0.82)
    ACCENT_LIGHT = lerp_color(ACCENT, "#FFFFFF", 0.28)
    ACCENT_SOFT = lerp_color(ACCENT, CARD, 0.84)
    ACCENT_SOFT_BORDER = lerp_color(ACCENT, BG, 0.55)
    ON_ACCENT = contrast_text(ACCENT)


def appearance() -> dict:
    """当前外观设置，可直接写进 settings.json。"""
    return {"name": _current_palette, "accent": ACCENT, "accent2": ACCENT2}


def apply_palette(name=None, accent=None, accent2=None) -> dict:
    """切换强调色；accent 为空时按预设名取色。

    传入了自定义 accent 时，accent2 省略会自动配一个协调辅色。
    返回应用后的 appearance()。
    """
    global ACCENT, ACCENT2, _current_palette
    if accent is None:
        if name in PALETTES:
            ACCENT, ACCENT2 = PALETTES[name]
            _current_palette = name
        else:
            ACCENT, ACCENT2 = PALETTES[DEFAULT_PALETTE]
            _current_palette = DEFAULT_PALETTE
    else:
        ACCENT = normalize_hex(accent, ACCENT)
        ACCENT2 = normalize_hex(accent2, auto_secondary(ACCENT))
        preset = PALETTES.get(name)
        if preset and preset[0].upper() == ACCENT:
            _current_palette = name
            ACCENT2 = preset[1]
        else:
            _current_palette = "自定义"
    _derive()
    return appearance()


def apply_appearance(data) -> dict:
    """从 settings.json 的 appearance 字段恢复配色（容错）。"""
    if not isinstance(data, dict):
        return appearance()
    name = data.get("name")
    accent = data.get("accent")
    accent2 = data.get("accent2")
    if accent is None and name not in PALETTES:
        return apply_palette()
    return apply_palette(name, accent, accent2)


_derive()


_DESIGN_SCALING = 96.0 / 72.0  # 界面按 96 DPI（100% 缩放）设计


def setup(root) -> None:
    """创建任何控件之前调用：校准缩放、挑字体并安装全部 ttk 样式。"""
    global _FAMILY, _MONO_FAMILY, _ready
    _normalize_scaling(root)
    if not _ready:
        _pick_fonts(root)
        _ready = True
    _install_styles(root)


def _normalize_scaling(root) -> None:
    """把 Tk 字号缩放固定到 96 DPI 基准。

    main.py 会声明 system DPI aware，在 150% 缩放的屏幕上 Tk 会把 9pt 当成
    24px 渲染，而本界面的列宽、内边距、1280x820 窗口全是固定像素，文字一放
    大就会出现“时长 0:04.”之类的截断。这里统一按 96 DPI 布局，高 DPI 屏上
    文字仍然清晰，且任何缩放下版式稳定。
    """
    try:
        current = float(root.tk.call("tk", "scaling"))
    except Exception:
        return
    if current < 0.1 or abs(current - _DESIGN_SCALING) < 0.01:
        return
    try:
        root.tk.call("tk", "scaling", _DESIGN_SCALING)
    except Exception:
        pass


def _pick_fonts(root) -> None:
    global _FAMILY, _MONO_FAMILY
    try:
        import tkinter.font as tkfont
        families = {str(name).lower() for name in tkfont.families(root)}
    except Exception:
        families = set()
    for candidate in ("Microsoft YaHei UI", "Microsoft YaHei", "微软雅黑", "Segoe UI"):
        if candidate.lower() in families:
            _FAMILY = candidate
            break
    for candidate in ("Consolas", "Cascadia Mono", "Courier New"):
        if candidate.lower() in families:
            _MONO_FAMILY = candidate
            break


def _install_styles(root) -> None:
    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass

    # 全局默认 --------------------------------------------------------------
    style.configure(
        ".", background=BG, foreground=TEXT, fieldbackground=FIELD,
        bordercolor=LINE, focuscolor=ACCENT, troughcolor=FIELD,
        selectbackground=ACCENT, selectforeground=ON_ACCENT,
        font=font(10),
    )

    # 按钮 ------------------------------------------------------------------
    style.configure(
        "TButton", background=CARD_HI, foreground=TEXT, bordercolor=LINE,
        lightcolor=CARD_HI, darkcolor=CARD_HI, borderwidth=1, relief="flat",
        padding=(12, 6), font=font(9),
    )
    style.map(
        "TButton",
        background=[("disabled", PANEL), ("pressed", "#243147"), ("active", "#22304A")],
        foreground=[("disabled", DIM), ("pressed", TEXT)],
        bordercolor=[("active", ACCENT_DIM)],
        lightcolor=[("active", CARD_HI)],
        darkcolor=[("active", CARD_HI)],
    )

    # 主行动按钮（薄荷实心）
    style.configure(
        "Accent.TButton", background=ACCENT, foreground=ON_ACCENT,
        bordercolor=ACCENT, lightcolor=ACCENT, darkcolor=ACCENT_DIM,
        borderwidth=1, relief="flat", padding=(18, 7), font=font(10, "bold"),
    )
    style.map(
        "Accent.TButton",
        background=[("disabled", lerp_color(ACCENT, BG, 0.72)),
                    ("pressed", ACCENT_DIM), ("active", ACCENT_LIGHT)],
        foreground=[("disabled", DIM)],
        bordercolor=[("active", ACCENT_LIGHT)],
        lightcolor=[("active", ACCENT_LIGHT)],
        darkcolor=[("active", ACCENT_DIM)],
    )

    # 次要按钮
    style.configure(
        "Soft.TButton", background=ACCENT_SOFT, foreground=ACCENT,
        bordercolor=ACCENT_SOFT_BORDER, lightcolor=ACCENT_SOFT,
        darkcolor=ACCENT_SOFT,
        borderwidth=1, relief="flat", padding=(14, 6), font=font(9),
    )
    style.map(
        "Soft.TButton",
        background=[("disabled", PANEL),
                    ("active", lerp_color(ACCENT, CARD, 0.80)),
                    ("pressed", lerp_color(ACCENT, BG, 0.75))],
        foreground=[("disabled", DIM), ("active", ACCENT_LIGHT)],
        bordercolor=[("active", ACCENT_DIM)],
        lightcolor=[("active", lerp_color(ACCENT, CARD, 0.80))],
        darkcolor=[("active", lerp_color(ACCENT, BG, 0.75))],
    )

    # 幽灵按钮（底色贴近面板）
    style.configure(
        "Ghost.TButton", background=PANEL, foreground=MUTED,
        bordercolor=LINE, lightcolor=PANEL, darkcolor=PANEL,
        borderwidth=1, relief="flat", padding=(12, 6), font=font(9),
    )
    style.map(
        "Ghost.TButton",
        background=[("disabled", BG), ("active", CARD_HI), ("pressed", CARD)],
        foreground=[("disabled", "#3E4A5E"), ("active", TEXT)],
        bordercolor=[("active", LINE)],
        lightcolor=[("active", CARD_HI)],
        darkcolor=[("active", CARD)],
    )

    # 危险 / 取消
    style.configure(
        "Danger.TButton", background="#2A1620", foreground=ERR,
        bordercolor="#4A2533", lightcolor="#2A1620", darkcolor="#2A1620",
        borderwidth=1, relief="flat", padding=(14, 6), font=font(9),
    )
    style.map(
        "Danger.TButton",
        background=[("disabled", PANEL), ("active", "#3A1D2A")],
        foreground=[("disabled", "#5A3A46")],
        bordercolor=[("active", ERR)],
        lightcolor=[("active", "#3A1D2A")],
        darkcolor=[("active", "#2A1620")],
    )

    # 链接式（日志）
    style.configure(
        "Link.TButton", background=PANEL, foreground=ACCENT2,
        bordercolor=LINE, lightcolor=PANEL, darkcolor=PANEL,
        borderwidth=1, relief="flat", padding=(12, 6), font=font(9),
    )
    style.map(
        "Link.TButton",
        background=[("active", CARD_HI)],
        foreground=[("active", lerp_color(ACCENT2, "#FFFFFF", 0.25))],
        bordercolor=[("active", ACCENT2)],
        lightcolor=[("active", CARD_HI)],
        darkcolor=[("active", CARD)],
    )

    # 输入框 ----------------------------------------------------------------
    style.configure(
        "TEntry", fieldbackground=FIELD, foreground=TEXT, insertcolor=ACCENT,
        bordercolor=LINE, lightcolor=LINE, darkcolor=LINE,
        borderwidth=1, relief="flat", padding=(7, 5), font=font(9),
    )
    style.map(
        "TEntry",
        bordercolor=[("focus", ACCENT)],
        lightcolor=[("focus", ACCENT)],
        darkcolor=[("focus", ACCENT)],
        fieldbackground=[("disabled", PANEL)],
        foreground=[("disabled", DIM)],
    )

    # 下拉框 ----------------------------------------------------------------
    style.configure(
        "TCombobox", fieldbackground=FIELD, background=CARD_HI, foreground=TEXT,
        arrowcolor=MUTED, bordercolor=LINE, lightcolor=CARD_HI, darkcolor=CARD_HI,
        borderwidth=1, relief="flat", padding=(7, 4), font=font(9),
    )
    style.map(
        "TCombobox",
        fieldbackground=[("readonly", FIELD), ("disabled", PANEL)],
        foreground=[("readonly", TEXT), ("disabled", DIM)],
        background=[("active", CARD_HI)],
        arrowcolor=[("disabled", "#3E4A5E")],
        bordercolor=[("focus", ACCENT), ("hover", ACCENT_DIM)],
        selectbackground=[("readonly", FIELD)],
        selectforeground=[("readonly", TEXT)],
        lightcolor=[("active", CARD_HI)],
        darkcolor=[("active", CARD_HI)],
    )
    try:
        root.option_add("*TCombobox*Listbox.background", FIELD)
        root.option_add("*TCombobox*Listbox.foreground", TEXT)
        root.option_add("*TCombobox*Listbox.selectBackground", ACCENT)
        root.option_add("*TCombobox*Listbox.selectForeground", ON_ACCENT)
        root.option_add("*TCombobox*Listbox.borderWidth", 0)
        root.option_add("*TCombobox*Listbox.font", font(9))
    except Exception:
        pass

    # 滚动条 ----------------------------------------------------------------
    # 窄轨道 + 深色滑块：trough 比面板更深（下沉感），thumb 比 trough 亮两档，
    # 保证在 PANEL / CARD / FIELD 三种底色上都清晰可辨（clam 默认是浅灰）。
    # 去掉 clam 的上下箭头按钮（否则两端各有一个浅色小方块，页面像默认控件），
    # 只保留 trough + thumb 的现代窄滚动条。
    for _name, _prefix, _sticky in (
            ("Vertical.TScrollbar", "Vertical", "ns"),
            ("Horizontal.TScrollbar", "Horizontal", "ew")):
        try:
            style.layout(_name, [
                ("%s.Scrollbar.trough" % _prefix, {
                    "sticky": _sticky,
                    "children": [
                        ("%s.Scrollbar.thumb" % _prefix,
                         {"expand": "1", "sticky": "nswe"}),
                    ],
                }),
            ])
        except Exception:
            pass
    style.configure(
        "Vertical.TScrollbar", background="#2C3A52", troughcolor="#0A0F18",
        bordercolor="#0A0F18", arrowcolor="#5E708C",
        lightcolor="#2C3A52", darkcolor="#2C3A52",
        borderwidth=0, relief="flat", arrowsize=10, gripcount=0,
    )
    style.map(
        "Vertical.TScrollbar",
        background=[("disabled", "#1A2231"), ("active", "#41546F"),
                    ("pressed", ACCENT_DIM)],
        arrowcolor=[("disabled", "#2E394B"), ("active", TEXT)],
        lightcolor=[("active", "#4A5E7C")],
        darkcolor=[("active", "#2C3A52")],
    )

    # 进度条 ----------------------------------------------------------------
    # trough 比底部面板更暗 + 1px 边框，空槽也看得见（之前与面板同色导致“隐形”）。
    style.configure(
        "Accent.Horizontal.TProgressbar", troughcolor="#080C13", background=ACCENT,
        lightcolor=ACCENT_LIGHT, darkcolor=ACCENT_DIM, bordercolor=LINE,
        borderwidth=1, relief="flat", thickness=9,
    )

    # 文件队列表格 ----------------------------------------------------------
    # 去掉 Treeview.field 元素（Windows/clam 会画白底 1px 外框），只保留树区域。
    try:
        style.layout("Queue.Treeview", [
            ("Queue.Treeview.treearea", {"sticky": "nswe"}),
        ])
    except Exception:
        pass
    style.configure(
        "Queue.Treeview", background=PANEL, fieldbackground=PANEL, foreground=TEXT,
        bordercolor=PANEL, borderwidth=0, relief="flat", rowheight=35, font=font(9),
    )
    style.map(
        "Queue.Treeview",
        background=[("selected", ACCENT)],
        foreground=[("selected", ON_ACCENT)],
    )
    style.configure(
        "Queue.Treeview.Heading", background=CARD, foreground=MUTED,
        bordercolor=CARD, lightcolor=CARD, darkcolor=CARD,
        borderwidth=0, relief="flat", padding=(6, 6), font=font(9, "bold"),
    )
    style.map(
        "Queue.Treeview.Heading",
        background=[("active", CARD_HI)],
        foreground=[("active", TEXT)],
    )

    # 分隔线 ----------------------------------------------------------------
    style.configure("TSeparator", background=LINE)
    style.configure("TFrame", background=BG)
    style.configure("TLabel", background=BG, foreground=TEXT, font=font(10))
    style.configure("TCheckbutton", background=CARD, foreground=TEXT, font=font(9))
