# Business profile

Save after setup (with the user's OK) to memory or `business-profile.json` so the next session doesn't ask again. Never store personal customer data here.

```json
{
  "business_name": "",
  "industry": "",
  "sub_industry": "",
  "business_model": "",
  "region": "",
  "currency": "",
  "timezone": "",
  "platforms_online": [],
  "platforms_offline": [],
  "data_sources": [],
  "accounts": {"google_ads": "", "meta_ads": "", "ga4": "", "semrush_project": ""},
  "aov_or_deal_value": null,
  "gross_margin_pct": null,
  "close_rate_pct": null,
  "monthly_budget": null,
  "goal": "",
  "target_cpa": null,
  "target_roas": null,
  "excluded_terms": [],
  "competitors": [],
  "field_labels": {},
  "implementation_preference": "",
  "last_audit_date": ""
}
```

`field_labels` keeps the user's answers about unclear columns from `marketing-data-import`, so they're not asked again.
