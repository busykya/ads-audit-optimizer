---
name: offline-marketing
description: Suggest, plan and audit offline marketing for the user's business, covering events and trade shows, print, outdoor/billboards, local and community marketing, retail and in-store, direct mail, radio/TV, sampling, partnerships, referrals and word of mouth, with costs, sourced benchmarks and a way to measure each one. Use when the user asks for offline marketing ideas, "non-digital marketing", "how do I get more walk-ins", "should I do an event / billboard / flyers", "word of mouth", "measure my offline marketing", or picks the offline option in a marketing audit.
---

# Offline Marketing

Offline channels sit alongside online ones in the audit. This skill does two things: **audits** offline channels the user already runs, and **suggests** new ones that fit their industry, location, budget and goal, each with a way to measure it.

Same rules as the rest of the suite: never invent a number, cite every benchmark with source and date (`marketing-audit/references/benchmarks.md`), and search generically (industry + city/region), never with the user's data.

## 1. Ask (structured question tool)

- **Mode** (single-select): Audit what I already do / Suggest new offline ideas / Both.
- **Offline channels in use** (multi-select checkboxes): events & trade shows, print (newspaper, magazine), flyers & brochures, outdoor (billboards, transit, hoardings), direct mail, radio, TV, retail/in-store, local community & sponsorships, partnerships & co-marketing, referrals & word of mouth, sampling & demos, field sales/telecalling, none yet.
- **Where customers are** (single-select): one location / one city / several cities / national / online-only but want local presence.
- **Offline budget per month** (single-select ranges in the user's currency, or "not sure, suggest one").
- Do they have a physical location customers visit? (yes/no)

Skip what the business profile already answers.

## 2. Audit existing offline channels

Bring data in through `marketing-data-import` (event lists, print bookings, POS, footfall, coupon redemptions, CRM "how did you hear about us"). For each channel compute where possible: cost, reach/impressions, leads or visits attributed, cost per lead/visit, conversions, revenue, ROI, and trend over time from dates.

If a channel has **no measurement**, that is the first finding: recommend a method from `references/measurement.md` (unique promo code, QR with UTM, dedicated phone number, landing URL, "how did you hear" field, geo or time-based lift).

Score offline under the audit's "Channel mix" area and add rows to the cross-channel table so online and offline are compared on the same columns.

## 3. Suggest new offline ideas

Use `references/offline-playbook.md` to shortlist channels that fit the industry and business model. Then:
1. Rank 5–8 ideas by fit with the goal, budget, and the user's location type.
2. For each: what to do (specific to their business, e.g. "booth at the city's home & interiors expo in March"), estimated cost range (researched locally, cited), expected outcome range with a cited benchmark, how to measure it, effort, and time to results.
3. Link it to online: QR to a landing page, retarget event visitors online, local search ads around billboard locations, collecting emails at events, Google Business Profile posts for in-store promos. Offline + online together usually beats either alone; cite a source if you state that as a fact.
4. Flag seasonal timing found in their data trends (e.g. run the event push before the peak month).
5. Research real local opportunities when asked (upcoming trade shows, local publications, community events) with web search, and list them with dates and links.

## 4. Output

Add to the audit report:
- **Offline channels table**: channel, cost, results, cost per result, ROI, measured? (Y/N), verdict (keep / fix measurement / scale / stop).
- **Offline ideas** ranked: idea, why it fits, cost, expected result (with source), measurement method, first step.
- A 90-day offline test plan with a small budget for the top 2–3 ideas, and success metrics.

Then hand over to `implementation-handoff` (for offline: checklists, vendor briefs, print/flyer copy via content skills, event plan).

## References
- `references/offline-playbook.md` — channel ideas by industry, costs drivers, tips
- `references/measurement.md` — how to track offline results
