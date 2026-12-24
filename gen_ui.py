#!/usr/bin/env python3
"""Generate SVG UI assets for SyrexLauncher - 3 styles, all pages."""
import os

OUT = "/workspace/chats/934cc2e39b248958f492fb7d/assets/dist"

STYLES = {
    "s1": {  # green glass (current syrex)
        "name": "syrex green",
        "acc": "#3ff28c",
        "acc_deep": "#14c565",
        "bg": "#05080a",
        "panel": "#0b1210",
        "txt": "#e9f6ee",
    },
    "s2": {  # blue ice
        "name": "frost blue",
        "acc": "#5bc8ff",
        "acc_deep": "#2a9ed6",
        "bg": "#04070a",
        "panel": "#0a1018",
        "txt": "#eef6ff",
    },
    "s3": {  # purple void
        "name": "void purple",
        "acc": "#b366ff",
        "acc_deep": "#8a4be2",
        "bg": "#0a040c",
        "panel": "#120a14",
        "txt": "#f6eeff",
    },
}

PAGES = ["home", "instances", "mods", "servers", "wardrobe", "news", "settings"]


def hexagon(s, acc):
    return (
        f'<path d="M24 3 43 14v16 24 45 5 34v-8 16 20v-6L24 3" '
        f'fill="none" stroke="{acc}" stroke-width="3"/>'
    )


def logo_svg(style, size=96):
    acc = style["acc"]
    deep = style["acc_deep"]
    txt = style["txt"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}"
 width="{size}" height="{size}">
  <defs>
    <linearGradient id="g{style['name'].split()[0]}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{acc}"/>
      <stop offset="100%" stop-color="{deep}"/>
    </linearGradient>
    <filter id="g{style['name'].split()[0]}glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="6" result="blur"/>
      <feComposite in="SourceGraphic" in2="blur" operator="over"/>
    </filter>
  </defs>
  <rect width="{size}" height="{size}" rx="14" fill="{style['bg']}"/>
  <g filter="url(#g{style['name'].split()[0]}glow)">
    {hexagon(size, acc)}
    <text x="{size/2}" y="{size/2 + 4}" font-size="{size*0.42}" font-weight="800"
      text-anchor="middle" fill="url(#g{style['name'].split()[0]})" font-family="Arial">S</text>
  </g>
</svg>'''


def banner_svg(style, page, w=1200, h=340):
    acc = style["acc"]
    deep = style["acc_deep"]
    bg = style["bg"]
    panel = style["panel"]
    labels = {
        "home": "PLAY",
        "instances": "INSTANCES",
        "mods": "MODS",
        "servers": "SERVERS",
        "wardrobe": "WARDROBE",
        "news": "NEWS",
        "settings": "SETTINGS",
    }
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"
 width="{w}" height="{h}">
  <defs>
    <linearGradient id="g{page}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{bg}"/>
      <stop offset="100%" stop-color="{panel}"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#g{page})"/>
  <circle cx="{w*0.82}" cy="{h*0.28}" r="{h*0.55}" fill="{acc}" opacity="0.08"/>
  <circle cx="{w*0.18}" cy="{h*0.72}" r="{h*0.4}" fill="{deep}" opacity="0.06"/>
  <path d="M{w*0.5} {h*0.55} L{w*0.62} {h*0.62} L{w*0.5} {h*0.69}" fill="none"
    stroke="{acc}" stroke-width="3" stroke-linecap="round"/>
  <text x="{w*0.08}" y="{h*0.62}" font-size="{h*0.42}" font-weight="800"
    fill="{style['txt']}" font-family="Arial">{labels[page]}</text>
  <text x="{w*0.08}" y="{h*0.82}" font-size="{h*0.09}" font-weight="600"
    fill="#a3b8a9" font-family="Arial">SyrexLauncher v5.3.8  &bull;  {style['name'].title()}</text>
</svg>'''


def version_banner_svg(style, ver, tag, w=300, h=120):
    acc = style["acc"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"
 width="{w}" height="{h}">
  <rect width="{w}" height="{h}" rx="12" fill="{style['panel']}"
    stroke="{style['acc']}" stroke-width="1" opacity="0.5"/>
  <text x="16" y="{h*0.42}" font-family="Silkscreen, monospace" font-size="11"
    font-weight="700" fill="{style['txt']}" letter-spacing="2">{ver.upper()}</text>
  <text x="16" y="{h*0.72}" font-family="Arial" font-size="15" font-weight="800"
    fill="{acc}">{tag}</text>
</svg>'''


os.makedirs(OUT, exist_ok=True)

# logos
for sid, st in STYLES.items():
    with open(f"{OUT}/logo_{sid}.svg", "w") as f:
        f.write(logo_svg(st, 96))

# page banners
for sid, st in STYLES.items():
    for page in PAGES:
        with open(f"{OUT}/banner_{page}_{sid}.svg", "w") as f:
            f.write(banner_svg(st, page))

# version banners
for sid, st in STYLES.items():
    for ver, tag in [("1.8.9", "Java 8"), ("1.21.11", "Fabric Java 21"),
                     ("26.3", "Fabric Java 25"), ("26.4.1", "Fabric Java 25 latest")]:
        with open(f"{OUT}/ver_{ver.replace('.', '-')}_{sid}.svg", "w") as f:
            f.write(version_banner_svg(st, ver, tag))

print("generated")
print("logos:", [f"logo_{s}.svg" for s in STYLES])
print("banners:", len(PAGES) * len(STYLES))
print("version banners:", 4 * len(STYLES))