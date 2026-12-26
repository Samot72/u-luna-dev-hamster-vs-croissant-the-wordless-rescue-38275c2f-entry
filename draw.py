"""Draw the wordless hamster-vs-croissant scene (1024x1024 PNG).

Original PIL illustration: a tiny hamster, leaning back with all its
weight, hauls a croissant many times its size across a kitchen counter
on a rope. Flour skid marks and paw prints trail back to the empty
plate; a tiny nest at the far end is plainly far too small for the prize.
No text anywhere.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample
W = H = 1024 * S
random.seed(7)

img = Image.new("RGB", (W, H), (250, 231, 199))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ellipse(cx, cy, rx, ry, **kw):
    d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), **kw)


def rot_ellipse(cx, cy, rx, ry, angle, fill, outline=None, width=1):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), fill=fill,
               outline=outline, width=int(sc(width)))
    layer = layer.rotate(angle, center=(sc(cx), sc(cy)), resample=Image.BICUBIC)
    img.paste(layer, (0, 0), layer)


def line(pts, fill, width):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=int(sc(width)),
           joint="curve")


def arc(cx, cy, rx, ry, a0, a1, fill, width):
    d.arc(box(cx - rx, cy - ry, cx + rx, cy + ry), a0, a1, fill=fill,
          width=int(sc(width)))


# ---------- kitchen wall ----------
for y in range(0, 700, 4):
    t = y / 700
    c = (int(252 - 14 * t), int(236 - 22 * t), int(205 - 34 * t))
    d.rectangle(box(0, y, 1024, y + 4), fill=c)
# soft tiles
for x in range(0, 1025, 128):
    line([(x, 0), (x, 690)], (232, 205, 168, 90), 3)
for y in range(64, 691, 128):
    line([(0, y), (1024, y)], (232, 205, 168, 90), 3)

# window, top right, morning sun
d.rounded_rectangle(box(742, 58, 972, 330), radius=sc(26),
                    fill=(196, 228, 238), outline=(146, 96, 58), width=int(sc(14)))
line([(857, 66), (857, 322)], (146, 96, 58), 10)
line([(750, 194), (964, 194)], (146, 96, 58), 10)
ellipse(905, 122, 34, 34, fill=(255, 214, 92))
ellipse(905, 122, 46, 46, outline=(255, 214, 92, 120), width=6)
ellipse(800, 128, 44, 20, fill=(255, 255, 255, 220))
ellipse(832, 116, 34, 18, fill=(255, 255, 255, 220))
ellipse(792, 262, 38, 17, fill=(255, 255, 255, 190))
ellipse(822, 252, 28, 15, fill=(255, 255, 255, 190))
# sunbeam onto the counter
d.polygon([(sc(760), sc(330)), (sc(960), sc(330)), (sc(1024), sc(700)),
           (sc(560), sc(700))], fill=(255, 226, 150, 52))
# little potted herb on the sill
d.polygon([(sc(770), sc(330)), (sc(822), sc(330)), (sc(814), sc(372)),
           (sc(778), sc(372))], fill=(192, 96, 62), outline=(140, 64, 40))
for ang, ln in [(-50, 44), (-25, 56), (0, 62), (25, 54), (50, 42)]:
    ex = 796 + ln * math.sin(math.radians(ang))
    ey = 332 - ln * math.cos(math.radians(ang))
    line([(796, 334), (ex, ey)], (74, 138, 78), 7)
    ellipse(ex, ey, 13, 8, fill=(96, 168, 96))

# little shelf with a jam jar and mug, top left
d.rounded_rectangle(box(52, 196, 300, 216), radius=sc(8), fill=(150, 96, 58),
                    outline=(110, 66, 38), width=int(sc(4)))
d.rounded_rectangle(box(84, 116, 148, 196), radius=sc(14), fill=(196, 62, 74),
                    outline=(140, 40, 54), width=int(sc(4)))
d.rectangle(box(80, 102, 152, 122), fill=(232, 196, 120), outline=(170, 130, 70), width=int(sc(3)))
ellipse(116, 156, 17, 21, fill=(226, 96, 108))
d.rounded_rectangle(box(186, 132, 252, 196), radius=sc(12), fill=(96, 150, 170),
                    outline=(62, 104, 124), width=int(sc(4)))
arc(254, 164, 18, 22, -80, 80, (62, 104, 124), 9)
ellipse(219, 164, 15, 15, fill=(240, 248, 250))

# ---------- counter ----------
d.rectangle(box(0, 690, 1024, 1024), fill=(176, 116, 70))
for y in range(690, 1024, 4):
    t = (y - 690) / 334
    c = (int(196 - 46 * t), int(134 - 40 * t), int(82 - 28 * t))
    d.rectangle(box(0, y, 1024, y + 4), fill=c)
line([(0, 690), (1024, 690)], (120, 72, 38), 8)
for i in range(26):  # wood grain
    y = random.randint(712, 1006)
    x = random.randint(-40, 760)
    ln = random.randint(120, 300)
    arc(x + ln / 2, y, ln / 2, random.randint(5, 11), 180, 360,
        (150, 94, 52, 110), 3)

# soft shadows under the actors
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shadow)
sd.ellipse(box(400, 776, 980, 846), fill=(90, 46, 18, 110))
sd.ellipse(box(150, 806, 400, 862), fill=(90, 46, 18, 120))
shadow = shadow.filter(ImageFilter.GaussianBlur(sc(14)))
img.paste(shadow, (0, 0), shadow)
d = ImageDraw.Draw(img, "RGBA")

# ---------- empty plate the croissant escaped from ----------
ellipse(918, 796, 104, 30, fill=(240, 244, 248), outline=(150, 164, 180), width=5)
ellipse(918, 792, 76, 20, fill=(222, 232, 240))
for _ in range(16):  # crumbs left behind
    cx, cy = random.randint(856, 978), random.randint(780, 804)
    ellipse(cx, cy, random.randint(2, 5), random.randint(2, 4),
            fill=(196, 128, 58))

# ---------- flour skid trail + paw prints ----------
for i in range(60):
    t = random.random()
    x = 880 - t * 470 + random.randint(-16, 16)
    y = 792 + 20 * math.sin(t * 5.2) + t * 30 + random.randint(-12, 12)
    r = random.randint(4, 11)
    ellipse(x, y, r * 1.8, r * 0.45, fill=(255, 250, 238, random.randint(40, 95)))
for i in range(9):  # tiny paw prints beside the skid
    x = 800 - i * 52
    y = 862 + (14 if i % 2 else -8)
    ellipse(x, y, 9, 6, fill=(255, 250, 238, 210))
    for dx in (-8, 0, 8):
        ellipse(x + dx, y - 9, 3.4, 3.4, fill=(255, 250, 238, 210))


# ---------- the giant croissant ----------
# One fat crescent silhouette: tips low at both ends, belly arched high.
OUT = (122, 62, 22)
outer = []
inner = []
for i in range(61):
    t = 0.035 + 0.93 * i / 60       # blunt tips at both ends
    ang = math.pi * (1 - t)         # pi .. 0
    cx = 692 + 262 * math.cos(ang)
    cy = 762 - 152 * math.sin(ang) ** 0.92
    thick = 58 + 138 * math.sin(math.pi * t) ** 0.72
    outer.append((cx, cy - thick * 0.66))
    inner.append((cx, min(cy + thick * 0.78, 796)))
silhouette = outer + inner[::-1]
mask = Image.new("L", (W, H), 0)
md = ImageDraw.Draw(mask)
md.polygon([(sc(x), sc(y)) for x, y in silhouette], fill=255)
# golden gradient body clipped to the silhouette
body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(body)
for y in range(380, 830, 3):
    t = (y - 380) / 450
    c = (int(240 - 76 * t), int(168 - 74 * t), int(78 - 40 * t), 255)
    bd.rectangle(box(400, y, 990, y + 3), fill=c)
body.putalpha(mask)
img.paste(body, (0, 0), body)
d = ImageDraw.Draw(img, "RGBA")
seg_x = [478, 556, 642, 730, 816, 892]
# outline + segment grooves following the curve
line(outer, OUT, 7)
line(inner, OUT, 7)
line([outer[0], inner[0]], OUT, 7)
line([outer[-1], inner[-1]], OUT, 7)
for x in seg_x:
    # groove: a bowed line from outer edge to inner edge near this x
    pts = []
    for i in range(21):
        t = i / 20
        # find silhouette top/bottom at x by scanning the sampled edges
        top = min(outer, key=lambda p: abs(p[0] - x))[1]
        bot = min(inner, key=lambda p: abs(p[0] - x))[1]
        y = top + (bot - top) * t
        bow = 26 * math.sin(math.pi * t) * (1 if x < 692 else -1)
        pts.append((x + bow, y))
    line(pts, (150, 78, 28, 235), 7)
    line([(px + 9, py) for px, py in pts], (255, 224, 160, 200), 5)
# flaky speckles inside the silhouette
for _ in range(130):
    x, y = random.randint(440, 950), random.randint(430, 800)
    if mask.getpixel((sc(x), sc(y))) > 0:
        ellipse(x, y, random.randint(2, 6), random.randint(2, 4),
                fill=(160, 86, 30, 150))
for _ in range(40):
    x, y = random.randint(480, 920), random.randint(440, 640)
    if mask.getpixel((sc(x), sc(y))) > 0:
        ellipse(x, y, random.randint(2, 5), random.randint(2, 3),
                fill=(255, 240, 200, 180))
# crumbs tumbling off the dragged tip
for cx, cy, r in [(418, 792, 8), (392, 812, 6), (446, 818, 5), (368, 796, 4)]:
    ellipse(cx, cy, r, r * 0.75, fill=(222, 152, 72), outline=OUT, width=2)

# ---------- rope: tied round the near tip, taut to the paws ----------
line([(460, 700), (454, 772)], (150, 104, 58), 13)
line([(488, 690), (482, 782)], (150, 104, 58), 13)
line([(460, 700), (454, 772)], (205, 160, 102), 5)
line([(488, 690), (482, 782)], (205, 160, 102), 5)
ellipse(440, 712, 14, 11, fill=(170, 120, 70), outline=(120, 80, 42), width=3)
line([(440, 712), (340, 694)], (150, 104, 58), 11)
line([(440, 712), (340, 694)], (205, 160, 102), 5)
for t in range(1, 7):
    x = 440 - t * 13
    y = 712 - t * 2.4
    line([(x, y - 6), (x - 7, y + 6)], (120, 80, 42), 3)

# ---------- the tiny hamster, leaning back with everything ----------
# braced legs first (behind body)
line([(268, 782), (222, 842)], (214, 150, 92), 30)
line([(306, 790), (330, 850)], (214, 150, 92), 30)
ellipse(210, 850, 30, 13, fill=(248, 196, 168), outline=(170, 104, 70), width=4)
ellipse(342, 856, 30, 13, fill=(248, 196, 168), outline=(170, 104, 70), width=4)
for dx in (-16, 0, 16):  # toe beans
    ellipse(210 + dx, 846, 5, 5, fill=(232, 140, 130))
    ellipse(342 + dx, 852, 5, 5, fill=(232, 140, 130))
# heel skid puffs of flour
for cx, cy, r in [(176, 858, 16), (150, 866, 11), (374, 864, 13)]:
    ellipse(cx, cy, r, r * 0.55, fill=(255, 250, 238, 220))

# body tilted back (top toward the left, hauling leftward)
rot_ellipse(282, 724, 86, 104, -24, (232, 168, 104), (160, 96, 52), 6)
rot_ellipse(258, 748, 56, 76, -24, (255, 238, 214))
# back patch
rot_ellipse(322, 682, 44, 62, -24, (198, 124, 66))
# tail nub
ellipse(362, 800, 20, 17, fill=(255, 238, 214), outline=(160, 96, 52), width=4)

# head, cheeks puffed with effort
ellipse(238, 606, 78, 72, fill=(240, 182, 116), outline=(160, 96, 52), width=6)
ellipse(196, 646, 42, 34, fill=(252, 214, 168))   # left cheek pouch
ellipse(288, 640, 40, 32, fill=(252, 214, 168))   # right cheek pouch
ellipse(240, 656, 34, 26, fill=(255, 240, 220))   # muzzle
# ears, flattened back with strain
rot_ellipse(182, 548, 30, 22, 32, (232, 168, 104), (160, 96, 52), 5)
rot_ellipse(182, 550, 17, 12, 32, (248, 178, 170))
rot_ellipse(296, 540, 30, 22, -28, (232, 168, 104), (160, 96, 52), 5)
rot_ellipse(296, 542, 17, 12, -28, (248, 178, 170))
# head tuft blown back
for dx, dy in [(-16, -18), (2, -24), (20, -16)]:
    line([(238 + dx, 540), (222 + dx, 540 + dy)], (198, 124, 66), 8)
# squeezed-shut determined eyes + angled brows
arc(206, 610, 17, 13, 15, 165, (70, 42, 24), 7)
arc(276, 604, 17, 13, 15, 165, (70, 42, 24), 7)
line([(186, 584), (224, 598)], (120, 70, 36), 9)
line([(296, 578), (258, 592)], (120, 70, 36), 9)
# nose, gritted teeth, whiskers swept back
ellipse(240, 640, 11, 8, fill=(232, 116, 128), outline=(170, 70, 84), width=3)
d.rounded_rectangle(box(222, 660, 258, 682), radius=sc(7),
                    fill=(255, 255, 252), outline=(120, 80, 50), width=int(sc(4)))
line([(240, 661), (240, 681)], (190, 160, 130), 3)
line([(222, 671), (258, 671)], (190, 160, 130), 3)
for sx, sy, ex, ey in [(206, 648, 140, 632), (204, 662, 138, 664),
                       (274, 646, 336, 626), (276, 660, 340, 656)]:
    line([(sx, sy), (ex, ey)], (150, 112, 84, 200), 3)
# blush of effort
ellipse(184, 634, 16, 10, fill=(244, 140, 120, 170))
ellipse(300, 628, 16, 10, fill=(244, 140, 120, 170))

# arms stretched forward, paws gripping the rope over the shoulder
line([(300, 700), (338, 688)], (232, 168, 104), 30)
line([(286, 730), (326, 704)], (222, 156, 96), 28)
ellipse(336, 690, 19, 16, fill=(248, 196, 168), outline=(170, 104, 70), width=4)
ellipse(322, 706, 18, 15, fill=(248, 196, 168), outline=(170, 104, 70), width=4)
for dx in (-9, 0, 9):
    arc(336 + dx, 690, 6, 8, 250, 80, (170, 104, 70), 3)

# sweat beads flying off
for cx, cy, r, ang in [(150, 560, 13, -30), (118, 606, 10, -55),
                       (168, 508, 9, -15), (330, 500, 10, 25),
                       (366, 552, 8, 45)]:
    rot_ellipse(cx, cy, r * 0.72, r * 1.25, ang, (140, 205, 240),
                (90, 160, 205), 3)
    ellipse(cx - r * 0.25, cy - r * 0.4, r * 0.28, r * 0.28,
            fill=(235, 250, 255))
# strain arcs around the body
arc(268, 706, 128, 138, 130, 215, (190, 120, 70, 200), 6)
arc(268, 706, 152, 164, 140, 205, (190, 120, 70, 140), 5)

# warm vignette
vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vd = ImageDraw.Draw(vig)
vd.ellipse(box(-260, -260, 1284, 1284), outline=(120, 60, 20, 90), width=sc(240))
vig = vig.filter(ImageFilter.GaussianBlur(sc(90)))
img.paste(vig, (0, 0), vig)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry-art.png", optimize=True)
print("wrote entry-art.png", img.size)
