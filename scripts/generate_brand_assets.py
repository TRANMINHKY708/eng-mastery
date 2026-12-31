#!/usr/bin/env python3
"""Generate branded English Mastery icons for Web PWA and Android Capacitor mipmap/splash densities."""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
WEB_ICONS = ROOT / "frontend" / "public" / "icons"
ANDROID_RES = ROOT / "frontend" / "android" / "app" / "src" / "main" / "res"


def draw_brand_icon(size: int, rounded: bool = True, foreground_only: bool = False) -> Image.Image:
    # Supersample 2x for crisp anti-aliasing
    s = size * 2
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    if not foreground_only:
        # Smooth diagonal teal -> deep indigo gradient
        bg = Image.new("RGBA", (s, s))
        px = bg.load()
        for y in range(s):
            ty = y / max(s - 1, 1)
            for x in range(s):
                t = (x / max(s - 1, 1) + ty) * 0.5
                r = int(15 + (30 - 15) * t)
                g = int(118 + (58 - 118) * t)
                b = int(110 + (138 - 110) * t)
                px[x, y] = (r, g, b, 255)

        if rounded:
            mask = Image.new("L", (s, s), 0)
            mdraw = ImageDraw.Draw(mask)
            rad = int(s * 0.22)
            mdraw.rounded_rectangle([0, 0, s - 1, s - 1], radius=rad, fill=255)
            img.paste(bg, (0, 0), mask)
        else:
            img.paste(bg, (0, 0))
        draw = ImageDraw.Draw(img)

    # Scale factor for inner emblem (adaptive foreground uses 66% safe zone)
    scale = 0.64 if foreground_only else 0.84
    ox = (s - s * scale) / 2
    oy = (s - s * scale) / 2
    u = s * scale

    def pt(nx: float, ny: float) -> tuple[float, float]:
        return (ox + nx * u, oy + ny * u)

    # Open book / cap base (soft mint)
    cap_base = [
        pt(0.24, 0.44),
        pt(0.50, 0.57),
        pt(0.76, 0.44),
        pt(0.76, 0.65),
        pt(0.50, 0.76),
        pt(0.24, 0.65),
    ]
    draw.polygon(cap_base, fill=(204, 251, 241, 255))

    # Graduation cap top diamond (crisp white)
    cap_top = [
        pt(0.50, 0.17),
        pt(0.90, 0.36),
        pt(0.50, 0.54),
        pt(0.10, 0.36),
    ]
    draw.polygon(cap_top, fill=(255, 255, 255, 255))

    # Center button on cap
    c = pt(0.50, 0.355)
    cr = u * 0.032
    draw.ellipse([c[0] - cr, c[1] - cr, c[0] + cr, c[1] + cr], fill=(245, 158, 11, 255))

    # Gold tassel
    t1 = pt(0.83, 0.39)
    t2 = pt(0.83, 0.64)
    lw = max(2, int(u * 0.036))
    draw.line([t1, t2], fill=(251, 191, 36, 255), width=lw)
    tr = u * 0.042
    draw.ellipse([t2[0] - tr, t2[1] - tr, t2[0] + tr, t2[1] + tr], fill=(245, 158, 11, 255))

    # Accent underline bar (open book pages motif)
    bar_l = pt(0.24, 0.82)
    bar_r = pt(0.76, 0.89)
    draw.rounded_rectangle(
        [bar_l[0], bar_l[1], bar_r[0], bar_r[1]],
        radius=max(2, int(u * 0.035)),
        fill=(94, 234, 212, 235),
    )

    return img.resize((size, size), Image.Resampling.LANCZOS)


def draw_round_icon(size: int) -> Image.Image:
    base = draw_brand_icon(size, rounded=False, foreground_only=False)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, size - 1, size - 1], fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(base, (0, 0), mask)
    return out


def draw_splash(width: int, height: int) -> Image.Image:
    img = Image.new("RGBA", (width, height), (15, 118, 110, 255))
    icon_size = min(width, height) // 3
    emblem = draw_brand_icon(icon_size, rounded=True, foreground_only=False)
    img.paste(emblem, ((width - icon_size) // 2, (height - icon_size) // 2), emblem)
    return img.convert("RGB")


def main():
    WEB_ICONS.mkdir(parents=True, exist_ok=True)
    draw_brand_icon(192, rounded=True).save(WEB_ICONS / "icon-192.png")
    draw_brand_icon(512, rounded=True).save(WEB_ICONS / "icon-512.png")

    # Android mipmap icons (all densities)
    densities = {
        "mipmap-mdpi": (48, 108),
        "mipmap-hdpi": (72, 162),
        "mipmap-xhdpi": (96, 216),
        "mipmap-xxhdpi": (144, 324),
        "mipmap-xxxhdpi": (192, 432),
    }
    for folder, (launcher_px, fg_px) in densities.items():
        d = ANDROID_RES / folder
        if d.exists():
            draw_brand_icon(launcher_px, rounded=True).save(d / "ic_launcher.png")
            draw_round_icon(launcher_px).save(d / "ic_launcher_round.png")
            draw_brand_icon(fg_px, rounded=False, foreground_only=True).save(d / "ic_launcher_foreground.png")

    # Android splash drawables
    splash_targets = {
        "drawable": (480, 800),
        "drawable-port-mdpi": (320, 480),
        "drawable-port-hdpi": (480, 800),
        "drawable-port-xhdpi": (720, 1280),
        "drawable-port-xxhdpi": (960, 1600),
        "drawable-port-xxxhdpi": (1280, 1920),
        "drawable-land-mdpi": (480, 320),
        "drawable-land-hdpi": (800, 480),
        "drawable-land-xhdpi": (1280, 720),
        "drawable-land-xxhdpi": (1600, 960),
        "drawable-land-xxxhdpi": (1920, 1280),
    }
    for folder, (w, h) in splash_targets.items():
        d = ANDROID_RES / folder
        if d.exists() and (d / "splash.png").exists():
            draw_splash(w, h).save(d / "splash.png")

    print("Generated Web PWA icons and Android launcher/splash assets successfully.")


if __name__ == "__main__":
    main()
