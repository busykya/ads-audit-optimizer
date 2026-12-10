#!/usr/bin/env python3
"""Profile a marketing data file: categorise columns, detect dates, mask personal data.

Usage: python3 profile_data.py FILE [--sheet NAME] [--out profile.json] [--sample 100000]
Supports CSV/TSV/TXT, Excel, JSON/NDJSON, Parquet. Needs pandas (and openpyxl for .xlsx).
Prints a JSON profile. Never prints personal data unmasked.
"""
import argparse, json, re, sys
import pandas as pd

ALIASES = {
    "Identity & dates": ["date", "day", "reportdate", "datestart", "period", "week", "month", "created", "createdat",
                          "createdate", "createdon", "createdtime", "leadcreated", "signupdate", "modified", "updatedat",
                          "lastmodified", "lastmodifieddate", "updatedon", "closedate", "closedat", "wondate",
                          "convertedat", "id", "leadid", "dealid", "orderid", "contactid"],
    "Campaign & source": ["source", "utmsource", "leadsource", "channel", "medium", "utmmedium", "campaign",
                           "campaignname", "utmcampaign", "adgroup", "adset", "adsetname", "adgroupname", "ad", "adname",
                           "creative", "creativename", "keyword", "searchterm", "query", "origin", "howdidyouhear"],
    "Spend & cost": ["spend", "cost", "amountspent", "mediacost", "budget", "dailybudget", "lifetimebudget", "budgetspent"],
    "Delivery": ["impressions", "impr", "reach", "uniquereach", "frequency"],
    "Engagement": ["clicks", "linkclicks", "clicksall", "outboundclicks", "ctr", "cpc", "avgcpc", "costperclick",
                    "sessions", "visits", "videoviews", "thruplays", "views", "engagements"],
    "Conversions & leads": ["conversions", "results", "conv", "purchases", "leads", "signups", "actions", "cpa",
                             "costperresult", "costperconversion", "cpl", "conversionrate", "convrate", "cvr"],
    "Revenue & value": ["revenue", "convvalue", "conversionvalue", "purchasevalue", "sales", "amount", "dealvalue",
                         "ordertotal", "roas", "purchaseroas", "aov", "averageordervalue", "value", "total"],
    "Customer & CRM stage": ["stage", "lifecyclestage", "dealstage", "status", "leadstatus", "pipelinestage", "owner",
                              "salesrep", "assignedto", "customertype", "segment", "newvsreturning"],
    "Product & catalogue": ["product", "sku", "productname", "item", "category", "qty", "quantity", "units"],
    "Geography & location": ["country", "state", "city", "region", "zip", "pincode", "postalcode", "store", "branch",
                              "location"],
    "Device & platform": ["device", "devicetype", "platform", "os", "placement", "browser"],
    "Offline channel": ["offlinechannel", "eventname", "event", "publication", "billboardid", "flyercode", "promocode",
                         "coupon", "storeid", "referralcode", "footfall", "walkins"],
    "Personal data": ["email", "emailaddress", "phone", "mobile", "contactnumber", "firstname", "lastname", "fullname",
                       "name", "address", "street", "ip", "ipaddress", "aadhaar", "pan", "ssn", "card", "cardnumber"],
}
LOOKUP = {a: cat for cat, al in ALIASES.items() for a in al}
EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", re.I)
PHONE = re.compile(r"^\+?[\d\s\-()]{8,16}$")
IP = re.compile(r"^\d{1,3}(\.\d{1,3}){3}$")


def norm(h):
    return re.sub(r"[^a-z0-9]", "", str(h).lower())


def mask(v):
    s = str(v)
    if EMAIL.match(s):
        u, d = s.split("@", 1)
        return u[:1] + "***@" + d
    if len(s) <= 4:
        return "*" * len(s)
    return s[:2] + "•" * (len(s) - 4) + s[-2:]


def load(path, sheet, nrows):
    p = path.lower()
    if p.endswith((".xlsx", ".xlsm", ".xls")):
        xl = pd.ExcelFile(path)
        return pd.read_excel(xl, sheet_name=sheet or xl.sheet_names[0], nrows=nrows), xl.sheet_names
    if p.endswith(".parquet"):
        return pd.read_parquet(path).head(nrows), None
    if p.endswith((".json", ".ndjson", ".jsonl")):
        try:
            df = pd.read_json(path, lines=p.endswith(("ndjson", "jsonl")))
        except ValueError:
            df = pd.json_normalize(json.load(open(path)))
        return df.head(nrows), None
    for enc in ("utf-8-sig", "utf-8", "latin-1"):
        try:
            return pd.read_csv(path, sep=None, engine="python", encoding=enc, nrows=nrows), None
        except UnicodeDecodeError:
            continue
    raise SystemExit("Could not read file")


def classify(name, s):
    key = norm(name)
    vals = s.dropna().astype(str).head(200)
    if len(vals):
        if vals.map(lambda x: bool(EMAIL.match(x))).mean() > 0.6:
            return "Personal data", "high", "values look like emails"
        if vals.map(lambda x: bool(IP.match(x))).mean() > 0.6:
            return "Personal data", "high", "values look like IP addresses"
        if key not in LOOKUP and vals.map(lambda x: bool(PHONE.match(x)) and sum(c.isdigit() for c in x) >= 10).mean() > 0.6:
            return "Personal data", "medium", "values look like phone numbers"
    if key in LOOKUP:
        return LOOKUP[key], "high", "header matches dictionary"
    for alias, cat in sorted(LOOKUP.items(), key=lambda kv: -len(kv[0])):
        if len(alias) >= 4 and alias in key:
            return cat, "medium", f"header contains '{alias}'"
    if is_date(s):
        return "Identity & dates", "medium", "values parse as dates"
    return "Unclear", "low", "no header or value match"


def is_date(s):
    if pd.api.types.is_datetime64_any_dtype(s):
        return True
    if s.dtype != object:
        return False
    sample = s.dropna().astype(str).head(100)
    if sample.empty:
        return False
    parsed = pd.to_datetime(sample, errors="coerce", format="mixed")
    return parsed.notna().mean() > 0.8


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--sheet")
    ap.add_argument("--out")
    ap.add_argument("--sample", type=int, default=100000)
    a = ap.parse_args()
    df, sheets = load(a.file, a.sheet, a.sample)
    cols, by_cat, dates = [], {}, {}
    for c in df.columns:
        s = df[c]
        cat, conf, why = classify(c, s)
        pii = cat == "Personal data"
        samples = [mask(v) if pii else str(v)[:60] for v in s.dropna().unique()[:3]]
        entry = {"column": str(c), "category": cat, "confidence": conf, "reason": why,
                 "dtype": str(s.dtype), "empty_pct": round(float(s.isna().mean() * 100), 1),
                 "unique": int(s.nunique()), "samples": samples, "personal_data": pii}
        if cat == "Identity & dates" and is_date(s):
            d = pd.to_datetime(s, errors="coerce", format="mixed")
            dates[str(c)] = {"min": str(d.min()), "max": str(d.max())}
            entry["date_range"] = dates[str(c)]
        cols.append(entry)
        by_cat.setdefault(cat, []).append(str(c))
    out = {"file": a.file, "sheets": sheets, "rows_profiled": len(df), "columns": cols,
           "by_category": by_cat, "date_columns": dates,
           "unclear": by_cat.get("Unclear", []) + [e["column"] for e in cols if e["confidence"] == "low" and e["category"] != "Unclear"],
           "personal_data_columns": by_cat.get("Personal data", [])}
    text = json.dumps(out, indent=2, default=str)
    if a.out:
        open(a.out, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
