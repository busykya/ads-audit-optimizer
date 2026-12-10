---
name: paid-ads-audit
description: Audit the user's Google Ads and Meta (Facebook/Instagram) Ads read-only, with wasted spend, budget pacing, targeting, creative fatigue, attribution check and a cross-channel comparison against goal KPIs and sourced benchmarks. Use when the user asks "where am I wasting money", "audit my Google Ads", "check my Facebook ads", "why is CPA up", "am I on budget", "which ads are tired", or as part of a marketing audit.
---

# Paid Ads Audit

Read-only. Use only read tools. For Meta, never call create/update/activate/delete/duplicate tools during an audit. Changes go through `implementation-handoff` and need the user's explicit yes per change.

Never state a number that did not come from a tool result or file. Ask what the business sells before calling any search term "waste".

## Inputs
Business profile (goal, target CPA/ROAS, margin, excluded terms), date range (default last 30 days vs previous 30, plus last 90 for trends), the tracking check result.

## Google Ads (read-only audit connector)
1. `list_accounts` → pick the account; `account_overview` for structure, conversion setup, bidding, budgets.
2. `campaign_performance` → spend, conversions, CPA, ROAS by campaign, period over period.
3. `find_wasted_spend` → non-converting search terms, keywords, placements, geos, devices, hours. Confirm with the user which terms are actually irrelevant; offer `remember_terms` once they agree.
4. `search_terms` → irrelevant queries, missing negatives, new keyword ideas from converting terms.
5. `change_history` → explain sudden moves ("CPA rose 3 days after the bid strategy changed").
6. `run_gaql_query` only for gaps (e.g. impression share lost to budget/rank, quality score), with field names you're sure exist.
7. Fix files on request: `negative_keywords_file`, `pause_file` (for the user to upload; nothing is applied).

## Meta Ads (read tools only)
1. `ads_get_ad_accounts` → `ads_get_ad_entities` for campaigns/ad sets/ads with metrics. Run any required read-only next actions it returns.
2. `ads_insights_performance_trend`, `ads_insights_anomaly_signal` → trends and anomalies.
3. `ads_insights_industry_benchmark`, `ads_insights_performance_vs_peers`, `ads_insights_auction_ranking_benchmarks` → benchmarks (cite them as Meta's own).
4. `ads_get_opportunity_score` → Meta's recommendations (treat as suggestions, check against the goal).
5. `ads_get_creatives`, `ads_get_ad_preview` → creative review.
6. `ads_account_get_activity_logs` → what changed and when.
7. `ads_library_search` → competitor ads (for `seo-visibility-audit` competitor section).

## Other ad platforms
LinkedIn, TikTok, Microsoft, etc.: connector if present, otherwise CSV via `marketing-data-import`. Apply the same checks.

## What to check

| Area | Checks |
|---|---|
| Wasted spend | spend with 0 conversions above ~2× target CPA; irrelevant search terms; poor placements/apps; geos outside service area; devices/hours with CPA far above target; overlapping audiences competing |
| Budget pacing | month-to-date spend vs plan; projected month-end; campaigns limited by budget while profitable vs. overspending while unprofitable; suggest moves with amounts |
| Bidding | strategy fits conversion volume (e.g. tCPA/tROAS need enough conversions); targets in line with goal KPIs; learning-phase resets |
| Structure | too many tiny campaigns/ad sets splitting data; brand vs non-brand separated; PMax/Advantage+ cannibalising brand |
| Targeting | negatives lists, exclusions (existing customers when the goal is new), remarketing, customer lists, lookalikes, location "presence" vs "interest" |
| Creative | frequency > ~3–4 with falling CTR = fatigue; ad age; format variety (video, carousel, static); ad strength; top and bottom performers and why |
| Landing | ad → landing page match; send slow or mismatched pages to `seo-visibility-audit` |
| Attribution | platform-reported conversions vs GA4 vs CRM; flag platforms claiming more than their share; view-through share on Meta; for budgets large enough, suggest a lift/holdout test (`ads_experiment_check_eligibility` read-only) or geo test |

## Output
- Per platform: score, KPI table vs target and benchmark, top issues.
- Waste table: item, spend, conversions, why it's waste, fix, monthly saving estimate.
- Budget moves: from → to, amount, expected effect, with reasoning.
- Creative table: best/worst ads, fatigue flags, ideas to test.
- Cross-channel row data for the main report.

See `references/checklist.md` for the full checklist.
