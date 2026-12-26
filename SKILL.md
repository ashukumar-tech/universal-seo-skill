---
name: universal-seo-skill
description: "Universal SEO, AEO (Answer Engine Optimization), and GEO (Generative Engine Optimization) audit suite for any AI agent. Covers technical SEO, Core Web Vitals (INP), E-E-A-T, Schema.org, AI Overviews/ChatGPT/Perplexity citability, agent readiness (llms.txt, WebMCP), local SEO, e-commerce, international hreflang, backlinks, topic clustering, SXO, and drift monitoring. Works in Antigravity, Gemini, Claude Code, Codex, Cursor, and free browser AI tools."
license: MIT
---

# Universal SEO, AEO & GEO Skill

An open-source, **agent-agnostic** SEO/AEO/GEO framework built with **Progressive Disclosure** and deterministic Python tooling.

Works out of the box with:
- **Google Antigravity** (native plugin with parallel subagents)
- **Gemini CLI / Web** (`AGENTS.md` / copy-paste prompts)
- **Claude Code** (compatible with `SKILL.md` + `agents/`)
- **Cursor / Windsurf / Cline** (via `adapters/`)
- **OpenAI Codex** (via `AGENTS.md`)
- **Free AI Web Chats** (ChatGPT, Gemini, Perplexity, DeepSeek — via `prompts/seo-aeo-geo-prompts.md`)

## How to Use (Routing Table)

Load only the specific sub-skill you need to keep context lean:

| Goal / Workflow | Load This File |
| --- | --- |
| Full site audit (orchestrated) | `skills/seo-audit/SKILL.md` |
| Deep single-page audit | `skills/seo-page/SKILL.md` |
| Technical SEO (crawl, index, speed, security) | `skills/seo-technical/SKILL.md` |
| Content quality & E-E-A-T | `skills/seo-content/SKILL.md` |
| SEO content brief | `skills/seo-content-brief/SKILL.md` |
| Schema.org structured data (JSON-LD) | `skills/seo-schema/SKILL.md` |
| XML sitemaps (analyze/generate) | `skills/seo-sitemap/SKILL.md` |
| Image SEO optimization | `skills/seo-images/SKILL.md` |
| **GEO & AEO** (AI Overviews, ChatGPT, Perplexity, Gemini) | `skills/seo-geo/SKILL.md` |
| **Agent Readiness** (`llms.txt`, WebMCP, AI crawlers) | `skills/seo-agentic/SKILL.md` |
| Semantic topic clustering | `skills/seo-cluster/SKILL.md` |
| Search Experience Optimization (SXO) | `skills/seo-sxo/SKILL.md` |
| Local SEO (GBP, reviews, map pack) | `skills/seo-local/SKILL.md` |
| E-commerce SEO | `skills/seo-ecommerce/SKILL.md` |
| International / Hreflang SEO | `skills/seo-hreflang/SKILL.md` |
| Programmatic SEO at scale | `skills/seo-programmatic/SKILL.md` |
| Competitor comparison pages | `skills/seo-competitor-pages/SKILL.md` |
| Backlink profile analysis | `skills/seo-backlinks/SKILL.md` |
| SEO Drift monitoring (SQLite snapshots) | `skills/seo-drift/SKILL.md` |
| Strategic SEO plan | `skills/seo-plan/SKILL.md` |
| Copy-paste prompts for free AI chat tools | `prompts/seo-aeo-geo-prompts.md` |

## Quality Gates (Always Apply)

See `rules/AGENTS.md`:
- Always use **INP** (Interaction to Next Paint), never deprecated FID, for Core Web Vitals.
- Never recommend deprecated **HowTo** schema rich results (retired Sept 2023).
- Note that Google retired **FAQPage** rich results for all sites on May 7, 2026 — flag existing FAQPage as Info, do not recommend new FAQPage purely for SERP rich results, and use `QAPage` for genuine user Q&A.
- **Location page gates:** Warn at 30+ location pages (require 60%+ unique content); hard stop at 50+.
- Every recommendation must explain **why it matters**, **what depends on it**, and **how to verify/falsify** it worked.

## Deterministic Python Tooling

46 bundled Python scripts live in `scripts/` (list them with `python scripts/seo_cli.py --list`). Run any script directly:

```bash
python scripts/seo_cli.py --list
python scripts/seo_cli.py run fetch_page.py --help
```

No API keys are required for core audits. Install optional Python dependencies with:

```bash
pip install -r requirements.txt
```
