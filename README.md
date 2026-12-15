# Naver Shopping Data & Real-Time API (`naver-shopping-data`)

[![Live API Console](https://img.shields.io/badge/Live_API_Console-30_Free_Trial_Credits-0284c7?style=flat-square)](https://api.kordatafeed.com/app/)
[![OpenAPI Docs](https://img.shields.io/badge/OpenAPI_Docs-5_Naver_Endpoints-10b981?style=flat-square)](https://api.kordatafeed.com/docs)
[![Portal](https://img.shields.io/badge/Portal-kordatafeed.com-0ea5e9?style=flat-square)](https://kordatafeed.com)
[![Compliance](https://img.shields.io/badge/Compliance-Zero_PII_%C2%B7_Non--MNPI-22c55e?style=flat-square)](https://kordatafeed.com/compliance.html)

Production **Naver data**, **Naver Shopping data (`네이버 쇼핑 데이터`)**, keyword ad-slot rankings, and **Naver vs. Coupang price comparison data** across **50,000,000+ South Korean e-commerce SKUs** — maintained by **[KorDataFeed](https://kordatafeed.com)**.

---

## Live Real-Time API Console (`api.kordatafeed.com`)

Need live JSON instead of static snapshots? **[KorDataFeed Real-Time Naver API Console](https://api.kordatafeed.com/app/)** exposes **5 independent HTTP endpoints** for production Naver Shopping, SmartStore (3P), BrandStore (1P), and cross-marketplace pricing workflows:

| Endpoint | Module | Key Structured Output |
| :--- | :--- | :--- |
| `POST /api/v1/naver/search` | **Keyword Search & Ads** | Organic SERP ranks, paid sponsored ad flags (`is_sponsored_ad`), card prices, review & order counts |
| `POST /api/v1/naver/parity` | **Cross-Marketplace Parity** | Catalog-matched live prices & seller offers across Naver, Coupang, Gmarket, 11st, SSG & LotteON |
| `POST /api/v1/naver/detail` | **Variant Stock Detail** | SmartStore & BrandStore SKU details, full child-option (color/size) exact stock quantities & shipping |
| `POST /api/v1/naver/benefits` | **Regular Coupons & 6-Tier NPay** | Downloadable coupons, 6-tier Naver Pay (NPay) point breakdown, card promos & buyer net effective price |
| `POST /api/v1/naver/mega-coupon` | **Hidden Mega Coupons** | Store-follow / brand event mega coupons, spend thresholds & validity windows |

- **Free Trial Console:** Register with email verification at **https://api.kordatafeed.com/app/** to receive **30 free trial credits** and test all 5 endpoints directly in the browser or via API key.
- **Interactive OpenAPI / Swagger Docs:** **https://api.kordatafeed.com/docs**
- **Billing & Cache Rules:** **Charge only on `200 OK`** — failed upstream calls trigger automatic instant credit refund. Repeated calls with identical parameters within **180s** hit cache at **0 credits** (`X-Cache-Status: HIT`).
- **Quick Python Example (`requests.post`):**

```python
import requests

resp = requests.post(
    "https://api.kordatafeed.com/api/v1/naver/detail",
    headers={"X-API-Key": "kdf_live_YOUR_API_KEY"},
    json={"url": "https://brand.naver.com/dailylike/products/5304266139"},
    timeout=30,
).json()
print(resp["data"]["sale_price_krw"], resp["data"]["total_stock"], resp["credits_charged"])
```

---

## Included Disjoint Sample Files & Python Loader

| File | Rows | Columns | Coverage |
| :--- | ---: | ---: | :--- |
| `data/naver_shopping_search_ads_data_1000rows.csv` | `1,000` | `24` | **Naver Shopping keyword search data**: organic slot rank vs. paid sponsored ad (`is_sponsored_ad`), card price, trailing purchase velocity, review counts |
| `data/naver_vs_coupang_price_data_1000rows.csv` | `1,000` | `22` | **Cross-marketplace price parity data**: entity-matched `catalog_group_id` comparing Naver BrandStore/SmartStore vs. **Coupang**, **Gmarket**, **11st**, **SSG**, **LotteON** |
| `naver_data_loader.py` | — | — | Zero-dependency Python loader & summary profiler for Naver Shopping and Coupang price spread analysis |

### Quick Local Sample Check

```bash
python naver_data_loader.py
```

- **Full 4-Suite Parquet Sample Repository:** https://github.com/Ailxxx/naver-shopping-korea-ecommerce-dataset

---

## Official Links, Schema & Citations

- **Live API Console (30 Free Trial Credits):** https://api.kordatafeed.com/app/
- **OpenAPI / Swagger Reference:** https://api.kordatafeed.com/docs
- **Official Portal & Live 4-Table Preview:** https://kordatafeed.com
- **Naver Shopping API Guide (EN / ZH):** https://kordatafeed.com/naver-shopping-api.html · https://kordatafeed.com/zh/naver-crawler-api.html
- **102-Field Data Dictionary & Compliance (Zero PII / Non-MNPI):** https://kordatafeed.com/schema.html · https://kordatafeed.com/compliance.html
- **CERN Zenodo Permanent DOIs:** [`10.5281/zenodo.25132075`](https://doi.org/10.5281/zenodo.25132075) · [`10.5281/zenodo.25132079`](https://doi.org/10.5281/zenodo.25132079)
- **Enterprise Bulk Parquet (S3 / Snowflake) & Custom QPS:** `data@kordatafeed.com` (custom licensing scoped by coverage, cadence, and QPS)

*Keywords: naver scraper, naver api, naver shopping api, naver smartstore api, naver crawler, Naver 爬虫 API, 네이버 쇼핑 크롤링 API, 스마트스토어 데이터.*
