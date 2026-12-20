<p align="right">
  <sub><b>English</b> · <a href="README.ko.md">한국어</a> · <a href="https://epoko77.com">epoko77.com</a> · <a href="https://imnotai.kr">imnotai.kr</a> · <a href="https://design-diversity.vercel.app">design-diversity</a></sub>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-en-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-en-light.png">
    <img alt="Seunghyun Lee (epoko77-ai) — Solving everyday AI friction with small, local-first tools." src="assets/hero-en-light.png" width="100%">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/stats-light.svg">
    <img alt="epoko77-ai GitHub live telemetry" src="assets/stats-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/epoko77-ai/im-not-ai"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-writing-en-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/card-writing-en-light.png"><img alt="im-not-ai — Korean AI-text humanizer" src="assets/card-writing-en-light.png" width="49%"></picture></a>
  <a href="https://github.com/epoko77-ai/design-diversity"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-design-en-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/card-design-en-light.png"><img alt="design-diversity — 122 visual design packs" src="assets/card-design-en-light.png" width="49%"></picture></a>
</p>

<p align="center">
  <a href="#tool-map"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-agents-en-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/card-agents-en-light.png"><img alt="AI Coding Agent Toolchain (7 local-first tools)" src="assets/card-agents-en-light.png" width="49%"></picture></a>
  <a href="https://github.com/epoko77-ai/korean-bill-debate-mcp"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-public-en-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/card-public-en-light.png"><img alt="Civic Records, Sovereign AI & Forms" src="assets/card-public-en-light.png" width="49%"></picture></a>
</p>

<a name="tool-map"></a>

## Problem → Tool Quick Map

| Friction | Tool | What it does |
|---|---|---|
| AI-written Korean reads stiff and translated | **[im-not-ai](https://github.com/epoko77-ai/im-not-ai)** · [Web](https://imnotai.kr) | Detects 86 AI tells & lexicon patterns and rewrites naturally |
| AI-generated slides & landing pages all look identical | **[design-diversity](https://github.com/epoko77-ai/design-diversity)** · [Catalog](https://design-diversity.vercel.app) | 32 animated HTML decks · 60 native `.pptx` · 30 web packs |
| Claude Code burns tokens faster than expected | **[tokenhabit](https://github.com/epoko77-ai/tokenhabit)** → **[context-hygiene](https://github.com/epoko77-ai/context-hygiene)** | Audit log habits, then prune Turn-1 cache bloat with 1-command rollback |
| Multi-agent harnesses leak cost or hit structural traps | **[tokensave](https://github.com/epoko77-ai/tokensave)** · **[harness-diagnostic](https://github.com/epoko77-ai/harness-diagnostic)** | Static lint across 31 cost patterns & 21 structural checks (0 LLM calls) |
| Picking the right model tier & reasoning effort per task | **[spec-hint](https://github.com/epoko77-ai/spec-hint)** | Appends a 1-line `Model × Effort` (+VETO) recommendation to every reply |
| Reviewing prompting habits & sprawling local AI projects | **[ai-talk-behind](https://github.com/epoko77-ai/ai-talk-behind)** · **[vibestrata](https://github.com/epoko77-ai/vibestrata)** | Local AI break-room roast board · Local multi-project dashboard |
| Verifying Korean National Assembly bills & floor quotes | **[korean-bill-debate-mcp](https://github.com/epoko77-ai/korean-bill-debate-mcp)** · [Web](https://korean-bill-debate-mcp.vercel.app) | MCP + web workspace linking bills, committee minutes & review reports |
| Filling or patching scanned / HWP-converted PDF forms | **[pdf-patch](https://github.com/epoko77-ai/pdf-patch)** | Local-first form filling & partial correction without printing |

---

<details>
<summary><b>Browse all 17 open-source projects</b></summary>

<br/>

| Track | Project | Description | Stack · Links |
|---|---|---|---|
| **AI Craft** | **[im-not-ai](https://github.com/epoko77-ai/im-not-ai)** | Korean AI-text humanizer skill for Claude Code, Codex, Gemini, Copilot & web apps | Python · MIT · [imnotai.kr](https://imnotai.kr) |
| **AI Craft** | **[design-diversity](https://github.com/epoko77-ai/design-diversity)** | 122 distinct design packs (32 HTML decks · 60 native `.pptx` · 30 web) + `design-pick` skill | HTML · Python · [Catalog](https://design-diversity.vercel.app) |
| **AI Craft** | **[korean-sildetoimage](https://github.com/epoko77-ai/korean-sildetoimage)** | Codex skill fixing Korean slide typos via stroke recovery before image regeneration | Python · Swift |
| **Agent Ops** | **[tokensave](https://github.com/epoko77-ai/tokensave)** | Static token-cost linter for multi-agent Claude Code harnesses (10 categories × 31 patterns) | Python · MIT |
| **Agent Ops** | **[tokenhabit](https://github.com/epoko77-ai/tokenhabit)** | Offline CLI scanning Claude Code logs for habits silently burning tokens | Python · MIT · [PyPI](https://pypi.org/project/tokenhabit/) |
| **Agent Ops** | **[ai-talk-behind](https://github.com/epoko77-ai/ai-talk-behind)** | 100% local break-room message board where AI agents clock out and roast your sessions | Node.js · MIT |
| **Agent Ops** | **[context-hygiene](https://github.com/epoko77-ai/context-hygiene)** | Read-only Turn-1 prompt-cache X-ray, safe archival & one-command rollback | Python · MIT |
| **Agent Ops** | **[spec-hint](https://github.com/epoko77-ai/spec-hint)** | Ultra-lightweight global rule + skill appending a 1-line `Model × Effort` hint per reply | Shell · Python · MIT |
| **Agent Ops** | **[harness-diagnostic](https://github.com/epoko77-ai/harness-diagnostic)** | System-level linter catching 21 structural traps in multi-agent harnesses | Python · MIT |
| **Agent Ops** | **[vibestrata](https://github.com/epoko77-ai/vibestrata)** | Local dashboard + Claude Code plugin tracking active, stuck & forgotten AI projects | Python · JS · MIT |
| **Public Tech** | **[korean-bill-debate-mcp](https://github.com/epoko77-ai/korean-bill-debate-mcp)** | MCP server & web research workspace for Korean National Assembly bills and debates | Python · Apache-2.0 · [Web](https://korean-bill-debate-mcp.vercel.app) |
| **Public Tech** | **[sovereign-ai-tclass-2.0](https://github.com/epoko77-ai/sovereign-ai-tclass-2.0)** | 7-tier standard framework for evaluating AI sovereignty and technical independence | CC BY-SA 4.0 |
| **Public Tech** | **[sovereign-ai-evaluator](https://github.com/epoko77-ai/sovereign-ai-evaluator)** | Evaluator implementation for the T-Class 2.0 AI sovereignty standard | Python |
| **Public Tech** | **[pdf-patch](https://github.com/epoko77-ai/pdf-patch)** | Local-first form filling & partial correction for scanned, OCR & HWP-converted PDFs | Python · JS · AGPL-3.0 |
| **Public Tech** | **[examguard](https://github.com/epoko77-ai/examguard)** | Open-source web prototype for exam-hall smart-glasses inspection (BLE · optics · guide) | TypeScript · MIT · [Demo](https://epoko77-ai.github.io/examguard/) |
| **Local Lab** | **[tidy-undo](https://github.com/epoko77-ai/tidy-undo)** | Organizes Mac Downloads by project & renames opaque PDFs (zero delete · 1-command undo) | Python · MIT |
| **Local Lab** | **[ai-iq-test](https://github.com/epoko77-ai/ai-iq-test)** | Open-source reasoning benchmark testing AI models on 168 fresh matrix puzzles | Python · MIT |

</details>

<p align="center">
  <sub>Local-first · Zero unnecessary LLM calls · Reversible by default — <a href="https://epoko77.com">epoko77.com</a></sub>
</p>
