# Platform checklist (multi-select checkboxes)

Show as checkboxes in two groups. The user can tick any number. For each, note how data comes in.

## Online

| Platform | Data route (first choice → fallback) |
|---|---|
| Google Ads | Google Ads read-only audit connector → CSV export from Google Ads reports |
| Google Analytics 4 | GA4 connector (if present) → GA4 Explore export / Looker Studio CSV |
| Google Search Console | GSC connector → Performance CSV export |
| Google Business Profile | connector → Insights export; Semrush `local_presence` |
| Meta Ads (Facebook & Instagram) | Meta connector (read tools only) → Ads Manager CSV export |
| LinkedIn Ads | connector → Campaign Manager CSV |
| TikTok Ads | connector → CSV export |
| Microsoft (Bing) Ads | connector → CSV export |
| YouTube | via Google Ads / YouTube Studio export |
| X / Pinterest / Snapchat / Reddit Ads | CSV export |
| SEO (organic) | Semrush (`organic_research`, `site_audit`, `position_tracking`) |
| AI search visibility | Semrush `aio_prompt_tracking` |
| Email / SMS / WhatsApp | Mailchimp, Klaviyo, HubSpot, etc. connector → CSV export |
| Marketplaces | Amazon, Flipkart, etc. → seller report exports |
| Affiliates / influencers | spreadsheet |
| Website / ecommerce platform | Shopify, WooCommerce → order export |
| CRM | HubSpot, Salesforce, Zoho, Pipedrive → connector or API (see `marketing-data-import`) |

## Offline

| Channel | Data route |
|---|---|
| Events & trade shows | spreadsheet of events, cost, leads captured |
| Print (newspapers, magazines, flyers, brochures) | spreadsheet; QR/promo code redemptions |
| Outdoor (billboards, transit, hoardings) | spreadsheet; location + dates for geo lift |
| Direct mail | spreadsheet; promo code or unique URL redemptions |
| Radio / TV | spreadsheet of flights; spot schedule for time-based lift |
| Retail / in-store (POS, footfall, visual merchandising) | POS export, footfall counter |
| Local community & sponsorships | spreadsheet |
| Partnerships & co-marketing | spreadsheet |
| Word of mouth & referrals | referral program export, "how did you hear about us" field in CRM |
| Field sales / cold calling / telemarketing | CRM activities export |
| Sampling & demos | spreadsheet |

See `offline-marketing` for audits and ideas for these channels.
