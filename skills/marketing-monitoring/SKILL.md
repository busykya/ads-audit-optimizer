---
name: marketing-monitoring
description: Keep watching the user's marketing after an audit, with scheduled weekly or monthly reports, alerts on spend spikes, CPA or ROAS swings, tracking breaks and budget pacing, and "did it work?" before/after checks on changes that were made. Use when the user says "send me a weekly report", "alert me if CPA jumps", "monitor my ads", "did the change work", "check results after the fix", or after implementation-handoff.
---

# Marketing Monitoring

Read-only. Monitoring never changes an account; it reports and alerts.

## 1. Scheduled reports
Ask (single-select): weekly / every two weeks / monthly; day and time in the user's timezone; format (chat summary, document/page, PDF, Google Sheet); white-label for agencies.

Create the schedule with the environment's scheduler (a scheduled task/trigger in Claude, or cron/CI in the user's own setup). Each run:
- pulls the same metrics as the audit's cross-channel view for the period and the previous one
- shows KPIs vs goal targets, top 3 movers, pacing to month-end, and alerts fired
- adds one relevant benchmark or fact (sourced)
- keeps it to one screen, with a link to details

## 2. Alerts
Defaults (user can change): 
- daily spend > 150% of planned daily spend
- CPA > 130% of target, or ROAS < 70% of target, over the last 3 days with enough volume
- conversions drop to zero for a day on a campaign that usually converts (likely tracking break)
- month-end projected spend off plan by more than 10%
- Meta frequency > 4 with CTR down 30% (creative fatigue)
- tracking/pixel errors from the platforms
- offline: promo code redemptions stop, or an event's leads not followed up within 48 hours (from CRM)

Each alert says what happened, the numbers, the likely cause (check change history and activity logs), and the suggested next step. Alert once per issue, not every run.

The Google Ads audit connector's `watchdog_script` can produce a Google Ads script for the user to install for in-platform alerts.

## 3. "Did it work?"
For each change logged by `implementation-handoff`:
- store before metrics (same length window before the change)
- after the agreed period (default 14 days, 30 for low volume), compare after vs before, and vs a control (unchanged campaigns or same period last year) to account for seasonality
- report: improved / no clear change / worse, with the numbers and confidence (low volume = low confidence)
- recommend keep, adjust, or roll back
Google Ads connector `did_it_work` can be used when available.

## 4. Live data
For CRM/database feeds, pull incrementally on each run (see `marketing-data-import/references/api-connections.md`) and refresh trends.
