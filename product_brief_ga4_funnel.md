# Product Brief — GA4 Funnel Analysis

*Generated 2026-12-08 · Model: Gemini (gemini-3.5-flash) · Context v7 · Session-scoped funnel · 26 Nov 2020 – 31 Jan 2021 · [GA4 public e-commerce sample](https://console.cloud.google.com/marketplace/product/google-analytics-public-data/ga4_obfuscated_sample_ecommerce)*

---

## Executive Summary
The primary funnel drop-off occurs during product discovery: only 20.3% of sessions saw products (54,313 of 267,358 sessions), creating a 79.7% discovery loss (in B2B SaaS terms, moving from session login to feature discovery). Because the channel spread for product discovery is 9.6pp, this is diagnosed as borderline leaning toward an on-site issue rather than bad traffic quality. Post-intent drop-off is also high, with 65.1% of carting sessions abandoning before checkout. 

Note: This analysis is based on an obfuscated public dataset sample; findings and revenue estimates represent planning assumptions that require validation on production data.

## Key Findings
1. **Primary Leak occurs at Product Discovery:** Only 20.3% of sessions (54,313 of 267,358) reached the "saw products" step, representing a 79.7% drop-off from session start (B2B SaaS: session_start → login, view_item → feature discovery). Acquisition channel spread in list views is 9.6pp, which keeps the verdict borderline leaning toward an on-site navigation leak rather than traffic quality.
   - **So what:** Product managers should focus optimization on home/landing page navigation pathways rather than assuming acquisition channels are bringing in bad traffic.

2. **Listing Pages Underperform the Site Average:** Out of 12 ranked product-type listing pages, 6 sit below the 29.7% site product-type average with 95% confidence. Three listing pages—Bags (17.8% saw-to-cart), Women's (20.2%), and Men's / Unisex (26.4%)—account for 1,054 carts at stake out of 1,678 across all flagged listing pages.
   - **So what:** Merchandising and listing presentations on these three specific category pages need immediate auditing to recapture cart intent.

3. **High Post-Intent Cart Abandonment:** 65.1% of carting sessions (9,292 of 14,268 sessions) end without beginning checkout.
   - **So what:** Automated cart recovery flows targeted at identifiable users represent a significant quick-win recovery opportunity.

4. **Landing Page Gaps Driven by Tagging and Entry Traffic:** Four landing pages handle 70,226 landings with low product discovery. Three entry-traffic pages (/Google+Redesign/Apparel, /store.html, and /Google+Redesign/Lifestyle/Drinkware) lose landing visitors immediately despite converting at 26.1% to 37.8% when visitors reach them internally. A fourth page (/Google+Redesign/Apparel/Google+Dino+Game+Tee) suffered a silent tracking gap where `view_item` events were unrecorded from 30 Nov 2020 to 17 Jan 2021.
   - **So what:** Address untagged off-site links and search destinations sending low-intent traffic to entry pages, and establish monitoring alerts for missing tracking events rather than redesigning the pages.

## Hypotheses
1. **[MEDIUM confidence — The primary discovery leak is driven by on-site navigation structures rather than channel traffic quality]**
   - **Evidence:** Channel spread in saw-a-product rates is 9.6pp (under the 10.0pp analyst threshold for traffic quality problems), and saw-a-product rates across 16 country markets are uniform within a 2.8pp spread (18.5% to 21.3%).
   - **Confounder:** 33.0% of the discovery loss (27.9% of total sessions) sits in short `(not set)` sessions missing medium tags, whose visitor intent cannot be measured.

2. **[MEDIUM confidence — Sub-optimal listing presentation or item selection suppresses saw-to-cart conversion on flagged listing pages]**
   - **Evidence:** Bags (17.8%), Women's (20.2%), and Men's / Unisex (26.4%) show saw-to-cart conversion lower than the 29.7% product-type average with 95% confidence, putting 1,054 carts at stake across these three listing pages.
   - **Confounder:** Item price (higher price bands show lower carting rates, e.g., $30–50 at 8.7% vs $10–20 at 16.3%, with a price rank correlation of -0.39) and listing composition (whether products appear in broad, mixed lists seen by less targeted sessions).

3. **[LOW confidence — Automated re-engagement will elevate returning user conversion toward current returning-session rates]**
   - **Evidence:** Returning sessions convert to purchase at 4.5x the rate of new sessions (2.3% vs 0.5%, p < 0.001).
   - **Confounder:** Self-selection bias—users who return unprompted already possess higher inherent motivation and intent.

## Recommended Actions
1. **Fix Acquisition Traffic Intent and Audit Tracking Gaps**
   - **What:** Identify untagged inbound links and search results driving traffic to entry-traffic landing pages (/Google+Redesign/Apparel, /store.html, /Google+Redesign/Lifestyle/Drinkware) and redirect that traffic to higher-intent destinations. Set automated monitoring alerts on tracking gaps such as the one identified on /Google+Dino+Game+Tee.
   - **Why:** 3 entry-traffic pages account for 52,517 landings where internal visitors see products at 26.1%–37.8% but landing traffic leaves immediately. 1 page has a tracking gap masking 17,709 landings.
   - **Metric:** Sized at 315 additional orders and $11.1k–$22.2k in revenue (planning assumption: added product-viewing sessions convert at 50–100% of today's saw-to-purchase rate).

2. **Deploy Automated Cart Recovery and User Re-engagement**
   - **What:** Implement cart abandonment recovery campaigns for identifiable users and trigger re-engagement sequences to lift return visit rates.
   - **Why:** 65.1% of carting sessions (9,292 sessions) abandon before checkout. Week-1 return averages 3.3% against an 8.0% planning target.
   - **Metric:** Sized at 491 cart recovery orders generating $34.6k in revenue, plus $2.7k–$14.0k in revenue from user re-engagement (planning assumptions: 10.0% of abandoned carts reach checkout, and Week-1 return reaches the 8.0% planning target). Note that unassisted baseline recovery within 7 days is 7.6% (8.3% within 14 days).

3. **Audit Listing Pages for Low-Converting Categories**
   - **What:** Review product placement, sorting, and listing presentation for three underperforming category listing pages: Bags, Women's, and Men's / Unisex.
   - **Why:** These three listing pages account for 1,054 carts at stake out of 1,678 across all flagged pages, converting significantly below the 29.7% product-type average.
   - **Metric:** Sized at 194 orders and $6.8k–$13.7k in revenue (planning assumption: added carts behave like today's carts at the upper end).

## What to Measure Next
1. **Inbound Link and Search Query Audit:** Analyze external traffic sources, campaign tags, and landing page URLs for entry-traffic pages to separate untagged external links from internal discovery path failures.
2. **Listing Price vs. Placement Analysis:** Compare carting rates on Bags, Women's, and Men's / Unisex across narrow price bands ($10–20 vs $30–50) and list contexts (dedicated category lists vs broad featured lists) to isolate pricing effects from layout issues.
3. **Incremental Cart Recovery Experiment:** Run a controlled A/B holdout test on cart recovery messaging to measure incremental conversion lift over the 7.6% baseline 7-day unassisted recovery rate.