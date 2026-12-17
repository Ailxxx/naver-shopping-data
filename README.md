# Naver Shopping Data & Real-Time API (`naver-shopping-data`)

[![Live API Console](https://img.shields.io/badge/Live_API_Console-30_Free_Trial_Credits-0284c7?style=flat-square)](https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en)
[![OpenAPI Docs](https://img.shields.io/badge/OpenAPI_Docs-5_Naver_Endpoints-10b981?style=flat-square)](https://api.kordatafeed.com/docs)
[![Portal](https://img.shields.io/badge/Portal-kordatafeed.com-0ea5e9?style=flat-square)](https://kordatafeed.com)
[![Compliance](https://img.shields.io/badge/Compliance-Zero_PII_%C2%B7_Non--MNPI-22c55e?style=flat-square)](https://kordatafeed.com/compliance.html)
[![Apify Store](https://img.shields.io/badge/Apify_Store-5_Naver_Actors-ff9013?style=flat-square)](https://apify.com/kordatafeed)

Production **Naver data**, **Naver Shopping data (`네이버 쇼핑 데이터`)**, keyword ad-slot rankings, and **Naver vs. Coupang price comparison data** across **50,000,000+ South Korean e-commerce SKUs** — maintained by **[KorDataFeed](https://kordatafeed.com)**.

---

<!-- KDF_LIVE_BENCHMARK_START -->
## Live Benchmark & Quick Try (2026-07-31 Naver API Sunset Ready)

> **2026-07-31 Naver Official Shopping Open API (`shop.json`) Sunset Notice:** Naver's legacy Shopping Search Open API shuts down permanently on **July 31, 2026**. **KorDataFeed** is unaffected and provides a zero-downtime drop-in replacement (organic vs. `is_ad` ranking, no 1,000-item cap, plus full SmartStore/BrandStore depth).

### Live Blind Benchmark (`brand.naver.com` Production SKUs)

Tested head-to-head on identical live BrandStore SKUs ([`dailylike/5304266139`](https://brand.naver.com/dailylike/products/5304266139) & [`popofancy/11314548029`](https://brand.naver.com/popofancy/products/11314548029)):

| Production Capability | KorDataFeed (Live Verified) | Common Naver Scrapers (Blind-Tested) |
| :--- | :--- | :--- |
| **210-Option Variant Stock (`dailylike`)** | **210 / 210 exact child SKUs** (`177` in stock, per-option `stock_quantity` & `addon_price_krw`) | **0 / 5 returned variants** (`options: null`, coarse total only, or `HTTP 404` on `brand.naver.com`) |
| **Hidden `알림받기` Voucher (`popofancy`)** | **Captured** (`TALK_FRIEND` 3% downloadable coupon, `20,000 KRW` min spend, `policy_no`, expiry) | **4 / 5 missed** hidden follower coupons (empty store data, missing fields, or `HTTP 404`) |
| **7-Tier NPay Net Price & Raw JSON** | **Full 7-tier NPay waterfall** (`12,900 -> 10,815 KRW` net) + **`include_raw=true`** unmodified JSON (`0` surcharge) | Missing NPay tiers / sticker price only; no unmodified raw upstream JSON passthrough |
| **Billing & Reliability** | **Charge only on `HTTP 200`** (auto-refund on failure · `180s` cache `0` cost · `$0` Direct API start fee) | High start fees (`$0.005/run`), `$4.99-$10/1K` stacked surcharges, or `65.6%` 30-day success / timeouts |

### Quick Try & Instant Onboarding

- 🚀 **Direct REST API (30 Free Trial Credits · Zero Start Fee):** [https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en](https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en)
- 💳 **Pay-Per-Event on Apify (`$2.99–$3.99/1K`, `$0.0005` flat start — 10x lower than `$0.005/GB` actors):** [https://apify.com/kordatafeed](https://apify.com/kordatafeed)
- 💬 **100K–1M+ QPD Volume Pricing / 5-Sec Raw JSON Proof (Send 1 SKU URL):** Telegram [`@shopee_naver_api`](https://t.me/shopee_naver_api) | Email [`data@kordatafeed.com`](mailto:data@kordatafeed.com)
<!-- KDF_LIVE_BENCHMARK_END -->

---

## Live Real-Time API Console (`api.kordatafeed.com`)

Need live JSON instead of static snapshots? **[KorDataFeed Real-Time Naver API Console](https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en)** exposes **5 independent HTTP endpoints** for production Naver Shopping, SmartStore (3P), BrandStore (1P), and cross-marketplace pricing workflows:

| Endpoint | Module | Key Structured Output |
| :--- | :--- | :--- |
| `POST /api/v1/naver/search` | **Keyword Search & Ads** | Organic SERP ranks, paid sponsored ad flags (`is_sponsored_ad`), card prices, review & order counts |
| `POST /api/v1/naver/parity` | **Cross-Marketplace Parity** | Catalog-matched live prices & seller offers across Naver, Coupang, Gmarket, 11st, SSG & LotteON |
| `POST /api/v1/naver/detail` | **Variant Stock Detail** | SmartStore & BrandStore SKU details, full child-option (color/size) exact stock quantities & shipping |
| `POST /api/v1/naver/benefits` | **Regular Coupons & 7-Tier NPay** | Downloadable coupons, 7-tier Naver Pay (NPay) point breakdown, card promos & buyer net effective price |
| `POST /api/v1/naver/mega-coupon` | **Hidden Mega Coupons** | Store-follow / brand event mega coupons, spend thresholds & validity windows |

- **Free Trial Console:** Register with email verification at **https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en** to receive **30 free trial credits** and test all 5 endpoints directly in the browser or via API key.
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