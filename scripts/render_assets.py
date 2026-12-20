#!/usr/bin/env python3
"""Render editorial 2x Retina PNG assets (Dark + Light, KO + EN) for epoko77-ai GitHub profile."""

from __future__ import annotations

import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONTS_DIR = Path.home() / "Library" / "Fonts"
CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def font_face_css() -> str:
    pairs = [
        ("Pretendard", 400, "Pretendard-Regular.otf", "opentype"),
        ("Pretendard", 500, "Pretendard-Medium.otf", "opentype"),
        ("Pretendard", 600, "Pretendard-SemiBold.otf", "opentype"),
        ("Pretendard", 700, "Pretendard-Bold.otf", "opentype"),
        ("Pretendard", 800, "Pretendard-ExtraBold.otf", "opentype"),
        ("NotoSerifKR", 600, "DD5-NotoSerifKR-SemiBold.ttf", "truetype"),
        ("NotoSerifKR", 700, "DD5-NotoSerifKR-Bold.ttf", "truetype"),
        ("Newsreader", 500, "DD5-Newsreader-Medium.ttf", "truetype"),
        ("Newsreader", 600, "DD5-Newsreader-SemiBold.ttf", "truetype"),
        ("Geist", 400, "DD5-Geist-Regular.ttf", "truetype"),
        ("Geist", 500, "DD5-Geist-Medium.ttf", "truetype"),
        ("Geist", 600, "DD5-Geist-SemiBold.ttf", "truetype"),
        ("Geist", 700, "DD5-Geist-Bold.ttf", "truetype"),
        ("GeistMono", 400, "DD5-GeistMono-Regular.ttf", "truetype"),
        ("GeistMono", 500, "DD5-GeistMono-Medium.ttf", "truetype"),
        ("GeistMono", 600, "DD5-GeistMono-SemiBold.ttf", "truetype"),
    ]
    blocks = []
    for family, weight, filename, fmt in pairs:
        path = FONTS_DIR / filename
        if path.exists():
            blocks.append(
                f"""@font-face {{
  font-family: '{family}';
  font-weight: {weight};
  font-style: normal;
  src: url('{path.as_uri()}') format('{fmt}');
}}"""
            )
    return "\n".join(blocks)


THEMES = {
    "light": {
        "bg": "#FAF8F4",
        "surface": "#F1EDE4",
        "surface2": "#FFFFFF",
        "border": "#E1DBD0",
        "border_strong": "#C7BFB2",
        "ink": "#151513",
        "ink2": "#504D46",
        "ink3": "#827D74",
        "accent": "#C44329",
        "accent_soft": "rgba(196, 67, 41, 0.10)",
        "accent_border": "rgba(196, 67, 41, 0.28)",
        "navy": "#1C4066",
        "navy_soft": "rgba(28, 64, 102, 0.09)",
        "green": "#1A6B4A",
        "green_soft": "rgba(26, 107, 74, 0.10)",
        "green_border": "rgba(26, 107, 74, 0.26)",
        "grid": "rgba(21, 21, 19, 0.045)",
        "swatch_dark_bg": "#15181E",
        "swatch_dark_ink": "#F2EFE9",
        "bar_muted": "#DDD7CC",
    },
    "dark": {
        "bg": "#101216",
        "surface": "#161920",
        "surface2": "#1C2029",
        "border": "#262B35",
        "border_strong": "#384050",
        "ink": "#F2EFE9",
        "ink2": "#A3A8B4",
        "ink3": "#6D7482",
        "accent": "#EA6B4D",
        "accent_soft": "rgba(234, 107, 77, 0.14)",
        "accent_border": "rgba(234, 107, 77, 0.34)",
        "navy": "#7AAEEB",
        "navy_soft": "rgba(122, 174, 235, 0.13)",
        "green": "#58C692",
        "green_soft": "rgba(88, 198, 146, 0.13)",
        "green_border": "rgba(88, 198, 146, 0.32)",
        "grid": "rgba(242, 239, 233, 0.035)",
        "swatch_dark_bg": "#0B0D10",
        "swatch_dark_ink": "#F2EFE9",
        "bar_muted": "#232833",
    },
}


def base_page(width: int, height: int, theme_name: str, body_html: str, extra_css: str = "") -> str:
    t = THEMES[theme_name]
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8" />
<style>
{font_face_css()}
:root {{
  --bg: {t['bg']};
  --surface: {t['surface']};
  --surface2: {t['surface2']};
  --border: {t['border']};
  --border-strong: {t['border_strong']};
  --ink: {t['ink']};
  --ink2: {t['ink2']};
  --ink3: {t['ink3']};
  --accent: {t['accent']};
  --accent-soft: {t['accent_soft']};
  --accent-border: {t['accent_border']};
  --navy: {t['navy']};
  --navy-soft: {t['navy_soft']};
  --green: {t['green']};
  --green-soft: {t['green_soft']};
  --green-border: {t['green_border']};
  --grid: {t['grid']};
  --swatch-dark-bg: {t['swatch_dark_bg']};
  --swatch-dark-ink: {t['swatch_dark_ink']};
  --bar-muted: {t['bar_muted']};
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: {width}px;
  height: {height}px;
  background: transparent;
  overflow: hidden;
  -webkit-font-smoothing: antialiased;
  font-family: 'Geist', 'Pretendard', -apple-system, BlinkMacSystemFont, sans-serif;
  color: var(--ink);
  word-break: keep-all;
}}
.frame {{
  position: relative;
  width: {width}px;
  height: {height}px;
  background: var(--bg);
  border: 1px solid var(--border);
  border-radius: 12px;
  overflow: hidden;
}}
.frame::before {{
  content: "";
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(to right, var(--grid) 1px, transparent 1px),
    linear-gradient(to bottom, var(--grid) 1px, transparent 1px);
  background-size: 36px 36px;
  pointer-events: none;
}}
.mono {{
  font-family: 'GeistMono', 'Pretendard', ui-monospace, SFMono-Regular, Menlo, monospace;
}}
.serif {{
  font-family: 'Newsreader', 'NotoSerifKR', Georgia, serif;
}}
{extra_css}
</style>
</head>
<body>
{body_html}
</body>
</html>"""


def render_hero(lang: str, theme: str) -> str:
    if lang == "ko":
        eyebrow = "SEUNGHYUN LEE · 이승현"
        headline_1 = "AI 시대의 실무 마찰을"
        headline_2 = "작고 단단한 오픈소스로 풉니다."
        sub = "한글 글쓰기 · 발표·웹 디자인 · AI 코딩 에이전트 · 공공 기록과 AI 주권"
        tracks = [
            ("01", "AI CRAFT", "한글 윤문 · 122 디자인 팩"),
            ("02", "AGENT OPS", "토큰·캐시·하네스·라우팅 7종"),
            ("03", "PUBLIC TECH", "국회 MCP · 소버린 AI · PDF"),
        ]
        meta_right = "LOCAL-FIRST · ZERO BLOAT · OPEN SOURCE"
        headline_size = "33px"
    else:
        eyebrow = "SEUNGHYUN LEE · EPOKO77-AI"
        headline_1 = "Solving everyday AI friction"
        headline_2 = "with small, local-first tools."
        sub = "Korean writing · Presentation & web systems · AI coding agents · Civic data & AI sovereignty"
        tracks = [
            ("01", "AI CRAFT", "Korean humanizer · 122 design packs"),
            ("02", "AGENT OPS", "7 tools for cost, cache & routing"),
            ("03", "PUBLIC TECH", "Assembly MCP · Sovereign AI · PDF"),
        ]
        meta_right = "LOCAL-FIRST · ZERO BLOAT · OPEN SOURCE"
        headline_size = "35px"

    track_rows = "".join(
        f"""
        <div class="track-row">
          <span class="track-num mono">{num}</span>
          <div class="track-body">
            <div class="track-title mono">{title}</div>
            <div class="track-desc">{desc}</div>
          </div>
        </div>
        """
        for num, title, desc in tracks
    )

    extra_css = f"""
.hero {{
  position: relative;
  z-index: 1;
  height: 100%;
  padding: 24px 32px 26px 32px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.top-bar {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 14px;
  border-bottom: 1px solid var(--border);
  font-size: 11px;
  letter-spacing: 0.08em;
  color: var(--ink3);
}}
.top-left {{
  display: flex;
  align-items: center;
  gap: 8px;
  color: var(--ink2);
  font-weight: 500;
}}
.dot {{
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--accent);
  display: inline-block;
}}
.main-split {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 28px;
  flex: 1;
  padding-top: 16px;
}}
.left {{
  flex: 1;
  min-width: 0;
}}
.eyebrow {{
  font-size: 11.5px;
  letter-spacing: 0.10em;
  color: var(--accent);
  font-weight: 600;
  margin-bottom: 12px;
}}
.headline {{
  font-size: {headline_size};
  line-height: 1.24;
  font-weight: 700;
  letter-spacing: -0.03em;
  color: var(--ink);
}}
.headline .em {{
  font-family: 'Newsreader', 'NotoSerifKR', serif;
  font-weight: 700;
}}
.sub {{
  margin-top: 14px;
  font-size: 13.5px;
  line-height: 1.5;
  color: var(--ink2);
  letter-spacing: -0.01em;
}}
.ledger {{
  width: 322px;
  flex-shrink: 0;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 12px 16px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}}
.track-row {{
  display: flex;
  align-items: flex-start;
  gap: 12px;
  padding-bottom: 9px;
  border-bottom: 1px solid var(--border);
}}
.track-row:last-child {{
  padding-bottom: 0;
  border-bottom: none;
}}
.track-num {{
  font-size: 11px;
  font-weight: 600;
  color: var(--accent);
  padding-top: 2px;
  letter-spacing: 0.04em;
}}
.track-title {{
  font-size: 11px;
  font-weight: 600;
  letter-spacing: 0.08em;
  color: var(--ink);
  margin-bottom: 2px;
}}
.track-desc {{
  font-size: 12px;
  color: var(--ink2);
  line-height: 1.35;
}}
"""
    html = f"""
<div class="frame">
  <div class="hero">
    <div class="top-bar mono">
      <div class="top-left"><span class="dot"></span>EPOKO77-AI / WORKBENCH</div>
      <div>{meta_right}</div>
    </div>
    <div class="main-split">
      <div class="left">
        <div class="eyebrow mono">{eyebrow}</div>
        <div class="headline">
          <div>{headline_1}</div>
          <div class="em">{headline_2}</div>
        </div>
        <div class="sub">{sub}</div>
      </div>
      <div class="ledger">
        {track_rows}
      </div>
    </div>
  </div>
</div>
"""
    return base_page(1000, 300, theme, html, extra_css)


CARD_SHARED_CSS = """
.card {
  position: relative;
  z-index: 1;
  height: 100%;
  padding: 20px 22px 18px 22px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.card-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}
.kicker {
  font-size: 10.5px;
  font-weight: 600;
  letter-spacing: 0.09em;
  color: var(--accent);
}
.pill {
  font-size: 10px;
  font-weight: 500;
  letter-spacing: 0.04em;
  color: var(--ink2);
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 999px;
  padding: 3px 9px;
}
.card-title-row {
  display: flex;
  align-items: baseline;
  gap: 8px;
  margin-bottom: 4px;
}
.card-title {
  font-size: 20px;
  font-weight: 700;
  letter-spacing: -0.025em;
  color: var(--ink);
}
.card-sub {
  font-size: 12.5px;
  color: var(--ink2);
  line-height: 1.4;
}
.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 10px;
  border-top: 1px solid var(--border);
  font-size: 10.5px;
  color: var(--ink3);
}
.card-footer strong {
  color: var(--ink2);
  font-weight: 500;
}
"""


def render_card_writing(lang: str, theme: str) -> str:
    if lang == "ko":
        kicker = "01 / AI CRAFT · WRITING"
        pill = "imnotai.kr ↗"
        title = "im-not-ai"
        sub = "사실과 수치는 그대로 두고, 한글 글의 AI 티만 걷어내는 윤문 스킬"
        before_lbl = "BEFORE"
        before_pre = "기술과 제도는 "
        before_bad = "혁신의 두 바퀴다"
        before_post = "."
        after_lbl = "AFTER"
        after_txt = "기술과 제도가 함께 가야 한다."
        foot_l = "10대 카테고리 · 86 패턴 · 어휘 레이어"
        foot_r = "CLI + 웹앱"
    else:
        kicker = "01 / AI CRAFT · WRITING"
        pill = "imnotai.kr ↗"
        title = "im-not-ai"
        sub = "Korean AI-text humanizer removing translationese & AI tells without altering facts"
        before_lbl = "BEFORE"
        before_pre = "기술과 제도는 "
        before_bad = "혁신의 두 바퀴다"
        before_post = "."
        after_lbl = "AFTER"
        after_txt = "기술과 제도가 함께 가야 한다."
        foot_l = "10 Categories · 86 Patterns · Lexicon"
        foot_r = "CLI + Web"

    extra = CARD_SHARED_CSS + """
.diff-box {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 9px;
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  gap: 9px;
  margin: 12px 0;
}
.diff-row {
  display: flex;
  align-items: center;
  gap: 10px;
}
.tag {
  font-size: 9.5px;
  font-weight: 600;
  letter-spacing: 0.07em;
  padding: 3px 7px;
  border-radius: 5px;
  width: 58px;
  text-align: center;
  flex-shrink: 0;
}
.tag-bad {
  background: var(--accent-soft);
  color: var(--accent);
  border: 1px solid var(--accent-border);
}
.tag-good {
  background: var(--green-soft);
  color: var(--green);
  border: 1px solid var(--green-border);
}
.diff-text {
  font-size: 13.5px;
  line-height: 1.4;
  color: var(--ink);
}
.diff-text.muted {
  color: var(--ink2);
}
.strike {
  background: var(--accent-soft);
  color: var(--accent);
  text-decoration: line-through;
  padding: 1px 4px;
  border-radius: 3px;
}
.divider-thin {
  height: 1px;
  background: var(--border);
}
"""
    html = f"""
<div class="frame">
  <div class="card">
    <div>
      <div class="card-top">
        <span class="kicker mono">{kicker}</span>
        <span class="pill mono">{pill}</span>
      </div>
      <div class="card-title-row">
        <span class="card-title">{title}</span>
      </div>
      <div class="card-sub">{sub}</div>
    </div>

    <div class="diff-box">
      <div class="diff-row">
        <span class="tag tag-bad mono">{before_lbl}</span>
        <span class="diff-text muted">{before_pre}<span class="strike">{before_bad}</span>{before_post}</span>
      </div>
      <div class="divider-thin"></div>
      <div class="diff-row">
        <span class="tag tag-good mono">{after_lbl}</span>
        <span class="diff-text"><strong>{after_txt}</strong></span>
      </div>
    </div>

    <div class="card-footer">
      <span>{foot_l}</span>
      <strong class="mono">{foot_r}</strong>
    </div>
  </div>
</div>
"""
    return base_page(520, 300, theme, html, extra)


def render_card_design(lang: str, theme: str) -> str:
    if lang == "ko":
        kicker = "01 / AI CRAFT · DESIGN"
        pill = "122 PACKS ↗"
        title = "design-diversity"
        sub = "AI가 만든 발표와 웹이 다 비슷해 보이는 문제를 푸는 122종 디자인 팩"
        foot_l = "HTML 발표 32 · 네이티브 PPT 60 · 웹 30"
        foot_r = "design-pick"
    else:
        kicker = "01 / AI CRAFT · DESIGN"
        pill = "122 PACKS ↗"
        title = "design-diversity"
        sub = "122 distinct visual design packs breaking cookie-cutter AI slides & sites"
        foot_l = "32 HTML Decks · 60 Native PPTX · 30 Web"
        foot_r = "design-pick"

    extra = CARD_SHARED_CSS + """
.swatches {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 8px;
  margin: 12px 0;
}
.sw {
  height: 102px;
  border-radius: 8px;
  border: 1px solid var(--border);
  padding: 9px 9px 8px 9px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  overflow: hidden;
}
.sw-1 { background: #F5F1E8; color: #191816; border-color: #DCD4C4; }
.sw-2 { background: #14171F; color: #F2EFE9; border-color: #2A3140; }
.sw-3 { background: #FBF9F6; color: #151513; border-color: #E2DBD0; }
.sw-4 { background: #162B45; color: #EAF1FA; border-color: #274469; }

.sw-label {
  font-size: 8.5px;
  letter-spacing: 0.08em;
  opacity: 0.72;
}
.sw-swiss-bars {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 4px;
  margin-top: 6px;
}
.sw-swiss-bars span {
  height: 16px;
  border-radius: 2px;
  background: #C44329;
}
.sw-swiss-bars span.b { background: #191816; }
.sw-swiss-bars span.c { background: #D7CFC0; grid-column: span 2; height: 10px; }

.sw-motion-lines {
  display: flex;
  flex-direction: column;
  gap: 5px;
  margin-top: 6px;
}
.sw-motion-lines span {
  height: 6px;
  border-radius: 99px;
  background: rgba(242,239,233,0.22);
}
.sw-motion-lines span.a { width: 88%; background: #EA6B4D; }
.sw-motion-lines span.b { width: 64%; background: #7AAEEB; }
.sw-motion-lines span.c { width: 76%; }

.sw-ink-title {
  font-family: 'NotoSerifKR', serif;
  font-size: 16px;
  font-weight: 700;
  line-height: 1.15;
  margin-top: 4px;
  color: #191816;
}
.sw-ink-rule {
  width: 28px;
  height: 2px;
  background: #C44329;
  margin-top: 5px;
}

.sw-bp-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 4px;
  margin-top: 8px;
}
.sw-bp-grid span {
  height: 18px;
  border: 1px solid rgba(234,241,250,0.28);
  border-radius: 2px;
}
.sw-bp-grid span.fill {
  background: rgba(122,174,235,0.35);
}
.sw-foot {
  font-size: 9px;
  font-weight: 600;
  letter-spacing: 0.03em;
}
"""
    html = f"""
<div class="frame">
  <div class="card">
    <div>
      <div class="card-top">
        <span class="kicker mono">{kicker}</span>
        <span class="pill mono">{pill}</span>
      </div>
      <div class="card-title-row">
        <span class="card-title">{title}</span>
      </div>
      <div class="card-sub">{sub}</div>
    </div>

    <div class="swatches">
      <div class="sw sw-1">
        <div class="sw-label mono">SWISS</div>
        <div class="sw-swiss-bars"><span></span><span class="b"></span><span class="c"></span></div>
        <div class="sw-foot mono">Web · 30</div>
      </div>
      <div class="sw sw-2">
        <div class="sw-label mono">MOTION</div>
        <div class="sw-motion-lines"><span class="a"></span><span class="b"></span><span class="c"></span></div>
        <div class="sw-foot mono">HTML · 32</div>
      </div>
      <div class="sw sw-3">
        <div class="sw-label mono">EDITORIAL</div>
        <div>
          <div class="sw-ink-title">서체와<br/>여백</div>
          <div class="sw-ink-rule"></div>
        </div>
        <div class="sw-foot mono">PPTX · 60</div>
      </div>
      <div class="sw sw-4">
        <div class="sw-label mono">BLUEPRINT</div>
        <div class="sw-bp-grid"><span class="fill"></span><span></span><span></span><span></span><span class="fill"></span><span></span></div>
        <div class="sw-foot mono">Spec · Skill</div>
      </div>
    </div>

    <div class="card-footer">
      <span>{foot_l}</span>
      <strong class="mono">{foot_r}</strong>
    </div>
  </div>
</div>
"""
    return base_page(520, 300, theme, html, extra)


def render_card_agents(lang: str, theme: str) -> str:
    if lang == "ko":
        kicker = "02 / AGENT OPS · 7 TOOLS"
        pill = "LOCAL · 0 LLM CALLS"
        title = "AI 코딩 에이전트 툴체인"
        sub = "습관 진단부터 캐시 정리·린트·모델 라우팅·세션 회고까지 한 흐름"
        nodes = [
            ("01", "습관 진단", "tokenhabit"),
            ("02", "캐시 정리", "context-hygiene"),
            ("03", "하네스 린트", "tokensave · diagnostic"),
            ("04", "모델 라우팅", "spec-hint"),
            ("05", "현황 · 회고", "vibestrata · talk-behind"),
        ]
        foot_l = "Claude Code · Codex · Gemini · Antigravity"
        foot_r = "MIT · Offline"
    else:
        kicker = "02 / AGENT OPS · 7 TOOLS"
        pill = "LOCAL · 0 LLM CALLS"
        title = "AI Coding Agent Toolchain"
        sub = "End-to-end local toolkit: habit audit, cache hygiene, lint, routing & retro"
        nodes = [
            ("01", "HABIT AUDIT", "tokenhabit"),
            ("02", "CACHE X-RAY", "context-hygiene"),
            ("03", "HARNESS LINT", "tokensave · diagnostic"),
            ("04", "ROUTING", "spec-hint"),
            ("05", "RETRO & MAP", "vibestrata · talk-behind"),
        ]
        foot_l = "Claude Code · Codex · Gemini · Antigravity"
        foot_r = "MIT · Offline"

    row1 = "".join(
        f"""
        <div class="node">
          <div class="node-head"><span class="n-num mono">{n}</span><span>{lbl}</span></div>
          <div class="node-repo mono">{repo}</div>
        </div>
        """
        for n, lbl, repo in nodes[:3]
    )
    row2 = "".join(
        f"""
        <div class="node">
          <div class="node-head"><span class="n-num mono">{n}</span><span>{lbl}</span></div>
          <div class="node-repo mono">{repo}</div>
        </div>
        """
        for n, lbl, repo in nodes[3:]
    )

    extra = CARD_SHARED_CSS + """
.pipe-wrap {
  display: flex;
  flex-direction: column;
  gap: 7px;
  margin: 12px 0;
}
.pipe-row-3 {
  display: grid;
  grid-template-columns: 0.84fr 1.02fr 1.28fr;
  gap: 7px;
}
.pipe-row-2 {
  display: grid;
  grid-template-columns: 0.92fr 1.48fr;
  gap: 7px;
}
.node {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 8px 10px;
}
.node-head {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 10px;
  color: var(--ink3);
  margin-bottom: 3px;
}
.n-num {
  color: var(--accent);
  font-weight: 600;
}
.node-repo {
  font-size: 10.5px;
  font-weight: 600;
  color: var(--ink);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
"""
    html = f"""
<div class="frame">
  <div class="card">
    <div>
      <div class="card-top">
        <span class="kicker mono">{kicker}</span>
        <span class="pill mono">{pill}</span>
      </div>
      <div class="card-title-row">
        <span class="card-title">{title}</span>
      </div>
      <div class="card-sub">{sub}</div>
    </div>

    <div class="pipe-wrap">
      <div class="pipe-row-3">{row1}</div>
      <div class="pipe-row-2">{row2}</div>
    </div>

    <div class="card-footer">
      <span>{foot_l}</span>
      <strong class="mono">{foot_r}</strong>
    </div>
  </div>
</div>
"""
    return base_page(520, 300, theme, html, extra)


def render_card_public(lang: str, theme: str) -> str:
    if lang == "ko":
        kicker = "03 / PUBLIC TECH & SOVEREIGNTY"
        pill = "CIVIC OPEN SOURCE ↗"
        title = "공공 기록 · 소버린 AI · 행정 도구"
        sub = "국회 입법조사 MCP, AI 주권 7단계 표준, 한글 행정서식 PDF까지"
        row_a_k = "국회 입법조사"
        row_a_v = "법안 → 소위 회의록 → 검토보고서 → 발언 검증"
        row_b_k = "T-CLASS 2.0"
        row_b_v = "AI 주권 7단계"
        chip_1 = "pdf-patch · 스캔/HWP PDF"
        chip_2 = "examguard · 시험장 점검"
        foot_l = "korean-bill-debate-mcp · sovereign-ai"
        foot_r = "Open Data"
    else:
        kicker = "03 / PUBLIC TECH & SOVEREIGNTY"
        pill = "CIVIC OPEN SOURCE ↗"
        title = "Civic Records, Sovereign AI & Forms"
        sub = "National Assembly MCP, 7-tier AI sovereignty standard & local PDF forms"
        row_a_k = "ASSEMBLY MCP"
        row_a_v = "Bills → Minutes → Reports → Verified Quotes"
        row_b_k = "T-CLASS 2.0"
        row_b_v = "7-Tier Standard"
        chip_1 = "pdf-patch · Scanned/HWP PDF"
        chip_2 = "examguard · Exam Proctor"
        foot_l = "korean-bill-debate-mcp · sovereign-ai"
        foot_r = "Open Data"

    tiers = "".join(
        f'<span class="tier {"active" if i >= 4 else "mid" if i >= 2 else ""}">T{i}</span>'
        for i in range(7)
    )

    extra = CARD_SHARED_CSS + """
.dossier {
  display: flex;
  flex-direction: column;
  gap: 7px;
  margin: 12px 0;
}
.d-row {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 8px 11px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
}
.d-k {
  font-size: 9.5px;
  font-weight: 600;
  color: var(--navy);
  letter-spacing: 0.05em;
  flex-shrink: 0;
}
.d-v {
  font-size: 11px;
  color: var(--ink);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.tiers {
  display: flex;
  gap: 4px;
}
.tier {
  font-size: 9.5px;
  font-weight: 600;
  padding: 2px 6px;
  border-radius: 4px;
  background: var(--bar-muted);
  color: var(--ink3);
}
.tier.mid {
  background: var(--navy-soft);
  color: var(--navy);
}
.tier.active {
  background: var(--accent-soft);
  color: var(--accent);
}
.chips {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 7px;
}
.chip {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 7px;
  padding: 6px 10px;
  font-size: 10.5px;
  color: var(--ink2);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
"""
    html = f"""
<div class="frame">
  <div class="card">
    <div>
      <div class="card-top">
        <span class="kicker mono">{kicker}</span>
        <span class="pill mono">{pill}</span>
      </div>
      <div class="card-title-row">
        <span class="card-title">{title}</span>
      </div>
      <div class="card-sub">{sub}</div>
    </div>

    <div class="dossier">
      <div class="d-row">
        <span class="d-k">{row_a_k}</span>
        <span class="d-v">{row_a_v}</span>
      </div>
      <div class="d-row">
        <span class="d-k mono">{row_b_k}</span>
        <div class="tiers mono">{tiers}</div>
      </div>
      <div class="chips">
        <div class="chip">{chip_1}</div>
        <div class="chip">{chip_2}</div>
      </div>
    </div>

    <div class="card-footer">
      <span>{foot_l}</span>
      <strong class="mono">{foot_r}</strong>
    </div>
  </div>
</div>
"""
    return base_page(520, 300, theme, html, extra)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    jobs = []
    for lang in ("ko", "en"):
        for theme in ("dark", "light"):
            jobs.append((f"hero-{lang}-{theme}.png", 1000, 300, render_hero(lang, theme)))
            jobs.append((f"card-writing-{lang}-{theme}.png", 520, 300, render_card_writing(lang, theme)))
            jobs.append((f"card-design-{lang}-{theme}.png", 520, 300, render_card_design(lang, theme)))
            jobs.append((f"card-agents-{lang}-{theme}.png", 520, 300, render_card_agents(lang, theme)))
            jobs.append((f"card-public-{lang}-{theme}.png", 520, 300, render_card_public(lang, theme)))

    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=CHROME_PATH,
            headless=True,
            args=["--disable-gpu", "--font-render-hinting=none"],
        )
        for filename, w, h, html in jobs:
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
            page.set_content(html, wait_until="load")
            page.evaluate("() => document.fonts.ready")
            out = ASSETS / filename
            page.screenshot(path=str(out), omit_background=True)
            page.close()
            size_kb = out.stat().st_size / 1024
            print(f"rendered {filename:34s} ({size_kb:5.1f} KB)")
        browser.close()


if __name__ == "__main__":
    main()
