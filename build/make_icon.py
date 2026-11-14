#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成「声匠 SoundSmith」应用图标 assets/app.ico。

设计：深色圆角方底（#141B29 -> #090C13 渐变）+ 薄荷色波形柱（#7AF7E2 -> #1ABEA8），
外圈一圈薄荷描边，保证在深色/浅色任务栏上都能看清。
输出 16/32/48/64/128/256 六个尺寸，全部单独超采样绘制后降采样，避免小尺寸糊成一团。

本脚本只在构建机上运行，需要 Pillow（运行时不依赖）：

    python build/make_icon.py

产物：
    assets/app.ico           —— 六个尺寸的 Windows 图标
    assets/icon_preview.png  —— 256px 预览图（仅用于 README / 人工检查）
"""
from __future__ import annotations

import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFilter
except ImportError:  # pragma: no cover - 构建机环境问题
    sys.exit("缺少 Pillow：请先执行  python -m pip install pillow  （仅构建机需要）")

ROOT = Path(__file__).resolve().parents[1]
OUT_ICO = ROOT / "assets" / "app.ico"
OUT_PREVIEW = ROOT / "assets" / "icon_preview.png"

SIZES = (16, 32, 48, 64, 128, 256)

# 调色板（与界面主题一致）
BG_TOP = (20, 27, 41)        # #141B29
BG_BOTTOM = (9, 12, 19)      # #090C13
RING = (55, 224, 196)        # #37E0C4 主色薄荷
MINT_TOP = (122, 247, 226)   # #7AF7E2
MINT_BOTTOM = (26, 190, 168) # #1ABEA8
GLOW = (55, 224, 196)


def _supersample(size: int) -> int:
    """小图标用 8 倍超采样，大图标 4 倍即可。"""
    return 8 if size <= 64 else 4


def _vertical_gradient(size: int, top, bottom) -> Image.Image:
    """生成竖向线性渐变正方形。"""
    grad = Image.new("RGBA", (size, size))
    px = grad.load()
    for y in range(size):
        t = y / max(1, size - 1)
        px_row = tuple(int(top[i] * (1.0 - t) + bottom[i] * t) for i in range(3)) + (255,)
        for x in range(size):
            px[x, y] = px_row
    return grad


def _rounded_mask(size: int, radius: int) -> Image.Image:
    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=255)
    return mask


def _bar_heights(count: int) -> tuple[float, ...]:
    """波形柱高度（相对边长，已对称居中）。"""
    if count == 3:
        return (0.34, 0.58, 0.34)
    if count == 5:
        return (0.20, 0.42, 0.56, 0.42, 0.20)
    return (0.16, 0.30, 0.45, 0.56, 0.45, 0.30, 0.16)


def render(size: int) -> Image.Image:
    """按目标尺寸绘制一张 RGBA 图标（先超采样再降采样）。"""
    ss = _supersample(size)
    canvas = size * ss

    icon = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
    radius = round(canvas * 0.215)
    icon.paste(_vertical_gradient(canvas, BG_TOP, BG_BOTTOM), (0, 0), _rounded_mask(canvas, radius))

    draw = ImageDraw.Draw(icon)

    # 描边：最终 1px(<=32) / 2px(<=64) / 3px(<=128) / 4px(256)
    ring_px = 1 if size <= 32 else 2 if size <= 64 else 3 if size <= 128 else 4
    ring = ring_px * ss
    inset = max(1, ring // 2)
    draw.rounded_rectangle(
        (inset, inset, canvas - 1 - inset, canvas - 1 - inset),
        radius=max(1, radius - inset),
        outline=RING + (210,),
        width=ring,
    )

    # 波形柱布局
    if size <= 20:
        count = 3
    elif size < 48:
        count = 5
    else:
        count = 7
    heights = _bar_heights(count)
    span = canvas * 0.66
    bar_w = span / (count + (count - 1) * 0.7)
    gap = bar_w * 0.7
    x0 = (canvas - (count * bar_w + (count - 1) * gap)) / 2.0

    bar_mask = Image.new("L", (canvas, canvas), 0)
    mask_draw = ImageDraw.Draw(bar_mask)
    for index, ratio in enumerate(heights):
        bar_h = max(bar_w, ratio * canvas)
        x = x0 + index * (bar_w + gap)
        y = (canvas - bar_h) / 2.0
        mask_draw.rounded_rectangle(
            (round(x), round(y), round(x + bar_w), round(y + bar_h)),
            radius=round(bar_w / 2.0),
            fill=255,
        )

    # 大尺寸加一层柔和辉光，小尺寸省略以免发糊
    if size >= 64:
        glow = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
        glow.paste(GLOW + (110,), (0, 0), bar_mask.filter(ImageFilter.GaussianBlur(canvas * 0.035)))
        icon.alpha_composite(glow)

    mint = _vertical_gradient(canvas, MINT_TOP, MINT_BOTTOM)
    icon.paste(mint, (0, 0), bar_mask)

    return icon.resize((size, size), Image.LANCZOS)


def main() -> int:
    OUT_ICO.parent.mkdir(parents=True, exist_ok=True)
    frames = [render(size) for size in SIZES]
    base = frames[-1]  # 256，作为保存时的基准图
    base.save(OUT_ICO, format="ICO", sizes=[(s, s) for s in SIZES], append_images=frames[:-1])
    base.save(OUT_PREVIEW, format="PNG")

    with Image.open(OUT_ICO) as check:
        got = sorted(check.info.get("sizes", set()))
    print("已生成：" + str(OUT_ICO))
    print("  ico 尺寸：" + ", ".join(str(s) for s in got) + "  （文件 %d 字节）" % OUT_ICO.stat().st_size)
    print("  预览图：" + str(OUT_PREVIEW))
    if got != sorted((s, s) for s in SIZES):
        print("警告：ICO 内尺寸与预期不一致：" + repr(got))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
