"""Рисует монохромные значки плеера (assets/icons/*.png) — бот загружает их как эмодзи приложения.

    python tools/make_icons.py

Значки простые геометрические, светло-серые на прозрачном фоне: на тёмных серых кнопках Discord
смотрятся спокойно, как в минималистичных плеерах.
"""
import math
import os

from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "icons")
S = 384           # рисуем крупно и уменьшаем — края гладкие
SIZE = 96
COL = (220, 222, 226, 255)
W = 30            # толщина линий


def tri(d, x, y, w, h, left=False):
    pts = [(x, y), (x + w, y + h / 2), (x, y + h)] if not left else [(x + w, y), (x, y + h / 2), (x + w, y + h)]
    d.polygon(pts, fill=COL)


def bar(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=w / 3, fill=COL)


def arrow_head(d, x, y, angle, size=70):
    a = math.radians(angle)
    pts = [(x + size * math.cos(a), y + size * math.sin(a)),
           (x + size * 0.6 * math.cos(a + 2.4), y + size * 0.6 * math.sin(a + 2.4)),
           (x + size * 0.6 * math.cos(a - 2.4), y + size * 0.6 * math.sin(a - 2.4))]
    d.polygon(pts, fill=COL)


def speaker(d):
    d.rectangle([60, 150, 120, 234], fill=COL)
    d.polygon([(110, 150), (190, 90), (190, 294), (110, 234)], fill=COL)


ICONS = {}


def icon(name):
    def deco(fn):
        ICONS[name] = fn
        return fn
    return deco


@icon("pl_play")
def _(d): tri(d, 120, 90, 180, 204)


@icon("pl_pause")
def _(d):
    bar(d, 110, 90, 56, 204)
    bar(d, 218, 90, 56, 204)


@icon("pl_next")
def _(d):
    tri(d, 90, 100, 160, 184)
    bar(d, 262, 100, 36, 184)


@icon("pl_prev")
def _(d):
    tri(d, 134, 100, 160, 184, left=True)
    bar(d, 86, 100, 36, 184)


@icon("pl_fwd")
def _(d):
    tri(d, 60, 110, 130, 164)
    tri(d, 190, 110, 130, 164)


@icon("pl_back")
def _(d):
    tri(d, 64, 110, 130, 164, left=True)
    tri(d, 194, 110, 130, 164, left=True)


@icon("pl_stop")
def _(d): d.rounded_rectangle([96, 96, 288, 288], radius=28, outline=COL, width=W)


@icon("pl_add")
def _(d):
    bar(d, 177, 80, W, 224)
    d.rounded_rectangle([80, 177, 304, 177 + W], radius=10, fill=COL)


@icon("pl_queue")
def _(d):
    for i, y in enumerate((100, 170, 240)):
        d.rounded_rectangle([60, y, 230 if i == 2 else 290, y + 26], radius=10, fill=COL)
    d.ellipse([250, 230, 320, 300], outline=COL, width=22)
    bar(d, 302, 110, 22, 150)


@icon("pl_shuffle")
def _(d):
    d.line([(60, 120), (150, 120), (240, 264), (300, 264)], fill=COL, width=W, joint="curve")
    d.line([(60, 264), (150, 264), (240, 120), (300, 120)], fill=COL, width=W, joint="curve")
    arrow_head(d, 300, 120, 0)
    arrow_head(d, 300, 264, 0)


def loop_arrows(d):
    d.rounded_rectangle([64, 110, 320, 274], radius=70, outline=COL, width=W)
    clear = (0, 0, 0, 0)
    d.rectangle([150, 90, 230, 150], fill=clear)   # разрывы под стрелки
    d.rectangle([154, 234, 234, 294], fill=clear)
    arrow_head(d, 122, 125, 0, 62)
    arrow_head(d, 262, 259, 180, 62)


@icon("pl_loop")
def _(d): loop_arrows(d)


@icon("pl_loop1")
def _(d):
    loop_arrows(d)
    bar(d, 179, 158, 26, 68)


@icon("pl_voldown")
def _(d):
    speaker(d)
    d.arc([130, 130, 250, 254], start=-45, end=45, fill=COL, width=W)


@icon("pl_volup")
def _(d):
    speaker(d)
    d.arc([130, 130, 250, 254], start=-45, end=45, fill=COL, width=W)
    d.arc([110, 80, 320, 304], start=-45, end=45, fill=COL, width=W)


@icon("pl_star")
def _(d):
    cx, cy, r1, r2 = 192, 200, 140, 58
    pts = [(cx + (r1 if i % 2 == 0 else r2) * math.sin(math.pi * i / 5),
            cy - (r1 if i % 2 == 0 else r2) * math.cos(math.pi * i / 5)) for i in range(10)]
    d.line(pts + [pts[0], pts[1]], fill=COL, width=W - 6, joint="curve")


@icon("pl_leave")
def _(d):
    d.line([(200, 90), (90, 90), (90, 294), (200, 294)], fill=COL, width=W, joint="curve")
    d.line([(160, 192), (300, 192)], fill=COL, width=W)
    arrow_head(d, 310, 192, 0, 80)


@icon("pl_radio")
def _(d):
    d.rounded_rectangle([60, 140, 324, 300], radius=30, outline=COL, width=W - 6)
    d.line([(110, 130), (270, 70)], fill=COL, width=W - 8)
    d.ellipse([200, 180, 280, 260], outline=COL, width=W - 8)
    for y in (190, 240):
        d.line([(100, y), (170, y)], fill=COL, width=W - 12)


def render(fn) -> Image.Image:
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    fn(ImageDraw.Draw(img))
    return img.resize((SIZE, SIZE), Image.LANCZOS)


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, fn in ICONS.items():
        render(fn).save(os.path.join(OUT, f"{name}.png"))
    print(f"{len(ICONS)} значков → {OUT}")


if __name__ == "__main__":
    main()
