---
name: tracking-privacy-check
description: Check that the user's marketing tracking and consent setup can be trusted before any audit: GA4 conversions, Google Ads and Meta conversion tracking, pixels and Conversions API, UTMs, timezone and currency, conversion totals across GA4, ad platforms and CRM, Consent Mode v2, and personal data leaks. Use before any marketing audit, or when the user asks "is my tracking right", "why don't my numbers match", "check my pixel", "consent mode", "GA4 setup check".
---

# Tracking & Privacy Check

If tracking is wrong, every other finding is wrong. Run this first and score it (weight 20 in the audit).

Read-only: inspect settings and reports; never change tags, pixels or settings.

## Checks

### A. Conversions exist and fire
- **GA4**: key events (conversions) defined for the real business outcome (purchase, generate_lead, booking), not only page views; events firing in the last 7 days; purchase events carry value and currency; no duplicate purchase events (transactions > orders).
- **Google Ads**: `account_overview` → conversion actions, which are Primary, status (recording / no recent conversions / unverified), counting (one vs every), attribution model, and whether GA4 imports duplicate native tags.
- **Meta**: `ads_get_datasets`, `ads_get_dataset_quality`, `ads_get_dataset_stats` → pixel + Conversions API both active, Event Match Quality, deduplication (event_id), events in the last 7 days; `ads_get_customconversions`.
- **CRM / offline**: are offline conversions (calls, store sales, closed deals) uploaded back to Google Ads / Meta? If not, flag as a missing item.

### B. Totals agree
Compare conversions and revenue for the same date range across GA4, each ad platform, and CRM/orders. Expect differences from attribution windows; flag when the gap exceeds ~15–20% (or when platforms together claim more conversions than the business actually had).

### C. Hygiene
- UTM parameters on all paid links; consistent naming (lowercase, no spaces); auto-tagging (gclid) on in Google Ads; Meta URL parameters set.
- Same timezone and currency across GA4, ad accounts and CRM (or note the conversion needed).
- Internal traffic and spam referrals filtered in GA4; cross-domain tracking for checkout/booking domains.
- Data retention in GA4 set to 14 months for trend analysis.

### D. Consent & privacy
- **Consent Mode v2** in regions that require it (EEA/UK; check local rules for others, e.g. India's DPDP Act): all four signals present — `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`. Note: research the current Google policy at run time; as of mid-2026 Google Ads measurement relies on `ad_storage`, so missing or mis-set consent can cut reported conversions.
- Consent banner (CMP) loads before tags; default state set correctly.
- **No personal data in analytics**: no emails, phone numbers, names in page URLs, page titles, event parameters, or UTM values. Spot-check GA4 page path reports and Meta event parameters.
- Enhanced conversions (Google) / advanced matching (Meta) send hashed data only.

## Output

```
Tracking & privacy score: {0-100}
Blockers (fix before trusting the audit): ...
Warnings: ...
Passed: ...
Conversion totals compared: | Source | Conversions | Revenue | Gap vs CRM |
```

For each issue: what we saw, why it matters, how to fix (steps), effort. Mark findings in other skills as "provisional" if a blocker affects them.

If a check can't be run (no access), list it under "Not checked" with what's needed (connector or export).
