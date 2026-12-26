# Part B Findings — Where the Orders Are, and Two Claims Tested

## (a) Total orders vs mean orders per restaurant

By **total orders**, **North Indian** leads with `total_orders = 97609` (`outputs/part_b_cuisine_table.csv`). By **mean orders per restaurant**, **Biryani** leads with `mean_orders = 590.3534` (`outputs/part_b_results.txt`, keys `top_cuisine_by_mean_orders` / `top_cuisine_mean_orders`).

These differ because total orders is a product of catalog size and per-restaurant demand: North Indian has 192 restaurants against Biryani's 116 (`outputs/part_b_cuisine_table.csv`), so even though each North Indian restaurant earns fewer orders on average (508.3802 vs Biryani's 590.3534), its much larger restaurant count pushes its total orders higher. Total orders rewards a cuisine that is simply widely listed; mean orders per restaurant rewards one with genuinely strong per-restaurant demand — exactly the distinction Part C's scoring is built to separate.

## (b) Price tier and cuisine-price cell

The leading price tier by mean orders is **Mid** (`mean_orders_Mid = 433.1409`, `outputs/part_b_results.txt`), ahead of Budget (361.4941), Premium (325.3695) and Luxe (172.4222). The single best cuisine-and-price cell (among the 26 cells with at least 10 restaurants) is **`Biryani | Mid`**, with `best_cell_mean_orders = 627.2469` (`outputs/part_b_cell_table.csv`).

## (c) Test 1 — "premium restaurants are where the volume is"

- **H0:** mean(monthly_orders, Premium) ≥ mean(monthly_orders, Mid)
- **H1:** mean(monthly_orders, Premium) < mean(monthly_orders, Mid)
- **p-value (one-tailed):** `test1_p_one_tail = 0.0000` (`outputs/part_b_results.txt`)
- **Decision at alpha = 0.05:** reject H0 (`test1_reject_h0 = yes`). Premium-tier restaurants receive, on average, significantly *fewer* monthly orders than Mid-tier restaurants (325.3695 vs 433.1409) — the opposite of the manager's claim.
- **A Type I error here** would mean rejecting H0 when Premium restaurants in fact do not receive fewer orders than Mid-tier ones. In this business that would mean the category team wrongly concludes Premium is a weak volume segment and de-prioritises catalog investment there, when the segment was actually comparable — a missed opportunity caused by the test itself, not by the business.

## (d) Test 2 — "Pizza and Mughlai are equally popular"

- **H0:** mean(monthly_orders, Pizza) ≥ mean(monthly_orders, Mughlai)
- **H1:** mean(monthly_orders, Pizza) < mean(monthly_orders, Mughlai)
- **p-value (one-tailed):** `test2_p_one_tail = 0.4979` (`outputs/part_b_results.txt`)
- **Decision at alpha = 0.05:** fail to reject H0 (`test2_reject_h0 = no`).

Failing to reject H0 is **not** proof that Pizza does at least as well as Mughlai, nor that the two are equal: the test only asks whether the data gives strong enough evidence that Pizza's mean is *lower*; a p-value of 0.4979 says the data simply cannot distinguish the two means (332.1134 vs 332.2267, almost identical) at this sample size — absence of evidence against H0 is not evidence for H0, let alone evidence of equality.

**A Type II error here** would mean failing to reject H0 when Pizza's true mean orders actually are lower than Mughlai's. In this business that would mean the category team treats the two cuisines as equally strong performers and keeps investing in both at the same level, when one is quietly underperforming and investment should have shifted toward Mughlai.

## (e) Lurking variable

The price-tier pattern in (b) is a correlation, not proof that price itself drives order volume: city mix is a plausible lurking variable, since restaurants in the larger, higher-demand metros (Mumbai, Delhi, Bengaluru — `outputs/part_a_results.txt` shows these as by far the biggest Tier-1 cities) could simply be more concentrated in one price tier than another, so a tier's apparent demand edge may really be a city-size effect rather than something about the price tier itself.
