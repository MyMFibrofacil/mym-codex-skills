"""Print MyM's official mark and name onto an approved 1080x1350 image without a backing box."""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

WIDTH, HEIGHT = 1080, 1350


def _ink_logo(source: Image.Image, height: int, color: tuple[int, int, int]) -> Image.Image:
    """Remove the source's white paper by converting only its gray/black mark to alpha."""
    rgb = source.convert("RGB")
    gray = ImageOps.grayscale(rgb)
    # White background becomes transparent; darker logo strokes become a smooth printed mask.
    mask = gray.point(lambda value: max(0, min(210, round((255 - value) * 2.4))))
    bounds = mask.getbbox()
    if bounds is None:
        raise ValueError("El archivo del logo no contiene trazos visibles")
    mask = mask.crop(bounds)
    ratio = height / mask.height
    size = (max(1, round(mask.width * ratio)), height)
    mask = mask.resize(size, Image.Resampling.LANCZOS)
    mark = Image.new("RGBA", size, (*color, 0))
    mark.putalpha(mask)
    return mark


def add_brand_lockup(source: Path, destination: Path, logo_path: Path, corner: str = "bottom-right") -> tuple[int, int, int, int]:
    """Add the official mark and exact brand name as a box-free, color-matched signature."""
    if destination.exists():
        raise FileExistsError(f"No se sobrescribe un archivo existente: {destination}")
    base = Image.open(source).convert("RGBA")
    if base.size != (WIDTH, HEIGHT):
        raise ValueError(f"La imagen base debe medir 1080 x 1350; mide {base.width} x {base.height}")

    logo_height, gap, margin = 70, 9, 24
    font_path = Path(r"C:\Windows\Fonts\arialbd.ttf")
    font = ImageFont.truetype(str(font_path), 23) if font_path.exists() else ImageFont.load_default()
    label = "MyM Fibrofacil"
    text_box = font.getbbox(label)
    text_width, text_height = text_box[2] - text_box[0], text_box[3] - text_box[1]
    probe_width = logo_height + gap + text_width
    probe_height = max(logo_height, text_height)
    if corner == "bottom-right":
        x, y = base.width - margin - probe_width, base.height - margin - probe_height
    elif corner == "bottom-left":
        x, y = margin, base.height - margin - probe_height
    else:
        raise ValueError(f"Esquina no compatible: {corner}")

    # Select a quiet, legible ink from the photo directly under the signature.
    sample = base.crop((x, y, min(base.width, x + probe_width), min(base.height, y + probe_height))).convert("RGB")
    mean = sum(sum(pixel) for pixel in sample.getdata()) / max(1, sample.width * sample.height * 3)
    ink = (76, 46, 31) if mean > 142 else (255, 242, 214)
    mark = _ink_logo(Image.open(logo_path), logo_height, ink)
    content_height = max(mark.height, text_height)
    block_width = mark.width + gap + text_width
    if corner == "bottom-right":
        x = base.width - margin - block_width
    else:
        x = margin
    y = base.height - margin - content_height
    bounds = (x, y, x + block_width, y + content_height)

    overlay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    overlay.alpha_composite(mark, (x, y + (content_height - mark.height) // 2))
    draw = ImageDraw.Draw(overlay)
    text_x = x + mark.width + gap
    text_y = y + (content_height - text_height) // 2 - text_box[1]
    draw.text((text_x, text_y), label, font=font, fill=(*ink, 232), stroke_width=1, stroke_fill=(*ink, 140))
    Image.alpha_composite(base, overlay).save(destination, format="PNG")
    return bounds


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--logo", type=Path, default=Path(__file__).resolve().parents[1] / "assets" / "logo.png")
    parser.add_argument("--corner", choices=("bottom-right", "bottom-left"), default="bottom-right")
    args = parser.parse_args()
    add_brand_lockup(args.source, args.destination, args.logo, args.corner)


if __name__ == "__main__":
    main()
