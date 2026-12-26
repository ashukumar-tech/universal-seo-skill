# Contributing to Universal SEO Skill

Contributions are welcome! Whether it's a new AI agent adapter, an improved SEO/AEO/GEO prompt, a bug fix in `scripts/`, or a clearer reference guide:

1. Fork the repository and create a branch (`git checkout -b feat/your-improvement`).
2. Keep all prompts and skills **agent-agnostic** (avoid vendor-only env vars or hardcoded model names).
3. Follow the quality gates in [`rules/AGENTS.md`](rules/AGENTS.md) (use `INP` instead of `FID`, avoid deprecated schema recommendations, never fabricate metrics).
4. If adapting code or ideas from another open-source repository, add proper attribution to [`CREDITS.md`](CREDITS.md).
5. Run basic sanity checks before opening a PR:
   ```bash
   python scripts/seo_cli.py --list
   python -m compileall -q scripts
   ```
