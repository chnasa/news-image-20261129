#!/usr/bin/env python3
"""Render the 29 Nov 2026 world-news infographic to entry.png.

Output: entry.png, 1024 x 1024, RGB, PNG, <= 1 MiB.
Deterministic: same input, same Pillow version, same output bytes.
No network, no time, no random input. Only Python 3 stdlib + Pillow.
Fonts are DejaVu from /usr/share/fonts/truetype/dejavu/.

Usage:
    python3 main.py
    python3 main.py /tmp/out.png

Template reused from the verified 28 Nov entry in
~/workspace/bounties/news-image-20261128-repo/ (same layout, fonts,
determinism test). Stories below are for Sunday 29 Nov 2026, taken
from Reuters, Le Monde, CNN, WSJ, TBS News, SRN News and
BleepingComputer reporting on 28-29 Nov 2026, each headline
cross-checked in at least two of those sources where noted.
No story was invented.
"""
import hashlib
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 245, 239)
CARD = (255, 255, 255)
INK = (20, 33, 61)
RED = (193, 18, 31)
GREY = (68, 68, 68)
MID = (136, 136, 136)
NAVY = (20, 33, 61)
GOLD = (255, 209, 102)
BORDER = (216, 210, 196)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


def serif_b(size):
    return font("DejaVuSerif-Bold.ttf", size)


def serif(size):
    return font("DejaVuSerif.ttf", size)


def sans_b(size):
    return font("DejaVuSans-Bold.ttf", size)


def sans(size):
    return font("DejaVuSans.ttf", size)


def wrap(draw, text, fnt, width):
    """Pixel-based word wrap. Deterministic for fixed font and text."""
    out = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    out.append(cur)
                cur = w
        if cur:
            out.append(cur)
    return out


def draw_para(draw, x, y, text, fnt, color, width, leading, max_lines=None):
    lines = wrap(draw, text, fnt, width)
    if max_lines is not None and len(lines) > max_lines:
        raise ValueError("text overflow: %r needs %d lines, max %d" % (text[:40], len(lines), max_lines))
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y, len(lines)


# tag, title, key fact, body, sources, accent colour, number
CARDS = [
    (
        "SPAIN - ELECTION",
        "Spain votes in snap election, far right in sight of power",
        "38.7m voters - 350 seats at stake",
        "Spain voted on Sunday in a snap general election, with polls "
        "putting the conservative PP first at about 31% and far-right Vox "
        "near 18% - together above the 176 seats for a majority, which "
        "could give Vox a cabinet role for the first time since Franco.",
        "Sources: Reuters / Le Monde",
        RED,
        "01",
    ),
    (
        "MYANMAR - MAGWAY",
        "Airstrike on village school kills at least 30",
        "Infant and schoolchildren among dead",
        "A military airstrike hit a school and monastery compound in "
        "Sinbaungwe during a religious ceremony on Thursday, killing at "
        "least 30 people, the opposition says. Reuters could not "
        "independently verify the toll.",
        "Sources: Reuters / TBS News",
        (29, 78, 137),
        "02",
    ),
    (
        "CHINA - TAIWAN",
        "Beijing: 'reunification' cannot be stopped",
        "DPP doubled its cities, lost Taipei mayor",
        "China said 'reunification' cannot be stopped after Taiwan's local "
        "elections, in which the ruling DPP doubled the cities and "
        "counties it controls but lost the Taipei mayoral vote. Taiwan "
        "rejects Beijing's claims.",
        "Sources: Reuters / SRN News",
        (42, 127, 98),
        "03",
    ),
    (
        "HONDURAS - COMAYAGUA",
        "Bus crash kills at least 9, injures 28",
        "Bus plunged into a ravine in Comayagua",
        "A passenger bus plunged into a ravine after colliding with a "
        "pickup truck on a steep, winding highway in Comayagua on "
        "Saturday. The bus was travelling from Tegucigalpa to La Esperanza.",
        "Sources: Reuters / SRN News",
        (183, 121, 31),
        "04",
    ),
    (
        "USA - COLLEGE BOARD",
        "Hackers breach SAT administrator, expose data",
        "AI-powered attack - scores not accessed",
        "The College Board said hackers used AI-powered tools to breach "
        "systems for new accounts and financial-aid applications, exposing "
        "names and emails of a small subset of users. Test scores were "
        "not accessed.",
        "Sources: Reuters / BleepingComputer",
        (91, 74, 138),
        "05",
    ),
    (
        "KUWAIT - GULF",
        "Two Italians killed in drone attack on Kuwait",
        "Rheinmetall technicians, 65 and 36",
        "Two Italian technicians working on a Skyguard air-defence system "
        "were killed when drones struck a Kuwaiti military site on "
        "Thursday. Kuwait and Italy blame Iran; Tehran denies involvement.",
        "Sources: CNN / WSJ",
        (14, 124, 123),
        "06",
    ),
]

TICKER = (
    "GAZA - Funerals were held in Gaza City for the two MSF staff killed "
    "outside a clinic on Friday, bringing MSF staff killed in Gaza to 17.  "
    "-  BRAZIL - Police arrested former Banco Master CEO Augusto Lima in a "
    "massive fraud probe, sources say.  -  IRAN - Iran used Starlink in "
    "attacks on US forces, the Washington Post reports."
)


def render():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    m = 32

    # Header
    y = 26
    d.text((m, y), "ONE DAY  -  SIX STORIES  -  THE WHOLE WORLD", font=sans_b(11), fill=RED)
    y += 28
    d.text((m, y), "The World in One Day", font=serif_b(46), fill=INK)
    y += 58
    d.text(
        (m, y),
        "Sunday, 29 November 2026 - the stories that defined the day, in a single picture.",
        font=sans(13),
        fill=GREY,
    )
    y += 26
    d.text((m, y), "SUN 29 NOV 2026", font=sans_b(11), fill=INK)
    right = "6 HEADLINES + 3 MORE BELOW"
    d.text((W - m - d.textlength(right, font=sans_b(11)), y), right, font=sans_b(11), fill=INK)
    y += 22
    d.rectangle([m, y, W - m, y + 4], fill=RED)
    y += 18

    # Cards: 2 columns x 3 rows
    cw, ch, gap = 473, 208, 14
    for i, (tag, title, big, body, src, color, num) in enumerate(CARDS):
        cx = m + (i % 2) * (cw + gap)
        cy = y + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=BORDER, width=1)
        d.rectangle([cx, cy, cx + cw, cy + 5], fill=color)
        d.text((cx + 16, cy + 14), tag, font=sans_b(9), fill=(102, 102, 102))
        d.text(
            (cx + cw - 16 - d.textlength(num, font=sans_b(20)), cy + 10),
            num,
            font=sans_b(20),
            fill=RED,
        )
        ty, _ = draw_para(d, cx + 16, cy + 36, title, serif_b(20), INK, cw - 32, 24, max_lines=2)
        d.text((cx + 16, ty + 4), big, font=sans_b(11), fill=RED)
        by, _ = draw_para(d, cx + 16, ty + 26, body, serif(12), (51, 51, 51), cw - 32, 16, max_lines=4)
        if by > cy + ch - 28:
            raise ValueError("card %s body overflows card" % num)
        d.text((cx + 16, cy + ch - 22), src, font=sans(9), fill=MID)

    y = y + 3 * ch + 2 * gap + 14

    # Ticker
    th = 96
    d.rectangle([m, y, W - m, y + th], fill=NAVY)
    d.text((m + 16, y + 10), "ALSO ON 29 NOVEMBER", font=sans_b(11), fill=GOLD)
    _, n = draw_para(d, m + 16, y + 32, TICKER, sans(11), (255, 255, 255), W - 2 * m - 32, 16, max_lines=3)
    if n > 3:
        raise ValueError("ticker overflow")
    y += th + 12

    # Footer, two centred lines
    f1 = "Checked 29 Nov 2026 (WIB). Sources are printed on each card below."
    f2 = "Figures are as reported on 29 Nov - tolls and counts change over time. No story was invented."
    d.text(((W - d.textlength(f1, font=sans(10))) // 2, y), f1, font=sans(10), fill=(119, 119, 119))
    d.text(((W - d.textlength(f2, font=sans(10))) // 2, y + 16), f2, font=sans(10), fill=(119, 119, 119))
    return img


def main(argv):
    here = Path(__file__).resolve().parent
    out = Path(argv[1]).resolve() if len(argv) > 1 else here / "entry.png"
    img = render()
    img.save(out, format="PNG")
    data = out.read_bytes()
    print("saved %s %s %d bytes sha256=%s" % (out, img.size, len(data), hashlib.sha256(data).hexdigest()))
    if len(data) > 1024 * 1024:
        raise SystemExit("entry.png exceeds 1 MiB: %d bytes" % len(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
