# Product Brief — GA4 Funnel Analysis

*Generated 2026-12-09 · Model: Gemini (gemini-3.5-flash) · Context v8 · Session-scoped funnel · 26 Nov 2020 – 31 Jan 2021 · [GA4 public e-commerce sample](https://console.cloud.google.com/marketplace/product/google-analytics-public-data/ga4_obfuscated_sample_ecommerce)*

---

## Executive Summary
The primary leak in the funnel occurs during product discovery, where only 20.3% of 267,358 sessions saw products (in B2B SaaS terms, converting from session login to feature discovery). Additionally, 65.1% of carting sessions abandon before starting checkout (the largest loss post-intent). Addressing low-intent entry landing traffic, re-engaging abandoned carts, and auditing underperforming product listing pages represent the primary growth opportunities. This analysis uses an obfuscated public sample, so all findings and planning targets require validation on production data.

## Key Findings
1. **Severe Product Discovery Loss:** Only 54,313 of 267,358 sessions (20.3%) saw products, resulting in a loss of 213,045 sessions before product discovery. 
   - **So what:** Focus on guiding site landing traffic to product listings rather than changing channel mix, as acquisition channel variation is borderline (a 9.6 percentage point spread across channels against the 10.0 percentage point site-vs-traffic threshold).
2. **High Post-Intent Cart Abandonment:** 9,292 of 14,268 carting sessions (65.1%) drop off without starting checkout. 
   - **So what:** Re-engaging identifiable cart abandoners offers a high-return recovery opportunity, which must beat the baseline where 7.6% of abandoned carts purchase unprompted within 7 days.
3. **Listing Page Underperformance in Top Categories:** Out of 12 ranked product-type listing pages, 6 convert from seen to carted below the 29.7% product-type average with 95% confidence. The top three by potential impact are Bags (17.8% seen-to-carted rate, 413 carts at stake), Women's (20.2%, 322 carts at stake), and Men's / Unisex (26.4%, 319 carts at stake), representing 1,054 of the 1,678 total carts at stake across all flagged pages.
   - **So what:** Audit listing layouts and item ordering on these three listing pages to bring their cart rates up to the site product-type average.
4. **Entry-Traffic Landing Page Leakage:** 3 landing pages (`/Google+Redesign/Apparel`, `/store.html`, `/Google+Redesign/Lifestyle/Drinkware`) take 52,517 landings where only 7.4% to 10.0% of landing visitors saw products. However, visitors reaching these same pages from inside the site saw products at a rate of 26.1% to 37.8%.
   - **So what:** The leakage is driven by external untagged entry traffic (62.6% to 72.9% missing channel tags) rather than page design, requiring traffic source auditing rather than redesigning page layouts.
5. **No Significant Variance Across Devices or Markets:** Device purchase rates show no statistically significant difference (desktop 1.0%, mobile 1.0%, tablet 1.0%; p = 0.315). Similarly, saw-product rates across 16 country markets span just 2.8 percentage points (Germany at 18.5% to Italy at 21.3%).
   - **So what:** Avoid spending engineering effort on device-specific or market-specific user flows; discovery challenges are uniform across segments.

## Hypotheses
1. **[MEDIUM confidence — Listing page underperformance in Bags, Women's, and Men's / Unisex is driven by listing layout and item arrangement.]**
   - **Evidence:** Bags (17.8%), Women's (20.2%), and Men's / Unisex (26.4%) convert below the 29.7% product-type average with 95% confidence, representing 1,054 carts at stake.
   - **Confounder:** Price and listing composition: item price correlates inversely with carting rates (-0.39 rank correlation), and items shown in broad mixed listings attract less focused intent than standalone category listings.
2. **[MEDIUM confidence — Poor product discovery on top landing pages is caused by misrouted or low-intent external traffic.]**
   - **Evidence:** Landing visitors on entry pages see products at 7.4%–10.0%, while internal visitors arriving at the same pages see products at 26.1%–37.8%. Between 62.6% and 72.9% of these landing sessions lack channel tags.
   - **Confounder:** Very short untagged sessions: if entry landings represent automated bots or accidental clicks, the reachable user opportunity is smaller than sized.
3. **[MEDIUM confidence — Targeted recovery campaigns can capture abandoned cart intent beyond passive return behavior.]**
   - **Evidence:** Returning sessions convert to purchase at 2.34% compared to 0.52% for new sessions (a 4.5x ratio), while 65.1% of carting sessions (9,292 sessions) currently drop off before checkout.
   - **Confounder:** Self-selection: users who return unprompted have higher baseline purchase intent, meaning returning conversion rates serve as an upper bound rather than a projected campaign outcome.

## Recommended Actions
1. **Fix Discovery on Weak Entry Landing Pages**
   - **What:** Investigate inbound traffic sources and search routing sending untagged visitors to `/Google+Redesign/Apparel`, `/store.html`, and `/Google+Redesign/Lifestyle/Drinkware`. Route external traffic to pages that match user expectations. Set up tracking alerts for `/Google+Redesign/Apparel/Google+Dino+Game+Tee` (where a tracking gap muted `view_item` events from 30 Nov 2020 to 17 Jan 2021) without modifying the page itself.
   - **Why:** Capturing lost views on entry-traffic landing pages is estimated to yield 315 orders and $11,110–$22,219 in revenue (derived from a planning assumption that added product-viewing sessions convert at 50–100% of the current saw-to-purchase rate).
   - **Metric:** Landing sessions that see a product (baseline: 7.9%, target: 20.3% as a planning assumption); needs at least 1 week.
2. **Execute Cart Recovery and Re-engagement Campaigns**
   - **What:** Deploy automated cart recovery communications (email/push) for identifiable cart abandoners, and re-engage dormant users to increase retention.
   - **Why:** Recovering abandoned carts is sized to yield 491 orders and $34,633 in revenue (planning assumption: 10% of abandoned carts reach checkout). User re-engagement adds $2,669–$14,019 in revenue (planning assumption: Week-1 return rate reaches the 8.0% target). Campaigns must measure lift against the 7.6% unprompted 7-day recovery baseline.
   - **Metric:** Abandoned carts bought within 7 days (baseline: 7.6%, target: 12.8% as a planning assumption); needs at least 2 weeks.
3. **Audit Listing Pages for Bags, Women's, and Men's / Unisex**
   - **What:** Review product placement, sorting options, and listing density on the Bags, Women's, and Men's / Unisex category listing pages.
   - **Why:** Elevating these three listing pages to the 29.7% product-type average targets 194 orders and $6,842–$13,684 in revenue (planning assumption: added carts convert to purchase at current cart rates at the upper end).
   - **Metric:** Seen-to-carted rate on each listing page (baselines: Bags 17.8%, Women's 20.2%, Men's / Unisex 26.4%; target: 29.7% as a planning assumption). Testing Bags needs at least 2 weeks, Women's needs at least 2 weeks, and Men's / Unisex needs at least 6 weeks.

## What to Measure Next
1. **Untagged Entry Traffic Breakdown:** Analyze session duration, bounce rates, and referrer URLs for `(not set)` traffic on entry landing pages to separate non-human or accidental traffic from genuine user intent.
2. **Item-Level Price Distribution within Listings:** Evaluate whether lower seen-to-carted rates in Bags and Apparel are driven by high-price items dominating top grid positions versus list layout friction.
3. **Checkout Initiation Drop-Off Timing:** Inspect events between adding to cart and beginning checkout to determine whether abandonment stems from unexpected fees, shipping presentation, or lack of persistent cart visibility.