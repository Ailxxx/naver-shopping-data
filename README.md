# Naver Shopping Data & Coupang Price Comparison Data (naver-shopping-data)

[![Naver Data Portal](https://img.shields.io/badge/Naver%20Data%20Portal-kordatafeed.com-0284c7?style=flat-square)](https://kordatafeed.com)
[![Schema](https://img.shields.io/badge/Schema-102%20Fields%20%C2%B7%20Parquet%20%26%20API-10b981?style=flat-square)](https://kordatafeed.com/schema.html)
[![Zero-PII](https://img.shields.io/badge/Compliance-100%25%20Public%20Web%20%C2%B7%20Zero--PII-22c55e?style=flat-square)](https://kordatafeed.com/compliance.html)

Production **Naver data**, **Naver Shopping data (`네이버 쇼핑 데이터`)**, search keyword ad-slot rankings, and **Naver vs. Coupang price comparison data** across **50,000,000+ South Korean e-commerce SKUs** — maintained by **[KorDataFeed](https://kordatafeed.com)**.

- **Interactive Live Naver Data Terminal:** https://kordatafeed.com
- **Full 4-Suite Data Dictionary & REST API Docs:** https://kordatafeed.com/schema.html
- **4-Suite Parquet Full Open Sample Repo:** https://github.com/Ailxxx/naver-shopping-korea-ecommerce-dataset
- **Enterprise Feed / API Inquiries:** `data@kordatafeed.com`

---

## Included Naver Data Samples & Python Toolkit

| File | Rows | Columns | Coverage |
| :--- | ---: | ---: | :--- |
| `data/naver_shopping_search_ads_data_1000rows.csv` | `1,000` | `24` | **Naver Shopping search keyword data**: organic slot rank vs. paid sponsored ad (`is_sponsored_ad`), card price, recent purchase velocity, review counts |
| `data/naver_vs_coupang_price_data_1000rows.csv` | `1,000` | `22` | **Cross-marketplace price parity data**: entity-matched `catalog_group_id` comparing Naver BrandStore/SmartStore vs. **Coupang**, **Gmarket**, **11st**, **SSG**, **LotteON** |
| `naver_data_loader.py` | — | — | Zero-dependency Python loader & summary profiler for Naver Shopping & Coupang price spread analysis |

## Quick Usage

```bash
python naver_data_loader.py
```

For automated daily/hourly **Zstd Parquet** cloud delivery (`AWS S3` / `Snowflake` / `GCS`) or sub-second **Naver Shopping & SmartStore REST API** access, visit **https://kordatafeed.com** or email `data@kordatafeed.com`.
