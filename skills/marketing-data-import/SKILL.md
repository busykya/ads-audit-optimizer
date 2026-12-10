---
name: marketing-data-import
description: Import the user's marketing, sales, CRM or offline data from CSV, Excel, JSON, Google Sheets, PDF reports, or a live API / CRM / database connection; group the columns into categories, ask the user to label fields it can't understand, mask personal data, and find trends from created/modified timestamps. Use when the user uploads a file, says "import my data", "here's my export", "connect my CRM", "pull from my database", "set up an API feed", or when a platform has no connector.
---

# Marketing Data Import

Bring the user's own data into the audit, understand it, and say what to focus on.

## 1. Accept the data

Supported inputs:

| Input | How |
|---|---|
| CSV, TSV, TXT | read with pandas; detect delimiter and encoding (utf-8, utf-8-sig, latin-1) |
| Excel (.xlsx, .xls) | list sheets, ask which to use if more than one looks like data |
| JSON / NDJSON | flatten nested fields with dot notation |
| Google Sheets | Sheets/Drive connector, or ask for a CSV export |
| PDF reports | extract tables (pdf skill); confirm numbers with the user |
| Parquet | pandas |
| Live API / CRM / database | see `references/api-connections.md` |

Large files: profile a sample of up to 100k rows first, then run the full analysis.

## 2. Profile and mask

Run `scripts/profile_data.py <file> [--sheet NAME] [--out profile.json]`. It reports per column: type, % empty, unique count, sample values (masked), the suggested category and confidence, date columns and date range, and columns that look like personal data.

**Personal data**: columns that hold emails, phone numbers, names, street addresses, IP addresses, or government/payment IDs are masked in every output (e.g. `r***@gmail.com`, `+91 98•••••210`). Use them only for counting and matching (hash them if matching across files is needed). Never send them to web search or any outside service, and never show them unmasked.

## 3. Group columns into categories

Group every column into one category from `references/field-dictionary.md`:

Identity & dates · Campaign & source · Spend & cost · Delivery (impressions, reach, frequency) · Engagement (clicks, CTR, views) · Conversions & leads · Revenue & value · Customer & CRM stage · Product & catalogue · Geography & location · Device & platform · Offline channel · Personal data (masked) · Unclear

Show the user a short table: category → columns → what it lets us analyse. Then **suggest what to focus on** based on what is present, for example:
- spend + conversions by campaign → efficiency and waste analysis
- lead stage + source → which channels bring leads that actually close
- created dates + source → trend and seasonality by channel
- store / location + sales → local and offline performance
- no cost column → "add cost to measure ROI per channel"

## 4. Unclear fields

For columns the script marks Unclear or low confidence, ask the user. Use the structured question tool:
- single-select with 2–4 suggested meanings from the dictionary (best guess first), plus "Something else (type it)" and "Ignore this column"
- group several unclear columns in one round (max 4 questions per round)

Example: `Column "src_cd" (values: FB, GGL, WOM, EXPO)` → options: Lead source / Campaign code / Sales rep code / Something else.

Save the answers to the business profile `field_labels` so the next import maps them automatically.

## 5. Trends from timestamps

Use created, modified, closed, order and event dates:
- volume and value by week/month, by source/channel
- growth rate period over period, and same period last year if data covers it
- seasonality (month of year, day of week, hour of day)
- time to convert (created → closed/won), and how it differs by channel
- stale records (modified long ago, still open) → nurture opportunity
- sudden breaks (a source going to zero, a spike) with the date it happened

Feed the trends to the audit report and tailor advice to them (e.g. "Leads from events convert in 12 days vs 41 for Meta; your Q4 peak starts in October, so shift budget from mid-September").

## 6. Hand back

Produce a clean, normalised table (standard column names from the dictionary, the user's currency, consistent dates) and a summary for `marketing-audit`. Keep the original file unchanged.

## References

- `references/field-dictionary.md` — categories, standard names, and common header aliases
- `references/api-connections.md` — setting up live feeds from CRMs and databases
- `scripts/profile_data.py` — profiling, categorising, PII masking, date detection
