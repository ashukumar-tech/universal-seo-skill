# Optimized SEO, AEO & GEO Prompt Library (Works in Any Free AI)

Copy and paste these prompts directly into **ChatGPT (Free), Google Gemini, Claude, Perplexity, DeepSeek, Microsoft Copilot**, or any coding agent — **zero installation required**.

> Replace `[URL]`, `[TOPIC]`, `[BUSINESS_TYPE]`, and `[PASTE_CONTENT]` with your real details.

---

## 1. Full SEO + AEO + GEO Audit Prompt (One-Shot)

```text
Act as a Principal SEO, AEO (Answer Engine Optimization), and GEO (Generative Engine Optimization) Strategist.

Audit this website/page: [URL]
Business type: [SaaS / E-commerce / Local / Publisher / Agency / Portfolio]
Primary target audience & market: [Country / Language / Persona]
Page HTML or visible text (if you cannot fetch the URL): [PASTE_CONTENT]

Evaluate using these exact weights (0-100 total score):
- Content Quality & E-E-A-T: 23%
- Technical SEO (crawl, index, redirects, robots.txt, sitemap, canonicals, HTTPS): 22%
- On-Page SEO (title, meta, H1-H3 hierarchy, internal links, URL slug): 20%
- Schema / Structured Data (JSON-LD accuracy, content-schema match): 10%
- Performance & Core Web Vitals (LCP <= 2.5s, INP <= 200ms, CLS <= 0.1 — NEVER use FID): 10%
- AI Search Readiness (GEO + AEO — citability, direct answers, entity clarity, llms.txt, AI crawler access): 10%
- Images (alt text, WebP/AVIF, dimensions, lazy-loading non-LCP): 5%

Strict rules:
- Never fabricate metrics (search volume, backlinks, DR, PageSpeed, or GSC clicks). Mark unavailable metrics as "Unverified — needs live data/GSC".
- Do NOT recommend HowTo schema (deprecated Sept 2023) or new FAQPage schema strictly for Google SERP rich results (retired May 7, 2026).

Output format:
1. Executive Summary + Weighted Score Table (0-100)
2. Top 5 Quick Wins (High Impact, Low Effort)
3. Prioritized Action Plan (Critical / High / Medium / Low) where EVERY item includes:
   - Exact Issue & Evidence
   - Ready-to-Paste Fix (HTML / JSON-LD / robots.txt / copy rewrite)
   - How to Verify / Falsify it worked
   - 30-Day Leading Indicator to monitor
4. AEO/GEO Citation Gaps (what prevents ChatGPT, Perplexity, Gemini, and Google AI Overviews from quoting this page)
```

---

## 2. AEO (Answer Engine Optimization) Rewrite Prompt

```text
Act as an AEO (Answer Engine Optimization) Editor specializing in featured snippets, People Also Ask (PAA), voice search, and zero-click answers.

Target keyword / question: [TOPIC_OR_QUESTION]
Existing content: [PASTE_CONTENT]

Rewrite/restructure the key sections so search & answer engines can extract clean answers directly:
1. Provide a crisp 40-60 word direct answer right below each H2 question (no fluff intros).
2. Convert complex comparisons or steps into clean Markdown tables, numbered steps, or bullet lists.
3. Add 5-7 high-intent People Also Ask (PAA) style H2/H3 headings matching real user phrasing.
4. Keep the tone factual, specific, and human-readable — remove filler phrases.
5. Output the before/after diff summary and list which exact query intents this page now satisfies.
```

---

## 3. GEO (Generative Engine Optimization) & AI Citability Prompt

```text
Act as a GEO (Generative Engine Optimization) Specialist focused on increasing brand and page citations inside Google AI Overviews, AI Mode, ChatGPT Search, Perplexity, Gemini, and Claude.

Brand / Domain: [BRAND_AND_URL]
Core topic / category: [TOPIC]
Competitors commonly cited: [COMPETITORS]
Page content: [PASTE_CONTENT]

Analyze and optimize:
1. Entity Clarity: Is it unmistakably clear WHO the brand is, WHAT it does, WHO it is for, and WHY it is credible?
2. Quotable Statements: Extract or write 5 concise, data-backed, self-contained statements (1-2 sentences each) an LLM can safely quote verbatim with attribution.
3. AI Crawler Access Check: Review robots.txt policy for GPTBot, OAI-SearchBot, ChatGPT-User, PerplexityBot, ClaudeBot, Google-Extended, and Applebot-Extended (clarify which allow search/citation vs training).
4. Generate a clean `llms.txt` file for this site summarizing key pages, docs, pricing, and brand facts.
5. Off-Site Authority Matrix: List which public sources (GitHub, Wikipedia/Wikidata, Reddit, YouTube, LinkedIn, industry directories) are missing or inconsistent.
```

---

## 4. Technical SEO & Schema.org Generator Prompt

```text
Act as a Technical SEO & Structured Data Engineer.

Page URL: [URL]
Page Type: [Homepage / Article / Product / LocalBusiness / SoftwareApplication / Course / Comparison]
Key visible facts from the page (name, author, price, address, rating, date, FAQs — ONLY real visible facts): [PASTE_FACTS]

Deliver:
1. A valid, clean JSON-LD `@graph` block matching ONLY facts visibly present on the page (no invented reviews, ratings, or fake authors).
2. Avoid deprecated schemas (no HowTo; no new FAQPage strictly for Google SERP rich results).
3. Technical checklist for this page type: canonical tag, meta robots, Open Graph/Twitter cards, hreflang (if multilingual), pagination, and Core Web Vitals (LCP, INP, CLS) risks.
4. Verification steps using Google Rich Results Test and Schema Markup Validator.
```

---

## 5. Content Brief & Topic Cluster Prompt (No Paid SEO Tools Needed)

```text
Act as an SEO Content Architect.

Seed topic / product: [TOPIC]
Target audience: [AUDIENCE]
Business goal: [Leads / Signups / Sales / Traffic]

Build a hub-and-spoke semantic content architecture:
1. 1 Pillar Page (title, URL slug, primary intent, H2 outline, internal links out).
2. 10 Supporting Spoke Articles grouped by funnel stage (Informational / Commercial / Comparison / Bottom-of-Funnel).
3. For each spoke: Title tag (<= 60 chars), Meta description (<= 155 chars), URL slug, Target Question (AEO), Unique Angle / E-E-A-T Proof Needed.
4. Internal linking matrix showing exact anchor text direction between Pillar and Spokes.
5. Do NOT invent fake search volumes or KD scores — instead label intent priority as High / Medium / Low.
```
