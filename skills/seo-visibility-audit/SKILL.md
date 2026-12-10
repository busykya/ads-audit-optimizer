---
name: seo-visibility-audit
description: Audit the user's organic search, AI search visibility, local listings, competitors, landing pages and conversion funnel using Semrush, Search Console, GA4 and page checks. Use when the user asks about SEO, rankings, "do I show up in ChatGPT / AI answers", competitors, "what are my competitors doing", landing page speed, funnel drop-off, or as part of a marketing audit.
---

# SEO, AI Visibility, Competitors & Funnel

Read-only. Semrush reports cost API units: check `price` in the discovery list, prefer cheaper reports, and keep `display_limit` to what's needed. Never run Semrush *actions* (which change the account) unless the user asks.

Use the user's market for the Semrush `database` (e.g. `in` for India, `us` for the US).

## 1. Organic search
- `domain_overview` → organic traffic, keywords, trend.
- `organic_research` → top keywords and pages, positions 4–20 (striking distance quick wins), lost keywords.
- Search Console (connector or export) → queries with high impressions and low CTR (title/description fixes), pages losing clicks.
- `site_audit` (existing project) → errors, Core Web Vitals issues, broken links, missing meta, crawlability. Report top 10 by impact.

## 2. AI search visibility
- `aio_prompt_tracking` (if available) → how often the brand appears in AI answers (Google AI Overviews / AI Mode, ChatGPT, Perplexity, etc.) for core prompts, and which competitors appear instead.
- Without it: list 10 prompts a customer would ask, note that a manual check is needed, and recommend content that earns citations (clear answers, FAQs, comparisons, structured data, reviews, mentions on trusted sites).

## 3. Local presence (local businesses)
- `local_presence` → listing consistency, Google Business Profile completeness, reviews count and rating vs competitors.
- Check NAP (name, address, phone) consistency, categories, photos, posts, Q&A, review replies.

## 4. Competitors
- `competitors_research` → organic and paid competitors; keyword gap (terms they rank for and the user doesn't).
- `paid_search_research` → competitor ad copy and keywords; `shopping_research` for ecommerce.
- Meta `ads_library_search` → competitor creatives, offers, how long ads run (long-running = likely working).
- Summarise: positioning, offers, channels they use that the user doesn't (including offline signals like events or retail presence found on their site), and 3–5 gaps to exploit.

## 5. Landing pages & funnel
- Page speed: PageSpeed Insights (web fetch of the public API, no key needed for light use) for top landing pages, mobile first. Report LCP, INP, CLS against Google's "good" thresholds.
- Message match: ad promise vs page headline and offer.
- Funnel: GA4 (or imported data) steps: landing → product/service → form/cart → checkout/submit → thank-you. Find the biggest drop-off and compare with benchmarks; give concrete fixes (fewer form fields, trust signals, price clarity, mobile layout, speed).
- Forms: number of fields, error handling, thank-you page tracking.

## Output
Scores for "Organic & AI visibility" and "Website & funnel", a competitor table, a keyword gap list, top site issues, landing page table (URL, speed, match, issue, fix) and funnel chart with the drop-off step highlighted.
