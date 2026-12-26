# Universal SEO Skill (SEO + AEO + GEO for Every AI)

> **Free, open-source, agent-agnostic SEO, AEO (Answer Engine Optimization), and GEO (Generative Engine Optimization) audit suite** — powered by **21 sub-skills**, **15 specialist agents**, **46 deterministic Python scripts**, and **copy-paste prompts** that work across **Google Antigravity, Gemini, Claude Code, Codex, Cursor, Windsurf, ChatGPT, Perplexity, and DeepSeek**.

<p align="center">
  <a href="https://github.com/ashukumar-tech/universal-seo-skill/stargazers"><img src="https://img.shields.io/github/stars/ashukumar-tech/universal-seo-skill?style=for-the-badge&color=EF4444" alt="GitHub Stars" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="MIT License" /></a>
  <a href="SKILL.md"><img src="https://img.shields.io/badge/Format-SKILL.md%20%2B%20AGENTS.md-111827?style=for-the-badge" alt="Agent Skill Format" /></a>
  <a href="llms.txt"><img src="https://img.shields.io/badge/GEO-llms.txt%20Ready-22C55E?style=for-the-badge" alt="llms.txt Ready" /></a>
</p>

---

## Why This Repo Exists

[`AgriciDaniel/claude-seo`](https://github.com/AgriciDaniel/claude-seo) is an awesome MIT-licensed project with **36,972+ stars** and **4,847+ forks** — **but it is built specifically for Claude Code** (using Claude-only plugin paths, hardcoded Claude models, Claude hook formats, and vendor promo footers).

**Universal SEO Skill opens up that same enterprise-grade SEO, AEO & GEO workflow to EVERY AI agent and FREE AI tool:**

| Feature | `claude-seo` | **Universal SEO Skill** |
| --- | --- | --- |
| Primary target | Claude Code only | **Antigravity, Gemini, Claude, Codex, Cursor, Windsurf, Free Web AIs** |
| Free browser AI prompts (ChatGPT/Gemini/Perplexity) | No | **Yes — [`prompts/seo-aeo-geo-prompts.md`](prompts/seo-aeo-geo-prompts.md)** |
| Native Google Antigravity plugin (`plugin.json`) | No | **Yes** |
| Portable Python CLI (`seo_cli.py`) | Claude launcher only | **Yes — works anywhere with Python 3.11+** |
| Model-agnostic agents (no hardcoded `model: sonnet`) | No | **Yes** |
| Clean output (no injected promo footers) | Promo footer | **100% clean** |
| `llms.txt` & `llms-full.txt` built in | No | **Yes** |
| License | MIT | **MIT (full credit preserved in [`CREDITS.md`](CREDITS.md))** |

---

## What It Covers (SEO + AEO + GEO)

- **Traditional SEO:** Technical SEO (crawlability, indexability, redirects, canonicals, `robots.txt`, HTTPS), XML sitemaps, Core Web Vitals (**LCP, INP, CLS** — never deprecated FID), On-Page SEO, Image SEO, E-E-A-T, Local SEO, E-commerce, International (`hreflang`), Programmatic SEO, Backlinks, and SQLite **SEO Drift Monitoring**.
- **AEO (Answer Engine Optimization):** Featured snippet structuring, concise 40–60 word direct answers, People Also Ask (PAA) headings, tables/steps, and zero-click answer extractability.
- **GEO (Generative Engine Optimization):** Citation readiness for **Google AI Overviews, AI Mode, ChatGPT Search, Perplexity, Gemini, and Claude** — entity clarity, quotable statements, AI crawler access, `llms.txt`, and WebMCP / Agent Readiness (`seo-agentic`).

---

## Quick Start

### Option 1: Free Browser AI (Zero Install — ChatGPT, Gemini, Claude, Perplexity, DeepSeek)

Open **[`prompts/seo-aeo-geo-prompts.md`](prompts/seo-aeo-geo-prompts.md)**, copy any optimized prompt (Full Audit, AEO Rewrite, GEO Citability, Schema Generator, or Topic Cluster), paste your URL/content, and run it in any free AI chat!

### Option 2: Google Antigravity (Native Plugin)

```powershell
# Windows (PowerShell)
git clone https://github.com/ashukumar-tech/universal-seo-skill.git "$env:USERPROFILE\.gemini\config\plugins\universal-seo-skill"
```

```bash
# macOS / Linux
git clone https://github.com/ashukumar-tech/universal-seo-skill.git ~/.gemini/config/plugins/universal-seo-skill
```

### Option 3: Any Coding Agent (Claude Code, Gemini CLI, Cursor, Windsurf, Codex)

```bash
git clone https://github.com/ashukumar-tech/universal-seo-skill.git .skills/universal-seo-skill
```

Pick your adapter guide:
- [Google Antigravity](adapters/antigravity.md)
- [Gemini CLI & Gems](adapters/gemini.md)
- [Claude Code](adapters/claude.md)
- [Cursor / Windsurf / Cline](adapters/cursor.md)
- [OpenAI Codex](adapters/codex.md)
- [Free Browser AI Tools](adapters/free-ai-web.md)

### Optional: Deterministic Python Scripts

No API keys needed for core audits. Install optional script dependencies:

```bash
pip install -r requirements.txt
python scripts/seo_cli.py --list
```

---

## Repository Structure

```text
universal-seo-skill/
├── plugin.json                    # Native Google Antigravity plugin manifest
├── SKILL.md                       # Lightweight universal router
├── AGENTS.md                      # Multi-agent working agreement
├── rules/AGENTS.md                # Always-on SEO/AEO/GEO quality gates
├── prompts/seo-aeo-geo-prompts.md # Copy-paste prompts for ANY free AI
├── adapters/                      # Setup guides for Antigravity, Gemini, Claude, Cursor, Codex, Web AI
├── skills/                        # 21 modular sub-skills (progressive disclosure)
├── agents/                        # 15 model-agnostic specialist agent prompts
├── scripts/                       # 46 deterministic Python scripts + seo_cli.py
├── references/                    # 17 reference guides (CWV, E-E-A-T, schema, local, GEO)
├── data/                          # Primary-source SEO update ledger
├── llms.txt & llms-full.txt       # GEO/AEO-ready repo summaries
├── CREDITS.md                     # Attribution to AgriciDaniel/claude-seo (MIT)
└── LICENSE                        # MIT License
```

---

## Credits

Inspired by and adapted from [`AgriciDaniel/claude-seo`](https://github.com/AgriciDaniel/claude-seo) (36,972 stars, 4,847 forks, MIT License). See [`CREDITS.md`](CREDITS.md) for full attribution and a breakdown of universal adaptations.

## License

MIT — free to use, modify, and share.
