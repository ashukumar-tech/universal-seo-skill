<p align="center">
  <img src="assets/banner.svg" alt="Universal SEO Skill — Open-source SEO, AEO, and GEO audit suite for every AI agent and free AI chat tool" width="100%" />
</p>

<h1 align="center">Universal SEO Skill (SEO + AEO + GEO for Every AI)</h1>

<p align="center">
  <b>Free, open-source, agent-agnostic SEO, AEO (Answer Engine Optimization), and GEO (Generative Engine Optimization) audit suite</b><br />
  21 sub-skills • 15 specialist agents • 45 Python scripts • Copy-paste prompts for <b>Antigravity, Gemini, Claude, Codex, Cursor, ChatGPT &amp; Perplexity</b>.
</p>

<p align="center">
  <a href="https://github.com/ashukumar-tech/universal-seo-skill/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/ashukumar-tech/universal-seo-skill/ci.yml?branch=main&style=for-the-badge&label=CI" alt="CI Status" /></a>
  <a href="https://github.com/ashukumar-tech/universal-seo-skill/releases/latest"><img src="https://img.shields.io/github/v/release/ashukumar-tech/universal-seo-skill?style=for-the-badge&color=22C55E" alt="Latest Release" /></a>
  <a href="https://github.com/ashukumar-tech/universal-seo-skill/stargazers"><img src="https://img.shields.io/github/stars/ashukumar-tech/universal-seo-skill?style=for-the-badge&color=EF4444" alt="GitHub Stars" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="MIT License" /></a>
  <a href="llms.txt"><img src="https://img.shields.io/badge/GEO-llms.txt%20Ready-8B5CF6?style=for-the-badge" alt="llms.txt Ready" /></a>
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

## Sample Audit Output

```markdown
## Weighted SEO + AEO + GEO Score: 74 / 100

| Category | Weight | Score | Status |
| --- | --- | --- | --- |
| Content Quality (E-E-A-T) | 23% | 78 | Good |
| Technical SEO | 22% | 82 | Strong |
| On-Page SEO | 20% | 70 | Needs Work |
| Schema / Structured Data | 10% | 55 | Critical Gap |
| Performance (LCP, INP, CLS) | 10% | 72 | Lab Estimate |
| AI Search Readiness (GEO/AEO) | 10% | 62 | Missing llms.txt |
| Images | 5% | 80 | Good |

### Top Quick Win (High Impact, Low Effort)
- Issue: Homepage `Organization` JSON-LD is missing `sameAs` links to GitHub, LinkedIn, and docs.
- Fix: Add verified `sameAs` URLs matching visible footer links.
- Verify: Validate with Google Rich Results Test & Schema Markup Validator.
- 30-Day Leading Indicator: Brand entity consistency across AI search citations.
```

---

## Repository Structure

```text
universal-seo-skill/
├── assets/banner.svg              # Repo hero banner
├── .github/workflows/ci.yml       # Automated syntax & CLI checks
├── plugin.json                    # Native Google Antigravity plugin manifest
├── SKILL.md                       # Lightweight universal router
├── AGENTS.md                      # Multi-agent working agreement
├── rules/AGENTS.md                # Always-on SEO/AEO/GEO quality gates
├── prompts/seo-aeo-geo-prompts.md # Copy-paste prompts for ANY free AI
├── adapters/                      # Setup guides for Antigravity, Gemini, Claude, Cursor, Codex, Web AI
├── skills/                        # 21 modular sub-skills (progressive disclosure)
├── agents/                        # 15 model-agnostic specialist agent prompts
├── scripts/                       # 45 runnable Python scripts + seo_cli.py
├── references/                    # 17 reference guides (CWV, E-E-A-T, schema, local, GEO)
├── data/                          # Primary-source SEO update ledger
├── llms.txt & llms-full.txt       # GEO/AEO-ready repo summaries
├── CHANGELOG.md                   # Release history
├── CONTRIBUTING.md                # Contribution guidelines
├── CREDITS.md                     # Attribution to AgriciDaniel/claude-seo (MIT)
└── LICENSE                        # MIT License
```

---

## FAQ

### What is Universal SEO Skill?
Universal SEO Skill is a free, open-source, MIT-licensed SEO, AEO (Answer Engine Optimization), and GEO (Generative Engine Optimization) audit suite that works across any AI coding agent or free browser AI chat — not just Claude Code.

### Do I need paid API keys or a Claude subscription?
No. Core audits, scripts, and the copy-paste prompt library work with zero paid API keys in free AI tools like Gemini, ChatGPT, Perplexity, DeepSeek, or Claude.

### How is it different from `claude-seo`?
`AgriciDaniel/claude-seo` (36,972+ stars, MIT) is designed specifically for Claude Code. Universal SEO Skill removes Claude-only plugin paths, hardcoded model names, and promo footers, and adds native Antigravity packaging, multi-agent adapters, `llms.txt`, and ready-to-paste SEO/AEO/GEO prompts for free AI chat users.

### Does it cover modern AI search (GEO & AEO)?
Yes. It checks direct-answer formatting (AEO), entity clarity, quotable statements, AI crawler rules (`GPTBot`, `PerplexityBot`, `ClaudeBot`, `Google-Extended`), `llms.txt`, and WebMCP / agent readiness.

---

## Credits & License

Inspired by and adapted from [`AgriciDaniel/claude-seo`](https://github.com/AgriciDaniel/claude-seo) (36,972 stars, 4,847 forks, MIT License). See [`CREDITS.md`](CREDITS.md) for full attribution.

Licensed under the **MIT License** — free to use, modify, and share.

---

<p align="center">
  Built by <strong><a href="https://github.com/ashukumar-tech">Ashu Kumar</a></strong> • <a href="https://arnzo.com">ARNZO™</a><br />
  Part of the ARNZO Open-Source Agent Skills Suite:
  <a href="https://github.com/ashukumar-tech/universal-video-skill">universal-video-skill</a> •
  <a href="https://github.com/ashukumar-tech/universal-horror-reel-skill">universal-horror-reel-skill</a> •
  <a href="https://github.com/ashukumar-tech/universal-game-skill">universal-game-skill</a> •
  <a href="https://github.com/ashukumar-tech/antigravity-unlimited-kit">antigravity-unlimited-kit</a> •
  <a href="https://github.com/ashukumar-tech/premium-site-audit-skill">premium-site-audit-skill</a>
</p>
