"""
Optimise the portfolio photography for the web.

- Reads the original photos from photos/ and writes web variants to assets/img/.
- Applies EXIF rotation (many phone photos are stored sideways).
- Crops portraits/cards to a consistent aspect ratio around a chosen focal point.
- Produces responsive AVIF + WebP + JPEG sizes.
- Generates the social share image, favicons and app icons.
- Writes assets/img/manifest.json with the final dimensions.

Run from the project root:
    python scripts/optimize_images.py
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

BASE = Path(__file__).resolve().parent.parent
SRC = BASE / "photos"
OUT = BASE / "assets" / "img"
OUT.mkdir(parents=True, exist_ok=True)

WEBP_QUALITY = 80
JPEG_QUALITY = 80
AVIF_QUALITY = 55
AVIF_SPEED = 4

# Optional per-image pre-crops, as fractions of the EXIF-rotated source:
# (left, top, right, bottom). Used to remove baked-in black bars.
PRECROPS = {
    "card-weddings": (0.236, 0.0, 0.747, 1.0),
    # Phone screenshot with black bars above and below the TV frame.
    "tv-zee": (0.0, 0.275, 1.0, 0.725),
    # Phone photo of a TV: crop to the screen, removing the wall, watermark and bezel.
    "tv-colors-2": (0.1102, 0.0917, 0.5594, 0.6903),
    # Remove the appointment phone-number banner below the channel branding.
    "tv-bengaluru": (0.1111, 0.0, 0.9630, 0.8042),
    # Remove the "Shot on OnePlus" watermark from the bottom of the stage photo.
    "gallery-celebrity-stage": (0.0, 0.0, 1.0, 0.92),
    # Trim the story screenshot's brown bands and "Blessed" overlay, keeping the stage.
    "gallery-community-celebration": (0.0, 0.28125, 1.0, 0.75),
}

# name, source, aspect (w, h) or None for natural, focal point, widths
ITEMS = [
    # Hero / about
    ("hero-hema", "20230702_192214.jpg.jpeg", (4, 5), (0.5, 0.35), [640, 960, 1280, 1600]),
    ("about-hema", "IMG-20230909-WA0031.jpg.jpeg", (4, 5), (0.5, 0.35), [480, 720, 960]),

    # Event category cards
    ("card-corporate", "DSC_5934.JPG.jpeg", (4, 5), (0.5, 0.45), [400, 600, 800]),
    ("card-weddings", "IMG_20231225_143905_209.jpg.jpeg", (4, 5), (0.5, 0.0), [400, 600, 800]),
    ("card-public", "IMG-20231227-WA0003.jpg.jpeg", (4, 5), (0.5, 0.35), [400, 600, 800]),
    ("card-live", "20230923_205530.jpg.jpeg", (4, 5), (0.5, 0.40), [400, 600, 800]),
    ("card-launches", "20231217_172539.jpg.jpeg", (4, 5), (0.5, 0.45), [400, 600, 800]),
    ("card-private", "IMG-20231018-WA0028.jpg.jpeg", (4, 5), (0.55, 0.50), [400, 600, 800]),

    # Gallery - most are cropped 4:5 so the masonry stays balanced.
    ("gallery-crowd", "CDS_8477.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-festival-cheer", "IMG-20231227-WA0007.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-award-group", "DSC_6188.JPG.jpeg", None, None, [400, 700, 1000]),
    ("gallery-birthday", "IMG-20231018-WA0028.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-celebrity-night", "celebrity-night-group.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-celebrity-stage", "celebrity-stage-guest.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-stage-interview", "IMG-20231028-WA0014.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-conference", "20230922_203418.jpg.jpeg", (4, 5), (0.5, 0.40), [400, 700, 1000]),
    ("gallery-anniversary", "20231022_193317.jpg.jpeg", (4, 5), (0.5, 0.40), [400, 700, 1000]),
    ("gallery-corporate-stage", "IMG-20231028-WA0012.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-red-carpet", "20231217_172501.jpg.jpeg", (4, 5), (0.5, 0.40), [400, 700, 1000]),
    ("gallery-store-crowd", "IMG20230410162743.jpg.jpeg", (3, 2), (0.5, 0.40), [400, 700, 1000]),
    ("gallery-store-launch", "IMG_20230410_154308.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-reception", "20231212_202614(0).jpg.jpeg", (4, 5), (0.5, 0.05), [400, 700, 1000]),
    ("gallery-celebration-stage", "20240121_175857.jpg.jpeg", (4, 5), (0.5, 0.18), [400, 700, 1000]),
    ("gallery-naming", "IMG-20231018-WA0026.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-kids", "20240121_172741.jpg.jpeg", (4, 5), (0.5, 0.40), [400, 700, 1000]),
    ("gallery-ganesh", "20230923_200337.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-avarebele", "IMG20240218201419.jpg.jpeg", (4, 5), (0.5, 0.30), [400, 700, 1000]),
    ("gallery-festival-portrait", "IMG-20231227-WA0003.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-avarebele-stage", "20240105_103551.jpg.jpeg", (4, 5), (0.5, 0.40), [400, 700, 1000]),
    ("gallery-community-celebration", "community-celebration.jpg.jpeg", None, None, [360, 540, 720]),
    ("gallery-live-portrait", "IMG-20231018-WA0033.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-chittara", "IMG-20231018-WA0030.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-cultural", "IMG_20230314_114652_119.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-traditional-ceremony", "20240215_132954.jpg.jpeg", (4, 5), (0.5, 0.40), [400, 700, 1000]),
    ("gallery-festival-stage", "20231020_201945.jpg.jpeg", (4, 5), (0.5, 0.40), [400, 700, 1000]),
    ("gallery-celebrity-duo", "celebrity-duo.jpg.jpeg", None, None, [400, 700, 1000]),
    ("gallery-family", "20240121_172531.jpg.jpeg", (4, 5), (0.5, 0.40), [400, 700, 1000]),

    # Milestones / press / screen
    ("award-solo", "20230829_134854.jpg.jpeg", (4, 5), (0.5, 0.40), [480, 800, 1200]),
    ("chittara-feature", "IMG-20231018-WA0030.jpg.jpeg", None, None, [600, 1000, 1275]),
    ("avarebele-feature", "IMG20240218201419.jpg.jpeg", (4, 5), (0.5, 0.30), [480, 800, 1200]),
    ("tv-colors", "IMG-20220326-WA0015__01.jpg.jpeg", (4, 3), (0.5, 0.45), [400, 640, 744]),
    ("tv-colors-2", "IMG-20230216-WA0024.jpg.jpeg", (4, 3), (0.5, 0.5), [320, 480, 575]),
    ("tv-zee", "Screenshot_2022-03-26-10-35-11-92_92460851df6f172a4592fca41cc2d2e6.jpg.jpeg", (4, 3), (0.5, 0.42), [400, 640, 960]),
    ("tv-bengaluru", "Screenshot_20200225-144415.jpg.jpeg", (4, 3), (0.5, 0.5), [400, 640, 920]),

    # Instagram grid — centred solo portraits
    ("insta-1", "IMG_20230314_114652_119.jpg.jpeg", (1, 1), (0.5, 0.50), [320, 480, 640]),
    ("insta-2", "IMG-20231018-WA0033.jpg.jpeg", (1, 1), (0.5, 0.50), [320, 480, 640]),
    ("insta-3", "DSC_5934.JPG.jpeg", (1, 1), (0.5, 0.40), [320, 480, 640]),
    ("insta-4", "20231020_201945.jpg.jpeg", (1, 1), (0.5, 0.18), [320, 480, 640]),
    ("insta-5", "20230702_192214.jpg.jpeg", (1, 1), (0.5, 0.16), [320, 480, 640]),
    ("insta-6", "IMG-20231227-WA0003.jpg.jpeg", (1, 1), (0.5, 0.12), [320, 480, 640]),
]


def load_rgb(path: Path) -> Image.Image:
    im = Image.open(path)
    im = ImageOps.exif_transpose(im)
    if im.mode in ("RGBA", "LA"):
        bg = Image.new("RGB", im.size, (248, 245, 240))
        bg.paste(im, mask=im.split()[-1])
        im = bg
    else:
        im = im.convert("RGB")
    return im


def save_variants(im: Image.Image, name: str, widths: list[int]) -> dict:
    """Resize and save WebP + JPEG variants. Returns metadata."""
    original_width = im.width
    actual_widths = sorted({min(w, original_width) for w in widths})
    outputs = []
    for w in actual_widths:
        h = round(im.height * (w / im.width))
        variant = im.resize((w, h), Image.LANCZOS)
        avif_path = OUT / f"{name}-{w}.avif"
        webp_path = OUT / f"{name}-{w}.webp"
        jpg_path = OUT / f"{name}-{w}.jpg"
        variant.save(avif_path, "AVIF", quality=AVIF_QUALITY, speed=AVIF_SPEED)
        variant.save(webp_path, "WEBP", quality=WEBP_QUALITY, method=4)
        variant.save(jpg_path, "JPEG", quality=JPEG_QUALITY, optimize=True, progressive=True)
        outputs.append({
            "width": w,
            "height": h,
            "avif": avif_path.name,
            "webp": webp_path.name,
            "jpg": jpg_path.name,
            "avif_kb": round(avif_path.stat().st_size / 1024, 1),
            "webp_kb": round(webp_path.stat().st_size / 1024, 1),
            "jpg_kb": round(jpg_path.stat().st_size / 1024, 1),
        })
    return {
        "name": name,
        "width": im.width,
        "height": im.height,
        "variants": outputs,
    }


def process_items() -> list[dict]:
    # Clear old generated variants so no stale sizes remain.
    for p in OUT.iterdir():
        if p.is_file():
            p.unlink()

    manifest = []
    for name, filename, aspect, focus, widths in ITEMS:
        source = SRC / filename
        if not source.exists():
            print(f"SKIP missing: photos/{filename}")
            continue
        im = load_rgb(source)
        pre = PRECROPS.get(name)
        if pre:
            left, top, right, bottom = pre
            im = im.crop((
                round(left * im.width),
                round(top * im.height),
                round(right * im.width),
                round(bottom * im.height),
            ))
        if aspect:
            aw, ah = aspect
            max_w = max(widths)
            target_h = round(max_w * ah / aw)
            im = ImageOps.fit(im, (max_w, target_h), method=Image.LANCZOS, centering=focus)
        meta = save_variants(im, name, widths)
        meta["source"] = f"photos/{filename}"
        meta["aspect"] = f"{aspect[0]}:{aspect[1]}" if aspect else "natural"
        meta["focus"] = focus
        manifest.append(meta)
        largest = meta["variants"][-1]
        print(f"{name:26s} {largest['width']}x{largest['height']:<5}  avif {largest['avif_kb']:6.1f} KB  webp {largest['webp_kb']:6.1f} KB  jpg {largest['jpg_kb']:6.1f} KB")
    return manifest


def get_font(size: int, serif: bool = False, bold: bool = False) -> ImageFont.FreeTypeFont:
    if serif:
        filename = "georgiab.ttf" if bold else "georgia.ttf"
    else:
        filename = "segoeuib.ttf" if bold else "segoeui.ttf"
    path = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts" / filename
    try:
        return ImageFont.truetype(str(path), size)
    except OSError:
        return ImageFont.truetype("arial.ttf", size)


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if draw.textlength(candidate, font=font) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def build_og_image() -> None:
    width, height = 1200, 630
    bg = Image.new("RGB", (width, height), (28, 26, 26))
    draw = ImageDraw.Draw(bg)

    glow = Image.new("L", (width, height), 0)
    glow_draw = ImageDraw.Draw(glow)
    glow_draw.ellipse((-260, -200, 720, 860), fill=90)
    glow = glow.filter(ImageFilter.GaussianBlur(150))
    gold_layer = Image.new("RGB", (width, height), (178, 138, 69))
    bg = Image.composite(gold_layer, bg, glow.point(lambda p: int(p * 0.22)))
    draw = ImageDraw.Draw(bg)

    portrait_source = BASE / "20230702_192214.jpg.jpeg"
    if portrait_source.exists():
        portrait = load_rgb(portrait_source)
        portrait = ImageOps.fit(portrait, (440, 630), method=Image.LANCZOS, centering=(0.5, 0.30))
        bg.paste(portrait, (760, 0))
        draw.rectangle((758, 0, 762, 630), fill=(178, 138, 69))
        fade = Image.new("L", (160, 630), 0)
        fade_draw = ImageDraw.Draw(fade)
        for x in range(160):
            fade_draw.line((x, 0, x, 630), fill=int(255 * (1 - x / 160)))
        dark = Image.new("RGB", (160, 630), (28, 26, 26))
        bg.paste(dark, (760, 0), fade)

    x = 72
    draw.text((x, 86), "ANCHOR HEMA", font=get_font(24, bold=True), fill=(232, 217, 191))
    draw.line((x, 132, x + 72, 132), fill=(178, 138, 69), width=2)

    headline = "The voice that brings your event to life."
    headline_font = get_font(58, serif=True, bold=False)
    lines = wrap_text(draw, headline, headline_font, 610)
    y = 180
    for line in lines:
        draw.text((x, y), line, font=headline_font, fill=(248, 245, 240))
        y += 66

    draw.text((x, y + 22), "Event Host & Emcee  ·  Bengaluru", font=get_font(24), fill=(178, 138, 69))
    draw.text((x, y + 62), "Kannada & English  ·  200+ events", font=get_font(22), fill=(232, 217, 191))

    draw.rounded_rectangle((x, y + 122, x + 26, y + 170), radius=13, outline=(178, 138, 69), width=2)
    draw.line((x + 13, y + 170, x + 13, y + 186), fill=(178, 138, 69), width=2)
    draw.line((x + 2, y + 186, x + 24, y + 186), fill=(178, 138, 69), width=2)

    bg.save(OUT / "og-image.jpg", "JPEG", quality=90, optimize=True, progressive=True)
    print("og-image.jpg             1200x630")


def build_icons() -> None:
    gold = (178, 138, 69)
    charcoal = (28, 26, 26)

    def icon(size: int) -> Image.Image:
        im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, size - 1, size - 1), radius=int(size * 0.22), fill=charcoal)
        cx = size / 2
        cap_w = size * 0.22
        cap_h = size * 0.34
        cap_x = cx - cap_w / 2
        cap_y = size * 0.20
        d.rounded_rectangle((cap_x, cap_y, cap_x + cap_w, cap_y + cap_h), radius=cap_w / 2, outline=gold, width=max(2, int(size * 0.025)))
        d.line((cx, cap_y + cap_h, cx, size * 0.70), fill=gold, width=max(2, int(size * 0.025)))
        d.line((size * 0.33, size * 0.70, size * 0.67, size * 0.70), fill=gold, width=max(2, int(size * 0.025)))
        d.ellipse((cx - size * 0.035, size * 0.78, cx + size * 0.035, size * 0.85), fill=gold)
        return im

    icon(32).save(OUT / "favicon-32.png")
    icon(180).save(OUT / "apple-touch-icon.png")
    icon(192).save(OUT / "icon-192.png")
    icon(512).save(OUT / "icon-512.png")
    print("icons generated")


def build_favicon() -> None:
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Anchor Hema">
  <rect width="64" height="64" rx="14" fill="#1C1A1A"/>
  <rect x="25" y="10" width="14" height="26" rx="7" fill="none" stroke="#B28A45" stroke-width="2.6"/>
  <path d="M18 30a14 14 0 0 0 28 0" fill="none" stroke="#B28A45" stroke-width="2.6" stroke-linecap="round"/>
  <path d="M32 44v7M24 53h16" fill="none" stroke="#B28A45" stroke-width="2.6" stroke-linecap="round"/>
  <circle cx="32" cy="20" r="2" fill="#E8D9BF"/>
</svg>
"""
    (OUT / "favicon.svg").write_text(svg, encoding="utf-8")
    print("favicon.svg")


def main() -> None:
    manifest = process_items()
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    build_og_image()
    build_icons()
    build_favicon()
    total = sum(p.stat().st_size for p in OUT.iterdir() if p.is_file())
    print(f"\nTotal assets/img size: {total / (1024 * 1024):.1f} MB")


if __name__ == "__main__":
    main()
