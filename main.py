#!/usr/bin/env python3
"""Sofa Fluff Denial - an original editorial-cartoon picture drawn in code.

A golden retriever sits proudly in the middle of an exploded sofa cushion,
surrounded by fluff, wearing a crooked halo and insisting it was not him.
Everything is drawn with PIL primitives at 2x supersampling; no image
assets are embedded or loaded.
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

SS = 2                      # supersampling factor
W = H = 1024                # final canvas


def S(v):
    return v * SS


# ---------------------------------------------------------------- palette
WALL_TOP = (250, 231, 199)
WALL_BOT = (243, 205, 160)
TRIM = (255, 248, 235)
FLOOR = (176, 116, 72)
FLOOR_DARK = (148, 92, 54)
RUG = (196, 84, 74)
RUG_EDGE = (232, 176, 120)
SOFA = (38, 128, 134)
SOFA_DARK = (27, 96, 104)
SOFA_LIGHT = (66, 158, 160)
CUSHION = (238, 164, 76)
FLUFF = (255, 252, 244)
FLUFF_SHADE = (233, 224, 205)
FLUFF_LINE = (205, 193, 168)
GOLD = (232, 170, 84)
GOLD_DARK = (196, 128, 52)
GOLD_DEEP = (160, 98, 38)
CREAM = (255, 238, 205)
INK = (62, 42, 30)
PINK = (244, 150, 140)
RED = (205, 74, 62)


class Canvas:
    def __init__(self):
        self.img = Image.new("RGB", (S(W), S(H)), WALL_TOP)
        self.d = ImageDraw.Draw(self.img, "RGBA")
        self.rng = random.Random(20261216)

    # -- scaled primitives -------------------------------------------------
    def ellipse(self, box, **kw):
        self.d.ellipse([S(v) for v in box], **kw)

    def circle(self, cx, cy, r, **kw):
        self.ellipse([cx - r, cy - r, cx + r, cy + r], **kw)

    def rect(self, box, **kw):
        self.d.rectangle([S(v) for v in box], **kw)

    def rrect(self, box, radius, **kw):
        self.d.rounded_rectangle([S(v) for v in box], radius=S(radius), **kw)

    def poly(self, pts, **kw):
        self.d.polygon([(S(x), S(y)) for x, y in pts], **kw)

    def line(self, pts, width=4, **kw):
        self.d.line([(S(x), S(y)) for x, y in pts], width=S(width),
                    joint="curve", **kw)

    def arc(self, box, start, end, width=4, **kw):
        self.d.arc([S(v) for v in box], start, end, width=S(width), **kw)

    def pieslice(self, box, start, end, **kw):
        self.d.pieslice([S(v) for v in box], start, end, **kw)


# ------------------------------------------------------------------- room
def draw_room(c):
    # wall gradient
    for y in range(H):
        if y > 700:
            break
        t = y / 700
        col = tuple(int(WALL_TOP[i] + (WALL_BOT[i] - WALL_TOP[i]) * t)
                    for i in range(3))
        c.line([(0, y), (W, y)], width=2, fill=col)
    # wainscot line + skirting
    c.rect([0, 668, W, 682], fill=TRIM)
    c.rect([0, 682, W, 700], fill=(226, 190, 148))
    # floor
    c.rect([0, 700, W, H], fill=FLOOR)
    for i, y in enumerate(range(716, H, 46)):
        c.line([(0, y), (W, y)], width=3, fill=FLOOR_DARK)
    for x in range(-200, W + 200, 170):
        c.line([(x + 260, 700), (x, H)], width=3,
               fill=(160, 104, 62, 160))
    # rug
    c.ellipse([90, 790, 934, 1010], fill=RUG_EDGE)
    c.ellipse([118, 806, 906, 996], fill=RUG)
    c.ellipse([190, 842, 834, 968], outline=(240, 196, 140), width=5)
    for x in range(240, 820, 72):
        c.poly([(x, 896), (x + 18, 918), (x, 940), (x - 18, 918)],
               fill=(240, 196, 140, 120))


def draw_window(c):
    # window, upper left, sun shining in like nothing is wrong
    c.rrect([56, 64, 300, 356], 14, fill=TRIM)
    c.rrect([74, 82, 282, 338], 8, fill=(178, 222, 240))
    c.circle(232, 140, 34, fill=(255, 214, 92))
    for a in range(0, 360, 45):
        x1 = 232 + 44 * math.cos(math.radians(a))
        y1 = 140 + 44 * math.sin(math.radians(a))
        x2 = 232 + 58 * math.cos(math.radians(a))
        y2 = 140 + 58 * math.sin(math.radians(a))
        c.line([(x1, y1), (x2, y2)], width=5, fill=(255, 196, 70))
    c.ellipse([96, 250, 210, 300], fill=(255, 255, 255, 220))
    c.ellipse([160, 228, 268, 282], fill=(255, 255, 255, 200))
    c.line([(178, 82), (178, 338)], width=10, fill=TRIM)
    c.line([(74, 210), (282, 210)], width=10, fill=TRIM)
    # curtains
    for side, x0 in ((0, 44), (1, 268)):
        pts = [(x0, 52), (x0 + 56, 52)]
        for i in range(7):
            pts.append((x0 + 56 - (14 if i % 2 else 2), 90 + i * 44))
        pts.append((x0 + 8, 380))
        for i in range(6, -1, -1):
            pts.append((x0 + (12 if i % 2 else 0), 90 + i * 44))
        c.poly(pts, fill=(214, 96, 84))
        c.poly([(x0, 52), (x0 + 56, 52), (x0 + 50, 92), (x0 + 6, 92)],
               fill=(190, 76, 66))
    c.line([(36, 52), (320, 52)], width=8, fill=GOLD_DEEP)
    c.circle(34, 52, 11, fill=GOLD_DEEP)
    c.circle(322, 52, 11, fill=GOLD_DEEP)


def draw_picture(c):
    # crooked family portrait, knocked askew by the "accident"
    cx, cy, ang = 838, 196, math.radians(9)
    def rot(x, y):
        dx, dy = x - cx, y - cy
        return (cx + dx * math.cos(ang) - dy * math.sin(ang),
                cy + dx * math.sin(ang) + dy * math.cos(ang))
    c.poly([rot(716, 92), rot(960, 92), rot(960, 300), rot(716, 300)],
           fill=(120, 78, 44))
    c.poly([rot(736, 112), rot(940, 112), rot(940, 280), rot(736, 280)],
           fill=(252, 240, 214))
    # little painted dog portrait inside
    hx, hy = rot(838, 196)
    c.ellipse([hx - 58, hy - 48, hx + 58, hy + 58], fill=GOLD)
    for sx in (-1, 1):
        ex, ey = rot(838 + sx * 62, 196)
        c.ellipse([ex - 24, ey - 44, ex + 24, ey + 52], fill=GOLD_DARK)
    c.ellipse([hx - 34, hy + 8, hx + 34, hy + 56], fill=CREAM)
    c.ellipse([hx - 15, hy + 12, hx + 15, hy + 34], fill=INK)
    for sx in (-1, 1):
        ex, ey = rot(838 + sx * 30, 178)
        c.circle(ex, ey, 8, fill=INK)
    # crack line across the glass
    c.line([rot(760, 130), rot(822, 196), rot(796, 238), rot(884, 272)],
           width=3, fill=(170, 160, 140))


# ------------------------------------------------------------------- sofa
def puff(c, cx, cy, r, shade=True):
    """One cloud-like ball of cushion stuffing."""
    bumps = [(0, 0, 1.0), (-0.55, 0.18, 0.62), (0.55, 0.18, 0.62),
             (-0.3, -0.42, 0.6), (0.32, -0.4, 0.58), (0, 0.42, 0.66)]
    for dx, dy, k in bumps:
        c.circle(cx + dx * r, cy + dy * r, r * k, fill=FLUFF)
    if shade:
        c.arc([cx - r * 0.85, cy - r * 0.7, cx + r * 0.85, cy + r * 0.95],
              15, 165, width=max(2, int(r * 0.07)), fill=FLUFF_SHADE)
        c.arc([cx - r * 0.5, cy - r * 0.85, cx + r * 0.55, cy + r * 0.2],
              200, 330, width=max(2, int(r * 0.06)), fill=FLUFF_LINE)


def draw_sofa(c):
    # shadow
    c.ellipse([96, 742, 946, 830], fill=(90, 50, 30, 90))
    # backrest: tall and wide so the sofa reads behind the dog
    c.rrect([122, 336, 914, 640], 46, fill=SOFA)
    c.rrect([122, 336, 914, 440], 46, fill=SOFA_LIGHT)
    c.rect([122, 412, 914, 640], fill=SOFA)
    # left back cushion: intact, smug about it
    c.rrect([168, 372, 492, 622], 34, fill=SOFA_LIGHT)
    c.rrect([168, 372, 492, 622], 34, outline=SOFA_DARK, width=5)
    for bx in (240, 330, 420):
        for by in (446, 540):
            c.circle(bx, by, 7, fill=SOFA_DARK)
    # right back cushion: EXPLODED. Torn shell + erupting stuffing.
    c.rrect([516, 372, 874, 622], 34, fill=(24, 82, 90))
    c.rrect([516, 372, 874, 622], 34, outline=SOFA_DARK, width=6)
    # burst lines radiating from the tear: it went off like a bomb
    for x1, y1, x2, y2 in [(700, 356, 688, 306), (790, 366, 818, 318),
                           (862, 420, 914, 392), (600, 380, 562, 338)]:
        c.line([(x1, y1), (x2, y2)], width=7, fill=(232, 164, 76))
    # stuffing bursting out of the tear
    for cx, cy, r in [(640, 462, 86), (752, 432, 98), (826, 508, 74),
                       (694, 552, 92), (588, 536, 64), (790, 590, 66),
                       (706, 386, 60)]:
        puff(c, cx, cy, r)
    # torn fabric flaps peeling back, with pale lining showing
    c.poly([(522, 392), (642, 452), (562, 556), (518, 606)],
           fill=SOFA_LIGHT)
    c.poly([(540, 420), (622, 462), (566, 540)], fill=(168, 214, 208))
    c.poly([(870, 402), (776, 492), (866, 596)], fill=SOFA)
    c.poly([(848, 432), (792, 494), (846, 566)], fill=(168, 214, 208))
    c.poly([(600, 618), (700, 540), (762, 618)], fill=SOFA_LIGHT)
    for pts in ([(522, 392), (642, 452), (562, 556)],
                [(870, 402), (776, 492), (866, 596)]):
        c.line(pts, width=4, fill=SOFA_DARK)
    # cushion button and zipper pull flung onto the seat: debris
    c.circle(742, 634, 12, fill=SOFA_DARK)
    c.circle(742, 634, 5, fill=SOFA_LIGHT)
    c.rrect([806, 622, 842, 642], 6, fill=(150, 156, 164))
    # a sprung spring, boinging out of the wreck
    spring = []
    for i in range(25):
        t = i / 24
        spring.append((806 + 46 * t + 16 * math.sin(t * math.pi * 6),
                       452 - 96 * t))
    c.line(spring, width=6, fill=(150, 156, 164))
    c.circle(856, 350, 10, fill=(150, 156, 164))
    # seat base
    c.rrect([168, 606, 868, 730], 30, fill=SOFA)
    c.line([(168, 648), (868, 648)], width=5, fill=SOFA_DARK)
    c.line([(518, 612), (518, 724)], width=5, fill=SOFA_DARK)
    # one surviving throw cushion, mustard, leaning away in horror
    c.poly([(228, 520), (352, 492), (384, 622), (252, 650)], fill=CUSHION)
    c.poly([(228, 520), (352, 492), (384, 622), (252, 650)],
           outline=(196, 126, 44), width=5)
    c.circle(306, 572, 9, fill=(196, 126, 44))
    # armrests
    c.rrect([96, 492, 218, 756], 40, fill=SOFA)
    c.rrect([96, 492, 218, 570], 40, fill=SOFA_LIGHT)
    c.rrect([820, 492, 942, 756], 40, fill=SOFA)
    c.rrect([820, 492, 942, 570], 40, fill=SOFA_LIGHT)
    # fluff draped over the right armrest
    puff(c, 882, 516, 46)
    puff(c, 840, 544, 34)
    # wooden feet
    for fx in (196, 806):
        c.poly([(fx, 724), (fx + 34, 724), (fx + 28, 776), (fx + 6, 776)],
               fill=(110, 70, 40))


# -------------------------------------------------------------------- dog
def fur_tuft(c, cx, cy, w, h, col, flip=1):
    pts = [(cx - w / 2, cy)]
    n = 5
    for i in range(n + 1):
        x = cx - w / 2 + w * i / n
        pts.append((x, cy + flip * h * (1 if i % 2 == 0 else 0.45)))
    pts.append((cx + w / 2, cy))
    c.poly(pts, fill=col)


def draw_dog(c):
    cx = 512
    # tail wagging behind, with motion arcs (guilty tail, happy dog)
    c.line([(cx + 150, 846), (cx + 262, 812), (cx + 318, 724)],
           width=54, fill=GOLD)
    c.line([(cx + 150, 846), (cx + 262, 812), (cx + 318, 724)],
           width=54, fill=GOLD)
    c.circle(cx + 318, 724, 30, fill=CREAM)
    for r in (64, 96):
        c.arc([cx + 318 - r, 724 - r, cx + 318 + r, 724 + r],
              -70, -12, width=7, fill=(210, 160, 100, 200))
    # a scrap of sofa fabric stuck to the tail: evidence
    c.poly([(cx + 292, 756), (cx + 348, 730), (cx + 340, 792),
            (cx + 296, 800)], fill=SOFA)
    c.line([(cx + 292, 756), (cx + 348, 730)], width=4, fill=SOFA_DARK)

    # haunches (sitting, wide and proud)
    c.ellipse([cx - 216, 700, cx + 216, 938], fill=GOLD)
    c.ellipse([cx - 216, 700, cx - 40, 938], fill=GOLD_DARK)
    c.ellipse([cx + 40, 700, cx + 216, 938], fill=GOLD_DARK)
    # hind paws splayed out front
    for sx in (-1, 1):
        px = cx + sx * 196
        c.ellipse([px - 66, 884, px + 66, 946], fill=GOLD)
        c.ellipse([px - 66, 884, px + 66, 946], outline=GOLD_DEEP, width=4)
        for t in (-32, 0, 32):
            c.line([(px + t, 902), (px + t, 930)], width=4, fill=GOLD_DEEP)
        c.ellipse([px - 26, 912, px + 26, 940], fill=(214, 140, 120))
    # torso: chest out
    c.poly([(cx - 148, 560), (cx + 148, 560), (cx + 196, 920),
            (cx - 196, 920)], fill=GOLD)
    c.ellipse([cx - 168, 520, cx + 168, 800], fill=GOLD)
    # cream chest bib with zigzag fur edge
    c.ellipse([cx - 104, 566, cx + 104, 896], fill=CREAM)
    fur_tuft(c, cx, 884, 190, 34, CREAM)
    fur_tuft(c, cx, 800, 168, 26, (255, 244, 220))
    # right front leg: straight and formal, like a statue of innocence
    lx = cx + 118
    c.rrect([lx - 42, 700, lx + 42, 928], 38, fill=GOLD)
    c.rrect([lx - 42, 700, lx - 8, 928], 30, fill=GOLD_DARK)
    c.ellipse([lx - 54, 896, lx + 54, 950], fill=GOLD)
    c.ellipse([lx - 54, 896, lx + 54, 950], outline=GOLD_DEEP, width=4)
    for t in (-26, 0, 26):
        c.line([(lx + t, 914), (lx + t, 940)], width=4, fill=GOLD_DEEP)
    # left front paw RAISED in a "stop, not me" gesture, pads to camera
    c.line([(cx - 128, 742), (cx - 214, 664), (cx - 238, 586)],
           width=76, fill=GOLD)
    c.line([(cx - 150, 730), (cx - 228, 652), (cx - 250, 584)],
           width=30, fill=GOLD_DARK)
    px, py = cx - 242, 548
    c.ellipse([px - 62, py - 72, px + 62, py + 72], fill=GOLD)
    c.ellipse([px - 62, py - 72, px + 62, py + 72],
              outline=GOLD_DEEP, width=5)
    # toe beans
    for tx, ty in [(-40, -48), (-14, -60), (14, -60), (40, -48)]:
        c.ellipse([px + tx - 13, py + ty - 17, px + tx + 13, py + ty + 17],
                  fill=(214, 140, 120))
    c.ellipse([px - 30, py - 6, px + 30, py + 52], fill=(214, 140, 120))
    # little denial wave marks beside the raised paw
    for r in (86, 118):
        c.arc([px - r, py - r, px + r, py + r], 150, 215,
              width=7, fill=(210, 160, 100, 210))
    # right front paw rests ON a pile of fluff, owning the scene
    puff(c, cx + 168, 940, 44)

    # ---- head, chin up, eyes sliding sideways: "who, me?"
    hy = 428
    # ears, long and feathery
    for sx in (-1, 1):
        ex = cx + sx * 138
        c.poly([(ex - sx * 30, hy - 96), (ex + sx * 66, hy - 60),
                (ex + sx * 58, hy + 128), (ex + sx * 6, hy + 176),
                (ex - sx * 44, hy + 90)], fill=GOLD_DARK)
        for i in range(3):
            c.line([(ex + sx * 30, hy - 10 + i * 52),
                    (ex + sx * 16, hy + 52 + i * 52)],
                   width=5, fill=(176, 112, 44, 160))
    # skull
    c.ellipse([cx - 152, hy - 140, cx + 152, hy + 138], fill=GOLD)
    c.ellipse([cx - 152, hy - 140, cx + 40, hy + 138], fill=(238, 182, 96))
    # cheek fluff
    fur_tuft(c, cx - 128, hy + 92, 92, 44, GOLD)
    fur_tuft(c, cx + 128, hy + 92, 92, 44, GOLD)
    # muzzle
    c.ellipse([cx - 88, hy + 30, cx + 88, hy + 150], fill=CREAM)
    c.ellipse([cx - 40, hy + 34, cx + 40, hy + 84], fill=INK)
    c.ellipse([cx - 26, hy + 42, cx - 2, hy + 58], fill=(255, 255, 255, 170))
    # smug little smile, slightly to one side
    c.line([(cx, hy + 84), (cx, hy + 104)], width=5, fill=INK)
    c.arc([cx - 66, hy + 78, cx + 6, hy + 132], 18, 96, width=6, fill=INK)
    c.arc([cx - 2, hy + 78, cx + 74, hy + 130], 84, 158, width=6, fill=INK)
    # one tiny tooth peeking out, because he is very pleased with himself
    c.poly([(cx + 34, hy + 118), (cx + 52, hy + 116), (cx + 44, hy + 140)],
           fill=(255, 255, 255))
    c.poly([(cx + 34, hy + 118), (cx + 52, hy + 116), (cx + 44, hy + 140)],
           outline=INK, width=3)
    # damning evidence: a scrap of teal sofa fabric still in his mouth
    c.poly([(cx - 58, hy + 112), (cx - 24, hy + 120), (cx - 34, hy + 168),
            (cx - 66, hy + 158)], fill=SOFA)
    c.line([(cx - 58, hy + 112), (cx - 34, hy + 168)], width=4,
           fill=SOFA_DARK)
    for i in range(3):
        c.line([(cx - 62 + i * 4, hy + 158 + i * 2),
                (cx - 70 + i * 4, hy + 176)], width=3, fill=SOFA_DARK)
    # a strand of fluff caught on his chin like a tiny beard
    puff(c, cx + 8, hy + 156, 24)
    # eyes: big, shiny, looking AWAY from the wreckage
    for sx in (-1, 1):
        ex = cx + sx * 74
        c.ellipse([ex - 34, hy - 52, ex + 34, hy + 26], fill=(255, 255, 255))
        c.ellipse([ex - 34, hy - 52, ex + 34, hy + 26],
                  outline=GOLD_DEEP, width=4)
        # pupils slid hard to his left (away from exploded cushion)
        c.circle(ex - 18, hy - 16, 18, fill=(74, 44, 24))
        c.circle(ex - 18, hy - 16, 11, fill=INK)
        c.circle(ex - 24, hy - 24, 5, fill=(255, 255, 255))
        c.circle(ex - 11, hy - 8, 3, fill=(255, 255, 255))
        # upper eyelid, relaxed and unbothered
        c.arc([ex - 36, hy - 58, ex + 36, hy + 30], 195, 345,
              width=7, fill=GOLD_DEEP)
        # brows: one arched high in innocence, the other flat with pride
        lift = 16 if sx < 0 else 0
        c.arc([ex - 38, hy - 100 - lift, ex + 38, hy - 42 - lift],
              205, 335, width=9, fill=GOLD_DEEP)
    # blush
    for sx in (-1, 1):
        c.ellipse([cx + sx * 118 - 30, hy + 44, cx + sx * 118 + 30,
                   hy + 78], fill=PINK + (140,))
    # a wig of cushion fluff on his head, worn like a crown
    puff(c, cx - 62, hy - 138, 46)
    puff(c, cx + 30, hy - 156, 54)
    puff(c, cx + 104, hy - 124, 38)
    # one lone puff balanced on the nose
    puff(c, cx + 6, hy + 22, 20)
    # crooked halo, because obviously he is an angel
    halo_cx, halo_cy = cx + 16, hy - 216
    for wdt, col in ((16, (240, 190, 70)), (8, (255, 224, 130))):
        pts = []
        for i in range(41):
            a = 2 * math.pi * i / 40
            x = halo_cx + 92 * math.cos(a)
            y = halo_cy + 26 * math.sin(a) - 14 * math.cos(a)
            pts.append((x, y))
        c.line(pts, width=wdt, fill=col)
    # sparkles of pride
    for sx, sy, r in [(cx - 226, hy - 120, 20), (cx + 238, hy - 60, 16),
                      (cx - 252, hy + 40, 14), (cx + 210, hy - 196, 13)]:
        c.poly([(sx, sy - r), (sx + r * 0.28, sy - r * 0.28),
                (sx + r, sy), (sx + r * 0.28, sy + r * 0.28),
                (sx, sy + r), (sx - r * 0.28, sy + r * 0.28),
                (sx - r, sy), (sx - r * 0.28, sy - r * 0.28)],
               fill=(255, 206, 84))


# ------------------------------------------------------------- foreground
def draw_fluff_field(c):
    rng = c.rng
    # big drifts of stuffing across the rug
    drifts = [(150, 918, 78), (262, 956, 64), (760, 946, 82),
              (884, 902, 66), (676, 972, 56), (356, 982, 58),
              (96, 846, 52), (928, 820, 48), (214, 864, 46),
              (820, 972, 52)]
    for cx, cy, r in drifts:
        puff(c, cx, cy, r)
    # scattered small puffs, denser near the sofa
    for _ in range(46):
        x = rng.uniform(40, 984)
        y = rng.uniform(700, 990)
        r = rng.uniform(12, 34) * (0.7 + (y - 700) / 500)
        puff(c, x, y, r)
    # airborne fluff still settling, with little drift trails
    for _ in range(26):
        x = rng.uniform(90, 950)
        y = rng.uniform(180, 680)
        r = rng.uniform(9, 24)
        c.arc([x - r * 2.4, y - r, x - r * 0.6, y + r * 1.6], 300, 60,
              width=3, fill=(255, 255, 255, 150))
        puff(c, x, y, r, shade=False)
    # paw-print trail in the fluff leading straight to the suspect
    for i, (px, py) in enumerate([(852, 872), (792, 902), (736, 880),
                                  (688, 914)]):
        c.ellipse([px - 20, py - 14, px + 20, py + 16],
                  fill=FLUFF_SHADE)
        for t in (-20, 0, 20):
            c.circle(px + t, py - 24, 8, fill=FLUFF_SHADE)
    # shredded fabric scraps
    for pts in ([(168, 800), (238, 782), (224, 838), (156, 846)],
                [(806, 786), (872, 806), (846, 852), (788, 830)],
                [(420, 966), (486, 950), (476, 996), (414, 998)]):
        c.poly(pts, fill=SOFA)
        c.line([pts[0], pts[1]], width=4, fill=SOFA_DARK)


def load_font(size):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
                 "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"):
        if os.path.exists(path):
            return ImageFont.truetype(path, S(size))
    return ImageFont.load_default()


def draw_speech(c):
    # the denial itself, delivered with total confidence
    box = [52, 66, 470, 232]
    # bubble tail first, pointing at the dog's cheek, clear of the halo
    c.poly([(330, 214), (404, 352), (262, 226)], fill=(255, 255, 255))
    c.line([(330, 214), (404, 352)], width=5, fill=INK)
    c.line([(262, 226), (404, 352)], width=5, fill=INK)
    c.rrect(box, 46, fill=(255, 255, 255), outline=INK, width=5)
    lines = [("Wasn't me.", 58), ("It exploded.", 44)]
    y = 92
    for text, size in lines:
        font = load_font(size)
        bbox = c.d.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
        c.d.text((S((box[0] + box[2]) / 2) - tw / 2 - bbox[0],
                  S(y) - bbox[1]), text, font=font, fill=INK)
        y += size + 18


def render():
    c = Canvas()
    draw_room(c)
    draw_window(c)
    draw_picture(c)
    draw_sofa(c)
    draw_fluff_field(c)     # drifts behind / around the dog
    draw_dog(c)
    # a few hero puffs in front of his paws so he sits IN the fluff,
    # kept low so the paws themselves stay visible
    puff(c, 318, 978, 42)
    puff(c, 712, 980, 44)
    puff(c, 512, 1002, 40)
    draw_speech(c)
    img = c.img.resize((W, H), Image.LANCZOS)
    return img


def main():
    img = render()
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.png")
    img.save(path, "PNG", optimize=True)
    # keep a copy beside the script for local inspection
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "entry.png")
    if os.path.abspath(local) != os.path.abspath(path):
        img.save(local, "PNG", optimize=True)
    print("wrote", path, img.size)


if __name__ == "__main__":
    main()
