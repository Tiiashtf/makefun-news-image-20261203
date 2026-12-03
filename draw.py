#!/usr/bin/env python3
"""draw.py — news-image-20261203: draws the newspaper front page summing up
the world news of Thursday 3 December 2026 and writes it to /output/entry.png.

Run locally to regenerate entry.png (needs Pillow and the DejaVu fonts).
The entry program itself is main.py, which only copies entry.png: the grader
runs main.py in a minimal Python image with no Pillow and no system fonts.

Fully deterministic: no network, no randomness, no external assets.
Every story below was reported on 3 December 2026 (events that happened
or were first reported that day, in any time zone).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 24)
NAVY = (18, 33, 61)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
GREY = (90, 88, 84)

F = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, color, leading=None):
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += lh
    return y


def tag(draw, x, y, label, color):
    f = SANS_B(15)
    w = draw.textlength(label, font=f) + 16
    draw.rounded_rectangle([x, y, x + w, y + 24], radius=4, fill=color)
    draw.text((x + 8, y + 4), label, font=f, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- scenes
def scene_kyiv(d, x, y, w, h):
    # Lead slot is only 330 px wide: keep every element inside w.
    d.rectangle([x, y, x + w, y + h], fill=(28, 42, 84))  # night sky
    # city skyline
    for i, (sx, sw, sh) in enumerate(((0, 56, 44), (48, 40, 60), (92, 64, 36), (132, 48, 54),
                                      (190, 58, 40), (234, 44, 52), (290, 60, 36))):
        d.rectangle([x + sx, y + h - sh, x + sx + sw, y + h], fill=(12, 18, 38))
        for wy in range(y + h - sh + 8, y + h - 6, 14):
            d.rectangle([x + sx + 8, wy, x + sx + 16, wy + 7], fill=(255, 196, 0))
    # explosions
    for ex, ey, r in ((70, 36, 22), (180, 26, 28), (280, 44, 18)):
        for rr, col in ((r, (255, 120, 0)), (int(r * 0.6), (255, 200, 40)), (int(r * 0.3), (255, 240, 160))):
            d.ellipse([x + ex - rr, y + ey - rr, x + ex + rr, y + ey + rr], fill=col)
    # drones
    for dx, dy in ((50, 64), (140, 80), (230, 56), (300, 80)):
        d.ellipse([x + dx - 5, y + dy - 5, x + dx + 5, y + dy + 5], fill=(220, 220, 220))
        d.line([x + dx - 14, y + dy, x + dx + 14, y + dy], fill=(220, 220, 220), width=3)
        d.line([x + dx, y + dy - 10, x + dx, y + dy + 10], fill=(220, 220, 220), width=2)


def scene_beijing(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 190, 150))  # warm dusk sky
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 80, 60))
    # Great Wall ridge
    d.polygon([(x, y + h - 30), (x + 90, y + 52), (x + 200, y + 66), (x + 320, y + 48),
               (x + 420, y + 62), (x + w, y + 44), (x + w, y + h - 30)],
              fill=(96, 62, 46))
    for tx in (x + 60, x + 180, x + 300, x + 420):
        d.rectangle([tx, y + 38, tx + 26, y + 66], fill=(120, 78, 56))
    # two flags on poles
    for fx, col in ((x + 90, (222, 41, 16)), (x + w - 110, (200, 20, 30))):
        d.line([fx, y + 18, fx, y + h - 30], fill=INK, width=3)
        d.polygon([(fx, y + 18), (fx + 52, y + 28), (fx, y + 40)], fill=col)
    # sun
    d.ellipse([x + w // 2 - 24, y + 12, x + w // 2 + 24, y + 60], fill=(255, 196, 0))
    # handshake: two hands meeting
    hx, hy = x + w // 2, y + h - 58
    d.ellipse([hx - 26, hy - 10, hx + 26, hy + 10], fill=(214, 196, 160))
    d.line([hx - 46, hy - 18, hx - 22, hy - 6], fill=(214, 196, 160), width=8)
    d.line([hx + 46, hy - 18, hx + 22, hy - 6], fill=(150, 90, 60), width=8)


def scene_nobel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 33, 61))  # navy
    # ribbon
    d.polygon([(x + w // 2 - 34, y + 2), (x + w // 2 - 10, y + 2), (x + w // 2 - 4, y + 26),
               (x + w // 2 - 28, y + 26)], fill=(178, 34, 34))
    d.polygon([(x + w // 2 + 10, y + 2), (x + w // 2 + 34, y + 2), (x + w // 2 + 28, y + 26),
               (x + w // 2 + 4, y + 26)], fill=(255, 255, 255))
    # gold medal
    cx, cy, r = x + w // 2, y + h // 2 + 12, 26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=(120, 90, 10), width=2)
    d.ellipse([cx - r + 7, cy - r + 7, cx + r - 7, cy + r - 7], outline=(120, 90, 10), width=2)
    # dove: simple white bird shape
    d.ellipse([cx - 12, cy - 4, cx + 12, cy + 6], fill=(255, 255, 255))
    d.polygon([(cx + 8, cy - 2), (cx + 18, cy - 10), (cx + 16, cy + 2)], fill=(255, 255, 255))
    d.ellipse([cx - 14, cy - 8, cx - 6, cy - 2], fill=(255, 255, 255))
    # small stars
    for sx, sy in ((x + 30, y + 18), (x + w - 30, y + 18), (x + 60, y + 58), (x + w - 60, y + 58)):
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 196, 0))


def scene_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 90, 130))  # sea
    for wy in (y + 30, y + h - 20):
        for wx in range(x, x + w, 40):
            d.arc([wx, wy, wx + 36, wy + 12], 180, 360, fill=(170, 215, 240), width=3)
    # LNG tanker
    bx, by = x + w // 2 - 150, y + h - 46
    d.polygon([(bx, by), (bx + 300, by), (bx + 272, by + 34), (bx + 28, by + 34)], fill=(120, 30, 30))
    d.rectangle([bx + 40, by - 34, bx + 110, by], fill=(214, 196, 160))
    d.rectangle([bx + 150, by - 34, bx + 230, by], fill=(214, 196, 160))
    # spherical LNG tanks
    for cx in (bx + 70, bx + 150, bx + 230):
        d.ellipse([cx - 26, by - 62, cx + 26, by - 14], fill=(230, 230, 230), outline=INK, width=2)
    # explosion above the tanker
    for r, col in ((24, (255, 120, 0)), (14, (255, 200, 40)), (7, (255, 240, 160))):
        d.ellipse([x + w // 2 - r, y + 26 - r, x + w // 2 + r, y + 26 + r], fill=col)
    # smoke
    for cx, cy, r in ((x + w // 2 - 50, y + 34, 18), (x + w // 2 + 46, y + 40, 16)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 70, 70))


def scene_nato(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 45, 100))  # NATO blue
    # compass star
    cx, cy = x + w // 2, y + h // 2 - 4
    d.polygon([(cx, cy - 46), (cx + 12, cy - 12), (cx + 46, cy), (cx + 12, cy + 12),
               (cx, cy + 46), (cx - 12, cy + 12), (cx - 46, cy), (cx - 12, cy - 12)],
              fill=(255, 255, 255))
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(20, 45, 100))
    # ring of stars
    import math
    for i in range(12):
        a = 2 * math.pi * i / 12
        sx, sy = cx + int(64 * math.cos(a)), cy + int(26 * math.sin(a))
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 196, 0))
    # split: red crack down the middle
    d.line([cx + 60, y + 8, cx + 44, y + h - 8], fill=RED, width=4)
    d.line([cx + 44, y + h - 8, cx + 58, y + h - 8], fill=RED, width=4)


def scene_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 196, 138))  # desert dusk
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(176, 120, 60))
    # Riyadh skyline: tall tower + blocks
    for sx, sw, sh in ((20, 46, 58), (76, 38, 40), (124, 52, 66), (186, 40, 44),
                       (236, 34, 50), (280, 60, 84), (350, 44, 40), (404, 52, 56)):
        d.rectangle([x + sx, y + h - 34 - sh, x + sx + sw, y + h - 34], fill=(60, 50, 44))
        for wy in range(y + h - 34 - sh + 8, y + h - 40, 12):
            d.rectangle([x + sx + 6, wy, x + sx + 14, wy + 6], fill=(255, 196, 0))
    # missile arc + interceptor burst
    pts = []
    for t in range(0, 21):
        u = t / 20
        px = x + 30 + (420 - 30) * u
        py = y + 66 - 46 * 4 * u * (1 - u)
        pts.append((px, py))
    d.line(pts, fill=(178, 34, 34), width=4)
    for r, col in ((20, (255, 120, 0)), (11, (255, 240, 160))):
        d.ellipse([x + 420 - r, y + 56 - r, x + 420 + r, y + 56 + r], fill=col)
    # falling debris
    for dx, dy in ((300, 84), (330, 96), (356, 78)):
        d.ellipse([x + dx - 4, y + dy - 4, x + dx + 4, y + dy + 4], fill=(255, 150, 30))


def scene_icc(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 205, 214))  # pale stone
    # courthouse: pediment + columns, drawn to fit an 80 px tall panel
    d.rectangle([x + 90, y + 34, x + w - 90, y + h], fill=(240, 238, 230))
    d.polygon([(x + 80, y + 34), (x + w // 2, y + 10), (x + w - 80, y + 34)], fill=(140, 60, 40))
    for cx in range(x + 112, x + w - 128, 56):
        d.rectangle([cx, y + 42, cx + 14, y + h - 4], fill=(160, 150, 130))
    d.rectangle([x + w // 2 - 16, y + h - 26, x + w // 2 + 16, y + h], fill=(80, 50, 40))
    # small scales of justice above the pediment
    jx, jy = x + w // 2, y + 0
    d.line([jx, jy + 1, jx, jy + 9], fill=INK, width=2)


# ---------------------------------------------------------------- build
def build(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.text((W // 2, 10), "THE WORLD IN ONE DAY", font=SERIF_B(52), fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 66), "THURSDAY  3  DECEMBER  2026", font=SANS_B(30), fill=GOLD, anchor="ma")
    d.text((W // 2, 100), "One day's news — every region, every field", font=SERIF(15),
           fill=(200, 205, 220), anchor="ma")
    d.line([24, 122, W - 24, 122], fill=INK, width=2)

    # ---- lead story: Russian strikes on Kyiv
    lx, ly, lw, lh = 24, 130, 976, 182
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=(255, 255, 255), outline=INK, width=2)
    scene_kyiv(d, lx + 2, ly + 2, 330, lh - 4)
    tx = lx + 352
    tag(d, tx, ly + 14, "UKRAINE · WAR", RED)
    y = text_block(d, tx, ly + 44,
                   wrap(d, "RUSSIAN STRIKES KILL AT LEAST 24 ACROSS UKRAINE", SERIF_B(29), lw - 372),
                   SERIF_B(29), INK)
    text_block(d, tx, y + 6,
               wrap(d, "Ten killed in the Kyiv area as drones and missiles hit the capital — "
                       "the German embassy is damaged.",
                    SANS(20), lw - 372), SANS(20), (50, 50, 54))

    # ---- grid panels
    panels = [
        ("CHINA · DIPLOMACY", (140, 60, 40), scene_beijing,
         "KIM ENDS FIRST CHINA STATE VISIT",
         "Kim Jong Un winds up his first state visit to China, stopping in Tianjin on his way home; the leaders pledged closer ties."),
        ("WORLD · AWARD", (18, 33, 61), scene_nobel,
         "NOBEL PEACE PRIZE CHIEF REPLACED",
         "Norway's ruling Labour Party replaces the head of the Nobel Peace Prize committee days before the ceremony."),
        ("ENERGY · MARKETS", (24, 90, 130), scene_hormuz,
         "OIL TOPS $95 ON HORMUZ FEARS",
         "Brent settles above $95 as fresh attacks on Hormuz shipping raise supply fears."),
        ("NATO · ALLIANCE", (20, 45, 100), scene_nato,
         "NATO SPLIT OVER DOWNING RUSSIAN MISSILES",
         "Poland urges allies to intercept missiles over Ukraine; Rutte says there is 'no consensus'. Rubio warns of spillover."),
        ("GULF · CONFLICT", (140, 60, 40), scene_riyadh,
         "HOUTHI MISSILE DEBRIS HITS RIYADH TOWER",
         "Four hurt as shrapnel from an intercepted missile strikes an office tower; Saudi Arabia vows a firm response."),
        ("ASIA · JUSTICE", (90, 90, 90), scene_icc,
         "DUTERTE TRIAL RESUMES IN THE HAGUE",
         "The former Philippine president's drug-war trial continues into its fourth day; Nobel laureate Maria Ressa has testified."),
    ]
    pw, ph, gap = 482, 196, 10
    for i, (label, col, scene, head, cap) in enumerate(panels):
        px = 24 + (i % 2) * (pw + gap)
        py = 322 + (i // 2) * (ph + gap)
        d.rectangle([px, py, px + pw, py + ph], fill=(255, 255, 255), outline=INK, width=2)
        scene(d, px + 2, py + 2, pw - 4, 80)
        tag(d, px + 12, py + 88, label, col)
        y = text_block(d, px + 12, py + 116,
                       wrap(d, head, SERIF_B(19), pw - 24), SERIF_B(19), INK, leading=22)
        text_block(d, px + 12, y + 2,
                   wrap(d, cap, SANS(15), pw - 24), SANS(15), (50, 50, 54), leading=17)

    # ---- footer: also today
    fy = 940
    d.rectangle([24, fy, W - 24, 1010], fill=NAVY)
    d.text((40, fy + 8), "ALSO TODAY", font=SANS_B(17), fill=GOLD)
    text_block(d, 40, fy + 30,
               wrap(d, "OpenAI reverses its Cursor cutoff in a new SpaceX deal  •  Google to invest $17B in a Georgia "
                       "data centre  •  New Mexico sues Musk's xAI over Grok  •  UK Parliament bans smart glasses  •  "
                       "World's largest wildlife bridge opens in Los Angeles",
                    SANS(15), W - 80), SANS(15), (235, 238, 245), leading=19)

    img.save(path, "PNG", optimize=True)
    return img


def main():
    outdir = "/output"
    os.makedirs(outdir, exist_ok=True)
    for name in os.listdir(outdir):
        p = os.path.join(outdir, name)
        if os.path.isfile(p):
            os.remove(p)
    build(os.path.join(outdir, "entry.png"))


if __name__ == "__main__":
    main()
