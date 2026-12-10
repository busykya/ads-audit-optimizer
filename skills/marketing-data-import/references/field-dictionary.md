# Field dictionary

Match headers case-insensitively after removing spaces, underscores, dashes and dots. Use aliases first, then values (e.g. values that look like emails → Personal data; ISO dates → Dates).

| Category | Standard name | Common aliases |
|---|---|---|
| Identity & dates | date | day, report_date, date_start, period, week, month |
| | created_at | created, create_date, created_on, createdtime, lead_created, signup_date |
| | modified_at | modified, updated_at, last_modified, lastmodifieddate, updated_on |
| | closed_at | close_date, won_date, converted_at, closedate |
| | record_id | id, lead_id, deal_id, order_id, contact_id |
| Campaign & source | source | utm_source, lead_source, source, channel, medium, hs_analytics_source, origin, how_did_you_hear |
| | medium | utm_medium |
| | campaign | campaign_name, utm_campaign, campaign |
| | ad_group | ad_set, adset_name, ad_group_name |
| | ad | ad_name, creative, creative_name |
| | keyword | search_term, query, keyword_text |
| Spend & cost | spend | cost, amount_spent, spend_inr, spend_usd, media_cost, budget_spent |
| | budget | daily_budget, lifetime_budget |
| Delivery | impressions | impr, impressions |
| | reach | reach, unique_reach |
| | frequency | frequency |
| Engagement | clicks | link_clicks, clicks_all, outbound_clicks |
| | ctr | click_through_rate |
| | cpc | avg_cpc, cost_per_click |
| | sessions | visits, sessions |
| | video_views | thruplays, views |
| Conversions & leads | conversions | results, conv, purchases, leads, signups, actions |
| | cpa | cost_per_result, cost_per_conversion, cpl |
| | conversion_rate | conv_rate, cvr |
| Revenue & value | revenue | conv_value, purchase_value, sales, amount, deal_value, order_total |
| | roas | purchase_roas, return_on_ad_spend |
| | aov | average_order_value |
| Customer & CRM stage | stage | lifecycle_stage, deal_stage, status, lead_status, pipeline_stage |
| | owner | sales_rep, assigned_to, owner |
| | customer_type | new_vs_returning, segment |
| Product & catalogue | product | sku, product_name, item, category |
| | quantity | qty, units |
| Geography & location | country, state, city, pincode | region, zip, postal_code, store, branch, location |
| Device & platform | device | device_type, platform, os, placement |
| Offline channel | offline_channel | event_name, publication, billboard_id, flyer_code, promo_code, coupon, store_id, referral_code, footfall |
| Personal data (mask) | email, phone, name, address, ip | email_address, mobile, contact_number, first_name, last_name, full_name, street, ip_address, aadhaar, pan, ssn, card |

When a header matches nothing and values don't make the type clear, mark it **Unclear** and ask the user.
