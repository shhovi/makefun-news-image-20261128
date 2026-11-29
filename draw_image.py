"""Render the 1024x1024 world-news poster for Saturday 28 November 2026.

Layout: one wide lead panel (the Russia-Ukraine drone night) over a
two-by-two grid (Afghanistan, Taiwan, Gaza, Victoria). Pillow only.
Run: python3 draw_image.py  ->  writes entry.png next to this file.
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
OUT = Path(__file__).resolve().with_name("entry.png")

INK = (26, 30, 40)
BODY = (54, 60, 72)
PAPER = (246, 242, 231)
CARD = (255, 255, 255)
EDGE = (204, 198, 184)
MUTED = (96, 102, 114)
HEADER_BG = (17, 31, 52)
HEADER_FG = (255, 255, 255)
ACCENT = (255, 196, 64)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
BOLD = str(FONT_DIR / "DejaVuSans-Bold.ttf")
REGULAR = str(FONT_DIR / "DejaVuSans.ttf")
COND_BOLD = str(FONT_DIR / "DejaVuSansCondensed-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


LEAD = {
    "region": "UKRAINE / RUSSIA",
    "color": (178, 44, 44),
    "headline": "A RECORD DRONE NIGHT",
    "lines": [
        "Russia says its air defences downed 1,246 Ukrainian",
        "drones overnight \u2014 a near-record claim, unverified.",
        "Ukraine counted 162 Russian drones, 141 of them",
        "stopped; at least 10 people were killed in Ukraine.",
        "Kyiv proposed a Black Sea ceasefire for food exports.",
    ],
}

PANELS = [
    {
        "region": "AFGHANISTAN",
        "color": (196, 110, 24),
        "headline": "BLAST BESIDE A SCHOOL",
        "lines": [
            "An explosives depot beside a",
            "school in Asadabad, Kunar,",
            "blew up on Saturday morning.",
            "Officials: 10 killed, 110 hurt,",
            "most of them children.",
        ],
    },
    {
        "region": "TAIWAN",
        "color": (22, 122, 96),
        "headline": "SPLIT LOCAL VERDICT",
        "lines": [
            "The KMT held Taipei as Mayor",
            "Chiang Wan-an won a 2nd term.",
            "The ruling DPP gained ground",
            "and flipped Taichung.",
            "Early tally: KMT 11, DPP 10.",
        ],
    },
    {
        "region": "GAZA",
        "color": (122, 62, 150),
        "headline": "2 MSF STAFF KILLED",
        "lines": [
            "An Israeli drone strike killed",
            "two MSF watchmen at a Gaza",
            "City clinic on Friday night.",
            "MSF: 17 staff dead since 2023.",
            "Israel calls them Hamas men.",
        ],
    },
    {
        "region": "AUSTRALIA",
        "color": (36, 84, 160),
        "headline": "LABOR FALLS IN VICTORIA",
        "lines": [
            "Coalition wins Victoria,",
            "ending 12 years of Labor rule.",
            "Jess Wilson will be premier,",
            "the first woman elected to it.",
            "Premier Carroll lost his seat.",
        ],
    },
]


def star(draw, cx, cy, r, fill):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    draw.polygon(pts, fill=fill)


def icon_drone(draw, x, y, s, color):
    """Quadcopter from above inside the box (x, y, x+s, y+s)."""
    c = s / 2
    for fx, fy in [(0.2, 0.2), (0.8, 0.2), (0.2, 0.8), (0.8, 0.8)]:
        px, py = x + fx * s, y + fy * s
        draw.line([x + c, y + c, px, py], fill=color, width=max(3, s // 18))
        r = s * 0.13
        draw.ellipse([px - r, py - r, px + r, py + r], outline=color, width=max(3, s // 16))
    draw.rounded_rectangle(
        [x + c - s * 0.13, y + c - s * 0.1, x + c + s * 0.13, y + c + s * 0.1],
        radius=s // 12,
        fill=color,
    )


def icon_school(draw, x, y, s, color):
    """Schoolhouse with a burst above its roof."""
    draw.polygon([(x + s * 0.08, y + s * 0.42), (x + s * 0.5, y + s * 0.14), (x + s * 0.92, y + s * 0.42)], fill=color)
    draw.rectangle([x + s * 0.18, y + s * 0.42, x + s * 0.82, y + s * 0.9], outline=color, width=max(3, s // 14))
    draw.rectangle([x + s * 0.43, y + s * 0.62, x + s * 0.57, y + s * 0.9], fill=color)
    star(draw, x + s * 0.86, y + s * 0.14, s * 0.13, (200, 40, 40))


def icon_ballot(draw, x, y, s, color):
    """Ballot box with a ticked paper going in."""
    draw.rectangle([x + s * 0.14, y + s * 0.48, x + s * 0.86, y + s * 0.92], outline=color, width=max(3, s // 14))
    draw.line([x + s * 0.3, y + s * 0.48, x + s * 0.7, y + s * 0.48], fill=color, width=max(3, s // 12))
    draw.rectangle([x + s * 0.34, y + s * 0.08, x + s * 0.66, y + s * 0.44], outline=color, width=max(3, s // 14))
    draw.line(
        [x + s * 0.41, y + s * 0.27, x + s * 0.48, y + s * 0.36, x + s * 0.6, y + s * 0.18],
        fill=color,
        width=max(3, s // 12),
    )


def icon_cross(draw, x, y, s, color):
    """Medical cross inside a circle."""
    draw.ellipse([x + s * 0.06, y + s * 0.06, x + s * 0.94, y + s * 0.94], outline=color, width=max(3, s // 13))
    draw.rectangle([x + s * 0.42, y + s * 0.24, x + s * 0.58, y + s * 0.76], fill=color)
    draw.rectangle([x + s * 0.24, y + s * 0.42, x + s * 0.76, y + s * 0.58], fill=color)


def icon_bars(draw, x, y, s, color):
    """Three rising bars: a changing of the guard at the ballot box."""
    base = y + s * 0.9
    for i, h in enumerate([0.3, 0.52, 0.78]):
        bx = x + s * (0.12 + i * 0.3)
        draw.rectangle([bx, base - s * h, bx + s * 0.2, base], fill=color)
    draw.line([x + s * 0.06, base, x + s * 0.94, base], fill=color, width=max(3, s // 14))


ICONS = [icon_school, icon_ballot, icon_cross, icon_bars]


def panel_frame(draw, x0, y0, x1, y1, panel, number):
    color = panel["color"]
    draw.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=CARD, outline=EDGE, width=2)
    draw.rounded_rectangle([x0, y0, x1, y0 + 42], radius=14, fill=color)
    draw.rectangle([x0, y0 + 28, x1, y0 + 42], fill=color)
    draw.text((x0 + 16, y0 + 10), f"{number}  {panel['region']}", font=font(BOLD, 20), fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    draw = ImageDraw.Draw(img)

    # Header band: the day being summed up, named up front.
    draw.rectangle([0, 0, SIZE, 150], fill=HEADER_BG)
    draw.rectangle([0, 150, SIZE, 158], fill=ACCENT)
    draw.text((28, 16), "WORLD NEWS", font=font(BOLD, 64), fill=HEADER_FG)
    draw.text((30, 94), "Saturday 28 November 2026", font=font(BOLD, 35), fill=ACCENT)
    sub = "Five stories that defined the day"
    sub_font = font(REGULAR, 24)
    draw.text((SIZE - 28 - draw.textlength(sub, font=sub_font), 102), sub, font=sub_font, fill=HEADER_FG)

    margin = 24
    # Lead panel, full width.
    lx0, ly0, lx1, ly1 = margin, 176, SIZE - margin, 442
    panel_frame(draw, lx0, ly0, lx1, ly1, LEAD, 1)
    draw.text((lx0 + 18, ly0 + 54), LEAD["headline"], font=font(COND_BOLD, 46), fill=INK)
    icon_drone(draw, lx1 - 150, ly0 + 108, 118, LEAD["color"])
    ty = ly0 + 114
    for line in LEAD["lines"]:
        draw.text((lx0 + 18, ty), line, font=font(REGULAR, 25), fill=BODY)
        ty += 30

    # Two-by-two grid under the lead.
    gap = 16
    gy0, gy1 = 458, 968
    pw = (SIZE - 2 * margin - gap) // 2
    ph = (gy1 - gy0 - gap) // 2
    for i, panel in enumerate(PANELS):
        col, row = i % 2, i // 2
        x0 = margin + col * (pw + gap)
        y0 = gy0 + row * (ph + gap)
        x1, y1 = x0 + pw, y0 + ph
        panel_frame(draw, x0, y0, x1, y1, panel, i + 2)
        draw.text((x0 + 16, y0 + 56), panel["headline"], font=font(COND_BOLD, 33), fill=INK)
        ICONS[i](draw, x1 - 82, y0 + 108, 62, panel["color"])
        ty = y0 + 104
        for line in panel["lines"]:
            draw.text((x0 + 16, ty), line, font=font(REGULAR, 23), fill=BODY)
            ty += 29

    footer = "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 MSF \u00b7 AAP/ABC \u00b7 Focus Taiwan \u2014 reported 28 Nov 2026"
    ff = font(REGULAR, 17)
    draw.text(((SIZE - draw.textlength(footer, font=ff)) / 2, 982), footer, font=ff, fill=MUTED)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT.name}: {OUT.stat().st_size} bytes, {img.width}x{img.height}")


if __name__ == "__main__":
    main()
