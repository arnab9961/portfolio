"""Regenerate the favicon set, social sharing image and profile photo.

Usage:
    python scripts/build_assets.py                      # icons + social image
    python scripts/build_assets.py --photo me.jpg       # also rebuild the photo

The outputs are committed under ``assets/``; this only needs to run again when
the name, headline or photograph changes. Requires Pillow (requirements-dev).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from portfolio.data.profile import PROFILE  # noqa: E402

ASSETS = ROOT / "assets"
BG = (17, 18, 22)
FG = (240, 239, 235)
MUTED = (162, 164, 173)
ACCENT = (139, 148, 255)

FONT_CANDIDATES = {
    "bold": [
        "C:/Windows/Fonts/segoeuib.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "regular": [
        "C:/Windows/Fonts/segoeui.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ],
}


def font(weight: str, size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_CANDIDATES[weight]:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    raise SystemExit(f"No {weight} font found; edit FONT_CANDIDATES.")


def monogram(size: int) -> Image.Image:
    scale = 4
    canvas = Image.new("RGBA", (size * scale,) * 2, (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)
    side = size * scale
    draw.rounded_rectangle((0, 0, side - 1, side - 1), radius=side // 5, fill=BG)
    draw.text(
        (side / 2, side / 2),
        PROFILE.monogram,
        font=font("bold", int(side * 0.46)),
        fill=FG,
        anchor="mm",
    )
    return canvas.resize((size, size), Image.LANCZOS)


def social_image() -> Image.Image:
    image = Image.new("RGB", (1200, 630), BG)
    draw = ImageDraw.Draw(image)
    draw.rectangle((90, 150, 162, 156), fill=ACCENT)
    draw.text((90, 200), PROFILE.name, font=font("bold", 70), fill=FG)
    draw.text((90, 320), PROFILE.headline, font=font("regular", 34), fill=ACCENT)
    draw.text(
        (90, 400),
        "Intelligent applications, practical AI systems",
        font=font("regular", 30),
        fill=MUTED,
    )
    draw.text(
        (90, 442),
        "and scalable software.",
        font=font("regular", 30),
        fill=MUTED,
    )
    return image


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--photo", type=Path, help="source portrait to optimise")
    args = parser.parse_args()

    (ASSETS / "icons").mkdir(parents=True, exist_ok=True)
    (ASSETS / "images").mkdir(parents=True, exist_ok=True)
    monogram(48).save(ASSETS / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    monogram(32).save(ASSETS / "icons" / "favicon-32.png")
    monogram(180).save(ASSETS / "icons" / "apple-touch-icon.png")
    social_image().save(ASSETS / "images" / "og-image.png", optimize=True)

    if args.photo:
        photo = Image.open(args.photo).convert("RGB")
        width, height = photo.size
        crop_height = min(height, int(width * 1.25))
        photo = photo.crop((0, 0, width, crop_height)).resize((640, 800), Image.LANCZOS)
        photo.save(ASSETS / "images" / "profile.webp", quality=82, method=6)


if __name__ == "__main__":
    main()
