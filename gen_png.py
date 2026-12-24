from PIL import Image, ImageDraw, ImageFont
import os

OUT = "assets/dist"
os.makedirs(OUT, exist_ok=True)

FALLBACK_FONT = "client/SyrexClient-26.4.1/src/main/resources/assets/syrexclient/font/inter.ttf"

def font_bold(size):
    try:
        return ImageFont.truetype(FALLBACK_FONT, size)
    except Exception:
        return ImageFont.load_default()

def font_regular(size):
    return font_bold(size)

# Styles: s1 green glass, s2 blue ice, s3 purple void
STYLES = {
    "s1": {"acc": (63, 242, 140), "glow": (20, 197, 101), "name": "Syrex Green"},
    "s2": {"acc": (91, 200, 255), "glow": (75, 163, 230), "name": "Syrex Blue"},
    "s3": {"acc": (179, 102, 255), "glow": (154, 78, 224), "name": "Syrex Purple"},
}

DARK = (5, 8, 10)
DARK2 = (11, 18, 16)
TEXT = (233, 246, 238)
SUB = (163, 184, 169)


def vgradient(w, h, c1, c2):
    """vertical gradient c1(top) -> c2(bottom)"""
    col = Image.new("RGB", (1, h))
    d = ImageDraw.Draw(col)
    for y in range(h):
        t = y / max(h - 1, 1)
        r = int(c1[0] + (c2[0] - c1[0]) * t)
        g = int(c1[1] + (c2[1] - c1[1]) * t)
        b = int(c1[2] + (c2[2] - c1[2]) * t)
        d.line((0, y, 0, y), fill=(r, g, b))
    return col.resize((w, h))


def rounded_rect(draw, x, y, w, h, r, fill):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=r, fill=fill)


def make_logo(style, path):
    acc = STYLES[style]["acc"]
    glow = STYLES[style]["glow"]
    size = 96
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # background rounded rect
    rounded_rect(d, 0, 0, size, size, 14, DARK + (255,))
    # glow circle behind center
    g = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    gd.ellipse([20, 20, 76, 76], fill=glow + (40,))
    img = Image.alpha_composite(img, g)
    d = ImageDraw.Draw(img)
    # hexagon outline (fabric style) — drawn on top so it stays crisp
    hex_pts = [
        (48, 6), (86, 28), (86, 68), (48, 90), (10, 68), (10, 28),
    ]
    d.polygon(hex_pts, outline=acc + (255,), width=4)
    # center letter S
    f = font_bold(80)
    bbox = d.textbbox((0, 0), "S", font=f)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    d.text((size / 2 - tw / 2, size / 2 - th / 2 - 2), "S", font=f, fill=acc + (255,))
    img.save(path, "PNG")


def make_page_banner(style, page, title, subtitle, path):
    acc = STYLES[style]["acc"]
    glow = STYLES[style]["glow"]
    w, h = 1200, 340
    img = vgradient(w, h, DARK, DARK2)
    d = ImageDraw.Draw(img)
    # decorative circles
    d.ellipse([w - 260, 40, w - 40, 260], fill=acc + (18,))
    d.ellipse([60, 160, 320, 420], fill=glow + (12,))
    # title
    f = font_bold(180)
    bbox = d.textbbox((0, 0), title, font=f)
    tw = bbox[2] - bbox[0]
    d.text((96, h / 2 - 90), title, font=f, fill=TEXT + (255,))
    # subtitle
    f2 = font_regular(40)
    d.text((96, h / 2 + 50), subtitle, font=f2, fill=SUB + (255,))
    # accent underline
    d.line([96, h / 2 + 100, 96 + 240, h / 2 + 100], fill=acc + (255,), width=5)
    img.save(path, "PNG")


def make_version_banner(style, ver, label, path):
    acc = STYLES[style]["acc"]
    glow = STYLES[style]["glow"]
    w, h = 400, 100
    img = vgradient(w, h, DARK, DARK2)
    d = ImageDraw.Draw(img)
    rounded_rect(d, 8, 8, w - 16, h - 16, 12, DARK + (220,))
    # left accent bar
    d.rectangle([20, 24, 36, h - 24], fill=acc + (255,))
    f = font_bold(48)
    d.text((60, h / 2 - 24), label, font=f, fill=TEXT + (255,))
    f2 = font_regular(20)
    d.text((60, h / 2 + 8), f"SyrexLauncher v5.3.8  •  {STYLES[style]['name']}", font=f2, fill=SUB + (255,))
    img.save(path, "PNG")


PAGES = [
    ("home", "PLAY", "SyrexLauncher v5.3.8  •  Syrex Green"),
    ("instances", "INSTANCES", "Manage your Minecraft installs"),
    ("mods", "MODS", "Browse and install mods"),
    ("servers", "SERVERS", "Connect to multiplayer servers"),
    ("wardrobe", "WARDROBE", "Character skins and capes"),
    ("news", "NEWS", "Latest Syrex updates"),
    ("settings", "SETTINGS", "Launcher options"),
]

VERSIONS = [
    ("1-8-9", "1.8.9"),
    ("1-21-11", "1.21.11"),
    ("26-3", "26.3"),
    ("26-4-1", "26.4.1"),
]

for style in STYLES:
    make_logo(style, f"{OUT}/logo_{style}.png")
    print("logo", style)

for page, title, subtitle in PAGES:
    for style in STYLES:
        make_page_banner(style, page, title, subtitle,
                         f"{OUT}/banner_{page}_{style}.png")
print("page banners done:", len(PAGES) * 3)

for ver, label in VERSIONS:
    for style in STYLES:
        make_version_banner(style, ver, label,
                            f"{OUT}/ver_{ver}_{style}.png")
print("version banners done:", len(VERSIONS) * 3)

print("ALL DONE")