# Seunghyun Lee (`epoko77-ai`)

Building deterministic CLI tools, diagnostics, and open-source skills for AI coding agents (**Claude Code**, **Codex CLI**, **Antigravity**, and **GitHub Copilot CLI**).

## Featured / New

### [context-hygiene](https://github.com/epoko77-ai/context-hygiene) — Read-only Turn-1 Context X-Ray & 1-Command Rollback
Cut prompt-cache waste across **Claude Code**, **Codex CLI**, and **Antigravity** without downgrading models or auto-compacting active conversations. Zero external dependencies, zero LLM calls, MIT licensed ([24s Demo](https://github.com/epoko77-ai/context-hygiene/releases/tag/v0.2.0)).

```bash
uvx --from git+https://github.com/epoko77-ai/context-hygiene.git context-hygiene scan --days 30
```

- Exposes **Turn-1 static bloat** (0-call global skills/agents, heavy plugins, 0-call MCP connectors, Codex remote packs) and **$O(N^2)$ long sessions**
- Safe archival with symlink protection (`~/.gemini/skills`, `~/.agents/skills`, `~/.codex/skills`), project-scoped plugins (`--keep-plugin-in`), non-blocking `H9-01` boundary hook, and `context-hygiene rollback latest`

---

## Open-Source Projects

| Project | Description | Stack |
|---|---|---|
| **[im-not-ai](https://github.com/epoko77-ai/im-not-ai)** | Korean AI writing humanizer (`humanize-korean`) with quantitative pre-scoring and multi-path orchestration for Claude Code, Codex, Copilot & Gemini CLI | Skills · Python |
| **[design-diversity](https://github.com/epoko77-ai/design-diversity)** | Design diversity toolkit and reference gallery ([live app](https://design-diversity.vercel.app)) | TypeScript · Web |
| **[context-hygiene](https://github.com/epoko77-ai/context-hygiene)** | Multi-agent Turn-1 context X-ray, 0-call MCP/plugin detector, non-blocking boundary hook, and 1-command rollback (`v0.2.0`) | Python stdlib · MIT |
| **[tokensave](https://github.com/epoko77-ai/tokensave)** | Cost-optimization static lint (`audit.py`) and 31-pattern taxonomy for multi-agent Claude Code harnesses | Python stdlib · MIT |
| **[tokenhabit](https://github.com/epoko77-ai/tokenhabit)** | Offline Claude Code habit diagnostics CLI (`uvx tokenhabit`) | Python stdlib · MIT |
| **[korean-bill-debate-mcp](https://github.com/epoko77-ai/korean-bill-debate-mcp)** | MCP server for Korean National Assembly legislative bills and debate records | MCP · TypeScript |
| **[harness-diagnostic](https://github.com/epoko77-ai/harness-diagnostic)** | 5-layer structural gap diagnostics (21 checks) for AI coding agent harnesses | Python · Skills |
