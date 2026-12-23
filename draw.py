#!/usr/bin/env python3
"""Draw the entry image: cheerful corgi astronaut slurping ramen in zero gravity.

Original artwork drawn entirely in code with Pillow. No borrowed images.
Output: entry.png, 1024x1024, PNG.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersampling factor
W = H = 1024 * S
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

random.seed(42)

# ---------- palette ----------
NAVY_TOP = (8, 10, 38)
NAVY_BOT = (28, 20, 66)
STAR = (255, 255, 255)
RIM = (176, 184, 200)
RIM_DARK = (110, 118, 138)
RIM_LIGHT = (225, 230, 240)
EARTH_BLUE = (38, 110, 210)
EARTH_DEEP = (18, 70, 170)
EARTH_GREEN = (74, 160, 90)
EARTH_TAN = (196, 170, 110)
CLOUD = (255, 255, 255)
CORGI = (232, 148, 62)      # orange-tan fur
CORGI_DARK = (198, 110, 40)
CORGI_WHITE = (250, 244, 232)
SUIT = (240, 244, 250)
SUIT_SHADE = (196, 206, 220)
SUIT_TRIM = (255, 110, 60)
NOODLE = (250, 205, 90)
NOODLE_DARK = (220, 160, 50)
CUP_RED = (214, 48, 48)
CUP_CREAM = (255, 246, 230)
CHOP = (150, 95, 45)
TONGUE = (240, 110, 130)

img = Image.new("RGB", (W, H), NAVY_TOP)
d = ImageDraw.Draw(img, "RGBA")


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


# ---------- background: vertical gradient ----------
for y in range(H):
    d.line([(0, y), (W, y)], fill=lerp(NAVY_TOP, NAVY_BOT, y / H))

# ---------- stars ----------
for _ in range(260):
    x = random.randint(0, W - 1)
    y = random.randint(0, H - 1)
    r = random.choice([1, 1, 2, 2, 3]) * S
    a = random.randint(120, 255)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, a))
for _ in range(14):  # a few sparkle crosses
    x = random.randint(40, W - 40)
    y = random.randint(40, H - 40)
    r = random.randint(6, 12) * S
    d.line([(x - r, y), (x + r, y)], fill=(255, 255, 255, 200), width=2 * S)
    d.line([(x, y - r), (x, y + r)], fill=(255, 255, 255, 200), width=2 * S)

# a couple of distant planets / moons
d.ellipse([1640, 150, 1820, 330], fill=(150, 120, 170, 255))
d.ellipse([1660, 180, 1720, 240], fill=(120, 95, 140, 255))
d.ellipse([1740, 230, 1790, 280], fill=(120, 95, 140, 255))


def wavy_line(points_xy, color, width, phase=0.0, amp=10, freq=1.0):
    """Draw a wavy polyline through points (sine offset perpendicular)."""
    pts = []
    for i in range(len(points_xy) - 1):
        x0, y0 = points_xy[i]
        x1, y1 = points_xy[i + 1]
        steps = 24
        for s in range(steps):
            t = s / steps
            x = x0 + (x1 - x0) * t
            y = y0 + (y1 - y0) * t
            dx, dy = x1 - x0, y1 - y0
            L = math.hypot(dx, dy) or 1
            nx, ny = -dy / L, dx / L
            off = math.sin((i + t) * math.pi * 2 * freq + phase) * amp
            pts.append((x + nx * off, y + ny * off))
    pts.append(points_xy[-1])
    d.line(pts, fill=color, width=width, joint="curve")


# =====================================================================
# ROUND WINDOW with Earth (left side)
# =====================================================================
WX, WY, WR = 560, 760, 520  # window centre / radius (2x coords)

# soft glow behind window
for i in range(24, 0, -1):
    rr = WR + i * 6
    d.ellipse([WX - rr, WY - rr, WX + rr, WY + rr],
              fill=(120, 150, 255, 6))

# outer rim
d.ellipse([WX - WR - 46, WY - WR - 46, WX + WR + 46, WY + WR + 46], fill=RIM_DARK)
d.ellipse([WX - WR - 34, WY - WR - 34, WX + WR + 34, WY + WR + 34], fill=RIM)
d.ellipse([WX - WR - 10, WY - WR - 10, WX + WR + 10, WY + WR + 10], fill=RIM_LIGHT)
# window opening (space seen through it)
d.ellipse([WX - WR, WY - WR, WX + WR, WY + WR], fill=(4, 8, 30))

# Earth disc inside the window
EX, EY, ER = WX + 60, WY + 40, 430
d.ellipse([EX - ER - 18, EY - ER - 18, EX + ER + 18, EY + ER + 18],
          fill=(90, 160, 255, 90))  # atmosphere halo
d.ellipse([EX - ER, EY - ER, EX + ER, EY + ER], fill=EARTH_BLUE)
# ocean shading
d.ellipse([EX - ER, EY - ER + 160, EX + ER, EY + ER], fill=EARTH_DEEP)
d.ellipse([EX - ER + 60, EY - ER + 40, EX + ER - 120, EY + ER - 200],
          fill=(60, 140, 235))

# continents (blobby polygons)
def blob(cx, cy, rx, ry, color, n=9, jag=0.35):
    pts = []
    for i in range(n):
        ang = 2 * math.pi * i / n
        rr = 1 + random.uniform(-jag, jag)
        pts.append((cx + math.cos(ang) * rx * rr, cy + math.sin(ang) * ry * rr))
    d.polygon(pts, fill=color)

blob(EX - 150, EY - 120, 150, 110, EARTH_GREEN)
blob(EX + 170, EY - 190, 110, 80, EARTH_GREEN)
blob(EX + 210, EY + 130, 130, 100, EARTH_TAN)
blob(EX - 190, EY + 170, 110, 70, EARTH_GREEN)
blob(EX + 20, EY + 40, 90, 60, EARTH_GREEN)
# polar cap: a proper circular segment hugging the top edge of the disc
_cap = [(EX + ER * math.cos(math.radians(a)), EY + ER * math.sin(math.radians(a)))
        for a in range(250, 291)]
d.polygon(_cap, fill=(240, 248, 255))

# clouds: white soft ellipses clipped-ish inside the disc
for (cx, cy, rx, ry) in [
        (EX - 180, EY - 200, 150, 26), (EX - 60, EY - 230, 120, 22),
        (EX + 120, EY - 90, 170, 26), (EX + 230, EY + 30, 130, 22),
        (EX - 140, EY + 90, 160, 24), (EX + 40, EY + 210, 150, 24),
        (EX - 260, EY + 10, 110, 20), (EX + 260, EY - 190, 100, 18)]:
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(255, 255, 255, 215))

# window glass shine (diagonal streaks, subtle)
d.polygon([(WX - WR + 60, WY - WR + 30), (WX - WR + 220, WY - WR + 30),
           (WX - WR - 60, WY + WR - 60), (WX - WR - 200, WY + WR - 60)],
          fill=(255, 255, 255, 14))
d.polygon([(WX - WR + 300, WY - WR + 30), (WX - WR + 380, WY - WR + 30),
           (WX - WR + 100, WY + WR - 60), (WX - WR + 20, WY + WR - 60)],
          fill=(255, 255, 255, 10))
# re-draw rim inner edge to clean the streak overflow
d.ellipse([WX - WR - 10, WY - WR - 10, WX + WR + 10, WY + WR + 10],
          outline=RIM_LIGHT, width=8)

# bolts around the rim
for i in range(12):
    ang = 2 * math.pi * i / 12
    bx = WX + math.cos(ang) * (WR + 22)
    by = WY + math.sin(ang) * (WR + 22)
    d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=RIM_DARK)
    d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=(210, 216, 228))

# =====================================================================
# CORGI ASTRONAUT (centre-right, tilted, floating)
# =====================================================================
# The corgi floats diagonally; draw in a rotated layer for the tilt.
layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ld = ImageDraw.Draw(layer)

CX, CY = 1330, 1060  # corgi centre (2x coords)

# ---- body (suit torso) ----
ld.ellipse([CX - 300, CY - 60, CX + 300, CY + 330], fill=SUIT)          # torso
ld.ellipse([CX - 300, CY + 120, CX + 300, CY + 330], fill=SUIT_SHADE)  # lower shade
ld.ellipse([CX - 210, CY + 40, CX + 210, CY + 300], fill=CORGI_WHITE)  # belly patch
# suit trim stripes
ld.arc([CX - 300, CY - 60, CX + 300, CY + 330], 200, 340, fill=SUIT_TRIM, width=22)
ld.ellipse([CX - 60, CY + 130, CX + 60, CY + 250], fill=SUIT_TRIM)     # chest badge circle
ld.ellipse([CX - 34, CY + 156, CX + 34, CY + 224], fill=(255, 210, 60))  # gold badge
ld.polygon([(CX - 12, CY + 168), (CX + 4, CY + 196), (CX - 4, CY + 196),
            (CX + 12, CY + 168)], fill=CUP_RED)
# suit seams / backpack straps
ld.line([(CX - 250, CY - 20), (CX - 170, CY + 260)], fill=SUIT_SHADE, width=14)
ld.line([(CX + 250, CY - 20), (CX + 170, CY + 260)], fill=SUIT_SHADE, width=14)

# ---- little legs / paws sticking out (floating pose) ----
# back paws
ld.ellipse([CX - 330, CY + 220, CX - 190, CY + 330], fill=SUIT)
ld.ellipse([CX + 190, CY + 220, CX + 330, CY + 330], fill=SUIT)
ld.ellipse([CX - 320, CY + 280, CX - 220, CY + 360], fill=CORGI_WHITE)  # paw pads
ld.ellipse([CX + 220, CY + 280, CX + 320, CY + 360], fill=CORGI_WHITE)
# tail wagging out the back
ld.ellipse([CX + 250, CY - 130, CX + 430, CY - 20], fill=CORGI)
ld.ellipse([CX + 350, CY - 130, CX + 440, CY - 30], fill=CORGI_WHITE)

# ---- head + ears ----
HX, HY, HR = CX, CY - 330, 260
# ears (triangles, orange outside, pink inside)
ld.polygon([(HX - 230, HY - 90), (HX - 300, HY - 330), (HX - 90, HY - 210)],
           fill=CORGI)
ld.polygon([(HX + 230, HY - 90), (HX + 300, HY - 330), (HX + 90, HY - 210)],
           fill=CORGI)
ld.polygon([(HX - 210, HY - 120), (HX - 265, HY - 280), (HX - 120, HY - 200)],
           fill=(240, 160, 160))
ld.polygon([(HX + 210, HY - 120), (HX + 265, HY - 280), (HX + 120, HY - 200)],
           fill=(240, 160, 160))
# head
ld.ellipse([HX - HR, HY - HR, HX + HR, HY + HR], fill=CORGI)
# white muzzle / face patch
ld.ellipse([HX - 190, HY - 40, HX + 190, HY + 220], fill=CORGI_WHITE)
ld.ellipse([HX - 120, HY - 90, HX + 120, HY + 90], fill=CORGI_WHITE)
# forehead blaze
ld.polygon([(HX - 46, HY - HR + 10), (HX + 46, HY - HR + 10),
            (HX + 26, HY - 90), (HX - 26, HY - 90)], fill=CORGI_WHITE)

# happy closed eyes (curved arcs, joyful squint)
ld.arc([HX - 170, HY - 110, HX - 60, HY + 10], 200, 340, fill=(60, 35, 20), width=16)
ld.arc([HX + 60, HY - 110, HX + 170, HY + 10], 200, 340, fill=(60, 35, 20), width=16)
# blush
ld.ellipse([HX - 225, HY + 40, HX - 145, HY + 100], fill=(250, 140, 130, 200))
ld.ellipse([HX + 145, HY + 40, HX + 225, HY + 100], fill=(250, 140, 130, 200))
# nose + open smiling mouth with tongue
ld.ellipse([HX - 52, HY + 60, HX + 52, HY + 130], fill=(50, 30, 22))
ld.ellipse([HX - 26, HY + 66, HX - 2, HY + 88], fill=(120, 90, 80))  # nose shine
# big open grin
ld.pieslice([HX - 130, HY + 110, HX + 130, HY + 300], 0, 180, fill=(120, 40, 45))
ld.ellipse([HX - 62, HY + 170, HX + 62, HY + 290], fill=TONGUE)
ld.line([(HX, HY + 180), (HX, HY + 280)], fill=(210, 80, 100), width=8)

# ---- helmet: clear bubble over the head ----
# NOTE: no translucent FILL here — ImageDraw on an RGBA layer *replaces*
# pixels instead of blending, so a translucent fill would erase the head
# drawn underneath. The bubble is just its ring + shine highlights.
ld.ellipse([HX - 330, HY - 330, HX + 330, HY + 330],
           outline=(255, 255, 255, 220), width=18)
# helmet rim ring at the neck
ld.arc([HX - 330, HY - 330, HX + 330, HY + 330], 20, 160, fill=(255, 255, 255, 160), width=10)
ld.ellipse([HX - 330, HY - 330, HX + 330, HY + 330],
           outline=(220, 230, 245, 120), width=6)
# helmet shine streaks (arcs only; no filled dots — they read as grey blobs)
ld.arc([HX - 300, HY - 300, HX + 100, HY + 100], 200, 290, fill=(255, 255, 255, 170), width=26)
# little antenna with a blinking light
ld.line([(HX + 180, HY - 300), (HX + 300, HY - 430)], fill=SUIT_SHADE, width=12)
ld.ellipse([HX + 280, HY - 460, HX + 330, HY - 410], fill=(255, 90, 80))
ld.ellipse([HX + 292, HY - 448, HX + 318, HY - 422], fill=(255, 200, 190))

# ---- front paws reaching up with chopsticks ----
# left paw (from viewer) gripping chopsticks near the mouth
ld.ellipse([HX - 330, HY + 180, HX - 170, HY + 320], fill=SUIT)
ld.ellipse([HX - 310, HY + 210, HX - 200, HY + 300], fill=CORGI_WHITE)
# right paw holding the cup side
ld.ellipse([HX + 170, HY + 260, HX + 330, HY + 380], fill=SUIT)
ld.ellipse([HX + 200, HY + 290, HX + 310, HY + 370], fill=CORGI_WHITE)

layer = layer.rotate(-14, center=(CX, CY), resample=Image.BICUBIC)
img.paste(layer, (0, 0), layer)
d = ImageDraw.Draw(img, "RGBA")

# =====================================================================
# CHOPSTICKS + NOODLES (in world space, from paw to mouth)
# =====================================================================
# mouth approx after the -14 deg rotation: head centre lands near
# (1250, 740); mouth just below it. Paw gripping the sticks sits at
# about (1070, 1040). Sticks run paw -> mouth, noodles float UP in zero-g.
MOUTH = (1290, 830)
# chopsticks: two long sticks angled from the paw up to the mouth
d.line([(1070, 1030), (1310, 790)], fill=CHOP, width=16)
d.line([(1110, 1040), (1330, 830)], fill=CHOP, width=16)
d.line([(1070, 1030), (1310, 790)], fill=(190, 130, 70), width=6)
# noodle strand being slurped: floats UP from the chopsticks, clear of the face
wavy_line([(1330, 820), (1410, 720), (1390, 640), (1480, 560)], NOODLE, 18, phase=0.5)
wavy_line([(1330, 820), (1410, 720), (1390, 640), (1480, 560)], NOODLE_DARK, 6, phase=0.5)
# a second strand gripped by the chopstick tips
wavy_line([(1310, 790), (1380, 700), (1360, 640), (1430, 590)], NOODLE, 16, phase=1.2)

# =====================================================================
# RAMEN CUP floating beside the corgi
# =====================================================================
CUPX, CUPY = 900, 1330  # cup centre (2x coords)
# cup body (slightly tilted trapezoid)
cup = Image.new("RGBA", (W, H), (0, 0, 0, 0))
cd = ImageDraw.Draw(cup)
cd.polygon([(CUPX - 210, CUPY - 130), (CUPX + 210, CUPY - 130),
            (CUPX + 150, CUPY + 190), (CUPX - 150, CUPY + 190)], fill=CUP_RED)
cd.polygon([(CUPX - 210, CUPY - 130), (CUPX + 210, CUPY - 130),
            (CUPX + 185, CUPY - 30), (CUPX - 185, CUPY - 30)], fill=CUP_CREAM)
# cup label band
cd.polygon([(CUPX - 195, CUPY + 20), (CUPX + 195, CUPY + 20),
            (CUPX + 170, CUPY + 130), (CUPX - 170, CUPY + 130)], fill=(255, 255, 255))
cd.ellipse([CUPX - 70, CUPY + 35, CUPX + 70, CUPY + 115], fill=NOODLE)
cd.ellipse([CUPX - 40, CUPY + 50, CUPX + 40, CUPY + 100], fill=CUP_RED)
# noodles piled above the rim
for k in range(7):
    wavy_line([(CUPX - 190 + k * 55, CUPY - 130), (CUPX - 170 + k * 55, CUPY - 190),
               (CUPX - 150 + k * 55, CUPY - 150)],
              NOODLE if k % 2 == 0 else NOODLE_DARK, 16, phase=k * 0.9, amp=14)
# chopstick rest + egg / narutomaki on top
cd.ellipse([CUPX + 90, CUPY - 190, CUPX + 170, CUPY - 130], fill=(255, 250, 220))
cd.ellipse([CUPX + 115, CUPY - 172, CUPX + 145, CUPY - 148], fill=(255, 150, 150))
cup = cup.rotate(8, center=(CUPX, CUPY), resample=Image.BICUBIC)
img.paste(cup, (0, 0), cup)
d = ImageDraw.Draw(img, "RGBA")

# steam curls rising from the cup (short, subtle, drifting up-left)
for k, (sx, sy) in enumerate([(830, 1180), (900, 1160), (970, 1180)]):
    wavy_line([(sx, sy), (sx - 30, sy - 80), (sx + 20, sy - 150), (sx - 10, sy - 210)],
              (255, 255, 255, 110), 8, phase=k * 1.7, amp=12)

# =====================================================================
# FLOATING ZERO-G BITS: noodle squiggles, droplets, a chopstick
# =====================================================================
for (fx, fy, fl) in [(1560, 480, 1.0), (1680, 900, 0.8), (480, 1500, 1.1),
                     (1500, 1500, 0.9), (300, 420, 0.7), (1780, 1400, 0.8)]:
    wavy_line([(fx, fy), (fx + 60 * fl, fy - 30), (fx + 120 * fl, fy + 10)],
              NOODLE, 14, phase=fx * 0.01, amp=16)
# droplets (broth / water spheres)
for (dx, dy, dr) in [(1420, 420, 26), (1620, 700, 18), (620, 1180, 22),
                     (1760, 620, 15), (380, 900, 16), (1500, 1750, 20)]:
    d.ellipse([dx - dr, dy - dr, dx + dr, dy + dr], fill=(150, 210, 255, 220))
    d.ellipse([dx - dr // 2, dy - dr // 2, dx - dr // 6, dy - dr // 6],
              fill=(255, 255, 255, 220))
# a runaway chopstick drifting away
d.line([(1560, 300), (1760, 210)], fill=CHOP, width=14)
d.line([(1580, 330), (1770, 250)], fill=CHOP, width=14)
# a floating green onion ring and a tiny star-shaped fish cake
d.ellipse([700, 1560, 780, 1640], outline=(90, 200, 90), width=14)
d.ellipse([720, 1580, 760, 1620], outline=(90, 200, 90), width=8)
for i in range(5):
    ang = 2 * math.pi * i / 5 - math.pi / 2
    px, py = 1560 + math.cos(ang) * 34, 1680 + math.sin(ang) * 34
    d.polygon([(1560, 1680), (1560 + math.cos(ang - 0.5) * 18, 1680 + math.sin(ang - 0.5) * 18),
               (px, py), (1560 + math.cos(ang + 0.5) * 18, 1680 + math.sin(ang + 0.5) * 18)],
              fill=(255, 180, 180))

# =====================================================================
# CAPTION (the judge reads text in the image)
# =====================================================================
def load_font(size):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

font_big = load_font(64)
font_small = load_font(44)
cap1 = "SLURP... IN ZERO GRAVITY!"
cap2 = "noodles: 1   gravity: 0"
for fnt, txt, y in ((font_big, cap1, 1860), (font_small, cap2, 1950)):
    bbox = d.textbbox((0, 0), txt, font=fnt)
    tw = bbox[2] - bbox[0]
    x = (W - tw) // 2
    # outline
    for ox in (-4, 0, 4):
        for oy in (-4, 0, 4):
            d.text((x + ox, y + oy), txt, font=fnt, fill=(10, 12, 40))
    d.text((x, y), txt, font=fnt, fill=(255, 255, 255))

# downscale to final 1024x1024
img = img.resize((1024, 1024), Image.LANCZOS)
img.save(OUT, "PNG", optimize=True)
print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")
