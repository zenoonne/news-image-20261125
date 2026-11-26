"""Render the news-image-20261125 front page: Wednesday 25 November 2026.

Pillow only, no network, deterministic. Writes entry.png (1024x1024).
"""
import os
from PIL import Image, ImageDraw, ImageFont

import worldmap

W = H = 1024
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

INK = (18, 18, 20)
PAPER = (250, 248, 241)
RED = (168, 28, 42)
BLUE = (26, 62, 128)
GREY = (104, 104, 106)
LINE = (40, 40, 44)

REGION = {
    "AFRICA": (198, 118, 30),
    "AMERICAS": (36, 92, 172),
    "ASIA-PACIFIC": (28, 138, 116),
    "EUROPE": (122, 52, 150),
    "MIDEAST": (176, 138, 26),
    "WORLD": (92, 92, 96),
}
CONF = {
    "REPORTED": (34, 120, 60),
    "FORECAST": (150, 96, 20),
    "CLAIM": (168, 28, 42),
}


def font(size, bold=True):
    return ImageFont.truetype(FB if bold else FR, size)


def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fits(draw, text, fnt, maxw, maxlines):
    ls = wrap(draw, text, fnt, maxw)
    if len(ls) <= maxlines:
        return ls
    ls = ls[:maxlines]
    last = ls[-1]
    while last and draw.textlength(last + "\u2026", font=fnt) > maxw:
        last = last[:-1]
    ls[-1] = last + "\u2026"
    return ls


def text_block(draw, x, y, text, fnt, fill, maxw, maxlines, gap=2):
    lh = fnt.size + gap
    for i, ln in enumerate(fits(draw, text, fnt, maxw, maxlines)):
        draw.text((x, y + i * lh), ln, font=fnt, fill=fill)
    return y + min(len(wrap(draw, text, fnt, maxw)), maxlines) * lh


def tag(draw, x, y, label, color, fnt):
    wd = draw.textlength(label, font=fnt) + 8
    ht = fnt.size + 5
    draw.rectangle([x, y, x + wd, y + ht], fill=color)
    draw.text((x + 4, y + 2), label, font=fnt, fill=(255, 255, 255))
    return wd, ht


def panel(draw, box, title, title_color=INK):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=PAPER, outline=LINE, width=2)
    fnt = font(15)
    draw.rectangle([x0, y0, x1, y0 + 22], fill=title_color)
    draw.text((x0 + 7, y0 + 3), title, font=fnt, fill=(255, 255, 255))
    return (x0 + 7, y0 + 28, x1 - 7, y1 - 4)


# ---------------------------------------------------------------- scenes ---

def _sky(d, b, top, bot):
    x0, y0, x1, y1 = b
    h = y1 - y0
    for i in range(h):
        t = i / max(1, h - 1)
        d.line([(x0, y0 + i), (x1, y0 + i)],
               fill=tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3)))


def _flag(d, x, y, w, h, bands, vertical=True, emblem=None):
    """bands: list of colors filling the flag in stripes or columns."""
    n = len(bands)
    for i, c in enumerate(bands):
        if vertical:
            xa = x + i * w / n
            d.rectangle([xa, y, xa + w / n, y + h], fill=c)
        else:
            ya = y + i * h / n
            d.rectangle([x, ya, x + w, ya + h / n], fill=c)
    d.rectangle([x, y, x + w, y + h], outline=(20, 20, 20), width=1)
    if emblem:
        emblem(d, x, y, w, h)


def scene(kind, d, b):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0

    if kind == "cairo":
        _sky(d, b, (96, 42, 30), (232, 150, 70))
        d.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(56, 52, 50))         # road
        for i in range(6):                                                  # buildings
            bx = x0 + 6 + i * (w / 6)
            bh = h * (0.18 + 0.05 * (i % 3))
            d.rectangle([bx, y0 + h * 0.62 - bh, bx + w / 8, y0 + h * 0.62], fill=(44, 40, 46))
        d.rounded_rectangle([x0 + w * 0.30, y0 + h * 0.50, x0 + w * 0.74, y0 + h * 0.68],
                            radius=5, fill=(210, 214, 218), outline=(30, 30, 30))  # tanker
        d.rectangle([x0 + w * 0.70, y0 + h * 0.55, x0 + w * 0.82, y0 + h * 0.66], fill=(180, 60, 40))
        for cx in (x0 + w * 0.40, x0 + w * 0.62):
            d.ellipse([cx, y0 + h * 0.66, cx + w * 0.10, y0 + h * 0.78], fill=(24, 24, 26))
        for i, (fx, fs) in enumerate([(0.18, 0.30), (0.30, 0.44), (0.42, 0.34)]):
            d.polygon([(x0 + w * fx, y0 + h * 0.62),
                       (x0 + w * (fx + fs * 0.28), y0 + h * (0.62 - fs)),
                       (x0 + w * (fx + fs * 0.55), y0 + h * 0.62)], fill=(240, 150, 40))
            d.polygon([(x0 + w * (fx + 0.04), y0 + h * 0.62),
                       (x0 + w * (fx + fs * 0.22), y0 + h * (0.62 - fs * 0.62)),
                       (x0 + w * (fx + fs * 0.42), y0 + h * 0.62)], fill=(250, 220, 90))
        for i in range(5):
            d.ellipse([x0 + w * (0.22 + i * 0.09), y0 + h * (0.10 - i * 0.005),
                       x0 + w * (0.42 + i * 0.09), y0 + h * (0.40 - i * 0.005)],
                      fill=(70, 62, 60))
        d.text((x0 + 5, y1 - 15), "GIZA RING ROAD", font=font(10), fill=(255, 240, 220))

    elif kind == "space":
        _sky(d, b, (6, 10, 34), (24, 30, 66))
        for sx, sy in [(0.12, 0.2), (0.28, 0.12), (0.5, 0.24), (0.72, 0.14),
                       (0.86, 0.3), (0.62, 0.4), (0.2, 0.45), (0.4, 0.08)]:
            d.ellipse([x0 + w * sx, y0 + h * sy, x0 + w * sx + 2, y0 + h * sy + 2], fill=(255, 255, 255))
        d.ellipse([x0 - w * 0.15, y0 + h * 0.62, x0 + w * 1.15, y0 + h * 1.5], fill=(40, 110, 190))
        d.ellipse([x0 + w * 0.05, y0 + h * 0.70, x0 + w * 0.55, y0 + h * 1.1], fill=(60, 150, 90))
        # Tiangong: central module + solar panels
        d.rectangle([x0 + w * 0.44, y0 + h * 0.34, x0 + w * 0.60, y0 + h * 0.46], fill=(210, 214, 220), outline=(20, 20, 20))
        d.rectangle([x0 + w * 0.30, y0 + h * 0.37, x0 + w * 0.44, y0 + h * 0.43], fill=(30, 60, 120), outline=(20, 20, 20))
        d.rectangle([x0 + w * 0.60, y0 + h * 0.37, x0 + w * 0.74, y0 + h * 0.43], fill=(30, 60, 120), outline=(20, 20, 20))
        d.ellipse([x0 + w * 0.47, y0 + h * 0.40, x0 + w * 0.53, y0 + h * 0.46], fill=(90, 170, 220))  # window
        # small docking craft
        d.ellipse([x0 + w * 0.68, y0 + h * 0.52, x0 + w * 0.78, y0 + h * 0.60], fill=(200, 200, 205))
        _flag(d, x0 + w * 0.05, y0 + h * 0.05, w * 0.16, h * 0.13, [(16, 62, 40)], False)

    else:  # huawei courthouse
        _sky(d, b, (120, 150, 185), (200, 214, 228))
        d.rectangle([x0 + w * 0.12, y0 + h * 0.30, x0 + w * 0.88, y0 + h * 0.82], fill=(226, 222, 210), outline=(30, 30, 30))
        d.polygon([(x0 + w * 0.08, y0 + h * 0.30), (x0 + w * 0.5, y0 + h * 0.10), (x0 + w * 0.92, y0 + h * 0.30)],
                  fill=(206, 200, 186), outline=(30, 30, 30))
        for i in range(5):
            cx = x0 + w * (0.20 + i * 0.15)
            d.rectangle([cx, y0 + h * 0.38, cx + w * 0.06, y0 + h * 0.74], fill=(240, 238, 230), outline=(60, 60, 60))
        d.rectangle([x0 + w * 0.12, y0 + h * 0.74, x0 + w * 0.88, y0 + h * 0.82], fill=(200, 196, 184), outline=(30, 30, 30))
        _flag(d, x0 + w * 0.40, y0 + h * 0.55, w * 0.22, h * 0.20,
              [(178, 34, 52), (255, 255, 255), (178, 34, 52)], True)
        d.polygon([(x0 + w * 0.12, y0 + h * 0.83), (x0 + w * 0.30, y0 + h * 0.83),
                   (x0 + w * 0.26, y0 + h * 0.98), (x0 + w * 0.08, y0 + h * 0.98)], fill=(150, 146, 138))
        for i in range(3):
            d.line([(x0 + w * (0.82 + i * 0.02), y0 + h * 0.16), (x0 + w * 1.0, y0 + h * (0.06 + i * 0.06))],
                   fill=(200, 205, 212), width=2)
        d.text((x0 + w * 0.10, y0 + h * 0.02), "VERDICT", font=font(11), fill=(150, 20, 30))


def small(kind, d, b):
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    if kind == "refinery":
        _sky(d, b, (108, 60, 44), (226, 168, 96))
        for i in range(3):
            tx = x0 + w * (0.12 + i * 0.24)
            d.rectangle([tx, y0 + h * 0.45, tx + w * 0.16, y0 + h * 0.86], fill=(200, 204, 208), outline=(30, 30, 30))
            d.ellipse([tx, y0 + h * 0.38, tx + w * 0.16, y0 + h * 0.52], fill=(180, 184, 190), outline=(30, 30, 30))
        d.polygon([(x0 + w * 0.72, y0 + h * 0.55), (x0 + w * 0.82, y0 + h * 0.10), (x0 + w * 0.92, y0 + h * 0.55)], fill=(240, 150, 40))
        d.polygon([(x0 + w * 0.76, y0 + h * 0.55), (x0 + w * 0.82, y0 + h * 0.24), (x0 + w * 0.88, y0 + h * 0.55)], fill=(250, 220, 90))
        for i in range(3):
            d.ellipse([x0 + w * (0.60 + i * 0.10), y0 + h * 0.04, x0 + w * (0.74 + i * 0.10), y0 + h * 0.18], fill=(72, 64, 62))
        d.text((x0 + 3, y1 - 13), "RAS TANURA", font=font(9), fill=(255, 240, 220))

    elif kind == "gaza":
        _sky(d, b, (150, 120, 90), (222, 196, 150))
        d.rectangle([x0, y0 + h * 0.80, x1, y1], fill=(150, 132, 108))
        for i in range(4):
            bx = x0 + w * (0.05 + i * 0.24)
            bh = h * (0.30 + 0.06 * (i % 2))
            d.rectangle([bx, y0 + h * 0.80 - bh, bx + w * 0.18, y0 + h * 0.80], fill=(176, 160, 138), outline=(60, 50, 40))
        d.polygon([(x0 + w * 0.50, y0 + h * 0.80), (x0 + w * 0.62, y0 + h * 0.34), (x0 + w * 0.74, y0 + h * 0.80)], fill=(70, 62, 58))
        for i in range(3):
            d.ellipse([x0 + w * (0.40 + i * 0.10), y0 + h * 0.06, x0 + w * (0.60 + i * 0.10), y0 + h * 0.26], fill=(84, 76, 70))
        d.rectangle([x0 + w * 0.02, y0 + h * 0.62, x0 + w * 0.16, y0 + h * 0.80], fill=(240, 240, 240), outline=(200, 30, 30))
        d.text((x0 + 3, y1 - 13), "AL-SHATI CAMP", font=font(9), fill=(80, 40, 20))

    elif kind == "athens":
        _sky(d, b, (150, 170, 200), (220, 226, 234))
        d.polygon([(x0 + w * 0.10, y0 + h * 0.42), (x0 + w * 0.30, y0 + h * 0.22), (x0 + w * 0.50, y0 + h * 0.42)],
                  fill=(220, 214, 190), outline=(120, 110, 90))
        for i in range(4):
            cx = x0 + w * (0.16 + i * 0.09)
            d.rectangle([cx, y0 + h * 0.42, cx + w * 0.04, y0 + h * 0.60], fill=(230, 226, 210), outline=(120, 110, 90))
        d.rectangle([x0, y0 + h * 0.70, x1, y1], fill=(120, 120, 124))
        for i in range(11):
            cx = x0 + w * (0.05 + i * 0.086)
            d.ellipse([cx, y0 + h * (0.60 + 0.03 * (i % 3)), cx + w * 0.05, y0 + h * (0.78 + 0.03 * (i % 3))], fill=(60, 66, 120))
        d.rectangle([x0 + w * 0.30, y0 + h * 0.30, x0 + w * 0.84, y0 + h * 0.44], fill=(230, 226, 210), outline=(60, 60, 60))
        d.text((x0 + 3, y1 - 13), "ATHENS", font=font(9), fill=(20, 20, 40))

    elif kind == "perfume":
        _sky(d, b, (232, 210, 226), (250, 244, 240))
        d.polygon([(x0 + w * 0.40, y0 + h * 0.44), (x0 + w * 0.60, y0 + h * 0.44),
                   (x0 + w * 0.58, y0 + h * 0.90), (x0 + w * 0.42, y0 + h * 0.90)],
                  fill=(240, 170, 200), outline=(120, 40, 80))
        d.rectangle([x0 + w * 0.47, y0 + h * 0.30, x0 + w * 0.53, y0 + h * 0.46], fill=(200, 200, 206), outline=(120, 40, 80))
        d.rectangle([x0 + w * 0.46, y0 + h * 0.24, x0 + w * 0.54, y0 + h * 0.32], fill=(150, 150, 156), outline=(120, 40, 80))
        d.line([(x0 + w * 0.10, y0 + h * 0.78), (x0 + w * 0.32, y0 + h * 0.78)], fill=(120, 60, 90), width=3)
        d.text((x0 + w * 0.68, y0 + h * 0.34), "\u20ac", font=font(30), fill=(150, 40, 80))

    elif kind == "garment":
        _sky(d, b, (210, 226, 236), (244, 246, 248))
        d.rounded_rectangle([x0 + w * 0.08, y0 + h * 0.40, x0 + w * 0.66, y0 + h * 0.86],
                            radius=5, fill=(180, 186, 196), outline=(40, 40, 40))
        d.rectangle([x0 + w * 0.08, y0 + h * 0.62, x0 + w * 0.66, y0 + h * 0.70], fill=(150, 156, 166), outline=(40, 40, 40))
        d.polygon([(x0 + w * 0.30, y0 + h * 0.30), (x0 + w * 0.44, y0 + h * 0.30),
                   (x0 + w * 0.44, y0 + h * 0.44), (x0 + w * 0.30, y0 + h * 0.44)],
                  fill=(200, 60, 70), outline=(40, 40, 40))
        d.text((x0 + w * 0.70, y0 + h * 0.40), "Tk", font=font(20), fill=(20, 90, 60))
        d.text((x0 + w * 0.70, y0 + h * 0.66), "17k", font=font(16), fill=(20, 90, 60))

    elif kind == "dragon":
        _sky(d, b, (170, 190, 214), (224, 230, 238))
        _flag(d, x0 + w * 0.10, y0 + h * 0.24, w * 0.26, h * 0.30,
              [(20, 60, 120), (200, 40, 50), (20, 60, 120)], False)
        _flag(d, x0 + w * 0.60, y0 + h * 0.24, w * 0.26, h * 0.30,
              [(200, 30, 40), (255, 216, 60), (200, 30, 40)], True)
        for i in range(3):
            cx = x0 + w * (0.30 + i * 0.14)
            d.ellipse([cx, y0 + h * 0.70, cx + w * 0.06, y0 + h * 0.80], fill=(70, 90, 60))
            d.rectangle([cx + w * 0.005, y0 + h * 0.76, cx + w * 0.055, y0 + h * 0.96], fill=(80, 100, 66))
        d.text((x0 + 3, y1 - 13), "GOLDEN DRAGON", font=font(9), fill=(30, 40, 60))

    elif kind == "pacific":
        _sky(d, b, (90, 160, 200), (200, 226, 238))
        d.rectangle([x0, y0 + h * 0.66, x1, y1], fill=(50, 100, 150))
        d.ellipse([x0 + w * 0.30, y0 + h * 0.70, x0 + w * 0.70, y0 + h * 0.86], fill=(220, 200, 150))
        _flag(d, x0 + w * 0.06, y0 + h * 0.12, w * 0.24, h * 0.28,
              [(20, 60, 150), (30, 130, 60)], False)
        _flag(d, x0 + w * 0.70, y0 + h * 0.12, w * 0.24, h * 0.28,
              [(20, 40, 90)], False)
        d.text((x0 + 3, y1 - 13), "SOLOMON IS.", font=font(9), fill=(10, 30, 50))

    elif kind == "tariff":
        _sky(d, b, (220, 224, 230), (240, 242, 246))
        d.ellipse([x0 + w * 0.30, y0 + h * 0.24, x0 + w * 0.70, y0 + h * 0.72], fill=(150, 200, 230), outline=(40, 80, 120))
        d.ellipse([x0 + w * 0.36, y0 + h * 0.32, x0 + w * 0.48, y0 + h * 0.44], fill=(120, 180, 120))
        d.ellipse([x0 + w * 0.54, y0 + h * 0.40, x0 + w * 0.66, y0 + h * 0.52], fill=(120, 180, 120))
        d.polygon([(x0 + w * 0.76, y0 + h * 0.30), (x0 + w * 0.90, y0 + h * 0.50), (x0 + w * 0.76, y0 + h * 0.70)], fill=(180, 160, 60))
        d.rectangle([x0 + w * 0.70, y0 + h * 0.44, x0 + w * 0.78, y0 + h * 0.56], fill=(180, 160, 60))
        d.text((x0 + 3, y1 - 13), "NEW TARIFFS", font=font(9), fill=(90, 60, 10))

    elif kind == "chip":
        _sky(d, b, (210, 216, 224), (238, 240, 244))
        d.rectangle([x0 + w * 0.30, y0 + h * 0.28, x0 + w * 0.70, y0 + h * 0.68], fill=(60, 66, 78), outline=(20, 20, 20))
        d.rectangle([x0 + w * 0.40, y0 + h * 0.36, x0 + w * 0.60, y0 + h * 0.60], fill=(120, 200, 160))
        for i in range(4):
            d.line([(x0 + w * (0.30 + i * 0.10), y0 + h * 0.28), (x0 + w * (0.30 + i * 0.10), y0 + h * 0.20)], fill=(60, 60, 60), width=2)
            d.line([(x0 + w * (0.30 + i * 0.10), y0 + h * 0.68), (x0 + w * (0.30 + i * 0.10), y0 + h * 0.76)], fill=(60, 60, 60), width=2)
        d.polygon([(x0 + w * 0.76, y0 + h * 0.20), (x0 + w * 0.86, y0 + h * 0.20), (x0 + w * 0.81, y0 + h * 0.40)], fill=(200, 40, 40))
        d.text((x0 + 3, y1 - 13), "NVIDIA RATING", font=font(9), fill=(150, 20, 30))

    else:  # guitar
        _sky(d, b, (60, 50, 80), (120, 100, 140))
        d.ellipse([x0 + w * 0.30, y0 + h * 0.30, x0 + w * 0.80, y0 + h * 0.80], fill=(150, 96, 50), outline=(60, 30, 10))
        d.ellipse([x0 + w * 0.48, y0 + h * 0.52, x0 + w * 0.62, y0 + h * 0.68], fill=(40, 24, 12))
        d.rectangle([x0 + w * 0.24, y0 + h * 0.42, x0 + w * 0.36, y0 + h * 0.56], fill=(90, 56, 28), outline=(60, 30, 10))
        for i in range(3):
            d.line([(x0 + w * (0.02 + i * 0.05), y0 + h * 0.05), (x0 + w * (0.20 + i * 0.05), y0 + h * 0.95)], fill=(230, 220, 180), width=1)
        d.text((x0 + 3, y1 - 13), "DURAN DURAN", font=font(9), fill=(240, 230, 240))


def paint(kind, img, box, big):
    """Draw a scene clipped to its own surface so nothing bleeds past the box."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    sub = Image.new("RGB", (w, h), PAPER)
    sd = ImageDraw.Draw(sub)
    (scene if big else small)(kind, sd, (0, 0, w, h))
    img.paste(sub, (x0, y0))


# --------------------------------------------------------------- stories ---
BIG = [
    dict(num=1, region="AFRICA", conf="REPORTED", kind="cairo",
         headline="Cairo fuel tanker explodes, killing at least 31",
         sub="Tanker overturned and exploded on the ring road around Giza and Cairo; at least 31 dead, 21 injured. Reuters / AP"),
    dict(num=2, region="ASIA-PACIFIC", conf="REPORTED", kind="space",
         headline="First Pakistani astronaut reaches China's space station",
         sub="Shenzhou-24 carried Muhammad Zeeshan Ali to the Tiangong station, China's first foreign crew member. AFP / Reuters"),
    dict(num=3, region="AMERICAS", conf="REPORTED", kind="huawei",
         headline="Brooklyn jury convicts Huawei on 10 of 12 counts",
         sub="A US federal jury found the firm and three units guilty of bank fraud, money laundering and trade-secret theft. Reuters"),
]

MEDIUM = [
    dict(num=4, region="MIDEAST", conf="CLAIM", kind="refinery",
         headline="Houthis say they hit Saudi oil refinery",
         sub="Ras Tanura, E. Province. NBC News"),
    dict(num=5, region="MIDEAST", conf="REPORTED", kind="gaza",
         headline="Gaza strike kills Hamas official and family",
         sub="Al-Shati, Gaza City. Al Jazeera"),
    dict(num=6, region="EUROPE", conf="REPORTED", kind="athens",
         headline="Greece strike halts ferries, metro and flights",
         sub="15,000 march in Athens. AFP"),
    dict(num=7, region="EUROPE", conf="REPORTED", kind="perfume",
         headline="EU, UK fine perfume makers over cartel",
         sub="Firmenich, Givaudan, IFF. AFP"),
    dict(num=8, region="ASIA-PACIFIC", conf="REPORTED", kind="garment",
         headline="Bangladesh garment wage raised to Tk 17,000",
         sub="Unions reject 4\u20132 board vote. AFP"),
    dict(num=9, region="ASIA-PACIFIC", conf="REPORTED", kind="dragon",
         headline="Cambodia and China start war games",
         sub="Golden Dragon 2026. AFP"),
    dict(num=10, region="ASIA-PACIFIC", conf="REPORTED", kind="pacific",
         headline="Solomon Islands names Australia top ally",
         sub="Security pact in Honiara. NBC"),
    dict(num=11, region="WORLD", conf="REPORTED", kind="tariff",
         headline="Trump proposes tariffs on 14 partners",
         sub="China and EU targeted. Reuters"),
    dict(num=12, region="AMERICAS", conf="REPORTED", kind="chip",
         headline="S&P puts Nvidia rating on downgrade watch",
         sub="CreditWatch Negative. Reuters"),
    dict(num=13, region="EUROPE", conf="REPORTED", kind="guitar",
         headline="Duran Duran guitarist Andy Taylor dies at 65",
         sub="London. The Guardian"),
]

ALSO = [
    "Syria: ISIS bomber kills 2 at Hasakah checkpoint (Anadolu)",
    "Iraq court lets Baghdad police Kurdistan oil (Al Jazeera)",
    "Israeli judges urge dropping one Netanyahu bribery case (US News)",
    "Iran: truckers' strike spreads on fifth day (Iran Intl.)",
    "Bangladesh: ~140 garment plants shut, highways blocked (Daily Star)",
    "Bangladesh Border Guard deploys 108 platoons (Daily Star)",
    "India: shares up, best month in six years (Reuters)",
    "South Korea sees hope for Panama copper mine (UPI)",
    "Nintendo adds eight courses to Mario Kart World (Nintendo)",
    "Mississippi plane crash kills family of six (PBS / NBC)",
    "US Army blows up 5 tons of lead azide in Iowa (CNN)",
    "US 3rd-quarter growth strong, inflation high (Reuters)",
    "US approves Musk plan for data centres in space (Guardian)",
    "San Diego king tides set a new record (KPBS)",
    "Abrego Garcia reaches Madrid from the US (AFP)",
    "South Africa's Biovac to lift output with EU loan (Reuters)",
    "Amazon: data-centre demand fuels illegal mining (Guardian)",
    "Eagle's Nest in Germany renovated after fire (US News)",
    "US dollar rally pauses before Thanksgiving (Reuters)",
    "UN tribunal faults sacking of Palestinian staff (Guardian)",
]

MARKETS = [
    ("Nasdaq & S&P 500", "close lower, off lows"),
    ("Gold", "$3,531.61/oz"),
    ("Silver", "$38.94/oz, \u22124.9%"),
    ("US dollar", "rally pauses"),
    ("India: Sensex/Nifty", "best month in 6 yrs"),
]

DATE_CHECK = [
    "Miss Universe won by Puerto Rico \u2014 24 Nov",
    "Senegal restored as 2025 AFCON champion \u2014 24 Nov",
    "Riyadh PIF Tower strike injures 11 \u2014 24 Nov",
    "Hasina plans return to Dhaka \u2014 24 Nov",
    "UAE bus crash kills 13 \u2014 24 Nov",
    "Hanoi hot-pot blast kills 7 \u2014 24 Nov",
    "UK record 5,258 heat deaths \u2014 24 Nov",
    "COP31 ends without a climate deal \u2014 21 Nov",
    "Later: tanker sinks near Ibiza \u2014 26 Nov",
]


# ---------------------------------------------------------------- layout ---

def render(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 90], fill=INK)
    d.text((W / 2 - d.textlength("WEDNESDAY 25 NOVEMBER 2026", font=font(41)) / 2, 8),
           "WEDNESDAY 25 NOVEMBER 2026", font=font(41), fill=PAPER)
    d.text((W / 2 - d.textlength("THE WORLD IN ONE PAGE", font=font(19)) / 2, 58),
           "THE WORLD IN ONE PAGE", font=font(19), fill=(235, 200, 90))

    # numbers strip
    d.rectangle([0, 92, W, 156], fill=(240, 236, 226))
    d.line([0, 92, W, 92], fill=LINE, width=2)
    d.line([0, 156, W, 156], fill=LINE, width=2)
    d.text((14, 96), "33 STORIES \u00b7 6 REGIONS \u00b7 25 NOVEMBER 2026", font=font(17), fill=RED)
    d.text((14, 118), "AFRICA 2  \u00b7  AMERICAS 10  \u00b7  ASIA-PACIFIC 8  \u00b7  EUROPE 4  \u00b7  MIDEAST 6  \u00b7  WORLD 3",
           font=font(12, False), fill=INK)
    d.text((14, 136), "31 killed Cairo fuel-fire \u00b7 \u20ac570m+ cartel fine \u00b7 Tk 17,000 garment wage \u00b7 15,000 march Athens \u00b7 ~140 plants shut \u00b7 6 dead Gulf crash",
           font=font(12, False), fill=GREY)

    # big features
    cols = [(16, 338), (350, 672), (684, 1006)]
    by = 164
    bh = 200
    for (cx0, cx1), s in zip(cols, BIG):
        d.rectangle([cx0, by, cx1, by + bh], outline=LINE, width=2)
        paint(s["kind"], img, (cx0 + 2, by + 2, cx1 - 2, by + 78), True)
        d.line([cx0, by + 80, cx1, by + 80], fill=LINE)
        tag(d, cx0 + 4, by + 84, s["region"], REGION[s["region"]], font(10))
        wd = d.textlength(s["conf"], font=font(10)) + 8
        tag(d, cx1 - 4 - wd, by + 84, s["conf"], CONF[s["conf"]], font(10))
        yy = text_block(d, cx0 + 5, by + 102, s["headline"], font(19), INK, cx1 - cx0 - 10, 3, 1)
        text_block(d, cx0 + 5, yy + 2, s["sub"], font(10, False), GREY, cx1 - cx0 - 10, 2, 1)

    # medium features: 2 rows of 5
    mtop = 372
    mrh = 142
    mcols = [16 + i * 200 for i in range(5)]
    mw = 190
    for idx, s in enumerate(MEDIUM):
        r, c = divmod(idx, 5)
        x0 = mcols[c]
        y0 = mtop + r * (mrh + 10)
        x1, y1 = x0 + mw, y0 + mrh
        d.rectangle([x0, y0, x1, y1], outline=LINE, width=2)
        paint(s["kind"], img, (x0 + 2, y0 + 2, x1 - 2, y0 + 54), False)
        d.line([x0, y0 + 55, x1, y0 + 55], fill=LINE)
        tag(d, x0 + 3, y0 + 58, s["region"], REGION[s["region"]], font(9))
        tw = d.textlength(s["conf"], font=font(9)) + 6
        tag(d, x1 - 3 - tw, y0 + 58, s["conf"], CONF[s["conf"]], font(9))
        yy = text_block(d, x0 + 4, y0 + 74, s["headline"], font(13), INK, mw - 8, 3, 1)
        text_block(d, x0 + 4, yy + 1, s["sub"], font(9, False), GREY, mw - 8, 1, 1)

    # bottom band
    byy = 668

    # world map (left top)
    mbox = (16, byy, 330, byy + 164)
    inner = panel(d, mbox, "WHERE IT HAPPENED")
    mb = (inner[0], inner[1], inner[2], inner[3] - 11)
    worldmap.draw_map(d, mb, (222, 226, 210), (120, 124, 110))
    for num, (lon, lat) in worldmap.PINS.items():
        px, py = worldmap.project(lon, lat, mb)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=(255, 255, 255))
        d.text((px - 3, py - 15), str(num), font=font(10), fill=INK)
    d.text((inner[0], inner[3] - 9), "1-3 big \u00b7 4-13 features", font=font(10, False), fill=INK)

    # DATE CHECK (left bottom)
    dc = (16, byy + 172, 330, 1018)
    ti = panel(d, dc, "DATE CHECK", RED)
    d.text((ti[0], ti[1]), "All stories happened 25 Nov 2026.", font=font(11, False), fill=INK)
    d.text((ti[0], ti[1] + 15), "LEFT OUT AS OTHER DAYS' NEWS:", font=font(10), fill=RED)
    ty = ti[1] + 30
    for it in DATE_CHECK:
        d.text((ti[0], ty), "\u00b7 " + it, font=font(10, False), fill=INK)
        ty += 13

    # ALSO ON WEDNESDAY (middle)
    al = (338, byy, 690, 1018)
    ti = panel(d, al, "ALSO ON WEDNESDAY 25 NOVEMBER")
    cw = (ti[2] - ti[0]) // 2 - 6
    for i, it in enumerate(ALSO):
        col = i // 10
        row = i % 10
        x = ti[0] + col * (cw + 10)
        y = ti[1] + row * 30
        d.text((x, y), f"{i + 14}.", font=font(10), fill=RED)
        text_block(d, x + 20, y, it, font(10, False), INK, cw - 20, 2, 1)

    # MARKETS & MONEY (right top)
    mk = (698, byy, 1008, byy + 172)
    ti = panel(d, mk, "MARKETS & MONEY", BLUE)
    my = ti[1] + 2
    for k, v in MARKETS:
        d.text((ti[0], my), k, font=font(12), fill=INK)
        d.text((ti[2] - d.textlength(v, font=font(12, False)), my), v, font=font(12, False), fill=BLUE)
        d.line([ti[0], my + 20, ti[2], my + 20], fill=(210, 210, 210))
        my += 25

    # HOW SURE ARE WE (right middle)
    hs = (698, byy + 180, 1008, byy + 262)
    ti = panel(d, hs, "HOW SURE ARE WE?")
    text_block(d, ti[0], ti[1], "33 stories, each checked against a primary outlet for its EVENT date (25 Nov 2026); 9 other-day stories left out (see DATE CHECK).",
               font(10, False), INK, ti[2] - ti[0], 4, 2)

    # footer (right bottom)
    ft = (698, byy + 270, 1008, 1018)
    ti = panel(d, ft, "SOURCES")
    text_block(d, ti[0], ti[1], "Reuters, AP, AFP, The Guardian, NBC News, Al Jazeera, Anadolu, PBS, CNN, KPBS, UPI, The Daily Star, U.S. News, Iran International. Verification: event date only.",
               font(10, False), INK, ti[2] - ti[0], 6, 2)

    img.save(path, "PNG", optimize=True)
    return path


if __name__ == "__main__":
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    render(os.path.join(here, "entry.png"))
    print("wrote entry.png")
