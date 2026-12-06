#!/usr/bin/env python3
"""Render self-hosted GitHub stats cards as SVGs (no third-party vercel apps).

Outputs: dist/stats.svg, dist/languages.svg
Runs in CI with GITHUB_TOKEN; locally falls back to `gh auth token`.
"""
import json, os, sys, urllib.request

TOKEN = os.environ.get("GITHUB_TOKEN") or os.popen("gh auth token").read().strip()
USER = "ebin-alex"

def api(path):
    req = urllib.request.Request(f"https://api.github.com{path}",
                                 headers={"Authorization": f"Bearer {TOKEN}",
                                          "User-Agent": "stats-gen", "Accept": "application/vnd.github+json"})
    return json.load(urllib.request.urlopen(req))

user = api(f"/users/{USER}")
repos = api(f"/users/{USER}/repos?per_page=100")
own = [r for r in repos if not r["fork"]]

stars = sum(r["stargazers_count"] for r in own)
forks = sum(r["forks_count"] for r in own)
followers = user["followers"]
repo_count = len(own)

langs = {}
IGNORE = {"GooglePhotosUnlimitedStation", "ebin-alex", "The-Elites-IGC"}  # config dumps / profile, not code
for r in own:
    if r["name"] in IGNORE:
        continue
    try:
        for lang, b in api(f"/repos/{USER}/{r['name']}/languages").items():
            langs[lang] = langs.get(lang, 0) + b
    except Exception:
        pass
top = sorted(langs.items(), key=lambda x: -x[1])[:7]
total_bytes = sum(b for _, b in top) or 1

# ---------- svg helpers ----------
DARK, FG, MUTED, GREEN, BLUE = "#0d1117", "#e6edf3", "#8b949e", "#39d353", "#58a6ff"
PALETTE = [GREEN, "#58a6ff", "#a371f7", "#f0883e", "#f778ba", "#79c0ff", "#d29922"]
W, H = 495, 195

def card_open(title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'font-family="Segoe UI, Ubuntu, Sans-serif">'
            f'<rect width="{W}" height="{H}" rx="12" fill="{DARK}" stroke="#30363d"/>'
            f'<text x="30" y="42" fill="{FG}" font-size="17" font-weight="600">{title}</text>')

def stat_row(x, y, icon, label, value, color):
    return (f'<text x="{x}" y="{y}" font-size="14" fill="{MUTED}">{icon} {label}</text>'
            f'<text x="{x}" y="{y+26}" font-size="24" font-weight="700" fill="{color}">{value}</text>')

# card 1: fleet stats
c1 = [card_open(f"⭐ Ebin Alex · {repo_count} public repos")]
c1.append(f'<line x1="30" y1="56" x2="{W-30}" y2="56" stroke="#21262d"/>')
c1.append(stat_row(30, 100, "⭐", "Total stars earned", stars, "#f7c948"))
c1.append(stat_row(265, 100, "🍴", "Total forks", forks, BLUE))
c1.append(stat_row(30, 165, "📦", "Public repositories", repo_count, GREEN))
c1.append(stat_row(265, 165, "👥", "Followers", followers, "#a371f7"))
c1.append(f'<text x="{W-30}" y="178" text-anchor="end" font-size="11" fill="{MUTED}">updated by CI · snake.yml</text>')
c1.append("</svg>")
open("dist/stats.svg", "w").write("".join(c1))

# card 2: languages
c2 = [card_open("💻 Languages across my repos")]
c2.append(f'<line x1="30" y1="56" x2="{W-30}" y2="56" stroke="#21262d"/>')
bar_w, x0, ybar = W - 60, 30, 88
c2.append(f'<clipPath id="r"><rect x="{x0}" y="{ybar}" width="{bar_w}" height="10" rx="5"/></clipPath>')
c2.append(f'<rect x="{x0}" y="{ybar}" width="{bar_w}" height="10" rx="5" fill="#161b22"/>')
seg, xoff = [], x0
for i, (lang, b) in enumerate(top):
    w = bar_w * b / total_bytes
    seg.append(f'<rect x="{xoff:.1f}" y="{ybar}" width="{w+0.5:.1f}" height="10" fill="{PALETTE[i]}" clip-path="url(#r)"/>')
    xoff += w
c2.append("".join(seg))
ly = 122
for i, (lang, b) in enumerate(top):
    pct = 100 * b / total_bytes
    col = 0 if i < 4 else 1
    x, yy = (30 + col * 235, ly + (i % 4) * 17)
    dot = f'<circle cx="{x+5}" cy="{yy-4}" r="4.5" fill="{PALETTE[i]}"/>'
    c2.append(f'{dot}<text x="{x+16}" y="{yy}" font-size="12.5" fill="{FG}">{lang}</text>'
              f'<text x="{x+16+115}" y="{yy}" font-size="12.5" fill="{MUTED}">{pct:.1f}%</text>')
c2.append("</svg>")
open("dist/languages.svg", "w").write("".join(c2))

print(f"stats: stars={stars} forks={forks} repos={repo_count} followers={followers}")
print("languages: " + ", ".join(f"{l} {100*b/total_bytes:.1f}%" for l, b in top))
