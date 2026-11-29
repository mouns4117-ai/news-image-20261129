#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page (1024x1024 PNG).

Original artwork: every shape and every line of text is drawn here from
news researched on 29 November 2026. No image is copied in.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (27, 42, 74)        # navy
GOLD = (201, 162, 39)
RED = (179, 38, 30)
TEAL = (18, 110, 105)
WHITE = (255, 255, 255)
GREY = (90, 96, 110)
LIGHT = (232, 227, 214)
CARD = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_IT = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, leading=None):
    lines = wrap(draw, text, fnt, max_w)
    lh = leading or int(fnt.size * 1.28)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def tag(draw, x, y, text, color):
    f = font(SANS_B, 21)
    w = int(draw.textlength(text, font=f)) + 22
    draw.rounded_rectangle([x, y, x + w, y + 30], radius=4, fill=color)
    draw.text((x + 11, y + 4), text, font=f, fill=WHITE)
    return w


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 118], fill=INK)
d.text((32, 16), "THE WORLD IN ONE PAGE", font=font(SERIF, 58), fill=WHITE)
d.text((32, 78), "SUNDAY  29  NOVEMBER  2026", font=font(SANS_B, 26), fill=GOLD)
d.text((W - 32, 30), "ONE DAY,", font=font(SERIF_IT, 26), fill=(200, 208, 224), anchor="ra")
d.text((W - 32, 62), "ONE IMAGE.", font=font(SERIF_IT, 26), fill=(200, 208, 224), anchor="ra")

# ---------- hero: Spain votes ----------
HX, HY, HW, HH = 24, 134, 976, 330
d.rounded_rectangle([HX, HY, HX + HW, HY + HH], radius=10, fill=WHITE, outline=(200, 194, 176), width=2)
tag(d, HX + 20, HY + 18, "SPAIN  •  ELECTION DAY", RED)

# ballot-box illustration, left side
bx, by = HX + 28, HY + 66
# ballot paper sticking out of the slot
d.polygon([(bx + 52, by - 18), (bx + 118, by - 18), (bx + 118, by + 34), (bx + 52, by + 34)], fill=(255, 252, 240), outline=INK, width=3)
d.line([(bx + 66, by + 8), (bx + 82, by + 24), (bx + 106, by - 8)], fill=TEAL, width=7)
# box
d.rounded_rectangle([bx, by + 34, bx + 170, by + 196], radius=8, fill=INK)
d.rectangle([bx + 24, by + 30, bx + 146, by + 42], fill=(60, 72, 100))
d.text((bx + 85, by + 96), "VOTA", font=font(SANS_B, 34), fill=WHITE, anchor="mm")
# small stars
for sx, sy in [(bx + 30, by + 150), (bx + 85, by + 160), (bx + 140, by + 150)]:
    d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=GOLD)

tx = HX + 240
d.text((tx, HY + 58), "SPAIN VOTES TODAY", font=font(SERIF, 64), fill=INK)
draw_wrapped(d, tx, HY + 138,
             "Snap general election: 38.7 million eligible to vote for 350 "
             "Congress seats — 176 for a majority. Polls 09:00–20:00 CET; "
             "far-right Vox expected to gain.",
             font(SANS, 29), HW - 264, INK, leading=38)
d.text((tx, HY + 272), "Counting begins tonight in Madrid.",
       font=font(SERIF_IT, 27), fill=GREY)

# ---------- card grid ----------
def card(x, y, w, h, label, color, headline, body, icon):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD, outline=(200, 194, 176), width=2)
    tag(d, x + 16, y + 14, label, color)
    d.text((x + 16, y + 54), headline, font=font(SERIF, 30), fill=INK)
    draw_wrapped(d, x + 16, y + 94, body, font(SANS, 22), w - 32, (52, 58, 72), leading=28)
    icon(x + w - 62, y + 12)


def icon_taiwan(x, y):
    d.ellipse([x, y, x + 44, y + 44], fill=RED)
    for k in range(12):
        import math
        a = k * math.pi / 6
        d.line([(x + 22 + 14 * math.cos(a), y + 22 + 14 * math.sin(a)),
                (x + 22 + 21 * math.cos(a), y + 22 + 21 * math.sin(a))], fill=WHITE, width=3)
    d.ellipse([x + 16, y + 16, x + 28, y + 28], fill=(30, 80, 160))


def icon_quake(x, y):
    pts = [(x, y + 34), (x + 10, y + 10), (x + 20, y + 36), (x + 30, y + 8), (x + 44, y + 34)]
    d.line(pts, fill=RED, width=6, joint="curve")
    d.line([(x, y + 44), (x + 44, y + 44)], fill=GREY, width=3)


def icon_blast(x, y):
    import math
    cx, cy = x + 22, y + 22
    for k in range(8):
        a = k * math.pi / 4
        r1, r2 = 8, 22
        d.line([(cx + r1 * math.cos(a), cy + r1 * math.sin(a)),
                (cx + r2 * math.cos(a), cy + r2 * math.sin(a))], fill=GOLD, width=5)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)


def icon_rotation(x, y):
    d.ellipse([x, y + 4, x + 30, y + 34], outline=INK, width=5)
    d.ellipse([x + 14, y + 10, x + 44, y + 40], outline=TEAL, width=5)


def icon_ball(x, y):
    d.ellipse([x, y, x + 44, y + 44], fill=(200, 220, 90), outline=(120, 140, 40), width=3)
    d.arc([x + 4, y + 4, x + 40, y + 40], start=200, end=340, fill=WHITE, width=5)
    d.arc([x + 4, y + 4, x + 40, y + 40], start=20, end=160, fill=WHITE, width=5)


CY1, CH = 480, 208
CW3 = 312
card(24, CY1, CW3, CH, "TAIWAN", RED,
     "KMT wins the locals",
     "KMT takes 11 of 22 mayor and county posts; the nuclear "
     "referendum passes, 62% yes.",
     icon_taiwan)
card(356, CY1, CW3, CH, "CALIFORNIA", TEAL,
     "5.0 quake shakes L.A.",
     "Magnitude 5.0 offshore; tremors felt across Los Angeles; "
     "smoke seen at a refinery.",
     icon_quake)
card(688, CY1, CW3, CH, "AFGHANISTAN", INK,
     "School blast: 10 dead",
     "Blast at a depot beside a school in Kunar: 10 dead, "
     "110 hurt, mostly children.",
     icon_blast)

CY2 = 700
CW2 = 488
card(24, CY2, CW2, CH, "ISRAEL", TEAL,
     "Netanyahu offers rival the top job",
     "PM says Gadi Eisenkot could serve first in a rotating unity "
     "government — talks stall over the rotation.",
     icon_rotation)
card(512, CY2, CW2, CH, "DAVIS CUP", GOLD,
     "Spain into the final",
     "Alcaraz powers Spain past Great Britain 2–0 in Bologna; the "
     "hosts face the final on Sunday.",
     icon_ball)

# ---------- footer ticker ----------
d.rectangle([0, 924, W, H], fill=INK)
ticker = ("GAZA: funerals for two MSF staff  •  "
          "CLOUD ONE: US Air Force cloud hacked  •  "
          "HORMUZ: two tankers hit mines  •  "
          "NZ: election deadlock  •  "
          "MACY'S: 100th parade steps off  •  "
          "CHESS: Gukesh–Sindarov 2–2")
tf = font(SANS_B, 20)
lines = wrap(d, ticker, tf, W - 48)
yy = 940
for ln in lines:
    d.text((24, yy), ln, font=tf, fill=(220, 224, 232))
    yy += 26

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
import os
print("bytes:", os.path.getsize("entry.png"))
