# GA4 Product Funnel Analysis

**Question:** only 0.98% of the Google Merchandise Store's sessions end in a purchase — where is the funnel losing people, and what should the team fix first?
**Answer:** 80% of sessions never see a product — leaning a site problem rather than a traffic one — and three landing pages whose visitors leave at once are the first fix; after that, 65% of carts are abandoned before checkout.

[![tests](https://github.com/guiarpi/ga4-product-analytics/actions/workflows/tests.yml/badge.svg)](https://github.com/guiarpi/ga4-product-analytics/actions/workflows/tests.yml)

**[→ View the live interactive dashboard](https://guiarpi.github.io/ga4-product-analytics/dashboard.html)**

[![Dashboard preview](assets/dashboard-preview.png)](https://guiarpi.github.io/ga4-product-analytics/dashboard.html)

A product-analytics study of Google's public GA4 BigQuery export (26 Nov 2020 – 31 Jan 2021): SQL in BigQuery, metrics and statistics in pandas and SciPy, an interactive dashboard, and an LLM-written product brief whose every number traces back to the computed results.

---

## Key findings

From 267,358 sessions (26 Nov 2020 – 31 Jan 2021) in the [public obfuscated GA4 sample](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=ga4_obfuscated_sample_ecommerce). The sample starts on 1 Nov, but `add_to_cart` is not recorded on 20 of the 25 days before 26 Nov while purchases continue, so those days are left out (Section 2). The rates and the method transfer; the absolute figures are illustrative.

- **Discovery is the largest loss.** Only 20.3% of sessions see any product; 213,045 sessions (79.7%) leave without seeing one. Session-to-purchase conversion is 0.98%.
- **Leaning site, not traffic — but borderline.** Every channel loses at least 70% of its sessions before a product. Product reach runs from 20.2% (cpc) to 29.8% (referral), a 9.6pp spread against a 10pp decision threshold. Markets are even more alike: across the 16 countries with at least 1% of sessions it runs from 18.5% (Germany) to 21.3% (Italy), a 2.8pp spread — unusually uniform, which may partly reflect the sample's obfuscation.
- **Three landing pages are the concrete target — and a fourth was a tracking gap.** Four pages take 70,226 landings (26% of sessions) and show a product to 7.4–11.7% of them, against 20.3% site-wide. Diagnosed week by week: the Apparel and Drinkware listings and `store.html` work for visitors who reach them from inside the site (26.0–37.8% see a product), but landing visitors leave at once and 64% of them carry no channel tag — the gap is in who lands there. On the Dino Game Tee page, `view_item` was silent from 30 Nov to 17 Jan while visitors behaved as usual: a measurement gap, not lost views. Bringing the three real pages to the site rate is worth ~315 orders, **$11.1k–$22.2k** over the window.
- **Most carts are abandoned — and some come back on their own.** 65% of carting sessions (9,292 of 14,268) never begin checkout, the largest loss once a shopper has shown purchase intent. With no campaign, 7.6% of carts abandoned before checkout (95% CI 7.0–8.2%) are followed by a purchase from the same user within 7 days: the baseline a recovery campaign has to beat.
- **Six product-type listing pages cart below average.** Against a 29.7% product-type average, 6 of 12 sit below with 95% confidence; Bags, Women's and Men's / Unisex hold 1,054 of the 1,678 carts at stake. Price is a confounder: items at $10–20 are carted at 16.3%, items at $30–50 at 8.7%.
- **January converted less than December.** Saw → carted fell from 30.3% to 19.6% and session → purchase from 1.15% to 0.69%, both beyond their 95% intervals; December is the holiday season, so the change may be seasonal.
- **Next-week return is low, and lower for December's new users.** Cohorts are new users only (the 4.2% already known before the window come back at 16.8% and would inflate the first weeks). Week-1 return averages 3.3% against an 8% planning target; January cohorts return more than December's (3.5% vs 3.2%, +0.3pp, beyond the 95% interval), within every channel rather than through a change in mix. December is the holiday season, so the gap is likely seasonal.
- **Returning sessions buy at 4.5× the rate of new ones** (2.34% vs 0.52%) — partly self-selection, so re-engaged users are sized between the two rates.
- **Device is not the lever:** purchase rates differ by 0.06pp across desktop, mobile and tablet (χ² p = 0.315).

---

## The analysis, section by section

The notebook, the dashboard and this README share one numbering: one question per section, answer first.

| # | Question | What is computed |
|---|---|---|
| 1 | **Setup and data** | Config, date range, event inventory |
| 2 | **Data quality — read before the numbers** | What untagged sessions are (short, not bots); `view_item` as a list impression; why `session_start` events (267,443) exceed sessions (267,358): 85 repeated starts in 78 sessions; why the window starts on 26 Nov (add-to-cart tracking) |
| 3 | **Where does the funnel leak?** | The sequential session funnel, revenue, landing pages with a page / tracking / entry-traffic diagnosis, time to convert, purchases outside the funnel and abandoned carts bought later, what changed from December to January |
| 4 | **Is it the traffic?** | The funnel by the session's own channel and by country, each with a chi-square test and Cramér's V |
| 5 | **Is it the device?** | The funnel by device, with Wilson intervals and a chi-square test |
| 6 | **Where in the catalogue?** | Shoppers funnel; seen → carted by product-type listing page (flagged only when the whole 95% interval is below average); price bands |
| 7 | **Do they come back?** | Weekly cohort retention of new users (users already known before the window left out, censored cells blank, partial first week excluded), its trend (tested, then split into channel mix and within-channel change), new vs returning |
| 8 | **What should we do?** | Three recommendations in one format: problem, action, sized revenue, metric and target, how long its test needs, confidence, main risk |
| 9 | **AI-written product brief** | The computed results and verdicts, as JSON, to an LLM; the brief is checked against them and embedded in the dashboard |

The dashboard is static HTML with interactivity: a funnel segment menu (all, excluding untagged, new, returning, each device, each channel, the largest countries), a revenue-opportunity calculator, sort and view toggles, sortable tables and collapsible caveats.

---

## Limitations

- **Obfuscated public sample.** Google masks or deletes some values (`<Other>`, `(data deleted)`, `(not set)`); findings need validation on production data.
- **Add-to-cart tracking starts late in the sample.** `add_to_cart` is missing on most days from 1 to 25 Nov 2020, so the window starts on 26 Nov; the check runs on every build and warns if a gap appears inside the window.
- **No session-level traffic-source fields in the 2020 schema.** The session's channel is taken from the `medium` event parameter; 28% of sessions carry none. It agrees with GA4's user-level first-touch medium in only 51.0% of sessions.
- **Price, but no cost or margin.** Item list prices are present and used for the price bands; there is no cost, margin, discount or stock data, so revenue is not profit.
- **Untagged and very short sessions.** 28% of sessions have no channel tag; 95% of them have a `page_view` (tagged sessions: 93%). The checks in Section 2 show they behave like ordinary short sessions rather than bots, but GA4's own bot filtering cannot be inspected.
- **No user-ID stitching.** `user_pseudo_id` is a cookie: a person on two devices, or who clears cookies, counts as two users, so "new" sessions and next-week return are understated for real people.
- **Listing pages, not product categories.** `item_category` records where a product was shown (384 of 412 products appear under more than one), and 33% of `view_item` events carry no items at all.
- **Session-scoped funnel.** 996 purchasing sessions fall outside the sequential funnel. Only 231 of them follow a cart from an earlier session of the same user; 643 show no cart in the window at all (a cart before it, another device or cookie, or a tracking gap — the data cannot tell which). 260 funnel purchases record no revenue.
- **The AI brief is not deterministic.** Each run can word things differently. The prompt forbids contradicting the computed verdicts; a draft that uses forbidden wording ("confirms", "failing", "benchmark", product-page claims) is sent back once for a rewrite (`brief_checks.py`), and every number in the brief is checked against the context it was given. Still, the dashboard's computed sections are the source of truth.

---

## What's next

Planned, not built — details in the [roadmap](docs/future_enhancements.md):

- **A tracking monitor in the weekly build (E14):** both tracking gaps here were found by hand; this flags a silent event or page automatically.
- **Open questions in the findings (E15–E19):** listing pages compared within price bands; where the untagged landings come from; a user-level funnel beside the session one; site search vs browsing; promotions and banners.
- **A Power BI version (E7):** build guide and data export ready.

---

## Metric glossary

| Term | Meaning here |
|---|---|
| **Session** | One (`user_pseudo_id`, `ga_session_id`) pair. |
| **Sequential conversion** | A session counts at a step only if it reached every earlier step in order, within the same session — as a closed funnel does in GA4. |
| **Saw products** | The session has a `view_item` event; in this export that is mostly a product list, not a product page. |
| **Listing page** | The `item_category` a product was shown under: a product type (Hats), brand (Google), collection (Sale) or parent page (Apparel). |
| **Seen → carted** | Of sessions that saw a listing page's products, the share that carted one of them (the item with a quantity) after the first sighting. |
| **Site average / product-type average** | Pooled, volume-weighted rate across the rows being compared. Internal comparisons only — no external benchmarks are used. |
| **Carts at stake** | Extra carting sessions a listing page would gain at the average rate; counted only for pages whose whole 95% interval is below it. |
| **Next-week return (Week-1)** | Share of a weekly cohort with any session in the next Monday-anchored calendar week — a 1–13-day window. Close to D7 retention, but not the same. |
| **Unattributed / untagged session** | A session with no `medium` on any event, shown as `(not set)` in channel tables. |
| **New vs returning** | New when GA4's `ga_session_number` is 1 (first session on that cookie ever), otherwise returning. |
| **95% interval** | Wilson score interval on a rate; flags and "significant" use it, sizes use the point estimate. |

---

## What's in this project

| File | Description |
|---|---|
| `ga4_funnel_analysis.ipynb` | The analysis, Sections 1–9, with every query shown and each chart saved as a static image so it renders on GitHub |
| `dashboard.html` | The interactive dashboard — [live on GitHub Pages](https://guiarpi.github.io/ga4-product-analytics/dashboard.html), or open the file locally; works offline |
| `generate_dashboard.py` | Runs the queries, computes every number and verdict, renders `dashboard.html` (`--dry-run` estimates the bytes each query would scan) |
| `queries.py` | All SQL, shared by the notebook and the dashboard |
| `metrics.py`, `stats_utils.py` | Pure calculations: flags, carts at stake, listing levels, landing-page targets, mix decomposition; Wilson intervals, chi-square, Cramér's V |
| `charts.py` | Plotly figures, shared by the notebook and the dashboard |
| `templates/` | The page (Jinja2): layout, CSS and the narrative's conditional wording |
| `md_render.py` | Escapes and renders the AI brief's markdown for the page |
| `brief_checks.py` | Wording checks on the AI brief (a draft that breaks a rule is sent back once) |
| `config.py` | Project, dataset, date window and query cost cap — all overridable with environment variables |
| `tests/` | pytest suite — no BigQuery, credentials or network needed |
| `.github/workflows/tests.yml` | CI: lint and tests on Python 3.11–3.13 |
| `.github/workflows/regenerate_dashboard.yml`, `ci/`, `ci_utils.py` | Scheduled rebuild of the dashboard from BigQuery: keyless auth, cost-capped, commits only on a real change |
| `requirements.txt`, `requirements-dev.txt`, `requirements-lock.txt` | Dependencies as ranges; test tools; the exact versions behind the committed outputs |
| `product_brief_ga4_funnel.md`, `product_brief_context.json` | The reviewed AI brief and the exact context it was written from — written by Section 9, committed so the scheduled build can embed it |
| [`docs/DASHBOARD_GUIDE.md`](docs/DASHBOARD_GUIDE.md) | Runbook: regenerate, check, publish and adapt the dashboard |
| [`docs/future_enhancements.md`](docs/future_enhancements.md) | Roadmap: what was built (E1–E13) and what is planned (E14–E19, and a Power BI version, E7) |
| `index.html`, `.nojekyll`, `assets/` | GitHub Pages plumbing and the README screenshot |
| `LICENSE` | MIT |

---

## How to run

### Prerequisites

- Python 3.11 or later. The committed outputs were produced on Python 3.13; CI tests 3.11, 3.12 and 3.13.
- A Google Cloud project with the BigQuery API enabled; the public dataset is readable from any project.
- For the notebook's static chart images: [kaleido](https://pypi.org/project/kaleido/) and a local Chrome. Without them the charts stay interactive only.

### Install and authenticate

```bash
pip install -r requirements.txt
gcloud auth application-default login     # Application Default Credentials — no key file
```

`requirements.txt` lists version ranges. To reproduce the committed outputs exactly, install the pinned versions they were produced with instead — Python 3.13, recorded in `requirements-lock.txt`:

```bash
pip install -r requirements-lock.txt
```

### Set your project (and optionally your own data)

Nothing needs editing in code: `config.py` reads its settings from environment variables, shared by the notebook and the dashboard script.

```bash
export GA4_PROJECT_ID="your-gcp-project-id"   # runs (and pays for) the queries
```

If unset, it falls back to `GOOGLE_CLOUD_PROJECT`, then to your `gcloud` default project. The dataset and dates default to Google's public GA4 sample, 26 Nov 2020 – 31 Jan 2021 (the sample starts on 1 Nov; `add_to_cart` is missing before 26 Nov). To run on your own GA4 export instead:

```bash
export GA4_DATASET="your-project.analytics_123456789"
export GA4_DATE_START="20240101"   # YYYYMMDD, inclusive
export GA4_DATE_END="20240331"
```

Every query runs under a cost cap of 5 GB billed per query: BigQuery refuses, without charging, any query that would bill more. On the public sample the largest query scans about 1.6 GB, and a full dashboard run about 17 GB. A larger export may need a higher cap, and you can see what a run would scan before running it:

```bash
python generate_dashboard.py --dry-run     # free estimate per query; runs nothing
export GA4_MAX_BYTES_BILLED="20GB"         # raise the per-query cap if needed
```

Invalid values are rejected before any query runs. On your own data, review the dashboard's "About this dataset" block and the recommendation text, which describe the public sample.

### Run the notebook

```bash
jupyter notebook ga4_funnel_analysis.ipynb
```

Restart the kernel and run all cells. Sections 1–8 need no API key. Section 9 writes the AI brief with an LLM — choose one:

- **Anthropic Claude (paid):** `export ANTHROPIC_API_KEY=...` — key from [console.anthropic.com](https://console.anthropic.com).
- **Google Gemini (free tier):** `export GEMINI_API_KEY=...` and `pip install google-genai` — key from [aistudio.google.com](https://aistudio.google.com). Used only when Claude produced no brief. The default model is `gemini-3.5-flash`; override with `GEMINI_MODEL` ([current models](https://ai.google.dev/gemini-api/docs/models)).
- **Neither:** Section 9 is skipped; the committed dashboard keeps the brief it already embeds.

Keys are read from environment variables only — never paste one into the notebook, whose outputs are committed.

### Generate the dashboard

```bash
python generate_dashboard.py
```

Writes `dashboard.html`, a self-contained file (~5 MB, plotly.js embedded). If `product_brief_ga4_funnel.md` exists it is embedded, and flagged on the page if it was written from an older version of the analysis.

### Run the tests

```bash
pip install -r requirements.txt -r requirements-dev.txt
python -m pytest -q
```

The suite checks the SQL builders, statistics, flags, chart menus, templates and config validation, with no BigQuery access, credentials or network. GitHub Actions runs it with a pyflakes lint on every push and pull request.

---

## SQL patterns used

| Pattern | Where |
|---|---|
| `(SELECT value.int_value FROM UNNEST(event_params) …)` | Session ID, medium, page path and engagement from the nested parameters |
| Sequential step flags (`ts_v >= ts_s AND …`) | Enforcing step order within a session |
| `_TABLE_SUFFIX BETWEEN` | Partition pruning: only the window's daily tables are scanned |
| `FROM events_*, UNNEST(items)` | Item-level grain for listing pages and price bands |
| `ARRAY_AGG(x IGNORE NULLS ORDER BY ts, x LIMIT 1)` | A session's first medium and landing page, deterministically |
| `GROUP BY GROUPING SETS` | Several data-quality splits from one scan |
| `PERCENTILE_CONT` / `PERCENTILE_DISC` windows | Exact medians, so every run gives the same page |
| `DATE_TRUNC(…, WEEK(MONDAY))` | Weekly cohort bucketing |
| `maximum_bytes_billed`, dry runs | Per-query cost cap and free size estimates |

All SQL is BigQuery Standard SQL and lives in `queries.py`.

---

## B2B SaaS translation

The funnel and retention logic carry over to product events; the event names, the session definition and the retention window need to be mapped to the product's own.

| GA4 event | SaaS analogue |
|---|---|
| `session_start` | Login / app open |
| `view_item` | Reaching a core feature |
| `add_to_cart` | First attempt at the core action |
| `begin_checkout` | Starting the key workflow, e.g. creating a first record |
| `purchase` | Activation — completing the key value moment |
| Next-week return | Early retention — closest to D7, but a calendar-week measure (1–13 days) |

---

## Tech stack

- **BigQuery** — Standard SQL on the GA4 export schema; partition pruning, cost cap, dry runs
- **Python** — pandas, SciPy (Wilson intervals, chi-square), google-cloud-bigquery
- **Plotly** — interactive charts; kaleido for the notebook's static images
- **Jinja2** — the dashboard page, autoescaped
- **Anthropic API / Google Gemini** — the AI-written brief (Gemini free tier supported)
- **pytest, pyflakes, GitHub Actions** — tests and lint on every push; a weekly, keyless (Workload Identity Federation) rebuild of the dashboard
- **GitHub Pages** — hosts the dashboard
