# Product Brief — GA4 Funnel Analysis

*Generated 2026-12-05 · Model: Gemini (gemini-3.5-flash) · Context v6 · Session-scoped funnel · 26 Nov 2020 – 31 Jan 2021 · [GA4 public e-commerce sample](https://console.cloud.google.com/marketplace/product/google-analytics-public-data/ga4_obfuscated_sample_ecommerce)*

---

## Executive Summary
The primary conversion leak is in product discovery, where 79.7% of sessions (213,045 of 267,358) drop off before viewing a product list. Acquisition channel performance shows a 9.6 percentage point spread in product view rates, leaning toward a site layout issue rather than traffic quality, while post-intent cart abandonment (65.1%) represents the largest secondary loss. Note that this dataset is an obfuscated public sample requiring validation on production data (for B2B SaaS applications, `session_start` maps to login, `view_item` to feature discovery, and `purchase` to core activation).

## Key Findings
1. **Product discovery is the largest funnel drop-off**
   - Only 20.3% of total sessions (54,313 of 267,358) reach product listings, resulting in a 79.7% initial loss. Across acquisition mediums, product view rates span 9.6 percentage points (organic at 25.5%, referral at 29.8%, direct `(none)` at 22.1%, and cpc at 20.2%).
   - **So what:** Prioritize getting logged-in/landing users to discover product listings over overhauling acquisition channels, as cross-market view rates are relatively uniform (a 2.8 percentage point spread across 16 countries).

2. **Cart abandonment drives major post-intent losses**
   - 65.1% of carting sessions (9,292 of 14,268) do not enter checkout. For sessions reaching checkout, 52.9% (2,630 of 4,976) complete a purchase.
   - **So what:** Intent is high once items are carted, making cart recovery the highest-leverage area to address post-discovery drop-off.

3. **Three category listing pages account for most underperforming carts at stake**
   - 6 of 12 ranked product-type listing pages convert below the 29.7% site product-type average with 95% confidence. The top 3—Bags (17.8%), Women's (20.2%), and Men's / Unisex (26.4%)—account for 1,054 of the 1,678 total carts at stake across flagged listing pages.
   - **So what:** Target list display optimizations specifically at Bags, Women's, and Men's / Unisex listing pages rather than neutral pages like Kids (28.2%).

4. **Entry-traffic landing pages underperform for initial session product discovery**
   - 4 top landing pages (70,226 total landings) yield saw-product rates far below the site's 20.3% rate. 3 pages representing 52,517 landings (/Google+Redesign/Apparel at 7.4%, /store.html at 8.8%, and /Google+Redesign/Lifestyle/Drinkware at 10.0%) suffer from high untagged landing traffic (62.6% to 72.9%) but perform when reached internally (26.1% to 37.8% saw products). 1 page (/Google+Redesign/Apparel/Google+Dino+Game+Tee, 17,709 landings) reflects a tracking gap where `view_item` events were unrecorded from 30 Nov 2020 to 17 Jan 2021.
   - **So what:** Fix incoming link tags and search targeting for entry traffic rather than redesigning functional page templates, and set automated alerts to resolve the Dino Tee tracking gap.

5. **Retention rate remains low with no active trend**
   - Average Week-1 return rate is 3.7% against an 8.0% target (a planning assumption input). Comparing Dec to Jan cohorts shows Week-1 returns shifted from 3.8% to 3.6% (change of -0.1 percentage points, 95% CI [-0.3, 0.0]), showing no statistically real change. Returning sessions convert to purchase at 2.3% versus 0.5% for new sessions (a 4.5x ratio).
   - **So what:** Re-engaging past sessions yields higher conversion rates, but self-selection means bringing users back will not automatically increase conversion by 4.5x.

## Hypotheses
1. **[MEDIUM confidence — The primary discovery leak is a site navigation problem rather than acquisition traffic quality]**
   - **Evidence:** The channel view rate spread is 9.6 percentage points (below the analyst-set 10.0 percentage point traffic-quality threshold), and geographic view rates across 16 countries show a narrow 2.8 percentage point spread (18.5% in Germany to 21.3% in Italy).
   - **Confounder:** 33.0% of the discovery loss sits in `(not set)` short sessions (27.9% of all sessions), whose user intent cannot be determined due to missing tags.

2. **[LOW confidence — Underperformance on Bags, Women's, and Men's / Unisex listing pages stems from item display composition rather than product pricing]**
   - **Evidence:** Bags (17.8%), Women's (20.2%), and Men's / Unisex (26.4%) convert significantly below the 29.7% site product-type average, holding 1,054 carts at stake.
   - **Confounder:** Price and list composition. The rank correlation between median listed price and listing cart rate is -0.39 (p = 0.205), and seen-to-carted rates drop to 8.7% for $30–50 items compared to 16.3% for $10–20 items. Furthermore, categories appearing in broad mixed lists are seen by less focused sessions.

3. **[LOW confidence — Low saw-product rates on entry-traffic landing pages are driven by misaligned external campaign links]**
   - **Evidence:** Entry-traffic landing pages convert well when reached from inside the site (26.1% to 37.8% saw products), but carry 62.6% to 72.9% untagged direct landing traffic.
   - **Confounder:** Who lands there. Landings on entry-traffic pages consist mostly of short, untagged sessions; if these represent automated or accidental visits, the reachable opportunity is smaller than sized.

## Recommended Actions
1. **Realign inbound links for entry-traffic landing pages and fix tracking gaps**
   - **What:** Audit untagged traffic sources pointing to /Google+Redesign/Apparel, /store.html, and /Google+Redesign/Lifestyle/Drinkware (52,517 landings) to fix missing UTM tags and realign search links to relevant pages. Resolve the `view_item` event tracking gap on /Google+Redesign/Apparel/Google+Dino+Game+Tee.
   - **Why:** Entry-traffic pages convert effectively when visitors arrive internally; correcting entry traffic routing captures missing product views without changing page designs.
   - **Metric:** 315 orders and $11.1k–$22.2k in revenue (assuming added product-viewing sessions convert at 50–100% of the current saw-to-purchase rate, a planning assumption input).

2. **Deploy cart recovery triggers and re-engagement campaigns**
   - **What:** Set up automated abandon cart recovery emails/notifications for logged-in users who drop off before checkout, and run retargeting to boost return sessions.
   - **Why:** 65.1% of carting sessions drop off before checkout. Without a campaign, only 7.6% of abandoned carts result in a purchase within 7 days.
   - **Metric:** 491 cart recovery orders ($34.6k revenue) based on a 10% checkout reach target (planning assumption input), plus $2.5k–$13.2k in re-engagement revenue based on reaching the 8.0% Week-1 return target (planning assumption input).

3. **Audit listing layouts for Bags, Women's, and Men's / Unisex pages**
   - **What:** Review product listing layouts, sorting defaults, and item card visibility on the Bags, Women's, and Men's / Unisex listing pages.
   - **Why:** These 3 listing pages account for 1,054 carts at stake out of 1,678 total across all 6 underperforming listing pages relative to the 29.7% site average.
   - **Metric:** 194 orders and $6.8k–$13.7k in revenue (assuming added carts convert at current cart rates at the upper end, a planning assumption input).

## What to Measure Next
1. **Inbound referral link audit:** Analyze exact source/medium parameters and search landing URLs for untagged landing sessions on /Google+Redesign/Apparel, /store.html, and /Google+Redesign/Lifestyle/Drinkware to identify misaligned campaign links.
2. **Price-controlled listing analysis:** Compare saw-to-carted rates within Bags, Women's, and Men's / Unisex categories controlled by price band ($10–20 vs $30–50) to separate layout underperformance from price resistance.
3. **Production sample validation:** Re-run discovery, listing view-to-cart, and acquisition channel spread metrics on production data to validate these findings outside the obfuscated public sample.