# Ads Audit Optimizer: 8 Claude Skills for Google Ads, Meta Ads and Marketing Audits

**[Website](https://busykya.github.io/ads-audit-optimizer/)** · [Install](#install) · [FAQ](#faq)

AI-powered Google Ads and Meta (Facebook and Instagram) Ads auditing, performance analysis, optimization recommendations and actionable growth strategies.

## About

A set of Claude skills that connect to your own marketing accounts (Google Analytics, Google Ads, Meta Ads, Semrush and more), take in your own data files or CRM feeds, research industry benchmarks, and produce a scored audit report with a plan to reach your goal. It covers online **and offline** marketing.

Everything is **read-only by default**. The skills suggest changes and give you files or steps to apply them. Nothing in an ad account changes until you approve that specific change.

## The skills

| Skill | What it does |
|---|---|
| [`marketing-audit`](skills/marketing-audit/SKILL.md) | The starting point. Sets up the business profile (industry, platforms, goal), asks what you want to achieve, runs the right checks, and writes the scored report. |
| [`marketing-data-import`](skills/marketing-data-import/SKILL.md) | Imports CSV, Excel, JSON, Google Sheets, or a live API/CRM/database feed. Groups columns into categories, asks about fields it can't read, masks personal data, and finds trends from timestamps. |
| [`tracking-privacy-check`](skills/tracking-privacy-check/SKILL.md) | Runs first. Checks GA4 conversions, pixels, UTMs, timezone, currency, cross-platform conversion totals, and Consent Mode v2. |
| [`paid-ads-audit`](skills/paid-ads-audit/SKILL.md) | Google Ads and Meta Ads: wasted spend, budget pacing, creative fatigue, attribution check, cross-channel view. |
| [`seo-visibility-audit`](skills/seo-visibility-audit/SKILL.md) | SEO, AI search visibility, competitors, landing pages and funnel drop-off. |
| [`offline-marketing`](skills/offline-marketing/SKILL.md) | Suggestions and audits for events, print, outdoor, local, retail, direct mail, radio/TV, partnerships and word of mouth, with ways to measure them. |
| [`implementation-handoff`](skills/implementation-handoff/SKILL.md) | After the audit, asks how you want to make the fixes (yourself, through a connector, with the Claude Chrome extension, bulk files, or an agency brief) and prepares that route. |
| [`marketing-monitoring`](skills/marketing-monitoring/SKILL.md) | Scheduled weekly/monthly reports, alerts on spend or CPA spikes, and "did it work?" follow-ups after a change. |

## How a session goes

1. **Setup.** Pick your industry from a dropdown (single choice) and your platforms with checkboxes (several at once). Connect accounts or import files.
2. **Data check.** Claude groups your data into categories, asks you to label anything unclear, and checks tracking health before trusting any number.
3. **Objective.** Claude asks what you want: a full audit, quick wins, what's missing, new things to try (online or offline), competitor view, and so on. It shares relevant benchmarks and facts as it goes.
4. **Report.** A scored report with each finding's evidence, fix, expected result, effort and impact, split into quick wins and bigger projects. Every benchmark shows its source and date.
5. **Next steps.** Claude asks whether you'll make the fixes yourself or want help, and sets up the route you're comfortable with. It can schedule a follow-up to check the result.

## Connectors these skills use (when available)

- Google Ads (read-only audit connector), Google Analytics 4, Google Search Console
- Meta / Facebook Ads (this connector *can* write; the skills only use read tools unless you approve a change)
- Semrush (SEO, competitors, AI visibility, local presence)
- Google Sheets / Drive for imports and exports
- Any CRM or database the user connects (HubSpot, Salesforce, Zoho, Postgres, BigQuery, etc.)

If a connector is missing, the skills fall back to file import (CSV/Excel export from that platform).

## Install

**Claude Code, as a plugin:**

```text
/plugin marketplace add busykya/ads-audit-optimizer
/plugin install ads-audit-optimizer@busykya-ads
```

**Claude Code:** copy the folders in `skills/` to `~/.claude/skills/` (personal) or `.claude/skills/` in a project.

**Claude.ai / Claude desktop:** zip each skill folder and upload it under Settings > Capabilities > Skills.

## Privacy

- Personal data (emails, phone numbers, names, addresses) in imported files is masked before analysis and never sent to outside services.
- Benchmarks are researched with generic queries (industry, region, channel), never with the user's own figures or names.
- API keys go in environment variables or the connector's own sign-in, never pasted into chat.

## FAQ

**Can Claude audit my Google Ads account?**
Yes. Connect a read-only Google Ads connector or export your campaign data as CSV, and the skills review it.

**Will it change my campaigns?**
Not without your approval. The skills use read tools by default and ask before each specific change.

**Does it cover Facebook and Instagram ads?**
Yes. The paid ads audit covers Meta Ads, including creative fatigue and attribution.

**Do I need every connector?**
No. Any missing platform can be covered with a CSV or Excel export.

## Related projects

- [Claude Marketing Agents: 10 agents for ads, SEO and lead generation](https://github.com/busykya/claude-marketing-agents)
- [Lead Generation Audit skill for Meta and Google Ads](https://github.com/busykya/lead-gen-research-audit-skill)
- [Video Summarizer skill for Claude](https://github.com/busykya/video-summarizer-skill)

## More free tools

To see what a finished audit looks like, read this [sample marketing audit report](https://www.brandmanthan.com/marketing-audit-sample/) from [BrandManthan](https://www.brandmanthan.com/), a digital marketing consultancy in Mumbai.
