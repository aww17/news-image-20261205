#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page as a 1024x1024 PNG.

Pillow only. Run: python3 draw.py  (writes entry.png next to this file)

Layout: a newspaper front page — masthead, red rule, date line, standfirst,
then seven numbered stories (kicker, headline, one fact), then a footer.
Every fact is kept short enough to wrap to at most two lines so nothing
collides with the footer.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = __file__.rsplit("/", 1)[0] or "."

INK = (24, 38, 68)          # navy text
ACCENT = (178, 24, 24)      # red kickers and rule
MUTED = (96, 104, 120)      # grey standfirst and footer
HAIRLINE = (205, 211, 220)  # story separators
PAPER = (255, 255, 255)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

SIDE = 1024
EDGE = 48

TITLE = "THE WORLD IN ONE PAGE"
DAY = "SATURDAY 5 DECEMBER 2026"
DEK = "The day in seven stories"

# (place, headline, fact) — every item happened, or was first reported,
# on Saturday 5 December 2026. Verified against real reporting (Al Jazeera,
# Reuters, AP, Arab News, SpaceNews, Dawn, CNN); facts trimmed to one line.
NEWS = [
    ("REKO DIQ",
     "Mine siege ends in bloodshed",
     "BLF gunmen seized the Reko Diq mine; 8 hostages killed incl. 3 foreigners."),
    ("FUJAIRAH",
     "Tanker ablaze off UAE coast",
     "Indian tanker Desh Viraat hit off Fujairah; fire out, all 33 crew safe."),
    ("FUJIAN",
     "Tunnel fire kills 26 in China",
     "Truck tyre fire trapped vehicles in Fujian's Jikeng tunnel; 26 killed."),
    ("KYIV",
     "Russia's missiles kill four",
     "Overnight barrage of 123 drones and 25 cruise missiles hit Kyiv and Kaniv; 4 killed."),
    ("BANJUL",
     "Gambia votes as Barrow seeks 3rd term",
     "1.14m voters cast marbles in drums at 1,773 polls; Barrow seeks a third term."),
    ("FORT HOOD",
     "Fort Hood gunman executed",
     "Nidal Hasan, 56, executed by firing squad; first US military execution in 65 years."),
    ("SPACE",
     "China grabs asteroid samples",
     "Tianwen-2 sampled asteroid Kamo'oalewa; samples due back on Earth in late 2027."),
]

CREDIT = ("All events of Saturday 5 December 2026.  "
          "Sources: Al Jazeera, Reuters, AP, Arab News, SpaceNews.")


def load(path, size):
    return ImageFont.truetype(path, size)


def fit_lines(draw, text, font, width):
    """Greedy word wrap of text to the given pixel width."""
    lines = []
    current = ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def centre(draw, y, text, font, colour):
    span = draw.textlength(text, font=font)
    draw.text(((SIDE - span) / 2, y), text, font=font, fill=colour)


def story_block(draw, y, number, place, headline, fact, fonts, lead):
    """Paint one story starting at y; hand back the y below it."""
    fkick, fhead, ffact = fonts
    width = SIDE - 2 * EDGE
    tag = f"{number}. {place}"
    draw.text((EDGE, y), tag, font=fkick, fill=ACCENT)
    y += 25
    size = 32 if lead else 30
    draw.text((EDGE, y), headline, font=load(BOLD, size), fill=INK)
    y += 40 if lead else 36
    for line in fit_lines(draw, fact, ffact, width):
        draw.text((EDGE, y), line, font=ffact, fill=INK)
        y += 25
    return y


def main():
    page = Image.new("RGB", (SIDE, SIDE), PAPER)
    draw = ImageDraw.Draw(page)
    draw.rectangle([10, 10, SIDE - 11, SIDE - 11], outline=INK, width=2)

    f_title = load(BOLD, 50)
    f_day = load(BOLD, 31)
    f_dek = load(REGULAR, 23)
    f_kick = load(BOLD, 17)
    f_fact = load(REGULAR, 21)
    f_credit = load(REGULAR, 16)

    y = 36
    centre(draw, y, TITLE, f_title, INK)
    y += 64
    draw.rectangle([EDGE, y, SIDE - EDGE, y + 4], fill=ACCENT)
    y += 20
    centre(draw, y, DAY, f_day, INK)
    y += 44
    centre(draw, y, DEK, f_dek, MUTED)
    y += 38
    draw.line([EDGE, y, SIDE - EDGE, y], fill=HAIRLINE, width=2)
    y += 18

    for index, (place, headline, fact) in enumerate(NEWS, start=1):
        y = story_block(draw, y, index, place, headline, fact,
                        (f_kick, None, f_fact), lead=(index == 1))
        y += 8
        if index < len(NEWS):
            draw.line([EDGE, y, SIDE - EDGE, y], fill=HAIRLINE, width=1)
            y += 9

    span = draw.textlength(CREDIT, font=f_credit)
    draw.text(((SIDE - span) / 2, SIDE - 44), CREDIT, font=f_credit, fill=MUTED)

    out = f"{HERE}/entry.png"
    page.save(out, "PNG", optimize=True)
    import os
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
