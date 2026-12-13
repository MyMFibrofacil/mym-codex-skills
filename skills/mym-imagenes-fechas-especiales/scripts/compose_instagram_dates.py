"""Compose exact Spanish date lettering onto a 1080x1350 Instagram art image and add the official MyM signature."""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps
from overlay_brand_lockup import add_brand_lockup

WIDTH, HEIGHT = 1080, 1350
SERIF = Path(r"C:\Windows\Fonts\georgiab.ttf")
SANS = Path(r"C:\Windows\Fonts\arialbd.ttf")
PALETTE = {
    "wine": (128, 23, 25, 255),
    "cream": (255, 245, 220, 255),
    "olive": (65, 75, 36, 255),
    "gold": (231, 188, 105, 255),
}


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size) if path.exists() else ImageFont.load_default()


def fit_cover(image: Image.Image) -> Image.Image:
    """Crop proportionally to 4:5 and return the required Instagram dimensions."""
    return ImageOps.fit(image.convert("RGB"), (WIDTH, HEIGHT), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5)).convert("RGBA")


def centered(draw: ImageDraw.ImageDraw, text: str, y: int, typeface: ImageFont.FreeTypeFont, color: tuple, stroke: tuple | None = None) -> None:
    box = draw.textbbox((0, 0), text, font=typeface, stroke_width=2 if stroke else 0)
    x = (WIDTH - (box[2] - box[0])) // 2
    draw.text((x, y - box[1]), text, font=typeface, fill=color, stroke_width=2 if stroke else 0, stroke_fill=stroke)


def left_aligned(draw: ImageDraw.ImageDraw, text: str, x: int, y: int, typeface: ImageFont.FreeTypeFont, color: tuple) -> None:
    draw.text((x, y), text, font=typeface, fill=color)


def pill(draw: ImageDraw.ImageDraw, text: str, y: int, *, foreground: tuple, background: tuple, border: tuple | None = None, size: int = 31, center_x: int = WIDTH // 2) -> None:
    typeface = font(SANS, size)
    box = draw.textbbox((0, 0), text, font=typeface)
    text_width, text_height = box[2] - box[0], box[3] - box[1]
    pad_x, pad_y = 26, 13
    bounds = (center_x - text_width // 2 - pad_x, y, center_x + text_width // 2 + pad_x, y + text_height + pad_y * 2)
    draw.rounded_rectangle(bounds, radius=22, fill=background, outline=border, width=2 if border else 1)
    draw.text((center_x - text_width // 2, y + pad_y - box[1]), text, font=typeface, fill=foreground)


def compose(source: Path, destination: Path, date: str, headline: str, status: str, style: str, logo: Path) -> None:
    """Fit a background, add the supplied occasion/operational copy, then brand the final."""
    if destination.exists():
        raise FileExistsError(f"No se sobrescribe un archivo existente: {destination}")
    image = fit_cover(Image.open(source))
    draw = ImageDraw.Draw(image, "RGBA")
    if style == "light":
        pill(draw, date, 400, foreground=PALETTE["wine"], background=(255, 250, 238, 225), border=PALETTE["wine"], size=30)
        centered(draw, "TRABAJAMOS", 535, font(SERIF, 82), PALETTE["wine"])
        centered(draw, "CON NORMALIDAD", 635, font(SERIF, 68), PALETTE["wine"])
    elif style == "tree":
        left_aligned(draw, date, 58, 130, font(SANS, 31), PALETTE["olive"])
        left_aligned(draw, "ARMAMOS", 58, 205, font(SERIF, 65), PALETTE["wine"])
        left_aligned(draw, "EL ARBOLITO", 58, 280, font(SERIF, 56), PALETTE["wine"])
        pill(draw, status, 390, foreground=PALETTE["wine"], background=(255, 250, 238, 238), border=PALETTE["wine"], size=25, center_x=270)
    elif style == "nochebuena":
        centered(draw, "NOCHEBUENA", 205, font(SERIF, 82), PALETTE["cream"], (31, 39, 20, 190))
        centered(draw, date, 320, font(SANS, 34), PALETTE["gold"], (31, 39, 20, 190))
        pill(draw, status, 445, foreground=PALETTE["olive"], background=(255, 245, 220, 238), border=PALETTE["gold"], size=27)
    elif style == "family":
        centered(draw, "FELICES FIESTAS", 145, font(SERIF, 76), PALETTE["wine"], (255, 248, 228, 210))
        centered(draw, date, 265, font(SANS, 34), PALETTE["olive"])
        pill(draw, status, 350, foreground=PALETTE["cream"], background=PALETTE["wine"], border=PALETTE["gold"], size=25)
    elif style == "year_end":
        centered(draw, date, 170, font(SANS, 34), PALETTE["gold"], (20, 37, 21, 220))
        centered(draw, "FELICES FIESTAS", 270, font(SERIF, 82), PALETTE["cream"], (20, 37, 21, 220))
        pill(draw, status, 505, foreground=PALETTE["olive"], background=(255, 245, 220, 238), border=PALETTE["gold"], size=26)
    else:
        raise ValueError(f"Estilo desconocido: {style}")

    temp = destination.with_name(destination.stem + "__sin_marca.png")
    temp.parent.mkdir(parents=True, exist_ok=True)
    image.save(temp, format="PNG")
    add_brand_lockup(temp, destination, logo, corner="bottom-left" if style == "tree" else "bottom-right")
    temp.unlink()
    final = Image.open(destination)
    if final.size != (WIDTH, HEIGHT):
        raise ValueError(f"Tamaño final inesperado: {final.size}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--date", required=True)
    parser.add_argument("--headline", required=True, help="Copy exacto operativo; la jerarquía la define style")
    parser.add_argument("--status", default="")
    parser.add_argument("--style", choices=("light", "tree", "nochebuena", "family", "year_end"), required=True)
    parser.add_argument("--logo", type=Path, default=Path(__file__).resolve().parents[1] / "assets" / "logo.png")
    args = parser.parse_args()
    compose(args.source, args.destination, args.date, args.headline, args.status, args.style, args.logo)


if __name__ == "__main__":
    main()
