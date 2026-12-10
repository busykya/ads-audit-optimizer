# Live data from a CRM, database or API

Goal: pull fresh data on demand or on a schedule instead of re-uploading files. Read-only always.

## Order of preference

1. **An existing connector (MCP)** for the tool: HubSpot, Salesforce, Zoho, Pipedrive, Shopify, BigQuery, Postgres, Snowflake, Google Sheets, etc. Check what is connected; if missing, suggest connecting it.
2. **A read-only API token / database user** the user creates, used from a script in their environment (Claude Code) with the secret in an environment variable or secret manager. Never ask the user to paste a key into chat.
3. **A scheduled export** (CRM report emailed or saved to Drive/Sheets daily) when neither is possible.

## Setup steps to give the user

| Source | What to create | Scope |
|---|---|---|
| HubSpot | Private app token | crm.objects.contacts.read, crm.objects.deals.read |
| Salesforce | Connected app / integration user | read-only profile on Leads, Opportunities, Campaigns |
| Zoho CRM | Self client OAuth | ZohoCRM.modules.READ |
| Pipedrive | API token of a read-only user | — |
| Shopify | Custom app | read_orders, read_customers, read_products |
| Postgres / MySQL | DB user | SELECT on the needed tables or a view |
| BigQuery | Service account | BigQuery Data Viewer + Job User |
| Any REST API | API key | read endpoints only |

## What to pull

Only the fields the audit needs: created/modified/closed dates, source/UTM fields, campaign, stage, value, owner, location, and offline source fields. Exclude personal data columns unless needed for matching, and hash them if so.

Prefer a database **view** that already selects these fields, so the user controls exactly what is exposed.

## Incremental pulls

Use `modified_at > last_sync` to pull only changes. Store `last_sync` in the business profile. This also feeds trend detection.

## Real-time / scheduled

Pair with `marketing-monitoring` to run the pull on a schedule and raise alerts.
