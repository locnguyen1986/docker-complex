"""Generate a conceptual visualization of AI transforming industries in 2026."""

import math
import os

from PIL import Image, ImageDraw, ImageFont

IMAGE_WIDTH = 1200
IMAGE_HEIGHT = 800
OUTPUT_FILENAME = "ai_industries_2026.png"

GRADIENT_TOP_COLOR = (10, 15, 60)
GRADIENT_BOTTOM_COLOR = (20, 80, 100)

TITLE_TEXT = "AI Transforming Industries in 2026"
TITLE_Y = 60

SECTORS = ["Healthcare", "Finance", "Manufacturing", "Education", "Transportation"]
SECTOR_POSITIONS = [
    (200, 320),
    (600, 320),
    (1000, 320),
    (400, 580),
    (800, 580),
]
SHAPE_RADIUS = 80
SHAPE_COLORS = [
    (40, 120, 200),
    (60, 160, 180),
    (80, 140, 220),
    (50, 180, 160),
    (70, 130, 200),
]

DOT_COUNT = 40
DOT_RADIUS = 2
LINE_COUNT = 8
LINE_ALPHA = 40


def draw_gradient_background(draw):
    """Draw a vertical gradient from dark blue to teal."""
    for y in range(IMAGE_HEIGHT):
        ratio = y / IMAGE_HEIGHT
        r = int(GRADIENT_TOP_COLOR[0] + (GRADIENT_BOTTOM_COLOR[0] - GRADIENT_TOP_COLOR[0]) * ratio)
        g = int(GRADIENT_TOP_COLOR[1] + (GRADIENT_BOTTOM_COLOR[1] - GRADIENT_TOP_COLOR[1]) * ratio)
        b = int(GRADIENT_TOP_COLOR[2] + (GRADIENT_BOTTOM_COLOR[2] - GRADIENT_TOP_COLOR[2]) * ratio)
        draw.line([(0, y), (IMAGE_WIDTH, y)], fill=(r, g, b))


def draw_hexagon(draw, center_x, center_y, radius, fill_color):
    """Draw a filled hexagon at the given center."""
    points = []
    for i in range(6):
        angle = math.radians(60 * i - 30)
        px = center_x + radius * math.cos(angle)
        py = center_y + radius * math.sin(angle)
        points.append((px, py))
    draw.polygon(points, fill=fill_color, outline=(255, 255, 255, 80))


def draw_decorative_elements(draw):
    """Add subtle dots and lines for a modern tech aesthetic."""
    for i in range(DOT_COUNT):
        x = (i * 137 + 50) % IMAGE_WIDTH
        y = (i * 97 + 30) % IMAGE_HEIGHT
        draw.ellipse(
            [x - DOT_RADIUS, y - DOT_RADIUS, x + DOT_RADIUS, y + DOT_RADIUS],
            fill=(255, 255, 255, 30),
        )

    for i in range(LINE_COUNT):
        x_start = (i * 150 + 100) % IMAGE_WIDTH
        y_start = (i * 100 + 50) % IMAGE_HEIGHT
        x_end = x_start + 60
        y_end = y_start + 30
        draw.line(
            [(x_start, y_start), (x_end, y_end)],
            fill=(255, 255, 255, LINE_ALPHA),
            width=1,
        )


def draw_sectors(draw, font):
    """Draw hexagonal sector shapes with text labels."""
    for sector, (cx, cy), color in zip(SECTORS, SECTOR_POSITIONS, SHAPE_COLORS):
        draw_hexagon(draw, cx, cy, SHAPE_RADIUS, color)

        outer_color = tuple(min(c + 40, 255) for c in color) + (60,)
        draw.ellipse(
            [cx - SHAPE_RADIUS - 10, cy - SHAPE_RADIUS - 10,
             cx + SHAPE_RADIUS + 10, cy + SHAPE_RADIUS + 10],
            outline=outer_color,
            width=1,
        )

        bbox = font.getbbox(sector)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        draw.text(
            (cx - text_width / 2, cy - text_height / 2),
            sector,
            fill=(255, 255, 255),
            font=font,
        )


def generate_image():
    """Create and save the AI industries visualization."""
    image = Image.new("RGBA", (IMAGE_WIDTH, IMAGE_HEIGHT))
    draw = ImageDraw.Draw(image)

    draw_gradient_background(draw)
    draw_decorative_elements(draw)

    font = ImageFont.load_default()

    title_bbox = font.getbbox(TITLE_TEXT)
    title_width = title_bbox[2] - title_bbox[0]
    draw.text(
        ((IMAGE_WIDTH - title_width) / 2, TITLE_Y),
        TITLE_TEXT,
        fill=(255, 255, 255),
        font=font,
    )

    subtitle = "Key Sectors Driving the $407B Market"
    sub_bbox = font.getbbox(subtitle)
    sub_width = sub_bbox[2] - sub_bbox[0]
    draw.text(
        ((IMAGE_WIDTH - sub_width) / 2, TITLE_Y + 30),
        subtitle,
        fill=(200, 220, 255),
        font=font,
    )

    draw_sectors(draw, font)

    output_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    image.save(output_path)


if __name__ == "__main__":
    generate_image()
