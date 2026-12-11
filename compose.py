"""Compose entry.png for 'The Great Egg Escape' (Fridge at 3 A.M.).

Procedural PIL illustration rendered at 2048x2048 and downscaled to
1024x1024 for smooth edges. Story: five eggs tiptoe in single file
out of their open carton across the middle shelf toward the bright
crack of the fridge door, the lead egg carrying a tiny suitcase.
A wall clock's hands sit at 3:00. No words carry the joke.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFilter

U = 2  # render scale: all coordinates below are in 1024-space


def X(v):
    return v * U


# Palette
NIGHT = (8, 13, 30)
CAVITY_TOP = (34, 66, 108)
CAVITY_BOT = (16, 34, 66)
STEEL = (148, 178, 205)
STEEL_DK = (96, 126, 156)
OUTLINE = (10, 18, 38)
EGG = (252, 246, 231)
EGG_SHADE = (238, 226, 199)
CARTON = (176, 141, 95)
CARTON_DK = (138, 107, 66)
BULB = (255, 233, 168)
CRACK = (255, 244, 196)
ORANGE = (245, 150, 60)
DIM = (70, 96, 128)
DIM_DK = (48, 70, 98)


def egg_points(cx, cy, rx, ry, lean=0.0):
    """Parametric egg outline: narrower at the top, wider at the base."""
    pts = []
    for i in range(72):
        t = 2 * math.pi * i / 72
        w = rx * math.sin(t) * (1 - 0.24 * math.cos(t))
        x = cx + w + lean * (-math.cos(t))
        y = cy - ry * math.cos(t)
        pts.append((X(x), X(y)))
    return pts


def draw_egg(d, cx, base_y, h, mood, lean=0.0, step=0):
    """One tiptoeing egg standing on base_y (its feet touch there)."""
    ry = h / 2
    rx = h * 0.36
    cy = base_y - ry - 10
    # soft shadow
    d.ellipse([X(cx - rx), X(base_y - 8), X(cx + rx), X(base_y + 10)],
              fill=(6, 10, 24, 120))
    # legs mid-stride: one planted, one lifted forward, knees bent
    lift = 22 if step % 2 == 0 else 4
    hip_y = base_y - 26
    for fx, fy, knee in ((cx - rx * 0.42, base_y - lift, -8),
                         (cx + rx * 0.42, base_y - (26 - lift), 10)):
        d.line([X(cx + (fx - cx) * 0.5), X(hip_y), X(fx + knee), X((hip_y + fy) / 2),
                X(fx), X(fy - 4)], fill=ORANGE, width=X(7))
        d.ellipse([X(fx - 15), X(fy - 7), X(fx + 19), X(fy + 6)],
                  fill=ORANGE, outline=OUTLINE, width=X(2))
    # body
    pts = egg_points(cx, cy, rx, ry, lean)
    d.polygon(pts, fill=EGG, outline=OUTLINE, width=X(4))
    # warm light kiss on the door side
    d.arc([X(cx - rx * 0.75), X(cy - ry * 0.8), X(cx + rx * 1.05), X(cy + ry * 0.85)],
          start=-55, end=55, fill=(255, 214, 130), width=X(5))
    # belly shade
    d.arc([X(cx - rx * 0.8), X(cy - ry * 0.2), X(cx + rx * 0.8), X(cy + ry * 0.95)],
          start=25, end=155, fill=EGG_SHADE, width=X(4))
    ex = cx - rx * 0.18  # face kept clear of the egg ahead in the file
    ey = cy - ry * 0.18
    ew = rx * 0.34
    if mood == "sleepy":
        for s in (-1, 1):
            d.arc([X(ex + s * ew - 12), X(ey - 8), X(ex + s * ew + 12), X(ey + 10)],
                  start=15, end=165, fill=OUTLINE, width=X(4))
        d.ellipse([X(ex - 9), X(ey + 22), X(ex + 9), X(ey + 44)],
                  fill=(120, 70, 60), outline=OUTLINE, width=X(3))
    elif mood == "shush":
        for s in (-1, 1):
            d.ellipse([X(ex + s * ew - 7), X(ey - 9), X(ex + s * ew + 7), X(ey + 9)],
                      fill=OUTLINE)
        d.ellipse([X(ex - 6), X(ey + 24), X(ex + 6), X(ey + 38)],
                  fill=OUTLINE)
        # arm raised, finger to lips
        d.line([X(cx + rx * 0.85), X(cy + ry * 0.25), X(ex + 14), X(ey + 30)],
               fill=OUTLINE, width=X(5))
        d.ellipse([X(ex + 6), X(ey + 22), X(ex + 20), X(ey + 36)], fill=EGG,
                  outline=OUTLINE, width=X(3))
    elif mood == "nervous":
        for s in (-1, 1):
            d.ellipse([X(ex + s * ew - 8), X(ey - 10), X(ex + s * ew + 8), X(ey + 10)],
                      fill=OUTLINE)
            d.line([X(ex + s * ew - 11), X(ey - 20), X(ex + s * ew + 9), X(ey - 26)],
                   fill=OUTLINE, width=X(4))
        wave = [(X(ex - 16 + 8 * i), X(ey + 30 + (5 if i % 2 else -5))) for i in range(5)]
        d.line(wave, fill=OUTLINE, width=X(4))
        # sweat drop
        sx, sy = cx - rx * 0.75, cy - ry * 0.55
        d.polygon([(X(sx), X(sy - 16)), (X(sx - 9), X(sy + 6)), (X(sx + 9), X(sy + 6))],
                  fill=(140, 205, 255), outline=OUTLINE, width=X(2))
        d.ellipse([X(sx - 9), X(sy), X(sx + 9), X(sy + 14)],
                  fill=(140, 205, 255), outline=OUTLINE, width=X(2))
    elif mood == "lookback":
        bx = cx - rx * 0.15
        for s in (-1, 1):
            d.ellipse([X(bx + s * ew - 7), X(ey - 9), X(bx + s * ew + 7), X(ey + 9)],
                      fill=OUTLINE)
            d.arc([X(bx + s * ew - 12), X(ey - 26), X(bx + s * ew + 12), X(ey - 8)],
                  start=200, end=340, fill=OUTLINE, width=X(4))
        d.arc([X(bx - 12), X(ey + 16), X(bx + 12), X(ey + 34)],
              start=200, end=340, fill=OUTLINE, width=X(4))
        # arm pointing back at the carton
        d.line([X(cx - rx * 0.8), X(cy + ry * 0.2), X(cx - rx * 1.35), X(cy - ry * 0.1)],
               fill=OUTLINE, width=X(5))
    else:  # leader: determined grin, eyes on the crack
        for s in (-1, 1):
            d.ellipse([X(ex + s * ew - 7), X(ey - 9), X(ex + s * ew + 7), X(ey + 9)],
                      fill=OUTLINE)
            d.line([X(ex + s * ew - 11), X(ey - 24), X(ex + s * ew + 10), X(ey - 17)],
                   fill=OUTLINE, width=X(5))
        d.arc([X(ex - 14), X(ey + 12), X(ex + 16), X(ey + 38)],
              start=15, end=150, fill=OUTLINE, width=X(4))
        # free arm reaching for the door crack
        d.line([X(cx + rx * 0.9), X(cy + ry * 0.1), X(cx + rx * 1.5), X(cy - ry * 0.15)],
               fill=OUTLINE, width=X(5))
        d.ellipse([X(cx + rx * 1.42), X(cy - ry * 0.22), X(cx + rx * 1.58), X(cy - ry * 0.06)],
                  fill=EGG, outline=OUTLINE, width=X(3))
    # rosy cheek
    d.ellipse([X(ex + ew + 8), X(ey + 14), X(ex + ew + 26), X(ey + 28)],
              fill=(250, 180, 160))
    return cy


def draw_suitcase(d, x, y):
    """Tiny brown suitcase swinging at the leader's side."""
    d.line([X(x + 30), X(y - 20), X(x + 30), X(y)], fill=OUTLINE, width=X(5))
    d.rounded_rectangle([X(x), X(y), X(x + 62), X(y + 50)], radius=X(8),
                        fill=(150, 96, 52), outline=OUTLINE, width=X(4))
    d.line([X(x), X(y + 25), X(x + 62), X(y + 25)], fill=(110, 68, 34), width=X(5))
    d.rectangle([X(x + 24), X(y + 18), X(x + 38), X(y + 32)], fill=(240, 200, 90),
                outline=OUTLINE, width=X(2))
    # leader's other arm down to the handle
    d.line([X(x + 58), X(y - 34), X(x + 32), X(y - 16)], fill=OUTLINE, width=X(5))


def draw_carton(d, base_y):
    """Open egg carton at the left of the middle shelf, cups empty."""
    # lid flipped open, leaning back
    d.polygon([(X(96), X(base_y - 96)), (X(64), X(base_y - 238)),
               (X(150), X(base_y - 262)), (X(196), X(base_y - 110))],
              fill=CARTON_DK, outline=OUTLINE, width=X(4))
    d.polygon([(X(196), X(base_y - 110)), (X(150), X(base_y - 262)),
               (X(310), X(base_y - 238)), (X(330), X(base_y - 96))],
              fill=CARTON, outline=OUTLINE, width=X(4))
    # embossed egg oval on the lid so the carton reads at a glance
    lid_egg = egg_points(232, base_y - 178, 30, 40)
    d.polygon(lid_egg, fill=(190, 156, 106), outline=CARTON_DK, width=X(3))
    # base tray
    d.polygon([(X(88), X(base_y - 96)), (X(338), X(base_y - 96)),
               (X(322), X(base_y)), (X(104), X(base_y))],
              fill=CARTON, outline=OUTLINE, width=X(4))
    d.polygon([(X(88), X(base_y - 96)), (X(338), X(base_y - 96)),
               (X(332), X(base_y - 66)), (X(94), X(base_y - 66))],
              fill=CARTON_DK)
    # empty cups along the top: pale moulded bumps with dark hollows
    for i in range(4):
        cx = 128 + i * 56
        d.ellipse([X(cx - 26), X(base_y - 118), X(cx + 26), X(base_y - 80)],
                  fill=(196, 162, 114), outline=OUTLINE, width=X(3))
        d.ellipse([X(cx - 15), X(base_y - 108), X(cx + 15), X(base_y - 88)],
                  fill=(96, 70, 40))
    # moulded ridges down the tray front
    for i in range(5):
        rx = 118 + i * 52
        d.line([X(rx), X(base_y - 62), X(rx - 4), X(base_y - 8)],
               fill=CARTON_DK, width=X(5))
    # one egg still asleep inside, left behind (small, far left cup)
    pts = egg_points(128, base_y - 118, 20, 26)
    d.polygon(pts, fill=EGG_SHADE, outline=OUTLINE, width=X(3))
    d.arc([X(114), X(base_y - 126), X(128), X(base_y - 116)], start=15, end=165,
          fill=OUTLINE, width=X(3))
    d.arc([X(130), X(base_y - 126), X(144), X(base_y - 116)], start=15, end=165,
          fill=OUTLINE, width=X(3))


def draw_clock(d, cx, cy, r):
    """Wall clock with hands at 3:00 — hour hand right, minute up."""
    d.ellipse([X(cx - r), X(cy - r), X(cx + r), X(cy + r)],
              fill=(250, 246, 232), outline=OUTLINE, width=X(6))
    for ang in (0, 90, 180, 270):
        a = math.radians(ang)
        x1, y1 = cx + (r - 16) * math.sin(a), cy - (r - 16) * math.cos(a)
        d.ellipse([X(x1 - 5), X(y1 - 5), X(x1 + 5), X(y1 + 5)], fill=OUTLINE)
    d.line([X(cx), X(cy), X(cx + r * 0.55), X(cy)], fill=OUTLINE, width=X(8))
    d.line([X(cx), X(cy), X(cx), X(cy - r * 0.78)], fill=OUTLINE, width=X(6))
    d.ellipse([X(cx - 7), X(cy - 7), X(cx + 7), X(cy + 7)], fill=(200, 60, 50),
              outline=OUTLINE, width=X(2))


def draw_sleeping_jar(d, cx, base_y, w, h, lid):
    d.rounded_rectangle([X(cx - w / 2), X(base_y - h), X(cx + w / 2), X(base_y)],
                        radius=X(10), fill=DIM, outline=OUTLINE, width=X(3))
    d.rectangle([X(cx - w / 2 - 4), X(base_y - h - 16), X(cx + w / 2 + 4), X(base_y - h)],
                fill=lid, outline=OUTLINE, width=X(3))
    for s in (-1, 1):
        d.arc([X(cx + s * 16 - 9), X(base_y - h * 0.55), X(cx + s * 16 + 9), X(base_y - h * 0.4)],
              start=15, end=165, fill=OUTLINE, width=X(3))
    d.arc([X(cx - 8), X(base_y - h * 0.34), X(cx + 8), X(base_y - h * 0.22)],
          start=200, end=340, fill=OUTLINE, width=X(3))


def draw_scene():
    img = Image.new("RGB", (X(1024), X(1024)), NIGHT)
    d = ImageDraw.Draw(img, "RGBA")
    # fridge cavity with vertical gradient
    for i in range(944):
        t = i / 944
        col = tuple(int(CAVITY_TOP[k] + (CAVITY_BOT[k] - CAVITY_TOP[k]) * t)
                    for k in range(3))
        d.line([X(52), X(40 + i), X(972), X(40 + i)], fill=col)
    d.rounded_rectangle([X(52), X(40), X(972), X(984)], radius=X(28),
                        outline=(120, 160, 200), width=X(5))
    # back-wall panel seams
    for x in (300, 540, 780):
        d.line([X(x), X(60), X(x), X(964)], fill=(255, 255, 255, 18), width=X(3))
    # shelves
    for sy in (302, 742, 924):
        d.rectangle([X(66), X(sy), X(958), X(sy + 16)], fill=STEEL, outline=OUTLINE, width=X(3))
        d.rectangle([X(66), X(sy + 16), X(958), X(sy + 26)], fill=STEEL_DK)
    # bulb glow (top right)
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r, a in ((300, 26), (220, 38), (150, 55), (95, 80)):
        gd.ellipse([X(852 - r), X(112 - r), X(852 + r), X(112 + r)], fill=(255, 226, 150, a))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([X(820), X(80), X(884), X(144)], fill=BULB, outline=OUTLINE, width=X(4))
    d.rectangle([X(838), X(58), X(866), X(84)], fill=STEEL_DK, outline=OUTLINE, width=X(3))
    # clock at 3:00
    draw_clock(d, 186, 158, 64)
    # top shelf: sleeping foods, kept dim
    draw_sleeping_jar(d, 330, 302, 84, 128, (170, 70, 60))
    draw_sleeping_jar(d, 470, 302, 70, 104, (90, 140, 90))
    # sleeping cheese wedge
    d.polygon([(X(560), X(302)), (X(668), X(302)), (X(668), X(232))],
              fill=(120, 110, 70), outline=OUTLINE, width=X(3))
    d.ellipse([X(610), X(268), X(634), X(288)], fill=(96, 86, 52))
    d.arc([X(626), X(250), X(642), X(262)], start=15, end=165, fill=OUTLINE, width=X(3))
    # milk carton asleep far right (background only, not the story)
    d.polygon([(X(716), X(302)), (X(716), X(196)), (X(752), X(168)), (X(788), X(196)),
               (X(788), X(302))], fill=DIM_DK, outline=OUTLINE, width=X(3))
    d.arc([X(738), X(238), X(754), X(250)], start=15, end=165, fill=OUTLINE, width=X(3))
    d.arc([X(758), X(238), X(774), X(250)], start=15, end=165, fill=OUTLINE, width=X(3))
    # bottom shelf: dim silhouettes
    for i, cx in enumerate((180, 250, 320)):
        d.polygon([(X(cx - 26), X(896)), (X(cx + 26), X(896)), (X(cx), X(924))],
                  fill=(130, 84, 52), outline=OUTLINE, width=X(3))
        d.line([X(cx), X(896), X(cx - 10), X(876)], fill=(80, 120, 70), width=X(5))
        d.line([X(cx), X(896), X(cx + 10), X(878)], fill=(80, 120, 70), width=X(5))
    d.ellipse([X(430), X(856), X(512), X(924)], fill=(120, 66, 58), outline=OUTLINE, width=X(3))
    d.arc([X(456), X(880), X(472), X(892)], start=15, end=165, fill=OUTLINE, width=X(3))
    d.arc([X(476), X(880), X(492), X(892)], start=15, end=165, fill=OUTLINE, width=X(3))
    draw_sleeping_jar(d, 620, 924, 76, 110, (120, 110, 160))
    d.rounded_rectangle([X(720), X(830), X(776), X(924)], radius=X(12),
                        fill=DIM_DK, outline=OUTLINE, width=X(3))
    d.rectangle([X(738), X(806), X(758), X(832)], fill=DIM_DK, outline=OUTLINE, width=X(3))
    # door crack of light on the right edge + spill across the stage
    spill = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(spill)
    sd.polygon([(X(930), X(430)), (X(1004), X(380)), (X(1004), X(820)), (X(610), X(742))],
               fill=(255, 236, 170, 70))
    sd.ellipse([X(700), X(712), X(980), X(756)], fill=(255, 240, 185, 90))
    img.paste(Image.alpha_composite(img.convert("RGBA"), spill).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    # wedge: narrow at top, opening wider toward the shelf, bright core
    d.polygon([(X(952), X(52)), (X(1004), X(52)), (X(1004), X(972)), (X(884), X(972))],
              fill=(255, 226, 150), outline=OUTLINE, width=X(4))
    d.polygon([(X(972), X(52)), (X(1004), X(52)), (X(1004), X(972)), (X(946), X(972))],
              fill=CRACK)
    d.rectangle([X(1004), X(0), X(1024), X(1024)], fill=(16, 24, 48))
    d.line([X(952), X(52), X(884), X(972)], fill=(255, 255, 240), width=X(5))
    # the escape: carton, footprint trail, five eggs in single file
    draw_carton(d, 742)
    # soft shadow band behind the file, then a brighter footprint trail
    d.ellipse([X(300), X(700), X(940), X(750)], fill=(4, 8, 20, 110))
    for i in range(9):
        fx = 360 + i * 52
        d.ellipse([X(fx), X(730 + (6 if i % 2 else -2)), X(fx + 16), X(738 + (6 if i % 2 else -2))],
                  fill=(255, 240, 200, 140))
    eggs = [
        (378, 212, "lookback", -14, 0, 742),
        (492, 228, "sleepy", 14, 1, 736),
        (606, 240, "shush", 16, 0, 742),
        (720, 252, "nervous", 18, 1, 736),
        (832, 274, "leader", 22, 0, 742),
    ]
    for cx, h, mood, lean, step, by in eggs:
        draw_egg(d, cx, by, h, mood, lean, step)
    draw_suitcase(d, 726, 648)
    # vignette: darken the outer corners
    vig = Image.new("RGBA", img.size, (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    for i in range(26):
        a = int(90 * (1 - i / 26))
        vd.rectangle([X(i * 2), X(i * 2), X(1024 - i * 2), X(1024 - i * 2)],
                     outline=(2, 4, 12, a), width=X(2))
    img = Image.alpha_composite(img.convert("RGBA"), vig).convert("RGB")
    return img


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    big = draw_scene()
    final = big.resize((1024, 1024), Image.LANCZOS)
    final.save(os.path.join(here, "entry.png"), optimize=True)
    print("wrote entry.png", final.size, os.path.getsize(os.path.join(here, "entry.png")))


if __name__ == "__main__":
    main()
