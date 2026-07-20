from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
BRAND = ROOT / "assets" / "brand"
SOURCE = BRAND / "proposals" / "main-logo-worldgate-proposal.png"

GOLD = (224, 164, 59, 255)
PARCHMENT = (255, 240, 211, 255)
TEAL = (91, 210, 190, 255)
OBSIDIAN = (7, 17, 15, 255)


def trim(image: Image.Image, padding: int = 0) -> Image.Image:
    image = image.convert("RGBA")
    box = image.getchannel("A").getbbox()
    if not box:
        return image
    left, top, right, bottom = box
    left = max(0, left - padding)
    top = max(0, top - padding)
    right = min(image.width, right + padding)
    bottom = min(image.height, bottom + padding)
    return image.crop((left, top, right, bottom))


def fit(image: Image.Image, width: int, height: int) -> Image.Image:
    image = trim(image)
    image.thumbnail((width, height), Image.Resampling.LANCZOS)
    return image


def build_primary(source: Image.Image):
    primary = trim(source, 48)
    primary.save(BRAND / "hanskari-gamoz-logo-primary.png", optimize=True)


def build_mark(source: Image.Image):
    # The left third is the complete Worldgate emblem: pillars, eye, and path.
    emblem = trim(source.crop((60, 95, 670, 790)), 12)
    emblem = fit(emblem, 884, 884)
    canvas = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    canvas.alpha_composite(emblem, ((1024 - emblem.width) // 2, (1024 - emblem.height) // 2))
    canvas.save(BRAND / "hanskari-gamoz-mark.png", optimize=True)


def build_glyph(source: Image.Image):
    # Small-size signifier: the portal eye and the path entering the unknown.
    eye = trim(source.crop((330, 320, 555, 515)), 4)
    eye = fit(eye, 320, 210)
    canvas = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)
    draw.arc((72, 62, 440, 430), 205, 330, fill=GOLD, width=18)
    draw.arc((72, 62, 440, 430), 25, 150, fill=GOLD, width=18)
    canvas.alpha_composite(eye, ((512 - eye.width) // 2, 128))
    draw.line(((256, 300), (217, 343), (278, 379), (235, 422), (260, 466)), fill=PARCHMENT, width=18, joint="curve")
    draw.ellipse((247, 457, 273, 483), fill=TEAL)
    canvas.save(BRAND / "hanskari-gamoz-glyph.png", optimize=True)


def build_icons():
    glyph = Image.open(BRAND / "hanskari-gamoz-glyph.png").convert("RGBA")
    for size, name in (
        (32, "favicon-32.png"),
        (192, "favicon-192.png"),
        (180, "apple-touch-icon.png"),
    ):
        icon = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(icon)
        radius = max(5, round(size * 0.18))
        draw.rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=OBSIDIAN)
        inset = max(2, round(size * 0.08))
        fitted = fit(glyph, size - 2 * inset, size - 2 * inset)
        icon.alpha_composite(fitted, ((size - fitted.width) // 2, (size - fitted.height) // 2))
        icon.save(BRAND / name, optimize=True)


def build_splash():
    logo = Image.open(BRAND / "hanskari-gamoz-logo-primary.png").convert("RGBA")
    logo = fit(logo, 1740, 700)
    canvas = Image.new("RGBA", (2048, 1024), (0, 0, 0, 0))
    canvas.alpha_composite(logo, ((canvas.width - logo.width) // 2, (canvas.height - logo.height) // 2))
    canvas.save(BRAND / "hanskari-gamoz-splash-logo.png", optimize=True)


def build_social_card():
    width, height = 1200, 630
    mountains = Image.open(ROOT / "assets" / "img" / "mountains.webp").convert("RGB")
    scale = max(width / mountains.width, height / mountains.height)
    mountains = mountains.resize(
        (round(mountains.width * scale), round(mountains.height * scale)),
        Image.Resampling.LANCZOS,
    )
    left = (mountains.width - width) // 2
    top = mountains.height - height
    background = mountains.crop((left, top, left + width, top + height)).convert("RGBA")
    background.alpha_composite(Image.new("RGBA", (width, height), (3, 12, 10, 208)))

    logo = Image.open(BRAND / "hanskari-gamoz-logo-primary.png").convert("RGBA")
    logo = fit(logo, 1040, 390)
    background.alpha_composite(logo, ((width - logo.width) // 2, 66))

    draw = ImageDraw.Draw(background)
    tagline = ImageFont.truetype(r"C:\Windows\Fonts\bahnschrift.ttf", 32)
    copy = "INDEPENDENT ANDROID GAME STUDIO"
    copy_width = draw.textlength(copy, font=tagline)
    draw.text(((width - copy_width) / 2, 505), copy, font=tagline, fill=GOLD)
    draw.line(((420, 564), (575, 564), (600, 550), (625, 564), (780, 564)), fill=TEAL, width=5)
    background.convert("RGB").save(
        ROOT / "assets" / "img" / "og-image-v2.jpg",
        quality=91,
        optimize=True,
        progressive=True,
    )


if __name__ == "__main__":
    BRAND.mkdir(parents=True, exist_ok=True)
    source = Image.open(SOURCE).convert("RGBA")
    build_primary(source)
    build_mark(source)
    build_glyph(source)
    build_icons()
    build_splash()
    build_social_card()
