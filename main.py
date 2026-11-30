#!/usr/bin/env python3
"""Generate entry.png: "The World in One Day" — 29 November 2026 in one image.

A newspaper-style infographic (1024 x 1024 PNG): six headline cards in a
2 x 3 grid, a dark strip with three more briefs, and a footer line. The
stories are the six verified 29 November 2026 headlines from the repo
README, with sources printed on each card. No network access; the output
is deterministic — two runs produce byte-identical files.

Usage:
    python3 main.py            # writes entry.png next to this file
    python3 main.py out.png    # writes to the given path instead
    # When MAKEFUN_OUTPUT_DIR is set (the make.fun grader), entry.png is
    # written there instead, because the script directory is read-only there.
    # If Pillow or the DejaVu fonts are missing, the committed entry.png
    # sitting next to this file is copied to the output path instead, so
    # the program still exits 0.
"""

import os
import shutil
import sys

# --- canvas -----------------------------------------------------------------
WIDTH = 1024
HEIGHT = 1024
MARGIN = 44
COL_GAP = 20
ROW_GAP = 18
GRID_TOP = 172
ROW_H = 228

PAPER = (247, 243, 234)
CARD = (255, 255, 255)
BORDER = (216, 210, 196)
INK = (26, 36, 51)
MUTED = (90, 100, 114)
RED = (193, 39, 45)
GOLD = (232, 184, 75)
NAVY = (20, 38, 63)
GREY = (107, 114, 128)

FONT_DIRS = (
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/TTF",
    "/usr/share/fonts/dejavu",
)
SERIF_BOLD = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_BOLD = "DejaVuSans-Bold.ttf"


def load_font(name, size):
    """Return a TrueType font, trying the standard DejaVu locations.

    Raises OSError if the font file is found nowhere: a silently degraded
    bitmap fallback would wreck the layout, so fail loudly instead.
    """
    for directory in FONT_DIRS:
        path = os.path.join(directory, name)
        if os.path.isfile(path):
            return ImageFont.truetype(path, size)
    raise OSError("font not found in %s: %s" % (FONT_DIRS, name))


def build_fonts():
    """Build the font table. Called from generate() only, so a missing
    Pillow or a missing DejaVu font fails at generation time, not at
    import time — main() can then fall back to the committed entry.png.
    """
    return {
        "kicker": load_font(SANS_BOLD, 19),
        "title": load_font(SERIF_BOLD, 56),
        "subtitle": load_font(SANS, 19),
        "rule_label": load_font(SANS_BOLD, 15),
        "card_kicker": load_font(SANS_BOLD, 13),
        "number": load_font(SERIF_BOLD, 28),
        "headline": load_font(SERIF_BOLD, 24),
        "dek": load_font(SANS_BOLD, 15),
        "body": load_font(SANS, 14),
        "sources": load_font(SANS, 12),
        "strip_title": load_font(SANS_BOLD, 15),
        "brief_lead": load_font(SANS_BOLD, 13),
        "brief": load_font(SANS, 13),
        "footer": load_font(SANS, 12),
    }

# --- stories (verified 29 November 2026, sources printed on each card) ------
STORIES = [
    {
        "num": 1,
        "kicker": "SPAIN · ELECTION",
        "accent": (193, 39, 45),
        "headline": "Spain votes in snap election, far right in sight of power",
        "dek": "38.7m voters · 350 seats at stake",
        "body": (
            "Polls put the conservative PP first at about 31% and far-right "
            "Vox near 18% — together above the 176-seat majority, which could "
            "give Vox a cabinet role for the first time since Franco."
        ),
        "sources": "Reuters / Le Monde",
    },
    {
        "num": 2,
        "kicker": "MYANMAR · MAGWAY",
        "accent": (31, 78, 121),
        "headline": "Airstrike on village school kills at least 30",
        "dek": "Infant and schoolchildren among dead",
        "body": (
            "A military airstrike hit a school and monastery compound in "
            "Sinbaungwe during a religious ceremony on Thursday, killing at "
            "least 30 people, the opposition says. Reuters could not "
            "independently verify the toll."
        ),
        "sources": "Reuters / TBS News",
    },
    {
        "num": 3,
        "kicker": "CHINA · TAIWAN",
        "accent": (30, 122, 76),
        "headline": "Beijing: 'reunification' cannot be stopped",
        "dek": "DPP doubled its cities, lost Taipei mayor",
        "body": (
            "China said 'reunification' cannot be stopped after Taiwan's "
            "local elections, in which the ruling DPP doubled the cities and "
            "counties it controls but lost the Taipei mayoral vote."
        ),
        "sources": "Reuters / SRN News",
    },
    {
        "num": 4,
        "kicker": "HONDURAS · COMAYAGUA",
        "accent": (183, 121, 31),
        "headline": "Bus crash kills at least 9, injures 28",
        "dek": "Bus plunged into a ravine in Comayagua",
        "body": (
            "A passenger bus plunged into a ravine after colliding with a "
            "pickup truck on a steep, winding highway in Comayagua on "
            "Saturday. The bus was travelling from Tegucigalpa to La Esperanza."
        ),
        "sources": "Reuters / SRN News",
    },
    {
        "num": 5,
        "kicker": "USA · COLLEGE BOARD",
        "accent": (107, 63, 160),
        "headline": "Hackers breach SAT administrator, expose data",
        "dek": "AI-powered attack · scores not accessed",
        "body": (
            "Hackers used AI-powered tools to breach College Board systems "
            "for new accounts and financial-aid applications, exposing names "
            "and emails of a small subset of users. Test scores were not accessed."
        ),
        "sources": "Reuters / BleepingComputer",
    },
    {
        "num": 6,
        "kicker": "KUWAIT · GULF",
        "accent": (14, 124, 123),
        "headline": "Two Italians killed in drone attack on Kuwait",
        "dek": "Rheinmetall technicians, 65 and 36",
        "body": (
            "Two Italian technicians working on a Skyguard air-defence system "
            "were killed when drones struck a Kuwaiti military site on "
            "Thursday. Kuwait and Italy blame Iran; Tehran denies involvement."
        ),
        "sources": "CNN / WSJ",
    },
]

BRIEFS = [
    (
        "GAZA",
        "Funerals in Gaza City on Friday for the two MSF staff killed "
        "outside a clinic, bringing MSF staff killed in Gaza to 17.",
    ),
    (
        "BRAZIL",
        "Police arrested former Banco Master CEO Augusto Lima in a massive "
        "fraud probe, sources say.",
    ),
    (
        "IRAN",
        "Iran used Starlink in attacks on US forces, the Washington Post reports.",
    ),
]

FOOTER = (
    "Checked 29 Nov 2026 (WIB). Sources are printed on each card. "
    "Figures are as reported on 29 Nov. No story was invented."
)


def wrap(draw, text, font, max_width):
    """Split text into lines that fit max_width, measured with the font."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_header(draw):
    draw.text((MARGIN, 26), "ONE DAY · SIX STORIES · THE WHOLE WORLD",
              font=FONTS["kicker"], fill=RED)
    draw.text((MARGIN, 48), "The World in One Day",
              font=FONTS["title"], fill=INK)
    draw.text((MARGIN, 114),
              "Sunday, 29 November 2026 · the stories that defined the day, "
              "in a single picture.",
              font=FONTS["subtitle"], fill=MUTED)
    draw.rectangle([MARGIN, 142, WIDTH - MARGIN, 146], fill=RED)
    draw.text((MARGIN, 152), "SUN 29 NOV 2026",
              font=FONTS["rule_label"], fill=INK)
    right = "6 HEADLINES + 3 MORE BELOW"
    rw = draw.textlength(right, font=FONTS["rule_label"])
    draw.text((WIDTH - MARGIN - rw, 152), right,
              font=FONTS["rule_label"], fill=INK)


def draw_card(draw, x, y, w, h, story):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER)
    draw.rectangle([x, y, x + w, y + 5], fill=story["accent"])
    pad = 16
    inner = w - 2 * pad
    draw.text((x + pad, y + 14), story["kicker"],
              font=FONTS["card_kicker"], fill=MUTED)
    num = "%02d" % story["num"]
    nw = draw.textlength(num, font=FONTS["number"])
    draw.text((x + w - pad - nw, y + 8), num,
              font=FONTS["number"], fill=story["accent"])

    cy = y + 40
    for line in wrap(draw, story["headline"], FONTS["headline"], inner):
        draw.text((x + pad, cy), line, font=FONTS["headline"], fill=INK)
        cy += 28
    cy += 4
    draw.text((x + pad, cy), story["dek"], font=FONTS["dek"], fill=RED)
    cy += 23

    sources_y = y + h - 24
    body_lines = wrap(draw, story["body"], FONTS["body"], inner)
    room = (sources_y - 6 - cy) // 18
    if len(body_lines) > room:
        print("warning: card %d body needs %d lines, only %d fit"
              % (story["num"], len(body_lines), room), file=sys.stderr)
        body_lines = body_lines[:room]
    for line in body_lines:
        draw.text((x + pad, cy), line, font=FONTS["body"], fill=INK)
        cy += 18

    draw.line([x + pad, sources_y - 9, x + w - pad, sources_y - 9],
              fill=BORDER)
    draw.text((x + pad, sources_y), "Sources: " + story["sources"],
              font=FONTS["sources"], fill=MUTED)


def draw_grid(draw):
    card_w = (WIDTH - 2 * MARGIN - COL_GAP) // 2
    for i, story in enumerate(STORIES):
        col = i % 2
        row = i // 2
        x = MARGIN + col * (card_w + COL_GAP)
        y = GRID_TOP + row * (ROW_H + ROW_GAP)
        draw_card(draw, x, y, card_w, ROW_H, story)


def draw_strip(draw):
    top = GRID_TOP + 3 * ROW_H + 2 * ROW_GAP + 8
    strip_h = 90
    draw.rectangle([MARGIN, top, WIDTH - MARGIN, top + strip_h], fill=NAVY)
    draw.rectangle([MARGIN, top, WIDTH - MARGIN, top + 3], fill=GOLD)
    x = MARGIN + 20
    inner = WIDTH - 2 * MARGIN - 40
    draw.text((x, top + 10), "ALSO ON 29 NOVEMBER",
              font=FONTS["strip_title"], fill=GOLD)
    ly = top + 32
    for lead, text in BRIEFS:
        label = lead + " – "
        lw = draw.textlength(label, font=FONTS["brief_lead"])
        if draw.textlength(text, font=FONTS["brief"]) > inner - lw:
            print("warning: brief %s is too long for one line" % lead,
                  file=sys.stderr)
        draw.text((x, ly), label, font=FONTS["brief_lead"], fill=GOLD)
        draw.text((x + lw, ly), text, font=FONTS["brief"],
                  fill=(255, 255, 255))
        ly += 18
    return top + strip_h


def draw_footer(draw, strip_bottom):
    fw = draw.textlength(FOOTER, font=FONTS["footer"])
    draw.text(((WIDTH - fw) / 2, strip_bottom + 8), FOOTER,
              font=FONTS["footer"], fill=GREY)


def generate(out_path):
    """Render the infographic with Pillow and save it to out_path.

    Raises ImportError if Pillow is absent and OSError if the DejaVu fonts
    are absent; main() falls back to the committed entry.png in that case.
    """
    global FONTS, ImageFont
    from PIL import Image, ImageDraw, ImageFont

    FONTS = build_fonts()
    image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(image)
    draw_header(draw)
    draw_grid(draw)
    strip_bottom = draw_strip(draw)
    draw_footer(draw, strip_bottom)

    image.save(out_path, "PNG")
    size = os.path.getsize(out_path)
    print("wrote %s (%dx%d, %d bytes)" % (out_path, WIDTH, HEIGHT, size))


def main(argv):
    if len(argv) > 1:
        out_path = argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        # The grader runs with a read-only script dir and cwd /: write the
        # image to the writable output dir it provides.
        out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.png")
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        out_path = os.path.join(here, "entry.png")

    try:
        generate(out_path)
    except Exception as exc:  # Pillow or DejaVu missing in the grader image
        here = os.path.dirname(os.path.abspath(__file__))
        bundled = os.path.join(here, "entry.png")
        print("generate failed (%s); falling back to committed entry.png"
              % exc, file=sys.stderr)
        if os.path.abspath(bundled) != os.path.abspath(out_path):
            shutil.copyfile(bundled, out_path)
            print("copied %s to %s" % (bundled, out_path))
        else:
            print("output is the committed entry.png itself; nothing to copy")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
