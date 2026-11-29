#!/usr/bin/env python3
"""Draw a one-image summary of world news for Saturday, 28 November 2026."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


WIDTH = 1024
HEIGHT = 1024
OUTPUT_PATH = Path(__file__).with_name("entry.png")

BACKGROUND_TOP = (7, 12, 24)
BACKGROUND_BOTTOM = (16, 24, 42)
PANEL_FILL = (17, 27, 45)
PANEL_OUTLINE = (54, 72, 102)
TITLE_COLOR = (248, 250, 252)
SUBTITLE_COLOR = (165, 180, 202)
BODY_COLOR = (232, 238, 248)
SOURCE_COLOR = (176, 192, 214)

FONT_CANDIDATES = {
    "regular": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ],
    "bold": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ],
}

STORIES = [
    {
        "region": "EUROPE",
        "title": "Ukraine-Russia: a night of drones",
        "body": (
            "Russia claimed it downed 1,246 Ukrainian drones; Ukraine counted "
            "162 Russian drones, 141 stopped. At least 10 died in Ukraine, and "
            "Kyiv proposed a Black Sea ceasefire for food exports."
        ),
        "source": "Reuters / AP",
        "accent": (96, 165, 250),
    },
    {
        "region": "ASIA",
        "title": "Afghanistan: blast beside a school",
        "body": (
            "An explosives depot at a mine beside a school in Asadabad, Kunar, "
            "exploded. Ten people died and 110 were injured, most of them children."
        ),
        "source": "AP / AFP",
        "accent": (251, 191, 36),
    },
    {
        "region": "ASIA",
        "title": "Taiwan: split local election results",
        "body": (
            "The KMT held Taipei as Chiang Wan-an won re-election, while the DPP "
            "took Taichung. The early count was KMT 11, DPP 10 of 22."
        ),
        "source": "Focus Taiwan",
        "accent": (52, 211, 153),
    },
    {
        "region": "MIDDLE EAST",
        "title": "Gaza: two MSF guards killed",
        "body": (
            "An Israeli drone strike killed two MSF guards at a Gaza City clinic. "
            "MSF says 17 of its staff have died since 2023."
        ),
        "source": "MSF / Reuters",
        "accent": (248, 113, 113),
    },
    {
        "region": "OCEANIA",
        "title": "Australia: Victoria changes hands",
        "body": (
            "The Coalition won Victoria's state election, ending 12 years of "
            "Labor rule. Jess Wilson becomes premier."
        ),
        "source": "AAP / ABC",
        "accent": (167, 139, 250),
    },
]


def load_font(weight: str, size: int) -> ImageFont.FreeTypeFont:
    for candidate in FONT_CANDIDATES[weight]:
        path = Path(candidate)
        if path.exists():
            return ImageFont.truetype(str(path), size=size)
    return ImageFont.load_default()


def draw_background(draw: ImageDraw.ImageDraw) -> None:
    for y in range(HEIGHT):
        ratio = y / (HEIGHT - 1)
        color = tuple(
            round(BACKGROUND_TOP[index] + (BACKGROUND_BOTTOM[index] - BACKGROUND_TOP[index]) * ratio)
            for index in range(3)
        )
        draw.line([(0, y), (WIDTH, y)], fill=color)

    dot_color = (30, 43, 66)
    for y in range(24, HEIGHT, 48):
        offset = 24 if (y // 48) % 2 else 0
        for x in range(24 + offset, WIDTH, 48):
            draw.ellipse([x - 1, y - 1, x + 1, y + 1], fill=dot_color)


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""

    for word in words:
        candidate = word if not current else f"{current} {word}"
        if draw.textlength(candidate, font=font) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word

    if current:
        lines.append(current)
    return lines


def fit_body(draw: ImageDraw.ImageDraw, text: str, max_width: int) -> tuple[ImageFont.FreeTypeFont, list[str]]:
    for size in (21, 20, 19):
        font = load_font("regular", size)
        lines = wrap_text(draw, text, font, max_width)
        if len(lines) <= 3:
            return font, lines
    font = load_font("regular", 19)
    return font, wrap_text(draw, text, font, max_width)[:3]


def draw_story_panel(draw: ImageDraw.ImageDraw, story: dict, index: int, top: int) -> None:
    left = 36
    right = WIDTH - 36
    bottom = top + 160
    accent = story["accent"]

    draw.rounded_rectangle(
        [left, top, right, bottom],
        radius=18,
        fill=PANEL_FILL,
        outline=PANEL_OUTLINE,
        width=2,
    )
    draw.rounded_rectangle([left, top, left + 12, bottom], radius=6, fill=accent)

    badge_font = load_font("bold", 17)
    badge_text = f"{index:02d}"
    badge_width = draw.textlength(badge_text, font=badge_font) + 18
    badge_left = left + 28
    badge_top = top + 16
    draw.rounded_rectangle(
        [badge_left, badge_top, badge_left + badge_width, badge_top + 28],
        radius=14,
        fill=accent,
    )
    draw.text(
        (badge_left + badge_width / 2, badge_top + 14),
        badge_text,
        font=badge_font,
        fill=(8, 13, 24),
        anchor="mm",
    )

    region_font = load_font("bold", 15)
    source_font = load_font("regular", 16)
    title_font = load_font("bold", 29)

    text_left = left + 88
    text_right = right - 28
    draw.text((text_left, top + 18), story["region"], font=region_font, fill=accent)
    draw.text(
        (text_right, top + 17),
        story["source"],
        font=source_font,
        fill=SOURCE_COLOR,
        anchor="ra",
    )
    draw.text((text_left, top + 42), story["title"], font=title_font, fill=TITLE_COLOR)

    body_font, body_lines = fit_body(draw, story["body"], text_right - text_left)
    line_height = 25
    body_top = top + 82
    for line_index, line in enumerate(body_lines):
        draw.text(
            (text_left, body_top + line_index * line_height),
            line,
            font=body_font,
            fill=BODY_COLOR,
        )


def main() -> None:
    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND_TOP)
    draw = ImageDraw.Draw(image)
    draw_background(draw)

    eyebrow_font = load_font("bold", 17)
    title_font = load_font("bold", 52)
    subtitle_font = load_font("regular", 23)

    draw.text((36, 28), "WORLD NEWS", font=eyebrow_font, fill=(125, 211, 252))
    draw.text((36, 54), "Saturday, 28 November 2026", font=title_font, fill=TITLE_COLOR)
    draw.text((36, 114), "The day in five stories", font=subtitle_font, fill=SUBTITLE_COLOR)

    panel_top = 154
    panel_gap = 9
    for index, story in enumerate(STORIES, start=1):
        draw_story_panel(draw, story, index, panel_top)
        panel_top += 160 + panel_gap

    image.save(OUTPUT_PATH, format="PNG", optimize=True, compress_level=9)

    size = OUTPUT_PATH.stat().st_size
    if size > 1024 * 1024:
        raise RuntimeError(f"entry.png is {size} bytes, above the 1 MiB limit")
    print(f"Wrote {OUTPUT_PATH} ({WIDTH}x{HEIGHT}, {size} bytes)")


if __name__ == "__main__":
    main()
