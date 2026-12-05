# Product Brief — GA4 Funnel Analysis

*Generated 2026-12-05 · Model: Gemini (gemini-3.5-flash) · Context v5 · Session-scoped funnel · Nov 2020 – Jan 2021 · [GA4 public e-commerce sample](https://console.cloud.google.com/marketplace/product/google-analytics-public-data/ga4_obfuscated_sample_ecommerce)*

---

## Executive Summary
The primary conversion leak occurs at feature discovery: only 21.2% of sessions view any product (equivalent to feature discovery in B2B SaaS), representing an absolute loss of 279,596 sessions. For sessions that establish purchase intent, cart abandonment is the second major drop-off point, with 65.0% of carting sessions failing to begin checkout. Note that these findings are derived from an obfuscated public sample and require validation on production data before implementation.

## Key Findings
1. **Primary Leak Occurs Between Session Start and Product Discovery**  
   Out of 354,857 total sessions, 279,596 drop off before viewing a product, resulting in a 21.2% site average saw-product rate (B2B SaaS equivalent: login to initial feature discovery).  
   - **So what:** Product teams must prioritize top-of-funnel discovery and landing session routing over lower-funnel optimizations.
2. **Post-Intent Abandonment Eliminates Most Carting Sessions**  
   65.0% of sessions that add an item to cart (9,665 out of 14,870 sessions) never begin checkout.  
   - **So what:** Re-engaging cart abandoners (or users dropping off prior to key SaaS activation steps) is the largest drop-off after user intent is confirmed.
3. **Core Listing Pages Underperform Site Product-Type Averages**  
   6 of 12 ranked product-type listing pages convert seen items to cart below the 22.1% product-type site average with 95% confidence. The top three pages by opportunity (Bags at 13.6%, Women's at 15.1%, and Men's / Unisex at 19.7%) represent 1,054 carts at stake out of 1,635 total across all flagged pages.  
   - **So what:** Listing layout and product ordering on these specific category listing pages need structural review to improve item add-to-cart rates.
4. **Landing Pages Suffer From Misdirected Entry Traffic and Tracking Gaps**  
   Four landing pages account for 76,426 landings with saw-product rates (8.9%–11.8%) far under the 21.2% site average. Three pages (/Google+Redesign/Apparel, /store.html, and /Google+Redesign/Lifestyle/Drinkware) taking 57,996 landings underperform only on landing traffic, while one page (/Google+Redesign/Apparel/Google+Dino+Game+Tee, 18,430 landings) suffered a tracking gap where `view_item` events were silent.  
   - **So what:** Do not redesign these landing pages; instead, fix incoming traffic sources that lack channel tags and resolve event tag monitoring.
5. **Retention Decline is Driven by Seasonal Within-Channel Factors**  
   Average Week-1 return rate is 4.2% against an 8.0% planning target. Return rates fell from 5.7% in November cohorts to 2.9% in December cohorts across 6 of 6 acquisition channels, with channel mix explaining only 7.2% of the drop.  
   - **So what:** The drop in return rates reflects seasonal timing rather than a shift toward lower-quality acquisition channels.

## Hypotheses
1. **[MEDIUM confidence] — Listing page item composition and item pricing lower seen-to-carted conversion on major product categories.**  
   - **Evidence:** Listing pages for Bags (13.6%), Women's (15.1%), and Men's / Unisex (19.7%) sit significantly below the 22.1% product-type average, accounting for 1,054 carts at stake.  
   - **Confounder:** Price (the rank correlation between category median listed price and conversion rate is -0.39, p = 0.205, and price bands show under-$10 items at 8.9% vs $10–20 at 12.2%) and listing composition (broad, mixed listing pages display products to sessions with lower specific intent).
2. **[MEDIUM confidence] — Off-site acquisition links without proper channel tags drive low-intent or misdirected entry traffic to specific landing pages.**  
   - **Evidence:** The three entry-traffic landing pages convert at only 8.9%–9.8% when visitors land directly, but reach 25.8%–35.2% saw-product rates when visitors reach them from inside the site. No-channel-tag traffic accounts for 59.7% to 74.8% of these landings.  
   - **Confounder:** Who lands there — untagged landings may consist of automated or accidental traffic, meaning the reachable user opportunity may be smaller than sized.
3. **[LOW confidence] — Unprompted returning users convert at higher rates due to product experience rather than user self-selection.**  
   - **Evidence:** Returning sessions convert from session to purchase at 1.7% compared to 0.4% for new sessions (a 4.1x ratio).  
   - **Confounder:** Self-selection — users who choose to return unprompted possessed higher purchase intent to begin with, making the returning user rate an upper bound rather than an expected outcome of re-engagement campaigns.

## Recommended Actions
1. **Address Untagged Entry Traffic and Fix Tracking Gaps on Weak Landing Pages**  
   - **What:** Identify external links missing UTM parameters that send misaligned entry traffic to /Google+Redesign/Apparel, /store.html, and /Google+Redesign/Lifestyle/Drinkware, rerouting them to matching discovery destinations. Set up automated alerts for missing `view_item` events to prevent tracking gaps like the one on the Dino Game Tee page.  
   - **Why:** Fixing entry traffic discovery targets an estimated 253 orders and $9.0k–$18.0k in revenue (derived under the planning assumption that added product-viewing sessions convert at 50%–100% of today's saw-to-purchase rate).  
   - **Metric:** Saw-product percentage on landing sessions across targeted landing pages (moving toward the 21.2% site average).
2. **Implement Cart Recovery and User Re-engagement Campaigns**  
   - **What:** Deploy automated cart abandonment notifications for identifiable users and launch re-engagement campaigns targeting non-returning cohorts.  
   - **Why:** 65.0% of carting sessions abandon prior to checkout. Cart recovery targets 505 orders and $35.9k in revenue (based on a 10% checkout reach planning assumption). Re-engagement targets $2.6k–$12.0k in revenue (based on achieving the 8.0% Week-1 return planning target).  
   - **Metric:** Cart-to-checkout rate (currently 35.0%) and Week-1 cohort return rate (currently 4.2%).
3. **Audit Listing Presentation for Bags, Women's, and Men's / Unisex Pages**  
   - **What:** Review product sorting, visual placement, and listing layout for the Bags, Women's, and Men's / Unisex product-type pages.  
   - **Why:** These three pages underperform the 22.1% product-type site average and represent 1,054 carts at stake. Optimization targets 193 orders and $6.9k–$13.7k in revenue (derived under the planning assumption that added carts convert at today's upper-end cart-to-purchase rates).  
   - **Metric:** Seen-to-carted percentage on flagged listing pages relative to the 22.1% product-type site average.

## What to Measure Next
1. **Traffic Source Audit for Untagged Landing Sessions:** Analyze referring URLs and search intent for the untagged traffic (representing 59.7%–74.8% of landings on entry-traffic pages) to separate bot/accidental traffic from misdirected human intent.
2. **Listing Page Position and Price Band Interaction:** Evaluate whether low seen-to-carted conversion on Bags, Women's, and Men's / Unisex listing pages is driven by item position in lists or price point distribution within those specific listings.
3. **Cross-Session Purchase Mapping:** Measure the volume of multi-session conversion paths to quantify how many of the 2,127 purchasing sessions occurring outside the sequential funnel represent returning users completing earlier intent.