#!/usr/bin/env python3
"""Render the profile banner SVGs (dark_mode.svg, light_mode.svg).

Simple static snapshot of the landing page (https://ebin-alex.github.io/):
pixel nav, the ebin.alex pixel wordmark, one tagline line and the contact
row. Run from the repo root: python3 scripts/card.py
"""
from pathlib import Path

# Pixel glyphs lifted from the landing page's pixel font (unit = 1 cell).
NAV = [
    ("about me", 43, """M6 0h1v1h-1zM25 0h1v1h-1zM6 1h1v1h-1zM25 1h1v1h-1zM1 2h3v1h-3zM6 2h4v1h-4zM13 2h3v1h-3zM18 2h1v1h-1zM22 2h1v1h-1zM24 2h3v1h-3zM32 2h2v1h-2zM35 2h2v1h-2zM39 2h3v1h-3zM4 3h1v1h-1zM6 3h1v1h-1zM10 3h1v1h-1zM12 3h1v1h-1zM16 3h1v1h-1zM18 3h1v1h-1zM22 3h1v1h-1zM25 3h1v1h-1zM32 3h1v1h-1zM34 3h1v1h-1zM36 3h1v1h-1zM38 3h1v1h-1zM42 3h1v1h-1zM1 4h4v1h-4zM6 4h1v1h-1zM10 4h1v1h-1zM12 4h1v1h-1zM16 4h1v1h-1zM18 4h1v1h-1zM22 4h1v1h-1zM25 4h1v1h-1zM32 4h1v1h-1zM34 4h1v1h-1zM36 4h1v1h-1zM38 4h5v1h-5zM0 5h1v1h-1zM4 5h1v1h-1zM6 5h1v1h-1zM10 5h1v1h-1zM12 5h1v1h-1zM16 5h1v1h-1zM18 5h1v1h-1zM22 5h1v1h-1zM25 5h1v1h-1zM32 5h1v1h-1zM34 5h1v1h-1zM36 5h1v1h-1zM38 5h1v1h-1zM0 6h1v1h-1zM4 6h1v1h-1zM6 6h1v1h-1zM10 6h1v1h-1zM12 6h1v1h-1zM16 6h1v1h-1zM18 6h1v1h-1zM22 6h1v1h-1zM25 6h1v1h-1zM32 6h1v1h-1zM34 6h1v1h-1zM36 6h1v1h-1zM38 6h1v1h-1zM42 6h1v1h-1zM1 7h4v1h-4zM6 7h4v1h-4zM13 7h3v1h-3zM19 7h4v1h-4zM25 7h2v1h-2zM32 7h1v1h-1zM34 7h1v1h-1zM36 7h1v1h-1zM39 7h3v1h-3z"""),
    ("writing", 31, """M12 0h1v1h-1zM15 0h1v1h-1zM18 0h1v1h-1zM15 1h1v1h-1zM0 2h1v1h-1zM4 2h1v1h-1zM6 2h1v1h-1zM8 2h2v1h-2zM12 2h1v1h-1zM14 2h3v1h-3zM18 2h1v1h-1zM20 2h4v1h-4zM27 2h3v1h-3zM0 3h1v1h-1zM4 3h1v1h-1zM6 3h2v1h-2zM10 3h1v1h-1zM12 3h1v1h-1zM15 3h1v1h-1zM18 3h1v1h-1zM20 3h1v1h-1zM24 3h1v1h-1zM26 3h1v1h-1zM30 3h1v1h-1zM0 4h1v1h-1zM4 4h1v1h-1zM6 4h1v1h-1zM12 4h1v1h-1zM15 4h1v1h-1zM18 4h1v1h-1zM20 4h1v1h-1zM24 4h1v1h-1zM26 4h1v1h-1zM30 4h1v1h-1zM0 5h1v1h-1zM2 5h1v1h-1zM4 5h1v1h-1zM6 5h1v1h-1zM12 5h1v1h-1zM15 5h1v1h-1zM18 5h1v1h-1zM20 5h1v1h-1zM24 5h1v1h-1zM27 5h4v1h-4zM0 6h1v1h-1zM2 6h1v1h-1zM4 6h1v1h-1zM6 6h1v1h-1zM12 6h1v1h-1zM15 6h1v1h-1zM18 6h1v1h-1zM20 6h1v1h-1zM24 6h1v1h-1zM30 6h1v1h-1zM1 7h1v1h-1zM3 7h1v1h-1zM6 7h1v1h-1zM12 7h1v1h-1zM15 7h2v1h-2zM18 7h1v1h-1zM20 7h1v1h-1zM24 7h1v1h-1zM30 7h1v1h-1zM27 8h3v1h-3z"""),
    ("github", 29, """M6 0h1v1h-1zM9 0h1v1h-1zM12 0h1v1h-1zM24 0h1v1h-1zM9 1h1v1h-1zM12 1h1v1h-1zM24 1h1v1h-1zM1 2h3v1h-3zM6 2h1v1h-1zM8 2h3v1h-3zM12 2h4v1h-4zM18 2h1v1h-1zM22 2h1v1h-1zM24 2h4v1h-4zM0 3h1v1h-1zM4 3h1v1h-1zM6 3h1v1h-1zM9 3h1v1h-1zM12 3h1v1h-1zM16 3h1v1h-1zM18 3h1v1h-1zM22 3h1v1h-1zM24 3h1v1h-1zM28 3h1v1h-1zM0 4h1v1h-1zM4 4h1v1h-1zM6 4h1v1h-1zM9 4h1v1h-1zM12 4h1v1h-1zM16 4h1v1h-1zM18 4h1v1h-1zM22 4h1v1h-1zM24 4h1v1h-1zM28 4h1v1h-1zM1 5h4v1h-4zM6 5h1v1h-1zM9 5h1v1h-1zM12 5h1v1h-1zM16 5h1v1h-1zM18 5h1v1h-1zM22 5h1v1h-1zM24 5h1v1h-1zM28 5h1v1h-1zM4 6h1v1h-1zM6 6h1v1h-1zM9 6h1v1h-1zM12 6h1v1h-1zM16 6h1v1h-1zM18 6h1v1h-1zM22 6h1v1h-1zM24 6h1v1h-1zM28 6h1v1h-1zM4 7h1v1h-1zM6 7h1v1h-1zM9 7h2v1h-2zM12 7h1v1h-1zM16 7h1v1h-1zM19 7h4v1h-4zM24 7h4v1h-4zM1 8h3v1h-3z"""),
]
WORDMARK = """M28 0h4v4h-4zM56 0h4v4h-4zM140 0h4v4h-4zM28 4h4v4h-4zM140 4h4v4h-4zM4 8h12v4h-12zM28 8h16v4h-16zM56 8h4v4h-4zM68 8h16v4h-16zM116 8h12v4h-12zM140 8h4v4h-4zM156 8h12v4h-12zM180 8h4v4h-4zM196 8h4v4h-4zM0 12h4v4h-4zM16 12h4v4h-4zM28 12h4v4h-4zM44 12h4v4h-4zM56 12h4v4h-4zM68 12h4v4h-4zM84 12h4v4h-4zM128 12h4v4h-4zM140 12h4v4h-4zM152 12h4v4h-4zM168 12h4v4h-4zM180 12h4v4h-4zM196 12h4v4h-4zM0 16h20v4h-20zM28 16h4v4h-4zM44 16h4v4h-4zM56 16h4v4h-4zM68 16h4v4h-4zM84 16h4v4h-4zM116 16h16v4h-16zM140 16h4v4h-4zM152 16h20v4h-20zM184 16h4v4h-4zM192 16h4v4h-4zM0 20h4v4h-4zM28 20h4v4h-4zM44 20h4v4h-4zM56 20h4v4h-4zM68 20h4v4h-4zM84 20h4v4h-4zM112 20h4v4h-4zM128 20h4v4h-4zM140 20h4v4h-4zM152 20h4v4h-4zM188 20h4v4h-4zM0 24h4v4h-4zM16 24h4v4h-4zM28 24h4v4h-4zM44 24h4v4h-4zM56 24h4v4h-4zM68 24h4v4h-4zM84 24h4v4h-4zM96 24h8v4h-8zM112 24h4v4h-4zM128 24h4v4h-4zM140 24h4v4h-4zM152 24h4v4h-4zM168 24h4v4h-4zM184 24h4v4h-4zM192 24h4v4h-4zM4 28h12v4h-12zM28 28h16v4h-16zM56 28h4v4h-4zM68 28h4v4h-4zM84 28h4v4h-4zM96 28h8v4h-8zM116 28h16v4h-16zM140 28h4v4h-4zM156 28h12v4h-12zM180 28h4v4h-4zM196 28h4v4h-4z"""

W, H = 1000, 420
NAV_SCALE = 2.4
NAV_GAP = 24
WM_W = 720
WM_SCALE = WM_W / 232

THEMES = {
    "dark_mode.svg": {
        "bg": "#040806",
        "border": "rgba(61,220,132,0.16)",
        "glow": "rgba(61,220,132,0.32)",
        "nav": "#3f8a6a",
        "led": "#3ddc84",
        "text": "#8fb5a1",
        "hint": "#4f8770",
        "sep": "#3f6656",
    },
    "light_mode.svg": {
        "bg": "#edf1e8",
        "border": "rgba(19,122,72,0.20)",
        "glow": None,
        "nav": "#4a7360",
        "led": "#137a48",
        "text": "#2f4639",
        "hint": "#4f7160",
        "sep": "#8ba596",
    },
}

FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, Liberation Mono, monospace"


def render(t):
    # centered pixel nav row
    total = sum(w for _, w, _ in NAV) + NAV_GAP * (len(NAV) - 1)
    x = (W - total * NAV_SCALE) / 2
    nav_y = 42
    nav = []
    for label, gw, d in NAV:
        nav.append(f'<g transform="translate({x:.2f} {nav_y}) scale({NAV_SCALE})">'
                   f'<path d="{d}" fill="{t["nav"]}"/></g>')
        x += (gw + NAV_GAP) * NAV_SCALE

    wm_x = (W - WM_W) / 2
    wm_y = 128
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
        '<title>ebin.alex — Ebin Alex, DevOps engineer</title>',
        '<defs>',
        f'<radialGradient id="bg" cx="50%" cy="42%" r="62%">'
        f'<stop offset="0" stop-color="{t["led"]}" stop-opacity="0.07"/>'
        f'<stop offset="1" stop-color="{t["led"]}" stop-opacity="0"/></radialGradient>',
    ]
    if t["glow"]:
        parts.append('<filter id="glow" x="-10%" y="-30%" width="120%" height="160%">'
                     '<feGaussianBlur stdDeviation="7"/></filter>')
    parts.append('</defs>')
    parts.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.5"/>')
    parts.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="url(#bg)"/>')
    # nav
    parts.append(f'<g aria-hidden="true">{"".join(nav)}</g>')
    # wordmark (soft glow behind, crisp blocks on top)
    if t["glow"]:
        parts.append(f'<path transform="translate({wm_x} {wm_y}) scale({WM_SCALE:.4f})" d="{WORDMARK}" '
                     f'fill="{t["led"]}" opacity="0.55" filter="url(#glow)"/>')
    parts.append(f'<path transform="translate({wm_x} {wm_y}) scale({WM_SCALE:.4f})" d="{WORDMARK}" fill="{t["led"]}"/>')
    # tagline
    tag = "devops engineer in kochi · 2,000+ servers, one led each"
    parts.append(f'<text x="{W/2}" y="300" text-anchor="middle" font-size="15" letter-spacing="0.4" fill="{t["text"]}">{tag}</text>')
    # contact row, like the landing page footer
    parts.append(
        f'<text x="{W/2}" y="366" text-anchor="middle" font-size="13.5" fill="{t["hint"]}">'
        f'ebin.dev.mail@gmail.com'
        f'<tspan fill="{t["sep"]}">  ·  </tspan>'
        f'linkedin'
        f'<tspan fill="{t["sep"]}">  ·  </tspan>'
        f'ebin-alex.github.io'
        f'</text>'
    )
    parts.append('</svg>')
    return "\n".join(parts) + "\n"


for name, theme in THEMES.items():
    Path(name).write_text(render(theme))
    print("wrote", name)
