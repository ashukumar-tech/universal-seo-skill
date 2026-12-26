# AGENTS.md — Universal SEO, AEO & GEO Working Agreement

This repository provides a **portable, model-agnostic SEO / AEO / GEO audit system** designed to run inside **any AI coding agent** or **free AI assistant**.

## Agent Capabilities Mapping

Different AI environments expose different tool names. Map instructions by capability:

| Capability | Examples |
| --- | --- |
| Read files | Read / view file tool |
| Search files | Grep / glob / search |
| Run Python scripts | Shell / terminal (`python scripts/<name>.py`) |
| Fetch web / live URL | Web fetch tool, curl, or `scripts/fetch_page.py` |
| Web search (SERP/GEO proxy) | Search web tool or user-provided SERP data |
| Parallel subagents | Native subagent spawning (Antigravity `invoke_subagent`, Claude Code `Task`, etc.) — if unavailable, run specialist checklists sequentially in one thread |

## Execution Workflow

1. **Start small:** Read `SKILL.md` first, then load only the matching `skills/<sub-skill>/SKILL.md` and relevant `references/*.md` files.
2. **Evidence before opinion:** Prefer running `scripts/` checks or inspecting real HTML/source files over guessing. Never fabricate Core Web Vitals, backlinks, rankings, or crawl counts.
3. **Apply Quality Gates:** Enforce `rules/AGENTS.md` on every audit and fix plan.
4. **Actionable output:** Sort recommendations into `Critical / High / Medium / Low` and include:
   - What is broken (with evidence)
   - Exact fix (copy-paste code/JSON-LD/config where possible)
   - How to verify it worked
   - Leading indicator to track over 30 days
5. **Respect privacy & safety:** Never print or commit credentials/API keys. Keep reports local unless the user asks to push or publish.
