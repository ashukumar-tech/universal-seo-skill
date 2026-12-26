# Gemini Antigravity Adapter

`universal-seo-skill` ships with a native Antigravity `plugin.json` at the repo root!

## Global Install (All Workspaces)

```powershell
# Windows (PowerShell)
git clone https://github.com/ashukumar-tech/universal-seo-skill.git "$env:USERPROFILE\.gemini\config\plugins\universal-seo-skill"
```

```bash
# macOS / Linux
git clone https://github.com/ashukumar-tech/universal-seo-skill.git ~/.gemini/config/plugins/universal-seo-skill
```

## Workspace Install (Single Project)

```bash
git clone https://github.com/ashukumar-tech/universal-seo-skill.git .agents/plugins/universal-seo-skill
```

## Usage

Once enabled in Antigravity Customizations/Plugins, ask naturally:
- *"Run a full SEO, AEO, and GEO audit on https://example.com"*
- *"Check schema markup, Core Web Vitals (INP), and `llms.txt` readiness for this Next.js app"*
- *"Use `seo-drift` to capture a baseline for https://example.com"*

Antigravity automatically discovers `skills/`, `agents/`, and `rules/AGENTS.md` and can spawn specialist agents in parallel via `invoke_subagent`.
