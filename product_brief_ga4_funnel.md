# Product Brief — GA4 Funnel Analysis

*Generated 2026-12-09 · Model: Gemini (gemini-3.5-flash) · Context v8 · Session-scoped funnel · 26 Nov 2020 – 31 Jan 2021 · [GA4 public e-commerce sample](https://console.cloud.google.com/marketplace/product/google-analytics-public-data/ga4_obfuscated_sample_ecommerce)*

---

## Executive Summary
The primary drop-off across the conversion funnel occurs at discovery: only 20.3% of sessions see a product (213,045 sessions dropped), which in B2B SaaS translates to users logging in without reaching feature discovery. Borderline channel performance (9.6pp spread against a 10.0pp threshold) indicates the leak sits on the site rather than in traffic acquisition quality. Addressing untagged entry traffic on low-discovery landing pages, setting up automated cart recovery, and optimizing high-stake category listings represent the most viable opportunities to increase conversion to purchase (or B2B user activation). Note: This analysis is based on an obfuscated public sample and findings require validation on real production data.

## Key Findings
1. **Primary Funnel Leak is at Product Discovery:** 79.7% of starting sessions (213,045 sessions) end without seeing a single product, leaving overall session-to-purchase conversion at 1.0% (session_start → login, view_item → feature discovery, purchase → activation).
   - **So what:** Product managers must focus on initial landing experience and site navigation to guide users to product listings before attempting downstream checkout optimizations.
2. **Heavy Intent Loss at Cart Abandonment:** 65.1% of carting sessions (9,292 sessions) never reach checkout, representing the single largest drop-off point after purchase intent is expressed.
   - **So what:** Implementing targeted cart recovery will capture high-intent users, as 7.6% of abandoned cart users currently return to buy within 7 days even without active recovery campaigns.
3. **Three Core Product Listings Underperform internal Site Averages:** Listing pages for Bags (17.78% seen-to-carted), Women's (20.21%), and Men's / Unisex (26.43%) fall below the 29.68% product-type average with 95% confidence, accounting for 1,054 carts at stake out of 1,678 total across all flagged pages.
   - **So what:** Merchandising teams should audit listing layouts and product positioning specifically for these three categories to capture lost add-to-cart demand.
4. **Low-Discovery Landing Pages Suffer From Entry-Traffic Misalignment:** Three entry-traffic landing pages (`/Google+Redesign/Apparel`, `/store.html`, `/Google+Redesign/Lifestyle/Drinkware`) receive 52,517 landings where visitors rarely see a product (7.4% to 10.0%), yet convert well (26.1% to 37.8%) when visitors arrive from inside the site.
   - **So what:** Do not redesign or change navigation on these pages; instead, audit external traffic sources and direct untagged entry traffic to intent-matched landing destinations.

## Hypotheses
1. **[MEDIUM confidence] — Higher item prices reduce listing-level cart additions across underperforming categories.**
   - **Evidence:** Lower-priced categories like Writing ($3.00 median price, 49.3% seen-to-carted) out-convert higher-priced categories like Women's ($29.00 median price, 20.2% seen-to-carted), and items priced under $10 convert at 12.1% compared to 8.7% for items priced $30–$50.
   - **Confounder:** Rank correlation between category price and seen-to-carted rate is weak (-0.39, p = 0.205), and category listing composition (whether products are seen in broad mixed lists vs. dedicated category pages) affects discovery context.
2. **[MEDIUM confidence] — Poor discovery performance on key landing pages is driven by mismatched entry traffic rather than page usability flaws.**
   - **Evidence:** Visitors arriving internally to `/Google+Redesign/Apparel` reach product views at 28.6%, whereas direct landings reach product views at only 7.4%; 62.6% to 72.9% of these landing sessions lack channel tags.
   - **Confounder:** Short, untagged sessions: if a significant portion of untagged traffic consists of bot or accidental bounces, the actual addressable volume of intent traffic is smaller than measured.
3. **[MEDIUM confidence] — Prompting abandoned-cart users via re-engagement will increase total conversions beyond organic return rates.**
   - **Evidence:** Returning sessions convert to purchase at 2.34% (4.5x the 0.52% rate of new sessions), establishing a higher conversion propensity among returning shoppers.
   - **Confounder:** Self-selection: users who return unprompted are inherently more motivated, meaning returning rates serve as an upper bound rather than a guaranteed outcome of re-engagement campaigns.

## Recommended Actions
1. **Optimize Acquisition Traffic Routing for Low-Discovery Landing Pages**
   - **What:** Identify and redirect external links and search traffic feeding untagged sessions into `/Google+Redesign/Apparel`, `/store.html`, and `/Google+Redesign/Lifestyle/Drinkware` toward intent-matched categories. Set up automated measurement alerts for tracking gaps on pages like `/Google+Redesign/Apparel/Google+Dino+Game+Tee`.
   - **Why:** Sized to unlock 315 orders and $11.1k–$22.2k ($11,110–$22,219) in revenue, assuming added product-viewing sessions convert at 50–100% of the current saw-to-purchase rate as a planning assumption.
   - **Metric:** Landing sessions that see a product (baseline 7.9%, target 20.3% as a planning assumption); split test needs at least 1 week.
2. **Deploy Re-engagement and Abandoned Cart Recovery Campaigns**
   - **What:** Trigger automated cart recovery messages for identifiable users who abandon carts prior to starting checkout.
   - **Why:** Sized to generate 491 cart recovery orders ($34,633 revenue) plus $2.7k–$14.0k ($2,669–$14,019) from re-engagement, assuming 10.0% of abandoned carts reach checkout and Week-1 returns reach the 8.0% target as planning assumptions.
   - **Metric:** Abandoned carts purchased within 7 days (baseline 7.6%, target 12.8% as a planning assumption); split test needs at least 2 weeks.
3. **Audit Listing Layouts for Bags, Women's, and Men's / Unisex**
   - **What:** Review item placement, list density, and listing presentation for Bags, Women's, and Men's / Unisex listing pages.
   - **Why:** Captures up to 1,054 carts at stake across these three pages, yielding an estimated 194 orders and $6.8k–$13.7k ($6,842–$13,684) in revenue, assuming added carts convert at current rates at the upper end as a planning assumption.
   - **Metric:** Seen-to-carted percentage on listing pages against the 29.7% product-type average (planning assumption); tests need at least 2 weeks for Bags (baseline 17.8%) and Women's (baseline 20.2%), and at least 6 weeks for Men's / Unisex (baseline 26.4%).

## What to Measure Next
1. **Referral Link & Query Parameter Audit:** Analyze incoming URLs and referral headers on entry-traffic landing pages to identify missing UTM campaign tags and untargeted traffic drivers.
2. **Listing Position & Exposure Type Analysis:** Breakdown seen-to-carted rates by item grid position (above vs. below fold) and listing type (focused product-type page vs. broad collection parent listing) to evaluate layout influence.
3. **Incrementality Holdout Test for Abandoned Carts:** Run a randomized holdout group (no message sent) on cart recovery campaigns to isolate true campaign lift above the baseline 7.6% 7-day organic return purchase rate.