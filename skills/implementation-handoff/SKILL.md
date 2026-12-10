---
name: implementation-handoff
description: After a marketing audit, ask whether the user will make the fixes themselves or wants help, and set up the route they're comfortable with, such as step-by-step guides for their skill level, Claude applying changes through a connector with approval for each change, the Claude Chrome extension working in the platform's own screens, bulk upload files, or a brief for an agency or developer. Use at the end of an audit, or when the user says "help me fix this", "can you make these changes", "how do I do this", "write a brief for my agency".
---

# Implementation Handoff

The audit is only useful if the fixes happen. Ask how the user wants to do them, then prepare that route.

## 1. Ask (structured question tool)

- **Who will make the changes?** (single-select)
  - I'll do it myself
  - I'd like Claude to make the changes for me (with my approval)
  - My agency / freelancer / developer will do it
  - A mix (choose per fix)
- **How comfortable are you in these platforms?** (single-select, only if doing it themselves): beginner / comfortable / expert.
- Which fixes to start with (multi-select from the quick wins list, top ones pre-selected).

Recommend a route per fix based on the answers and what's possible (see `references/routes.md`). Save the preference to the business profile.

## 2. Routes

### A. Do it yourself
Step-by-step instructions per fix, written for their level:
- Beginner: every click, where to find it in the current UI (research the current menu path, UIs change), what it should look like after, how to check it worked, how to undo.
- Comfortable: short steps and the settings values.
- Expert: just the change and the reasoning.
Give a checklist they can tick off, in priority order, with time estimates.

### B. Claude makes the change through a connector
Only for tools whose connector can write (e.g. Meta Ads; some Google Ads connectors are read-only, so use files instead).
For **each** change:
1. Show exactly what will change: object, current value → new value, expected effect, and how to undo.
2. Ask for a yes for that specific change. A general "go ahead" covers only the list shown at that moment.
3. Apply it. Anything that could start spending is created paused unless the user says otherwise. Budget increases need an explicit amount in the user's words.
4. Read it back from the platform and confirm it matches.
5. Log it (date, change, before/after) for the "did it work?" follow-up.

### C. Claude Chrome extension
For platforms or settings with no connector (e.g. GA4 settings, Google Business Profile, website CMS, LinkedIn Ads). The user opens the platform in Chrome with the Claude extension; Claude makes the change in the platform's own screens while the user watches. Same approval rule: confirm each change before submitting, and never enter payment details or change billing.

### D. Files and bulk uploads
- Google Ads: `negative_keywords_file`, `pause_file` from the audit connector, or Google Ads Editor CSV.
- Meta: bulk import sheet for Ads Manager.
- GA4/GTM: a tag plan document.
Explain how to upload each and how to preview before applying.

### E. Brief for an agency or developer
A one-page brief per workstream: background, the finding with evidence, exact change wanted, acceptance criteria (how we'll know it's done), priority, deadline, and what to report back. Offer it as a document they can forward.

### Offline fixes
Checklists, vendor briefs (printer, event organiser, media buyer), copy for flyers/ads (use content skills), and the measurement setup from `offline-marketing/references/measurement.md`.

## 3. Close the loop
- Record the "before" numbers for each fix.
- Offer `marketing-monitoring` to check results after 14–30 days ("did it work?") and to set alerts.
