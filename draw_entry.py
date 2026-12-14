#!/usr/bin/env python3
"""Draw the loaf-achieved entry: a flour-dusted robot hoisting its first sourdough."""
import math
import random
from PIL import Image, ImageDraw, ImageFilter

S = 2048
random.seed(1214)
img = Image.new("RGB", (S, S), (247, 217, 176))
d = ImageDraw.Draw(img, "RGBA")
OUTLINE = (91, 58, 42, 255)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


# warm wall gradient
for y in range(S):
    d.line([(0, y), (S, y)], fill=lerp((250, 226, 188), (233, 176, 128), y / S))

# arched window with morning glow, right side
glow = Image.new("RGBA", (S, S), (255, 240, 196, 0))
g = ImageDraw.Draw(glow)
g.rounded_rectangle([1500, 190, 1930, 980], 215, fill=(255, 240, 196, 235))
g.ellipse([1580, 300, 1760, 480], fill=(255, 214, 130, 255))
glow = glow.filter(ImageFilter.GaussianBlur(6))
img.paste(glow, (0, 0), glow)
d = ImageDraw.Draw(img, "RGBA")
d.rounded_rectangle([1500, 190, 1930, 980], 215, outline=(154, 96, 58, 255), width=22)
d.line([(1715, 210), (1715, 980)], fill=(154, 96, 58, 255), width=16)
d.line([(1510, 620), (1920, 620)], fill=(154, 96, 58, 255), width=16)

# shelf with jars and a herb pot, left side (kept quiet)
d.rounded_rectangle([130, 560, 620, 600], 18, fill=(154, 96, 58, 255))
for x, h, c in [(190, 190, (196, 120, 74)), (330, 140, (222, 168, 102)), (455, 170, (168, 96, 66))]:
    d.rounded_rectangle([x, 560 - h, x + 105, 560], 26, fill=c + (255,), outline=OUTLINE, width=8)
    d.rounded_rectangle([x + 8, 560 - h - 34, x + 97, 560 - h + 6], 14, fill=(120, 74, 48, 255))
d.polygon([(250, 900), (430, 900), (400, 1030), (280, 1030)], fill=(176, 92, 60, 255), outline=OUTLINE)
for ang in range(-70, 80, 24):
    ex = 340 + 150 * math.sin(math.radians(ang))
    ey = 900 - 190 * math.cos(math.radians(ang))
    d.line([(340, 905), (ex, ey)], fill=(96, 138, 82, 255), width=20)
    d.ellipse([ex - 42, ey - 30, ex + 42, ey + 30], fill=(118, 164, 96, 255))

# hanging pan
d.line([(250, 120), (250, 300)], fill=(110, 72, 48, 255), width=14)
d.ellipse([140, 300, 360, 520], fill=(88, 84, 92, 255), outline=OUTLINE, width=10)
d.ellipse([185, 345, 315, 475], fill=(116, 112, 122, 255))

# wooden counter
d.rectangle([0, 1610, S, S], fill=(150, 92, 54, 255))
d.rectangle([0, 1610, S, 1665], fill=(176, 114, 68, 255))
for x in range(120, S, 340):
    d.line([(x, 1680), (x - 60, S)], fill=(126, 76, 44, 160), width=10)
for y in (1820, 1970):
    d.line([(0, y), (S, y)], fill=(126, 76, 44, 120), width=8)

# soft shadow under the robot
shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
ImageDraw.Draw(shadow).ellipse([520, 1810, 1560, 1990], fill=(70, 38, 22, 110))
shadow = shadow.filter(ImageFilter.GaussianBlur(35))
img.paste(shadow, (0, 0), shadow)
d = ImageDraw.Draw(img, "RGBA")


# ---- tipped flour sack at the robot's feet, spilling white ----
d.ellipse([150, 1830, 760, 1985], fill=(255, 252, 244, 235))          # spill puddle
d.ellipse([300, 1865, 620, 1960], fill=(255, 255, 255, 255))
sack = [(255, 1560), (520, 1490), (640, 1620), (600, 1880), (330, 1900), (235, 1760)]
d.polygon(sack, fill=(222, 196, 158, 255), outline=OUTLINE, width=12)
d.polygon([(520, 1490), (640, 1620), (560, 1660), (470, 1560)], fill=(196, 166, 124, 255), outline=OUTLINE, width=10)
d.ellipse([455, 1565, 650, 1690], fill=(255, 253, 246, 255), outline=OUTLINE, width=8)  # open mouth of flour
d.line([(410, 1855), (410, 1665)], fill=(176, 144, 104, 255), width=13)                  # wheat stalk label
for wy in (1705, 1760, 1815):
    d.line([(410, wy), (345, wy - 55)], fill=(176, 144, 104, 255), width=13)
    d.line([(410, wy), (475, wy - 55)], fill=(176, 144, 104, 255), width=13)
    d.ellipse([322, wy - 82, 368, wy - 38], fill=(196, 164, 110, 255))
    d.ellipse([452, wy - 82, 498, wy - 38], fill=(196, 164, 110, 255))
for _ in range(26):  # flour specks around the spill
    x, y = random.uniform(140, 820), random.uniform(1760, 2000)
    r = random.uniform(6, 20)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 220))

# ---- robot: legs and shoes ----
for cx in (855, 1195):
    d.rounded_rectangle([cx - 62, 1690, cx + 62, 1885], 50, fill=(120, 128, 140, 255), outline=OUTLINE, width=10)
    d.rounded_rectangle([cx - 130, 1855, cx + 145, 1955], 48, fill=(164, 62, 50, 255), outline=OUTLINE, width=10)
    d.ellipse([cx - 130, 1855, cx + 145, 1925], fill=(196, 84, 64, 255))

# ---- arms raised high and wide, hoisting the board (drawn before the head) ----
for sx, hx in [(680, 520), (1370, 1535)]:
    d.line([(sx, 1420), (hx, 690)], fill=OUTLINE, width=132)
    d.line([(sx, 1420), (hx, 690)], fill=(178, 196, 210, 255), width=104)
    d.line([(sx - 26, 1400), (hx - 26, 710)], fill=(214, 228, 238, 255), width=34)  # metal sheen
    for t in (0.30, 0.56, 0.82):  # segmented joints
        jx, jy = sx + (hx - sx) * t, 1420 + (690 - 1420) * t
        d.ellipse([jx - 64, jy - 64, jx + 64, jy + 64], fill=(140, 162, 182, 255), outline=OUTLINE, width=10)
        d.ellipse([jx - 18, jy - 18, jx + 18, jy + 18], fill=(240, 178, 110, 255), outline=OUTLINE, width=7)

# ---- body with red apron ----
d.rounded_rectangle([690, 1300, 1360, 1780], 190, fill=(255, 243, 223, 255), outline=OUTLINE, width=13)
d.polygon([(790, 1330), (1260, 1330), (1330, 1760), (720, 1760)], fill=(200, 75, 63, 255), outline=OUTLINE, width=11)
d.line([(790, 1330), (905, 1505)], fill=(164, 54, 44, 255), width=26)   # apron straps
d.line([(1260, 1330), (1145, 1505)], fill=(164, 54, 44, 255), width=26)
d.rounded_rectangle([905, 1505, 1145, 1690], 36, fill=(216, 96, 80, 255), outline=(150, 48, 40, 255), width=10)
d.line([(740, 1585), (1310, 1585)], fill=(150, 48, 40, 255), width=14)  # waist tie

# flour handprint slapped on the apron skirt, plus dusting all over the red
for dx, dy, r in [(0, 0, 54), (-62, -82, 25), (-22, -104, 25), (20, -104, 25), (60, -78, 23)]:
    cx, cy = 855 + dx, 1645 + dy
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 252, 244, 225))
for _ in range(38):
    x, y = random.uniform(760, 1300), random.uniform(1360, 1740)
    r = random.uniform(3, 10)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 252, 244, 140))

# ---- head ----
for cx in (618, 1432):  # ear knobs
    d.ellipse([cx - 72, 1010, cx + 72, 1154], fill=(196, 84, 64, 255), outline=OUTLINE, width=10)
    d.ellipse([cx - 34, 1048, cx + 34, 1116], fill=(240, 178, 110, 255))
d.rounded_rectangle([625, 700, 1425, 1400], 300, fill=(255, 246, 228, 255), outline=OUTLINE, width=14)
d.rounded_rectangle([625, 700, 1425, 880], 300, fill=(255, 252, 240, 160))  # forehead sheen
# bent antenna escaping sideways past the ear, flour ball on the tip
d.line([(1400, 800), (1560, 730), (1635, 790)], fill=OUTLINE, width=42)
d.line([(1400, 800), (1560, 730), (1635, 790)], fill=(140, 162, 182, 255), width=26)
d.ellipse([1585, 735, 1710, 860], fill=(245, 166, 60, 255), outline=OUTLINE, width=11)
d.ellipse([1595, 730, 1685, 800], fill=(255, 253, 246, 240))  # flour cap on the antenna ball
# robot rivets on the head shell
for rx, ry in [(700, 820), (1350, 820), (700, 1290), (1350, 1290)]:
    d.ellipse([rx - 17, ry - 17, rx + 17, ry + 17], fill=(178, 196, 210, 255), outline=OUTLINE, width=7)
    d.line([(rx - 10, ry), (rx + 10, ry)], fill=OUTLINE, width=6)


# ---- face: one wide hopeful eye, one squinting with pride ----
# wide eye (left)
d.ellipse([745, 945, 955, 1155], fill=(58, 42, 40, 255))
d.ellipse([782, 982, 918, 1118], fill=(245, 166, 60, 255))
d.ellipse([818, 1018, 882, 1082], fill=(70, 40, 24, 255))
d.ellipse([800, 995, 852, 1047], fill=(255, 255, 255, 255))
d.ellipse([872, 1078, 902, 1108], fill=(255, 240, 210, 255))
# proud squint (right): happy arc with a glowing amber slit under it
d.arc([1085, 960, 1310, 1130], 195, 345, fill=(58, 42, 40, 255), width=42)
d.arc([1120, 1010, 1275, 1125], 20, 160, fill=(245, 166, 60, 255), width=30)
# raised brows, hopeful
d.arc([740, 855, 960, 985], 200, 330, fill=OUTLINE, width=30)
d.arc([1090, 845, 1310, 975], 205, 335, fill=OUTLINE, width=30)
# rosy cheek lights
for cx in (745, 1305):
    d.ellipse([cx - 78, 1150, cx + 78, 1238], fill=(248, 150, 128, 190))
# wobbly determined smile, slightly open with effort
d.arc([905, 1120, 1150, 1300], 25, 155, fill=(120, 58, 44, 255), width=34)
d.pieslice([955, 1185, 1100, 1285], 15, 165, fill=(150, 70, 58, 255))
d.ellipse([985, 1235, 1070, 1278], fill=(238, 140, 128, 255))  # tongue tip

# flour dusted over face and head: soft white blobs
dust = Image.new("RGBA", (S, S), (255, 253, 247, 0))
dd = ImageDraw.Draw(dust)
for cx, cy, r in [(720, 790, 120), (800, 740, 90), (1330, 800, 105), (1265, 735, 75),
                  (690, 1240, 85), (1360, 1220, 80), (1025, 730, 70)]:
    for _ in range(14):
        x = cx + random.uniform(-r, r) * 0.8
        y = cy + random.uniform(-r, r) * 0.55
        rr = random.uniform(18, 52)
        dd.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 253, 247, 150))
dust = dust.filter(ImageFilter.GaussianBlur(10))
img.paste(dust, (0, 0), dust)
d = ImageDraw.Draw(img, "RGBA")
# visible flour smudges: one across the forehead, one on the proud cheek
for cx, cy, r in [(790, 765, 62), (865, 745, 48), (725, 800, 42), (1315, 1185, 46), (1365, 1150, 34)]:
    d.ellipse([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62], fill=(255, 255, 255, 235))

# ---- the board, tilted, and the lopsided loaf on it ----
def chaikin(pts, rounds=3):
    for _ in range(rounds):
        nxt = []
        for i in range(len(pts)):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % len(pts)]
            nxt += [(x1 * 0.75 + x2 * 0.25, y1 * 0.75 + y2 * 0.25),
                    (x1 * 0.25 + x2 * 0.75, y1 * 0.25 + y2 * 0.75)]
        pts = nxt
    return pts


board = [(420, 650), (1640, 545), (1670, 655), (450, 765)]
d.polygon(board, fill=(186, 130, 78, 255), outline=OUTLINE, width=13)
d.line([(455, 712), (1645, 605)], fill=(150, 98, 56, 255), width=13)
d.line([(470, 672), (1630, 568)], fill=(214, 164, 106, 255), width=10)

# loaf: tall proud dome on the left, sagging droop sliding off the right
loaf = [(560, 645), (560, 470), (650, 320), (830, 230), (1030, 245), (1170, 340),
        (1310, 385), (1460, 440), (1575, 545), (1605, 690), (1545, 845), (1445, 800),
        (1395, 665), (1200, 630), (900, 645)]
d.polygon(chaikin(loaf), fill=(201, 123, 61, 255), outline=OUTLINE, width=13)
# crust shading: lighter crown, darker sagging belly
d.polygon(chaikin([(575, 470), (660, 330), (830, 245), (1020, 255), (1160, 340), (1050, 430),
           (820, 420), (650, 500)]), fill=(233, 179, 106, 255))
d.polygon(chaikin([(1300, 570), (1460, 500), (1575, 570), (1605, 690), (1545, 845),
           (1445, 800), (1395, 665)]), fill=(176, 100, 48, 255))
# scored slashes down the crown, cream against the crust
for sx, sy, ln in [(760, 350, 210), (940, 320, 230), (1120, 370, 190), (1285, 435, 150)]:
    d.line([(sx, sy), (sx + ln * 0.72, sy + ln * 0.42)], fill=(255, 238, 205, 255), width=42)
    d.line([(sx, sy), (sx + ln * 0.72, sy + ln * 0.42)], fill=(255, 248, 226, 255), width=20)
# droop fold lines where it sags over the board edge
for x0 in (1415, 1485, 1545):
    d.arc([x0 - 70, 580, x0 + 70, 850], 300, 80, fill=(140, 78, 38, 255), width=16)
# flour dusting on the loaf
for _ in range(40):
    x, y = random.uniform(620, 1480), random.uniform(270, 560)
    r = random.uniform(5, 16)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 238, 200))
# a crumb and flour specks falling from the drooping tip
for x, y, r in [(1565, 925, 20), (1505, 1005, 13), (1600, 1065, 10), (1440, 1115, 8)]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=(222, 168, 102, 255), outline=OUTLINE, width=5)

# hands gripping the board's front edge
for hx, hy in [(520, 705), (1535, 615)]:
    d.ellipse([hx - 82, hy - 70, hx + 82, hy + 80], fill=(255, 243, 223, 255), outline=OUTLINE, width=11)
    for fx in (-48, -16, 16, 48):
        d.line([(hx + fx, hy - 55), (hx + fx, hy + 5)], fill=OUTLINE, width=10)

# steam curls of fresh bread, plus a tiny heart of pride
for cx, cy in [(820, 165), (1080, 140)]:
    d.arc([cx - 55, cy - 70, cx + 55, cy + 40], 90, 300, fill=(255, 252, 244, 210), width=24)
    d.arc([cx - 45, cy - 150, cx + 65, cy - 40], 250, 110, fill=(255, 252, 244, 170), width=24)
hx, hy, hr = 1690, 1180, 62
d.ellipse([hx - hr, hy - hr * 0.7, hx, hy + hr * 0.5], fill=(232, 110, 104, 235))
d.ellipse([hx, hy - hr * 0.7, hx + hr, hy + hr * 0.5], fill=(232, 110, 104, 235))
d.polygon([(hx - hr + 8, hy), (hx + hr - 8, hy), (hx, hy + hr * 1.25)], fill=(232, 110, 104, 235))

# drifting flour motes in the warm light
for _ in range(70):
    x, y = random.uniform(80, 1970), random.uniform(120, 1550)
    r = random.uniform(4, 13)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 130))

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("wrote entry.png", out.size)
