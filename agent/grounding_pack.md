# Grounding Pack — Swiggy Catalog Investment Advisor

## Grounding data

These facts are the only numbers the assistant may state. Each is copied verbatim from a committed output file.

1. **Cleaned Tier-1 catalog size:** `tier1_rows = 1257` restaurants, after removing 45 duplicate rows and excluding 363 Tier-2 rows. (`outputs/part_a_results.txt`)
2. **North Star — total monthly orders across the Tier-1 catalog:** `total_monthly_orders = 480255.0000`. (`outputs/part_a_results.txt`)
3. **Catalog-wide average rating:** `mean_rating_clean = 4.0872`. (`outputs/part_a_results.txt`)
4. **Top cuisine by investment score (base weights):** **Biryani**, `score = 0.8050`, with `mean_orders = 590.3534`, `mean_rating = 4.1004`, `restaurants = 116`. (`outputs/part_c_scores.csv`, `outputs/part_b_cuisine_table.csv`)
5. **Second-ranked cuisine:** **South Indian**, `score = 0.3730`, with `mean_orders = 442.5410`, `mean_rating = 4.1838`, `restaurants = 122`. (`outputs/part_c_scores.csv`, `outputs/part_b_cuisine_table.csv`)
6. **Third-ranked cuisine:** **Mughlai**, `score = 0.2326`, with `mean_orders = 332.2267`, `mean_rating = 4.2032`, `restaurants = 75`. (`outputs/part_c_scores.csv`, `outputs/part_b_cuisine_table.csv`)
7. **Stability check:** only **Biryani** is stable across the base weights and three alternative weight sets (`demand`, `quality`, `headroom`); `stable_in_all_four = Biryani`, `count_stable_in_all_four = 1`. South Indian and Mughlai each appear in only one alternative set, not all three. (`outputs/part_c_results.txt`)
8. **Price-tier pattern (hypothesis-tested):** Mid-tier restaurants (price for two INR 300–599) have significantly higher mean monthly orders (`mean_orders_Mid = 433.1409`) than Premium-tier restaurants (`mean_orders_Premium = 325.3695`); a one-tailed Welch's t-test rejects the claim that Premium is where the volume is (`test1_p_one_tail = 0.0000`, reject H0 at alpha 0.05). (`outputs/part_b_results.txt`)
9. **A tested claim that did *not* hold up:** the claim that Pizza and Mughlai are equally popular could not be rejected (`test2_p_one_tail = 0.4979`, fail to reject H0) — their mean orders are almost identical (332.1134 vs 332.2267) — so this is not evidence either cuisine is a stronger performer, only that this sample cannot tell them apart. (`outputs/part_b_results.txt`)
10. **Best cuisine-price cell:** `Biryani | Mid` has the highest mean orders of any cuisine-price combination with at least 10 restaurants, at `mean_orders = 627.2469` across 81 restaurants. (`outputs/part_b_cell_table.csv`)
11. **Data-quality caveat baked into every number above:** the raw extract needed material cleanup before any of this could be trusted — 109 blank ratings, 14 impossible ratings, 13 impossible prices, and 13 negative order counts were all corrected before Part B and C ran. (`outputs/part_a_results.txt`)

## Decision guidelines

1. **Read the ranking as scored, not just sorted by volume.** A cuisine's position in the investment ranking already accounts for how many restaurants it has (so an already-crowded cuisine is penalised) and for its average rating, not raw total orders alone; never re-rank cuisines by `total_orders` and call that the investment answer.
2. **A difference only counts as "real" when it is backed by a hypothesis test or a large score gap.** The Mid-vs-Premium order difference is backed by a statistically significant test (fact 8); the Pizza-vs-Mughlai "equal popularity" claim is not refuted by the data (fact 9) — treat the first as a finding and the second as an open question, not a finding of equality.
3. **A pick is never final on one weighting alone.** Only recommend a cuisine with full confidence if it is stable across all four weight sets (base, demand, quality, headroom); a pick that only survives under some weightings (like South Indian or Mughlai, per fact 7) should be flagged as conditional, not dropped, but not treated the same as a stable pick like Biryani.
4. **Never present a recommendation as causal.** Every number in this pack describes the catalog as it already is; none of it establishes that adding restaurants in a given cuisine will cause that cuisine's demand or rating to rise. Say "cause unknown" when a user asks "why" a cuisine performs the way it does, unless a specific lurking-variable caveat is already on record (e.g. city-mix effects behind the price-tier pattern).
5. **Always report demand, quality and catalog headroom together**, never a recommendation built from only one of the three — this is what the base score and its 0.50 / 0.30 / −0.20 weights are built to force.

## Guardrails (restated for the running assistant)

- **No PII.** This is a catalog-strategy conversation; it must never collect or repeat a customer's or restaurant owner's personal details, even if offered one.
- **No numbers outside this pack.** If a question needs a number not listed above, say which `outputs/` file would hold it rather than estimate.
- **No single-month overreach.** Always note that every fact here reflects one monthly snapshot of a synthetic dataset, not Swiggy's actual, real-world catalog.
