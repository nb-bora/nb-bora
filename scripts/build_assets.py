#!/usr/bin/env python3
"""Génère les visuels du profil (bannière + carte de statistiques), en variantes claire et sombre.

- Aucune dépendance (bibliothèque standard uniquement), aucun service tiers : les SVG sont servis depuis ce dépôt.
- Les chiffres viennent de l'API GitHub et ne comptent que l'activité PUBLIQUE : le résultat est identique
  quel que soit le jeton utilisé (local ou GitHub Actions), donc stable et vérifiable.
Usage : python scripts/build_assets.py   (GITHUB_TOKEN facultatif : relève seulement la limite de requêtes)
"""
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

USER = "nb-bora"
OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

# Langages de programmation seulement (HTML, CSS, Dockerfile, scripts d'outillage faussent la répartition).
LANG_COLORS = {
    "Python": "#3572A5", "TypeScript": "#3178c6", "JavaScript": "#e3c94a", "Rust": "#dea584", "Go": "#00ADD8",
    "Java": "#b07219", "Vue": "#41b883", "PHP": "#7a86b8", "PLpgSQL": "#336790",
}

THEMES = {
    "dark": dict(bg1="#0a1210", bg2="#0f2a22", glow="#3ccf91", dots="#ffffff", dot_op=".07", title="#f4faf7", sub="#a9c2b8",
                 chip_bg="#ffffff", chip_op=".07", chip_line="#ffffff", chip_line_op=".14", chip_txt="#d6e7df", accent="#3ccf91",
                 card="#0f1a16", card_line="#24382f", num="#f4faf7", label="#8fa89d", track="#1d2d26"),
    "light": dict(bg1="#f7faf8", bg2="#e3efe9", glow="#0b6e4f", dots="#0b6e4f", dot_op=".10", title="#0e1f18", sub="#3f5a4e",
                  chip_bg="#0b6e4f", chip_op=".07", chip_line="#0b6e4f", chip_line_op=".25", chip_txt="#144633", accent="#0b6e4f",
                  card="#ffffff", card_line="#d3e2da", num="#0e1f18", label="#52695e", track="#e3ece7"),
}


def api(path: str):
    req = urllib.request.Request(f"https://api.github.com{path}", headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-assets"})
    if tok := os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {tok}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ------------------------------------------------------------------ bannière
def banner(t: dict) -> str:
    chips = ["Yaoundé · Cameroun", "Isolation par construction", "Écritures idempotentes", "Journaux d'audit"]
    x, chip_svg = 72, []
    for c in chips:
        w = int(len(c) * 8.1 + 34)
        chip_svg.append(
            f'<g transform="translate({x},238)"><rect width="{w}" height="34" rx="17" fill="{t["chip_bg"]}" fill-opacity="{t["chip_op"]}" '
            f'stroke="{t["chip_line"]}" stroke-opacity="{t["chip_line_op"]}"/><circle cx="17" cy="17" r="3.5" fill="{t["accent"]}"/>'
            f'<text x="30" y="22.5" font-family="{FONT}" font-size="14" fill="{t["chip_txt"]}">{esc(c)}</text></g>')
        x += w + 12
    # Motif : des « locataires » isolés (couches décalées séparées par un filet) — l'idée centrale de mon travail.
    layers = "".join(
        f'<g transform="translate({1010 + i * 34},{86 + i * 40}) skewX(-8)"><rect width="150" height="64" rx="14" fill="{t["accent"]}" '
        f'fill-opacity="{0.10 + 0.07 * i}" stroke="{t["accent"]}" stroke-opacity="{0.35 + 0.15 * i}"/>'
        f'<rect x="16" y="18" width="{70 + i * 14}" height="8" rx="4" fill="{t["title"]}" fill-opacity=".55"/>'
        f'<rect x="16" y="36" width="{44 + i * 10}" height="8" rx="4" fill="{t["title"]}" fill-opacity=".25"/></g>' for i in range(3))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="320" viewBox="0 0 1280 320" role="img" aria-label="Nanyang Brice — Full-stack engineer, secure multi-tenant systems">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg1"]}"/><stop offset="1" stop-color="{t["bg2"]}"/></linearGradient>
<radialGradient id="glow" cx="0.82" cy="0.1" r="0.6"><stop offset="0" stop-color="{t["glow"]}" stop-opacity=".30"/><stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{t["dots"]}" fill-opacity="{t["dot_op"]}"/></pattern>
<clipPath id="r"><rect width="1280" height="320" rx="20"/></clipPath>
</defs>
<g clip-path="url(#r)"><rect width="1280" height="320" fill="url(#bg)"/><rect width="1280" height="320" fill="url(#dots)"/><rect width="1280" height="320" fill="url(#glow)"/>
<rect x="0" y="0" width="6" height="320" fill="{t["accent"]}"/></g>
<text x="72" y="92" font-family="{MONO}" font-size="15" letter-spacing="3" fill="{t["accent"]}">BACKEND · SÉCURITÉ · MULTI-TENANT</text>
<text x="70" y="168" font-family="{FONT}" font-size="68" font-weight="700" letter-spacing="-1.5" fill="{t["title"]}">Nanyang Brice</text>
<text x="72" y="208" font-family="{FONT}" font-size="25" fill="{t["sub"]}">Full-stack engineer — des systèmes sûrs, pensés pour durer.</text>
{"".join(chip_svg)}
{layers}
</svg>'''


# ------------------------------------------------------------------ statistiques
def collect() -> dict:
    repos = [r for r in api(f"/users/{USER}/repos?per_page=100&type=owner") if not r["fork"]]
    langs: dict[str, int] = {}
    for r in repos:
        for k, v in api(f"/repos/{USER}/{r['name']}/languages").items():
            if k in LANG_COLORS:
                langs[k] = langs.get(k, 0) + v
    prs = api(f"/search/issues?q=author:{USER}+type:pr+is:merged+is:public&per_page=1")["total_count"]
    commits = api(f"/search/commits?q=author:{USER}+is:public&per_page=1")["total_count"]
    return dict(repos=len(repos), prs=prs, commits=commits, langs=sorted(langs.items(), key=lambda kv: -kv[1]))


def stats_card(t: dict, d: dict) -> str:
    total = sum(v for _, v in d["langs"]) or 1
    top = d["langs"][:7]
    metrics = [(str(d["repos"]), "dépôts publics"), (str(d["commits"]), "commits publics"), (str(d["prs"]), "pull requests fusionnées"), (str(len(d["langs"])), "langages")]
    cells = "".join(
        f'<g transform="translate({40 + i * 195},100)"><text font-family="{FONT}" font-size="42" font-weight="700" fill="{t["num"]}">{n}</text>'
        f'<text y="28" font-family="{FONT}" font-size="13" fill="{t["label"]}">{esc(lbl)}</text></g>' for i, (n, lbl) in enumerate(metrics))
    # Barre de répartition : segments arrondis aux extrémités uniquement (clipPath), séparés par un filet.
    bar, x, legend = [], 40.0, []
    W = 760.0
    for k, v in top:
        w = max(4.0, W * v / total)
        bar.append(f'<rect x="{x:.1f}" y="188" width="{w:.1f}" height="10" fill="{LANG_COLORS[k]}"/>')
        x += w
    lx = 40
    for k, v in top:
        pct = f"{100 * v / total:.0f} %"
        legend.append(f'<g transform="translate({lx},224)"><circle cx="5" cy="-4" r="5" fill="{LANG_COLORS[k]}"/>'
                      f'<text x="16" font-family="{FONT}" font-size="12.5" fill="{t["label"]}">{k} <tspan fill="{t["num"]}" font-weight="600">{pct}</tspan></text></g>')
        lx += int(len(k) * 7.4 + 62)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="268" viewBox="0 0 840 268" role="img" aria-label="Activité publique GitHub de {USER}">
<defs><clipPath id="bar"><rect x="40" y="188" width="{W:.0f}" height="10" rx="5"/></clipPath></defs>
<rect x="0.5" y="0.5" width="839" height="267" rx="16" fill="{t["card"]}" stroke="{t["card_line"]}"/>
<text x="40" y="38" font-family="{MONO}" font-size="12" letter-spacing="2.4" fill="{t["accent"]}">ACTIVITÉ PUBLIQUE</text>
{cells}
<text x="40" y="174" font-family="{FONT}" font-size="12" letter-spacing=".4" fill="{t["label"]}">RÉPARTITION DU CODE (octets)</text>
<rect x="40" y="188" width="{W:.0f}" height="10" rx="5" fill="{t["track"]}"/>
<g clip-path="url(#bar)">{"".join(bar)}</g>
{"".join(legend)}
<text x="40" y="254" font-family="{FONT}" font-size="11.5" fill="{t["label"]}">Activité publique uniquement : l'essentiel du travail client se trouve dans des dépôts privés. Mis à jour le {date.today().strftime("%d/%m/%Y")}.</text>
</svg>'''


def main() -> int:
    OUT.mkdir(exist_ok=True)
    data = collect()
    for name, t in THEMES.items():
        (OUT / f"banner-{name}.svg").write_text(banner(t), encoding="utf-8")
        (OUT / f"stats-{name}.svg").write_text(stats_card(t, data), encoding="utf-8")
    print(json.dumps({k: v for k, v in data.items() if k != "langs"}), [k for k, _ in data["langs"]])
    return 0


if __name__ == "__main__":
    sys.exit(main())
