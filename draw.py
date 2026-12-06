#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page as a 1024x1024 PNG.

Seventeen verified stories of Saturday 5 December 2026 (any time zone):
one hero tile plus a 4x4 grid. Deterministic: same bytes every run.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
PAPER = (247, 243, 236)
INK = (24, 26, 32)
MUTED = (92, 96, 106)
RED = (178, 34, 34)
NAVY = (18, 32, 54)
GOLD = (201, 138, 28)
TEAL = (16, 110, 105)
PLUM = (105, 48, 110)
GREEN = (38, 116, 62)
BLUE = (36, 84, 160)
RUST = (176, 84, 32)

SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, path, start, width, max_lines):
    size = start
    while size > 11:
        fnt = font(path, size)
        lines = wrap(draw, text, fnt, width)
        if len(lines) <= max_lines:
            return fnt, lines
        size -= 1
    return font(path, size), wrap(draw, text, font(path, size), width)[:max_lines]


# kicker, headline, caption, stat, accent
TILES = [
    ("PAKISTAN · AP/REUTERS", "Mine siege kills 8",
     "Gunmen seized about 30 hostages at the Reko Diq copper-gold mine; 950 people were rescued.", "8 DEAD", RED),
    ("USA · AP", "First military execution since 1961",
     "Nidal Hasan, who killed 13 at Fort Hood in 2009, was executed by firing squad there.", "1961 > 2026", NAVY),
    ("GAMBIA · AP", "Voting with marbles",
     "Barrow seeks a third term; voters drop marbles into drums.", "1.15M VOTERS", GREEN),
    ("LEBANON · REUTERS", "Hezbollah vows protest campaign",
     "Qassem rallies supporters after days of Beirut protests.", "DAY 5", PLUM),
    ("DOHA · BBC", "MI6: 1.6M Russian casualties",
     "Chief Metreweli says 600,000+ Russian troops killed, about 50,000 lost a month.", "1.6M", RUST),
    ("INDONESIA · POLRI", "1,900 police reach Papua",
     "Final wave arrives to restore security after riots; 11,111 people remain displaced.", "1,900", TEAL),
    ("MARKETS · REUTERS", "Nasdaq sinks 2.37%",
     "Nvidia delays its filing amid control weaknesses; US payrolls fall by 6,000.", "-2.37%", RED),
    ("CRYPTO · COINDESK", "Bitcoin rebounds to $44,600",
     "Recovery from a $41,400 low after a brutal week of forced selling.", "$44.6K", GOLD),
    ("AI · JOINT STATEMENT", "AI finds encryption flaws",
     "Unreleased OpenAI and Anthropic models found the flaws.", "PQC BY 2027", BLUE),
    ("CHIPS · REUTERS", "TSMC: Arizona plan is $265bn",
     "Firm reaffirms its total, disputing a $365bn figure at the fifth fab groundbreaking.", "$265BN", NAVY),
    ("BANGLADESH · DGHS", "Measles toll reaches 1,414",
     "Five more children die; 272,108 suspected cases recorded since March.", "1,414", RED),
    ("CULTURE · UNESCO", "60 living traditions listed",
     "Xiamen session closes: Chinese cuisine, Spanish Jota, Barbados road tennis.", "60 NEW", TEAL),
    ("FILM · CRITICS CHOICE", "'The Odyssey' sets record",
     "Christopher Nolan's epic leads with 19 nominations, beating Barbie's 18.", "19 NOMS", PLUM),
    ("CRICKET · AAP", "Sixers win WBBL by 1 wicket",
     "Sydney chase 124 against Perth with a ball to spare for a record third title.", "124/9", GREEN),
    ("SWIMMING · AAP", "Short & Forrester strike gold",
     "Australian duo win at Beijing's Water Cube; 27 world records fall this week.", "2 GOLDS", BLUE),
    ("FOOTBALL · SPORTSNET", "Canada wins Concacaf W 3-1",
     "Canada beat Jamaica in the Houston final for a third continental title.", "3-1", RUST),
]


def draw_hero(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], 10, fill=NAVY)
    # night sky, missile trails, dam and river: a simple scene, right side
    sx = x + int(w * 0.58)
    for i, (tx, ty) in enumerate([(0, 18), (70, 6), (150, 26), (235, 10)]):
        d.line([sx + tx, y + ty, sx + tx + 120, y + ty + 78], fill=(255, 176, 92), width=3)
        d.ellipse([sx + tx + 116, y + ty + 74, sx + tx + 126, y + ty + 84], fill=(255, 214, 140))
    dam_y = y + h - 58
    d.rectangle([sx - 10, dam_y, x + w - 18, dam_y + 16], fill=(150, 164, 184))
    for i in range(9):
        px = sx + 6 + i * 42
        d.rectangle([px, dam_y + 16, px + 16, y + h - 18], fill=(110, 126, 150))
    d.rectangle([sx - 10, y + h - 18, x + w - 18, y + h - 8], fill=(64, 110, 160))
    d.text((x + 22, y + 14), "UKRAINE · REUTERS", font=font(BOLD, 15), fill=(255, 176, 92))
    fnt, lines = fit(d, "Russian barrage kills 12, hits Kaniv dam", SERIF_B, 40, int(w * 0.56), 3)
    ty = y + 38
    for line in lines:
        d.text((x + 22, ty), line, font=fnt, fill=(255, 255, 255))
        ty += int(fnt.size * 1.08)
    cap = ("25 cruise missiles and 123 drones overnight; ballistic missiles struck Kyiv "
           "and the Dnipro dam, closing its crossing.")
    cf, clines = fit(d, cap, SANS, 17, int(w * 0.55), 2)
    for line in clines:
        d.text((x + 22, ty + 4), line, font=cf, fill=(214, 222, 236))
        ty += 21
    d.text((x + 22, y + h - 34), "12 KILLED · 13 REGIONS HIT", font=font(BOLD, 17), fill=(255, 176, 92))


def draw_tile(d, tile, x, y, w, h):
    kicker, head, cap, stat, accent = tile
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=(255, 255, 255), outline=(216, 210, 198), width=1)
    d.rectangle([x, y, x + w, y + 6], fill=accent)
    d.text((x + 12, y + 13), kicker, font=font(BOLD, 11), fill=accent)
    hf, hlines = fit(d, head, BOLD, 23, w - 24, 2)
    ty = y + 32
    for line in hlines:
        d.text((x + 12, ty), line, font=hf, fill=INK)
        ty += int(hf.size * 1.1)
    cf, clines = fit(d, cap, SANS, 15, w - 24, 4)
    ty += 3
    for line in clines:
        d.text((x + 12, ty), line, font=cf, fill=MUTED)
        ty += 18
    sw = d.textlength(stat, font=font(BOLD, 15))
    d.text((x + w - 12 - sw, y + h - 26), stat, font=font(BOLD, 15), fill=accent)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 86], fill=INK)
    d.text((24, 10), "SATURDAY 5 DECEMBER 2026", font=font(SERIF_B, 38), fill=(255, 255, 255))
    d.text((26, 56), "THE WORLD IN ONE DAY · 17 STORIES", font=font(BOLD, 16), fill=(255, 176, 92))
    right = "WORLD NEWS"
    d.text((W - 24 - d.textlength(right, font=font(BOLD, 16)), 56), right,
           font=font(BOLD, 16), fill=(255, 255, 255))
    margin, gap = 18, 10
    # v2: surface the Bangladesh measles toll in the top row, Lebanon drops down
    TILES[3], TILES[10] = TILES[10], TILES[3]
    draw_hero(d, margin, 98, W - 2 * margin, 210)
    top = 98 + 210 + gap
    cols, rows = 4, 4
    tw = (W - 2 * margin - (cols - 1) * gap) // cols
    footer = 30
    th = (H - top - footer - (rows - 1) * gap) // rows
    for i, tile in enumerate(TILES):
        cx = margin + (i % cols) * (tw + gap)
        cy = top + (i // cols) * (th + gap)
        draw_tile(d, tile, cx, cy, tw, th)
    foot = "Events of 5 Dec 2026 in some time zone · Sources named on each tile"
    d.text((margin, H - 24), foot, font=font(SANS, 13), fill=MUTED)
    img.save("entry.png", optimize=True)
    print("entry.png", img.size)


if __name__ == "__main__":
    main()
