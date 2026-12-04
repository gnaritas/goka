#!/usr/bin/env python3
"""og.png 1200x630 for Gōka — ember & bronze card."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1200, 630
INK = (23, 18, 21)
BRONZE = (179, 135, 78)
BRONZE_HI = (216, 176, 120)
EMBER = (140, 47, 31)
PAPER = (242, 236, 223)
DIM = (164, 145, 124)

im = Image.new("RGB", (W, H), INK)
# ember glows
glow = Image.new("RGB", (W, H), INK)
d0 = ImageDraw.Draw(glow)
d0.ellipse((700, -260, 1500, 380), fill=(70, 26, 18))
d0.ellipse((-220, 420, 420, 980), fill=(52, 36, 20))
glow = glow.filter(ImageFilter.GaussianBlur(90))
im = Image.blend(im, glow, 0.75)
# faint vertical kanji column on the right
d = ImageDraw.Draw(im)
try:
    fkan = ImageFont.truetype("/System/Library/Fonts/Hiragino Sans GB.ttc", 120)
    for i, ch in enumerate("豪火"):
        d.text((1064, 120 + i * 150), ch, font=fkan, fill=(46, 36, 40))
except OSError:
    pass
try:
    fser = ImageFont.truetype("/System/Library/Fonts/Iowan Old Style.ttc", 150)
    fser_b = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia.ttf", 150)
    fsans = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 26)
    fsans_b = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 30)
except OSError:
    fser = fser_b = ImageFont.load_default()
    fsans = fsans_b = ImageFont.load_default()

def spaced(draw, xy, text, font, fill, gap):
    x, y = xy
    for c in text:
        draw.text((x, y), c, font=font, fill=fill)
        x += draw.textlength(c, font=font) + gap
    return x

# top eyebrow
spaced(d, (84, 72), "MONTROSE · HOUSTON, TEXAS", fsans, BRONZE_HI, 4)
# wordmark
d.text((80, 130), "Gōka", font=fser, fill=PAPER)
# kanji accent under wordmark
try:
    fk = ImageFont.truetype("/System/Library/Fonts/Hiragino Sans GB.ttc", 64)
    d.text((88, 310), "豪火", font=fk, fill=BRONZE)
except OSError:
    pass
# tagline
d.text((84, 420), "Japanese-Mediterranean · sushi · rooftop patio", font=fsans, fill=(221, 210, 189))
# bottom rule + facts
d.rectangle((84, 500, 1116, 502), fill=(179, 135, 78, 120))
d.text((84, 520), "Opens December 4, 2026", font=fsans_b, fill=BRONZE)
d.text((84, 560), "3503 W. Dallas St., Floor 2 · second floor above Georgia James", font=fsans, fill=DIM)
im.save("/Users/rleon/sites/goka/public/og.png", "PNG", optimize=True)
print("saved og.png")