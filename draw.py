#!/usr/bin/env python3
"""Render entry.png: a dog caught red-pawed beside the ruined Christmas dinner.

Pillow, supersampled 3x and downscaled. Deterministic, no network.
Run locally; main.py (stdlib only) copies the shipped entry.png for grading.
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

S = 3
W = H = 1024
img = Image.new("RGB", (W * S, H * S), (24, 58, 54))
d = ImageDraw.Draw(img, "RGBA")
OUT = (46, 30, 22)


def sc(v):
    return v * S


def box(b):
    return [sc(x) for x in b]


def E(b, fill, outline=None, width=4):
    d.ellipse(box(b), fill=fill, outline=outline, width=sc(width) if outline else 1)


def RR(b, r, fill, outline=None, width=4):
    d.rounded_rectangle(box(b), radius=sc(r), fill=fill, outline=outline,
                        width=sc(width) if outline else 1)


def P(pts, fill, outline=None, width=4):
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=fill)
    if outline:
        d.line([(sc(x), sc(y)) for x, y in pts + [pts[0]]], fill=outline,
               width=sc(width), joint="curve")


def L(pts, fill, width=5):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(width), joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = width / 2
        E([x - r, y - r, x + r, y + r], fill)


def C(x, y, r, fill, outline=None, width=3):
    E([x - r, y - r, x + r, y + r], fill, outline, width)


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", sc(size))


# --- room -----------------------------------------------------------------
for i in range(64):  # wall gradient
    t = i / 63
    d.rectangle([0, sc(i * 12), sc(W), sc(i * 12 + 13)],
                fill=(int(22 + 26 * t), int(62 + 30 * t), int(56 + 22 * t)))
d.rectangle(box([0, 742, W, H]), fill=(112, 70, 42))          # floor
for y in range(770, H, 46):
    L([(0, y), (W, y - 14)], (88, 52, 30), 4)
for x in range(60, W, 170):
    L([(x, 748), (x - 40, H)], (92, 56, 32), 3)
E([70, 800, 980, 1010], (146, 38, 42), (196, 82, 70), 5)      # rug
E([130, 832, 920, 982], None, (222, 170, 92), 4)

# garland + lights across the top
for k, sag in enumerate((0, 46)):
    pts = [(x, 26 + sag + 44 * math.sin(math.pi * x / W)) for x in range(-10, W + 11, 32)]
    L(pts, (34, 96, 58), 9)
    cols = [(255, 90, 80), (255, 205, 80), (110, 220, 160), (120, 190, 255)]
    for i, (x, y) in enumerate(pts[1:-1]):
        C(x, y + 16, 15, cols[(i + k) % 4] + (70,))
        C(x, y + 16, 8, cols[(i + k) % 4], OUT, 2)

# --- Christmas tree, far left ----------------------------------------------
for i, (cx, top, half, bot) in enumerate([(150, 150, 92, 360), (150, 270, 122, 510),
                                           (150, 400, 152, 680)]):
    P([(cx, top), (cx - half, bot), (cx + half, bot)], (30, 110, 64), OUT, 4)
    for j in range(7):
        yy = top + (bot - top) * (j + 1) / 8
        ww = half * (j + 1) / 8
        L([(cx - ww * .8, yy), (cx + ww * .8, yy + 16)], (24, 88, 50), 7)
RR([128, 668, 176, 736], 8, (96, 58, 34), OUT, 4)
star = []
for i in range(10):
    a = -math.pi / 2 + i * math.pi / 5
    r = 34 if i % 2 == 0 else 15
    star.append((150 + r * math.cos(a), 128 + r * math.sin(a)))
P(star, (255, 205, 70), OUT, 3)
for i, (x, y, c) in enumerate([(120, 300, (230, 60, 60)), (185, 380, (255, 205, 80)),
                               (95, 470, (120, 190, 255)), (210, 540, (230, 60, 60)),
                               (140, 600, (255, 160, 200)), (225, 640, (110, 220, 160))]):
    C(x, y, 14, c, OUT, 3)
    C(x - 4, y - 5, 4, (255, 255, 255))
# one ornament has escaped and shattered by the tree
for pts in [[(268, 880), (300, 862), (306, 892)], [(312, 884), (344, 870), (340, 900)],
            [(286, 902), (318, 896), (306, 922)]]:
    P(pts, (120, 190, 255), OUT, 3)

# --- the ruined dinner table, right -----------------------------------------
# askew tablecloth + slanted top
P([(560, 560), (992, 500), (992, 640), (880, 700), (790, 648), (690, 706), (600, 650)],
  (238, 228, 208), OUT, 5)
P([(560, 560), (992, 500), (992, 548), (560, 606)], (196, 44, 48), OUT, 4)
for x, y0 in [(596, 640), (946, 620)]:
    L([(x, y0), (x - 8, 852)], (84, 50, 30), 20)
    L([(x, y0), (x - 8, 852)], OUT, 3)
# cranberry splat + gravy river down the cloth
for x, y, r in [(700, 590, 34), (748, 606, 22), (668, 618, 18), (724, 566, 15)]:
    C(x, y, r, (168, 24, 44))
for x, y, r in [(858, 560, 30), (890, 596, 20), (872, 640, 15), (884, 690, 11)]:
    C(x, y, r, (150, 96, 44))
# half-eaten turkey, one drumstick already gone
E([742, 438, 938, 548], (176, 102, 52), OUT, 5)
E([776, 462, 884, 532], (205, 132, 70))
C(762, 452, 34, (196, 118, 60), OUT, 4)                        # remaining drumstick
L([(742, 430), (712, 398)], (246, 236, 214), 15)
C(706, 392, 15, (246, 236, 214), OUT, 3)
C(724, 384, 14, (246, 236, 214), OUT, 3)
for x, y, r in [(902, 462, 17), (922, 488, 15)]:  # bite scallops on the rim
    C(x, y, r, (196, 44, 48))
# overturned gravy boat, tipped candle, scattered sprouts & plates
E([596, 500, 692, 556], (250, 248, 240), OUT, 4)
P([(660, 506), (706, 486), (692, 528)], (250, 248, 240), OUT, 4)
E([612, 512, 676, 540], (150, 96, 44))
L([(946, 452), (976, 500)], (244, 232, 200), 20)
E([958, 492, 1002, 522], (150, 110, 60), OUT, 3)
C(942, 444, 12, (255, 170, 60))
C(942, 444, 6, (255, 226, 150))
for x, y in [(640, 586), (806, 574), (936, 586), (700, 540)]:
    C(x, y, 15, (86, 160, 74), OUT, 3)
    L([(x - 10, y - 6), (x, y + 4), (x + 10, y - 6)], (52, 110, 46), 3)
    L([(x - 10, y + 8), (x, y - 2), (x + 10, y + 8)], (120, 196, 104), 3)
E([566, 612, 660, 652], (250, 248, 240), OUT, 4)              # plate sliding off
E([586, 622, 640, 644], (214, 206, 188))
# gravy puddle + the missing drumstick bone on the floor
E([640, 856, 940, 946], (150, 96, 44, 235))
E([700, 876, 872, 922], (172, 116, 58, 235))
L([(724, 912), (806, 884)], (246, 236, 214), 17)
for x, y in [(716, 906), (722, 926), (812, 876), (820, 896)]:
    C(x, y, 16, (246, 236, 214), OUT, 3)

# gravy pawprints: the trail of evidence, table -> dog
def paw(x, y, s, ang, col):
    ca, sa = math.cos(ang), math.sin(ang)
    for dx, dy, r in [(0, 6, 13), (-17, -8, 7), (-6, -15, 7), (6, -15, 7), (17, -8, 7)]:
        px, py = x + (dx * ca - dy * sa) * s, y + (dx * sa + dy * ca) * s
        C(px, py, r * s, col)

for x, y, a in [(612, 820, -.5), (560, 866, -.9), (618, 920, -.4), (540, 952, -.8)]:
    paw(x, y, 1.0, a, (150, 96, 44, 220))

# --- THE DOG: sitting very, very innocently ---------------------------------
# tail, wagging hard enough to blur (he is delighted with himself)
tail=[(268-118*math.sin(t*1.9), 828-104*t+40*math.sin(t*3.1)) for t in [i/16 for i in range(17)]]
L(tail, (196, 132, 74), 42)
C(tail[-1][0], tail[-1][1], 24, (246, 230, 204), OUT, 4)
for a in (-.5, -.15, .2):  # wag arcs
    pts=[(118+66*math.cos(a+t), 742+66*math.sin(a+t)) for t in [i*.09 for i in range(7)]]
    L(pts,(255,225,170,190),6)
# haunches + body
E([238, 640, 470, 930], (196, 132, 74), OUT, 5)
E([430, 640, 640, 930], (196, 132, 74), OUT, 5)
E([292, 560, 600, 940], (214, 150, 88), OUT, 5)
E([356, 660, 540, 930], (246, 230, 204))                       # belly
for x in (300, 560):                                          # back paws
    E([x - 58, 896, x + 66, 952], (246, 230, 204), OUT, 4)
    for dx in (-30, 0, 30):
        L([(x + dx, 912), (x + dx, 938)], OUT, 3)
# front legs: one planted, one raised and dripping gravy ("red-pawed")
RR([356, 730, 424, 922], 30, (214, 150, 88), OUT, 5)
E([344, 896, 440, 952], (246, 230, 204), OUT, 4)
for dx in (-26, 2, 30):
    L([(392 + dx, 912), (392 + dx, 938)], OUT, 3)
L([(516, 740), (596, 806)], (214, 150, 88), 62)               # raised leg
L([(516, 740), (596, 806)], OUT, 3)
E([556, 766, 664, 852], (246, 230, 204), OUT, 5)              # raised paw
for dx in (-32, 0, 32):
    L([(610 + dx, 782), (610 + dx, 812)], OUT, 3)
C(588, 828, 17, (150, 96, 44))                                 # gravy on the paw
C(628, 806, 13, (168, 24, 44))                                 # cranberry too
for x, y in [(600, 884), (626, 922)]:                          # drips
    P([(x, y - 22), (x - 10, y + 8), (x + 10, y + 8)], (150, 96, 44))
    C(x, y + 8, 10, (150, 96, 44))
# tinsel garland worn as a necklace (evidence item #2)
for i in range(13):
    a = math.radians(18 + i * 12)
    x, y = 446 + 138 * math.cos(a), 588 + 92 * math.sin(a)
    C(x, y, 13, [(230, 60, 60), (255, 205, 80), (110, 220, 160)][i % 3], OUT, 2)
# floppy ears, pinned back in guilt
P([(322, 330), (238, 420), (262, 586), (348, 560), (368, 400)], (146, 88, 48), OUT, 5)
P([(560, 330), (648, 424), (618, 588), (534, 560), (516, 400)], (146, 88, 48), OUT, 5)
# head
E([292, 272, 602, 616], (222, 162, 98), OUT, 6)
E([330, 300, 470, 430], (236, 182, 120))                       # forehead light
# askew Santa hat
P([(330, 318), (470, 176), (612, 300), (520, 330), (420, 306)], (196, 44, 48), OUT, 5)
P([(470, 176), (612, 300), (560, 322), (452, 238)], (168, 32, 40))
RR([312, 292, 606, 352], 28, (250, 248, 240), OUT, 5)
C(618, 308, 30, (250, 248, 240), OUT, 4)                      # pom-pom
# muzzle, thoroughly incriminating
E([356, 452, 548, 606], (246, 230, 204), OUT, 5)
for x, y, r in [(392, 540, 24), (428, 566, 18), (512, 548, 20), (488, 576, 14)]:
    C(x, y, r, (150, 96, 44, 225))                             # gravy beard
C(536, 512, 15, (168, 24, 44))                                 # cranberry on cheek
E([414, 452, 492, 512], (52, 34, 30), OUT, 4)                  # nose
C(438, 470, 11, (255, 255, 255))
L([(453, 510), (453, 540)], OUT, 5)
# guilty grin: wavy mouth, one tooth, tongue trying to clean up
pts = [(384 + i * 9, 548 + 10 * math.sin(i * 1.5)) for i in range(16)]
L(pts, OUT, 6)
P([(492, 552), (516, 550), (504, 582)], (255, 255, 255), OUT, 3)
E([420, 560, 486, 620], (238, 128, 140), OUT, 4)               # tongue
L([(453, 574), (453, 606)], (205, 96, 110), 4)
# HUGE innocent eyes, pupils slid hard toward the table
for cx in (388, 512):
    E([cx - 52, 356, cx + 52, 462], (255, 255, 255), OUT, 5)
    C(cx + 26, 400, 27, (52, 34, 30))
    C(cx + 35, 390, 9, (255, 255, 255))
    C(cx + 16, 414, 5, (255, 255, 255))
# raised, pleading brows + a sweat drop
L([(340, 362), (388, 344), (436, 360)], OUT, 9)
L([(472, 360), (520, 344), (562, 364)], OUT, 9)
P([(640, 392), (622, 434), (658, 434)], (150, 205, 240), OUT, 3)
C(640, 434, 18, (150, 205, 240), OUT, 3)
# blush of shame
E([318, 470, 378, 512], (240, 140, 120, 130))
E([522, 470, 582, 512], (240, 140, 120, 130))

# --- speech bubble: the alibi ----------------------------------------------
RR([618, 118, 986, 262], 44, (255, 253, 246), OUT, 5)
P([(660, 252), (612, 330), (724, 258)], (255, 253, 246))
L([(660, 252), (612, 330)], OUT, 5)
L([(612, 330), (724, 258)], OUT, 5)
f = font(33)
d.text((sc(802), sc(160)), "I was guarding it.", font=f, fill=(52, 34, 30), anchor="mm")
f2 = font(24, bold=False)
d.text((sc(802), sc(216)), "The turkey attacked first.", font=f2, fill=(110, 84, 66), anchor="mm")

img = img.resize((W, H), Image.LANCZOS)
img.save(Path(__file__).resolve().parent / "entry.png")
print("entry.png", img.size)
