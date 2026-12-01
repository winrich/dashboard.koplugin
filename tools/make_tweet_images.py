# -*- coding: utf-8 -*-
"""生成桌面看板 v3.21 推文配图（e-ink 黑白极简风）。"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "assets")
os.makedirs(OUT, exist_ok=True)

FONT = "C:/Windows/Fonts/msyh.ttc"
FONT_BD = "C:/Windows/Fonts/msyhbd.ttc"

def f(size, bold=False):
    return ImageFont.truetype(FONT_BD if bold else FONT, size)

# e-ink palette
INK = "#111111"
GRAY = "#666666"
LGRAY = "#BBBBBB"
PAPER = "#F4F4F4"
CARD = "#FFFFFF"
LINE = "#DDDDDD"


def rounded_card(draw, box, fill=CARD, outline=LINE, radius=14, width=2):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- 竖版主图
def make_poster():
    W, H = 1080, 1600
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # header band
    d.rectangle((0, 0, W, 8), fill=INK)
    d.text((72, 70), "桌面看板", font=f(78, True), fill=INK)
    d.text((74, 176), "Kindle · KOReader 全屏电子墨水看板", font=f(30), fill=GRAY)

    # version badge
    bx = 72
    d.rounded_rectangle((bx, 236, bx+150, 288), radius=10, fill=INK)
    d.text((bx+24, 246), "v3.21", font=f(30, True), fill=CARD)
    d.text((bx+176, 248), "开源免费 · 持续更新", font=f(26), fill=GRAY)

    # hero device shot (portrait preview) cropped to card
    shot = Image.open(os.path.join(ROOT, "preview", "portrait-1.png")).convert("RGB")
    sw, sh = shot.size
    target_w = 430
    target_h = int(sh * target_w / sw)
    shot = shot.resize((target_w, target_h), Image.LANCZOS)
    sx, sy = 72, 330
    img.paste(shot, (sx, sy))
    d.rectangle((sx, sy, sx+target_w, sy+target_h), outline=LINE, width=2)

    # right side highlight cards
    rx = sx + target_w + 36
    rw = W - rx - 72
    highlights = [
        ("01", "App Store 安装", "需先装 App Store 插件\n搜 dashboard 一键装/更新"),
        ("02", "城市自定义", "城市名自动查坐标\n境外可手填经纬度"),
        ("03", "横屏等宽布局", "B/C 两区等宽\n11 组件自由搭配"),
    ]
    cy = sy
    for num, title, sub in highlights:
        ch = 176
        rounded_card(d, (rx, cy, rx+rw, cy+ch))
        d.text((rx+22, cy+16), num, font=f(24, True), fill=LGRAY)
        d.text((rx+22, cy+50), title, font=f(31, True), fill=INK)
        d.text((rx+22, cy+100), sub, font=f(21), fill=GRAY, spacing=6)
        cy += ch + 20

    # divider
    d.line((72, sy+target_h+40, W-72, sy+target_h+40), fill=LINE, width=2)

    # feature grid below
    fy = sy + target_h + 74
    d.text((72, fy), "一屏看完", font=f(38, True), fill=INK)
    d.text((72, fy+56), "时钟 · 天气 · 农历节气 · 月历 · 倒数日 · 待办 · 在读进度", font=f(24), fill=GRAY)

    feats = [
        ("v3.4–v3.10", "取消今日行动 · 倒数日分栏 · 竖屏 A/B 等高 · 组件统一"),
        ("v3.11–v3.17", "地理编码查城市 · 重名候选 · 修 PW3 输入崩溃"),
        ("v3.18", "空气明细六格与农历行「整行不显示」修复"),
        ("v3.19–v3.21", "App Store 安装更新 · README 修复 · 横屏等宽合集"),
    ]
    gy = fy + 118
    for ver, desc in feats:
        d.text((74, gy), ver, font=f(23, True), fill=INK)
        d.text((330, gy), desc, font=f(22), fill=GRAY)
        d.line((74, gy+38, W-72, gy+38), fill=LINE, width=1)
        gy += 62

    # footer
    d.rectangle((0, H-120, W, H), fill=INK)
    d.text((72, H-84), "GitHub · winrich/dashboard.koplugin", font=f(28, True), fill=CARD)
    d.text((W-300, H-80), "⭐ Star 支持", font=f(24), fill=CARD)

    path = os.path.join(OUT, "tweet_poster.png")
    img.save(path, quality=95)
    print("saved", path, img.size)


# ---------------------------------------------------------------- 横版细节图
def make_landscape():
    W, H = 1600, 1420
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle((0, 0, W, 8), fill=INK)
    d.text((72, 60), "桌面看板 · 横屏布局", font=f(58, True), fill=INK)
    d.text((74, 146), "A 区时钟天气 · B/C 等宽双卡 · 11 组件自由搭配", font=f(27), fill=GRAY)

    shot = Image.open(os.path.join(ROOT, "preview", "landscape_bc", "real", "bc-b-lunar_term.png")).convert("RGB")
    target_w = 1456
    target_h = int(shot.height * target_w / shot.width)  # ~1078
    shot = shot.resize((target_w, target_h), Image.LANCZOS)
    sx, sy = 72, 200
    img.paste(shot, (sx, sy))
    d.rectangle((sx, sy, sx+target_w, sy+target_h), outline=LINE, width=2)

    fy = sy + target_h + 40
    cols = [
        ("时钟天气", "大字时钟 + 城市天气 + 体感温度"),
        ("农历节气", "干支 · 节气进度 · 日出日落 · AQI"),
        ("月历", "当月日历 · 今天/节气标记"),
        ("自由搭配", "横屏 B/C 等宽，11 组件任选"),
    ]
    cw = (W - 144) // 4
    for i, (t, s) in enumerate(cols):
        x = 72 + i*cw
        d.text((x+10, fy), t, font=f(27, True), fill=INK)
        d.text((x+10, fy+44), s, font=f(19), fill=GRAY, spacing=4)

    path = os.path.join(OUT, "tweet_landscape.png")
    img.save(path, quality=95)
    print("saved", path, img.size)


if __name__ == "__main__":
    make_poster()
    make_landscape()
