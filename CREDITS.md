# Credits & Attribution

`universal-seo-skill` is an agent-agnostic, multi-platform edition of open-source SEO, AEO, and GEO workflows — adapted so anyone can use them across **Gemini Antigravity, Claude Code, Codex, Cursor, Windsurf, and free browser AI tools (ChatGPT, Gemini, Perplexity, DeepSeek)**.

| Project | Role / Inspiration | License |
| --- | --- | --- |
| [`AgriciDaniel/claude-seo`](https://github.com/AgriciDaniel/claude-seo) (36,972 stars, 4,847 forks as of Dec 2026) | Upstream source for the core MIT-licensed SEO sub-skills, specialist agent prompts, reference docs, and deterministic Python audit scripts (`v3.0.1`). | MIT License |
| Open Agent Skills (`SKILL.md` / `AGENTS.md`) | Portable multi-agent skill packaging and progressive disclosure conventions. | Open Ecosystem |

## What We Changed for Universal Compatibility

1. **Removed Claude-only runtime lock-in:** Replaced `${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo` launcher calls with a portable `python scripts/seo_cli.py run <script.py>` runner.
2. **Model-agnostic agents:** Removed hardcoded `model:` / Claude-specific frontmatter fields from `agents/*.md` so they run smoothly on Gemini, Claude, GPT, and open models.
3. **Removed vendor/community promo footers:** Cleaned tool outputs so reports are ready for client or personal use without injected promotional banners.
4. **Added native Antigravity packaging & multi-agent adapters:** Added root `plugin.json`, `rules/AGENTS.md`, and setup guides for Antigravity, Gemini CLI, Claude Code, Cursor, Codex, and free browser AIs.
5. **Added AEO + GEO Prompt Pack:** Created copy-paste prompts in `prompts/seo-aeo-geo-prompts.md` so users with zero coding tools can run full SEO/AEO/GEO audits in any free AI chat.
6. **Added `llms.txt` & `llms-full.txt`:** Dogfooding GEO/AEO best practices on the repo itself.

All upstream MIT copyright notices are preserved in [`LICENSE`](LICENSE).
