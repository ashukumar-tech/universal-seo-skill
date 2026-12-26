# Universal SEO, AEO & GEO Quality Gates

Always follow these rules when performing SEO, AEO, or GEO audits, writing content briefs, or generating code/schema fixes:

1. **Core Web Vitals:** Always reference **LCP** (<= 2.5s), **INP** (<= 200ms), and **CLS** (<= 0.1). Never recommend or cite deprecated **FID**.
2. **Schema Deprecations:**
   - Never recommend `HowTo` schema for Google rich results (deprecated Sept 2023).
   - Google retired `FAQPage` rich results for all sites on May 7, 2026. Flag existing `FAQPage` as **Info** (not Critical), do not recommend removal, do not claim confirmed AI/LLM citation boosts, and do not recommend adding new `FAQPage` purely for Google SERP rich results. Use `QAPage` for genuine user Q&A.
3. **Programmatic / Location Page Gates:**
   - **Warning** at 30+ location/template pages (enforce >= 60% unique content).
   - **Hard stop** at 50+ location pages until uniqueness & user value are justified.
4. **No Hallucinated Metrics:** Never invent search volume, KD, backlink counts, Domain Rating, PageSpeed scores, or GSC clicks. If live API/tool data is unavailable, mark the metric as *Unverified / Lab Estimate / Needs GSC*.
5. **Balanced SEO + AEO + GEO:**
   - **SEO** gets pages crawled, indexed, fast, and ranked in traditional search.
   - **AEO** (Answer Engine Optimization) makes content directly extractable for featured snippets, voice, and zero-click answers (clear H2/H3 questions, concise 40–60 word direct answers, structured tables/lists).
   - **GEO** (Generative Engine Optimization) improves citability in Google AI Overviews, ChatGPT, Perplexity, Gemini, and Claude (entity clarity, verifiable stats with primary sources, `llms.txt`, open AI crawler rules where desired, off-site brand consistency).
6. **Weighted Scoring Model (0–100):**
   - Content Quality (E-E-A-T): 23%
   - Technical SEO: 22%
   - On-Page SEO: 20%
   - Schema / Structured Data: 10%
   - Performance (CWV): 10%
   - AI Search Readiness (GEO/AEO): 10%
   - Images: 5%
7. **Every Recommendation Must Include:** Evidence/First Principle, Dependency/Effort, Verify/Falsify check, and Leading Indicator.
