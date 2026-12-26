# Part C Findings — The Investment Score and Recommendation

## (a) The three recommended cuisines

Scored with `score = 0.50 × z_mean_orders + 0.30 × z_mean_rating − 0.20 × z_restaurants` (`outputs/part_c_scores.csv`):

| Rank | Cuisine | mean_orders | mean_rating | restaurants | score |
|---|---|---|---|---|---|
| 1 | **Biryani** | 590.3534 | 4.1004 | 116 | 0.8050 |
| 2 | **South Indian** | 442.5410 | 4.1838 | 122 | 0.3730 |
| 3 | **Mughlai** | 332.2267 | 4.2032 | 75 | 0.2326 |

(Figures for `mean_orders`, `mean_rating` and `restaurants` from `outputs/part_b_cuisine_table.csv`; scores from `outputs/part_c_scores.csv`.)

Biryani earns a strong score on demand alone (the highest `mean_orders` of any cuisine) while carrying a below-average restaurant count, so it scores well on both the demand and headroom components. South Indian and Mughlai both combine above-average ratings with below-average-to-moderate restaurant counts — they are not yet crowded, and customers rate them well, which is exactly the combination the score was built to reward over cuisines (like North Indian) that have high total orders only because they already have many restaurants.

## (b) Stability under alternative weights

From `outputs/part_c_results.txt`:

- `top3_demand = Biryani; North Indian; South Indian`
- `top3_quality = Desserts; Bakery; Biryani`
- `top3_headroom = Biryani; Mughlai; Bakery`
- `stable_in_all_four = Biryani` (`count_stable_in_all_four = 1`)

**Biryani** is the only pick stable across the base ranking and all three alternative weight sets — it is a robust recommendation regardless of how the category lead weighs demand, quality and headroom.

**South Indian** is not stable: it appears in `top3_demand` but drops out under both `quality` and `headroom` weighting. **Mughlai** is likewise not stable: it appears in `top3_headroom` but drops out under both `demand` and `quality` weighting. For both, I would treat the pick as **conditional** rather than committed: fund a smaller first tranche of catalog investment (fewer new restaurant slots, a shorter review cycle) rather than the full investment given to Biryani, and re-score once the category lead has settled on how much weight quality should carry relative to raw demand — the two picks are reasonable bets, but the ranking depends on a choice (the weights) that is still open.

## (c) The gap to fourth place

The gap between the third pick (Mughlai, score 0.2326) and the fourth-ranked cuisine (Desserts, score 0.2063) is `0.2326 − 0.2063 = 0.0263` — a narrow margin compared with the 0.4320 gap between the first and second picks (0.8050 − 0.3730). This implies the third slot in the base ranking is close and should be read with less confidence than the first two: a small change in how the three components are measured or weighted (consistent with part (b), where Mughlai is already unstable) could swap Mughlai and Desserts, so the category lead should not treat the third recommendation as settled in the way the top pick is.

## (d) Caveats

**Correlation, not causation:** the score is built entirely from cuisines' existing mean orders, ratings and restaurant counts — it identifies cuisines whose current numbers look attractive, but it does not establish that *investing* in a cuisine's catalog will *cause* its orders or ratings to rise; a cuisine could score well because of factors the score cannot see (for example, which cities it happens to be concentrated in, per the lurking-variable caveat in Part B).

**Data limitation:** the entire analysis is built on a single monthly snapshot of listings and orders. It cannot show whether a cuisine's demand is seasonal, trending up or down, or stable, so a recommendation based on one month's numbers carries the risk of reacting to a temporary pattern rather than a durable one.
