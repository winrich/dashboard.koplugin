#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""临时评估：竖屏 A/B 等高后，把每个可进 A/B 的组件单独渲染成卡片图拼总览。
用法：python tools/_eval_zone_ab.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import render_board as RB
from PIL import Image, ImageDraw, ImageFont

# 竖屏各区可用组件（对照 main.lua COMPONENTS 白名单）。
# v3.17 起 A/B 等高同宽、备选集合相同：两区都是这 12 个组件。
AB_COMPS = ["clock_weather", "clock_big", "weather_big", "lunar_term", "calendar",
            "weather_today_3d", "forecast_week", "reading_now", "sun_moon",
            "air_detail", "countdown", "todo"]
A_COMPS = AB_COMPS
B_COMPS = AB_COMPS
LABELS = {
    "clock_weather": "时钟天气", "clock_big": "大字时钟", "weather_big": "纯天气",
    "weather_today_3d": "今日+三日", "forecast_week": "一周预报", "reading_now": "在读卡",
    "countdown": "倒数日", "todo": "待办", "lunar_term": "农历节气", "calendar": "月历",
    "sun_moon": "日月", "air_detail": "空气明细",
}
# 用固定三件套填满 C 区，避免空区影响；目标组件放 A 或 B
FILL_A, FILL_B, FILL_C = "clock_weather", "todo", "stats_cells"


def shot_card(zones3, slot):
    """渲染整屏，裁出 A 或 B 卡片区域。返回灰度图。"""
    # STUB_ZONES 需要 6 个 id（竖 3 + 横 3），横屏给占位即可
    zones = zones3 + ["clock_weather", "todo", "stats_cells"]
    agenda = RB.agenda_block(RB.AGENDA)
    items = RB.grab(RB.NATIVE_W, RB.NATIVE_H, 0, zones, "zh", RB.POWER, RB.WIFI,
                    RB.READING, agenda)
    img = RB.draw_items(items, RB.NATIVE_W, RB.NATIVE_H)
    # 卡片矩形是 D tag（dimen 边框），按 y 排序取前三个 = A/B/C
    cards = sorted([it for it in items if it[0] == "D"], key=lambda t: t[2])
    if len(cards) < 3:
        raise SystemExit("没找到 3 个卡片边框 D tag")
    it = cards[0] if slot == "A" else cards[1]
    x, y, cw, ch = it[1], it[2], it[3], it[4]
    return img.crop((x, y, x + cw, y + ch)).convert("L")


def sheet(title, comps, slot, out_path):
    cols = 2
    tw = 500
    thumbs = []
    for c in comps:
        zones = ([c, FILL_B, FILL_C] if slot == "A"
                 else [FILL_A, c, FILL_C])
        card = shot_card(zones, slot)
        th = round(card.height * tw / card.width)
        thumbs.append((card.resize((tw, th), Image.LANCZOS), LABELS.get(c, c), th))
    label_h = 34
    cellw = tw + 24
    cellh = max(t[2] for t in thumbs) + label_h + 20
    rows = (len(thumbs) + cols - 1) // cols
    W = cols * cellw + 20
    H = 70 + rows * cellh + 20
    out = Image.new("L", (W, H), 0xF2)
    d = ImageDraw.Draw(out)
    try:
        f_title = ImageFont.truetype("C:/Windows/Fonts/msyhbd.ttc", 30)
        f_lab = ImageFont.truetype("C:/Windows/Fonts/simhei.ttf", 22)
    except Exception:
        f_title = f_lab = ImageFont.load_default()
    d.text((20, 20), title, font=f_title, fill=0)
    for i, (im, lab, th) in enumerate(thumbs):
        r, c = divmod(i, cols)
        x, y = 20 + c * cellw, 70 + r * cellh
        out.paste(im, (x, y))
        d.rectangle([x, y, x + im.width - 1, y + im.height - 1], outline=0x90, width=2)
        d.text((x + 4, y + im.height + 4), "%s  (%s)" % (lab, comps[i]), font=f_lab, fill=0x22)
    out.save(out_path, optimize=True)
    print("[SHEET]", out_path, out.size)


def main():
    dst = os.path.join(RB.OUT_DIR, "_zone_eval_ab")
    os.makedirs(dst, exist_ok=True)
    sheet("竖屏 A 区等高 258 · 各组件效果", A_COMPS, "A",
          os.path.join(dst, "zoneA_258.png"))
    sheet("竖屏 B 区等高 258 · 各组件效果", B_COMPS, "B",
          os.path.join(dst, "zoneB_258.png"))


if __name__ == "__main__":
    main()
