# -*- coding: utf-8 -*-
"""Zero-dependency Python profiler for Naver Shopping search ads data & Coupang price parity data."""
import csv
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))

def profile_naver_shopping_data():
    p1 = os.path.join(HERE, "data", "naver_shopping_search_ads_data_1000rows.csv")
    with open(p1, "r", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    ads = sum(1 for r in rows if r["is_sponsored_ad"].lower() == "true")
    print(f"[Naver Shopping Search Data] Loaded {len(rows)} rows | Sponsored Ads: {ads} | Organic: {len(rows)-ads}")

    p2 = os.path.join(HERE, "data", "naver_vs_coupang_price_data_1000rows.csv")
    with open(p2, "r", encoding="utf-8-sig") as f:
        rows2 = list(csv.DictReader(f))
    ch_counts = Counter(r["marketplace_channel"] for r in rows2)
    print(f"[Naver vs. Coupang Parity Data] Loaded {len(rows2)} rows | Channels: {dict(ch_counts)}")

if __name__ == "__main__":
    profile_naver_shopping_data()
