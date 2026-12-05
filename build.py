#!/usr/bin/env python3
"""Render the 5 December 2026 world-news poster (1024x1024 PNG).

Build-time only: uses Pillow to draw the poster, then writes entry.png
and entry.png.b64 (the same bytes, base64 on one line) next to this file.
The shipped entrypoint, main.py, is stdlib-only and just decodes the
base64 file at run time.
"""
import base64
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H = 1024, 1024

MINT = (220, 239, 224)
DARK = (15, 59, 46)
INK = (24, 32, 28)
MUTED = (74, 88, 80)
WHITE = (255, 255, 255)
GOLD = (232, 185, 60)
ORANGE = (247, 147, 26)
CARD = (255, 255, 255)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
REG = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns a list of lines fitting max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def starburst(draw, cx, cy, r_out, r_in, colour, points=8):
    import math

    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=colour)


def draw_icon(draw, kind, x, y, s=56):
    """Simple geometric icon inside a 56x56 box at (x, y)."""
    if kind == "flag":
        draw.rounded_rectangle([x, y, x + s, y + s], radius=8, fill=(43, 94, 167))
        draw.rectangle([x + 8, y + 10, x + s - 8, y + s // 2], fill=(0, 87, 184))
        draw.rectangle([x + 8, y + s // 2, x + s - 8, y + s - 10], fill=(255, 215, 0))
    elif kind == "blast":
        starburst(draw, x + s // 2, y + s // 2, 26, 12, (237, 125, 36))
        draw.ellipse([x + 20, y + 20, x + 36, y + 36], fill=(255, 255, 255))
    elif kind == "tree":
        draw.polygon([(x + 28, y + 6), (x + 10, y + 34), (x + 46, y + 34)],
                     fill=(30, 122, 76))
        draw.polygon([(x + 28, y + 20), (x + 14, y + 44), (x + 42, y + 44)],
                     fill=(30, 122, 76))
        draw.rectangle([x + 25, y + 44, x + 31, y + 52], fill=(120, 72, 20))
    elif kind == "rain":
        for dx, dy in ((8, 8), (26, 18), (14, 30)):
            draw.ellipse([x + dx, y + dy, x + dx + 12, y + dy + 14],
                         fill=(46, 127, 168))
            draw.polygon([(x + dx + 6, y + dy - 6), (x + dx, y + dy + 6),
                          (x + dx + 12, y + dy + 6)], fill=(46, 127, 168))
    elif kind == "chess":
        draw.rectangle([x + 6, y + 6, x + s - 6, y + s - 6],
                       outline=(40, 40, 40), width=2)
        draw.rectangle([x + 6, y + 6, x + s // 2, y + s // 2], fill=(40, 40, 40))
        draw.rectangle([x + s // 2, y + s // 2, x + s - 6, y + s - 6],
                       fill=(40, 40, 40))
    elif kind == "chart":
        draw.line([(x + 8, y + 44), (x + 20, y + 32), (x + 30, y + 36),
                   (x + 46, y + 12)], fill=(30, 122, 76), width=5)
        draw.polygon([(x + 46, y + 12), (x + 34, y + 12), (x + 46, y + 24)],
                     fill=(30, 122, 76))
    elif kind == "doc":
        draw.rectangle([x + 12, y + 6, x + 44, y + 50], fill=(255, 255, 255),
                       outline=(43, 94, 167), width=3)
        draw.rectangle([x + 12, y + 6, x + 44, y + 16], fill=(43, 94, 167))
        for i, yy in enumerate((24, 32, 40)):
            draw.line([(x + 18, y + yy), (x + 38, y + yy)],
                      fill=(90, 90, 90), width=3)


def panel(draw, x, y, w, h, tag, tag_colour, headline, body, icon, wide=False):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=CARD)
    draw.line([(x + 18, y + 14), (x + 18, y + h - 14)], fill=tag_colour, width=5)
    draw.text((x + 34, y + 12), tag, font=BOLD(17), fill=tag_colour)
    # Shrink the headline until it clears the icon at the top right.
    head_size = 27
    while head_size > 20 and draw.textlength(
            headline, font=BOLD(head_size)) > w - 34 - 84:
        head_size -= 2
    draw.text((x + 34, y + 36), headline, font=BOLD(head_size), fill=INK)
    draw_icon(draw, icon, x + w - 74, y + 12)
    max_w = w - 68 if wide else w - 68
    lines = wrap(draw, body, REG(19), max_w)
    yy = y + 70
    for line in lines[:3]:
        draw.text((x + 34, yy), line, font=REG(19), fill=MUTED)
        yy += 23


def main():
    img = Image.new("RGB", (W, H), MINT)
    draw = ImageDraw.Draw(img)

    # ---- header ----
    draw.rectangle([0, 0, W, 148], fill=DARK)
    draw.text((24, 22), "WORLD NEWS  •  ONE DAY, ONE IMAGE",
              font=BOLD(26), fill=(168, 216, 185))
    draw.text((24, 58), "SATURDAY 5 DECEMBER 2026",
              font=BOLD(60), fill=WHITE)
    draw.rectangle([0, 148, W, 154], fill=GOLD)

    # ---- lead: bitcoin ----
    draw.rounded_rectangle([24, 168, 1000, 358], radius=16, fill=CARD)
    draw.ellipse([48, 196, 168, 316], fill=ORANGE)
    draw.text((92, 216), "B", font=BOLD(84), fill=WHITE)
    draw.text((192, 186), "BITCOIN BELOW $50,000",
              font=BOLD(52), fill=INK)
    facts = [
        "First time below $50,000 since August 2024",
        "Down about 60% from its $126,000 high in Oct 2025",
        "AI and quantum fears shake crypto; fear index at a record low",
    ]
    yy = 254
    for fact in facts:
        draw.text((192, yy), fact, font=REG(21), fill=MUTED)
        yy += 30

    # ---- grid: 2 columns x 3 rows, then one full-width row ----
    stories = [
        ("UKRAINE", (43, 94, 167), "Embassy hit in Kyiv",
         "Russian strikes damage the German embassy; 21 killed "
         "across Ukraine. Berlin summons Moscow's envoy.", "flag"),
        ("RUSSIA", (179, 64, 42), "Blast at nuclear centre",
         "Explosion at Sarov weapons research site kills 5. "
         "Gunpowder charge blamed; no radiation, officials say.", "blast"),
        ("LEBANON", (30, 122, 76), "Grenade wounds 3 soldiers",
         "Hezbollah 'day of rage' protests in Beirut; troops hit "
         "near a rally on the airport road.", "tree"),
        ("GAZA", (46, 127, 168), "Storm floods 20,000 tents",
         "Winter rain swamps 67 displacement sites; about 5,000 "
         "families hit. A 5-year-old boy drowns.", "rain"),
        ("CHESS  •  GENEVA", (107, 79, 161), "Game 9 ends in a draw",
         "Sindarov leads Gukesh 5.5-3.5 in the world title match, "
         "with five games left to play.", "chess"),
        ("INDIA  •  ECONOMY", (176, 122, 26), "RBI lifts rate to 6%",
         "Repo rate up 50 points, the biggest rise since 2022, "
         "as inflation tops 6%.", "chart"),
    ]
    col_w, row_h, gap = 476, 140, 14
    for i, (tag, colour, head, body, icon) in enumerate(stories):
        x = 24 + (i % 2) * (col_w + gap)
        y = 374 + (i // 2) * (row_h + gap)
        panel(draw, x, y, col_w, row_h, tag, colour, head, body, icon)

    # ---- full-width: Bolton ----
    panel(draw, 24, 836, 976, 140, "USA", (51, 51, 51),
          "Bolton jailed for six months",
          "Ex-Trump adviser John Bolton gets 6 months in prison and "
          "a $2.25m fine for mishandling classified files.", "doc",
          wide=True)

    # ---- footer ----
    draw.text((512, 990), "5 December 2026  —  as reported by WSJ, Reuters, AP, CNN, BBC",
              font=REG(18), fill=MUTED, anchor="ma")

    png_bytes = None
    img.save(HERE / "entry.png", format="PNG", optimize=True)
    png_bytes = (HERE / "entry.png").read_bytes()
    (HERE / "entry.png.b64").write_text(
        base64.b64encode(png_bytes).decode("ascii") + "\n")
    print(f"entry.png: {len(png_bytes)} bytes, {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()
