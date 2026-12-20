#!/usr/bin/env python3
"""Fetch live GitHub stats for epoko77-ai and render theme-aware SVG telemetry strips.

Uses only Python 3 stdlib so GitHub Actions runs in seconds with zero external installs.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

USERNAME = os.environ.get("GITHUB_USERNAME", "epoko77-ai")
EXCLUDED = {USERNAME, f"{USERNAME}.github.io"}
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

THEMES = {
    "light": {
        "bg": "#FAF8F4",
        "border": "#E1DBD0",
        "divider": "#E1DBD0",
        "label": "#827D74",
        "value": "#151513",
        "accent": "#C44329",
        "recent": "#504D46",
    },
    "dark": {
        "bg": "#101216",
        "border": "#262B35",
        "divider": "#262B35",
        "label": "#6D7482",
        "value": "#F2EFE9",
        "accent": "#EA6B4D",
        "recent": "#A3A8B4",
    },
}


def fetch_repos() -> list[dict]:
    repos: list[dict] = []
    page = 1
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-stats",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    while True:
        url = f"https://api.github.com/users/{USERNAME}/repos?type=owner&per_page=100&page={page}"
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=20) as resp:
            batch = json.loads(resp.read().decode("utf-8"))
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return repos


def compute_metrics(repos: list[dict]) -> dict:
    own = [
        r
        for r in repos
        if not r.get("fork")
        and not r.get("private")
        and not r.get("archived")
        and r.get("name") not in EXCLUDED
    ]
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in own)
    total_forks = sum(int(r.get("forks_count", 0)) for r in own)
    tool_count = len(own)
    recent = sorted(own, key=lambda r: r.get("pushed_at") or "", reverse=True)[:3]
    recent_names = " · ".join(r["name"] for r in recent)
    if len(recent_names) > 54:
        recent_names = " · ".join(r["name"] for r in recent[:2])
    return {
        "stars": f"{total_stars:,}",
        "forks": f"{total_forks:,}",
        "tools": str(tool_count),
        "recent": recent_names,
    }


def render_svg(metrics: dict, theme_name: str) -> str:
    t = THEMES[theme_name]
    font_mono = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
    recent = escape(metrics["recent"])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="58" viewBox="0 0 1000 58" role="img" aria-label="GitHub repository stats for {escape(USERNAME)}">
  <rect x="0.5" y="0.5" width="999" height="57" rx="10" fill="{t['bg']}" stroke="{t['border']}" />
  <circle cx="24" cy="29" r="3.5" fill="{t['accent']}" />

  <text x="40" y="23" font-family="{font_mono}" font-size="9.5" font-weight="600" letter-spacing="1.2" fill="{t['label']}">TOTAL STARS</text>
  <text x="40" y="42" font-family="{font_mono}" font-size="16" font-weight="700" fill="{t['value']}">{escape(metrics['stars'])}</text>

  <line x1="185" y1="14" x2="185" y2="44" stroke="{t['divider']}" />
  <text x="207" y="23" font-family="{font_mono}" font-size="9.5" font-weight="600" letter-spacing="1.2" fill="{t['label']}">FORKS</text>
  <text x="207" y="42" font-family="{font_mono}" font-size="16" font-weight="700" fill="{t['value']}">{escape(metrics['forks'])}</text>

  <line x1="330" y1="14" x2="330" y2="44" stroke="{t['divider']}" />
  <text x="352" y="23" font-family="{font_mono}" font-size="9.5" font-weight="600" letter-spacing="1.2" fill="{t['label']}">OPEN-SOURCE TOOLS</text>
  <text x="352" y="42" font-family="{font_mono}" font-size="16" font-weight="700" fill="{t['value']}">{escape(metrics['tools'])}</text>

  <line x1="530" y1="14" x2="530" y2="44" stroke="{t['divider']}" />
  <text x="552" y="23" font-family="{font_mono}" font-size="9.5" font-weight="600" letter-spacing="1.2" fill="{t['label']}">RECENTLY ACTIVE</text>
  <text x="552" y="41" font-family="{font_mono}" font-size="12.5" font-weight="500" fill="{t['recent']}">{recent}</text>
</svg>
"""


def main() -> None:
    if len(sys.argv) == 2 and sys.argv[1] == "--from-json":
        repos = json.load(sys.stdin)
    else:
        repos = fetch_repos()
    metrics = compute_metrics(repos)
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        out = ASSETS / f"stats-{theme}.svg"
        out.write_text(render_svg(metrics, theme), encoding="utf-8")
        print(f"wrote {out.name}: {metrics}")


if __name__ == "__main__":
    main()
