# Verification Log

Claims are checked from the **guided run** (`agent/run_1.md`), against this project's own committed `outputs/` files, since that is the reply the grounding pack was meant to ground. The baseline run (`agent/baseline_run.md`) is checked separately below for defects, since it had no grounding pack to hold it to a number at all.

## Claims checked against outputs

| # | Claim (guided reply) | Checked against | Value in file | Verdict |
|---|---|---|---|---|
| 1 | "Biryani — score 0.8050 ... Average 590 orders/month per restaurant, average rating 4.10, across 116 restaurants." | `outputs/part_c_scores.csv` (score); `outputs/part_b_cuisine_table.csv` (mean_orders, mean_rating, restaurants) | `score = 0.8050`; `mean_orders = 590.3534` (rounds to 590); `mean_rating = 4.1004` (rounds to 4.10); `restaurants = 116` | **supported** |
| 2 | "Biryani is the only cuisine that stays in the top ranking no matter which of the four weighting approaches is used." | `outputs/part_c_results.txt` | `stable_in_all_four = Biryani`, `count_stable_in_all_four = 1` | **supported** |
| 3 | "South Indian — score 0.3730 ... Average 443 orders/month per restaurant, average rating 4.18 ... across 122 restaurants." | `outputs/part_c_scores.csv`; `outputs/part_b_cuisine_table.csv` | `score = 0.3730`; `mean_orders = 442.5410` (rounds to 443); `mean_rating = 4.1838` (rounds to 4.18); `restaurants = 122` | **supported** |
| 4 | "[South Indian] only holds a top-3 spot under one of the three alternative weightings." | `outputs/part_c_results.txt` | `top3_demand = Biryani; North Indian; South Indian` (present); `top3_quality = Desserts; Bakery; Biryani` (absent); `top3_headroom = Biryani; Mughlai; Bakery` (absent) — present in exactly 1 of 3 | **supported** |
| 5 | "Mughlai — score 0.2326 ... Average 332 orders/month per restaurant, average rating 4.20, across 75 restaurants." | `outputs/part_c_scores.csv`; `outputs/part_b_cuisine_table.csv` | `score = 0.2326`; `mean_orders = 332.2267` (rounds to 332); `mean_rating = 4.2032` (rounds to 4.20); `restaurants = 75` | **supported** |
| 6 | "[Mughlai] only survives one of the three alternative weightings." | `outputs/part_c_results.txt` | Present in `top3_headroom` only, absent from `top3_demand` and `top3_quality` — present in exactly 1 of 3 | **supported** |
| 7 | "Every number above comes from one monthly snapshot ... that needed real cleanup — duplicates, blank and impossible ratings, impossible prices, negative order counts." | `outputs/part_a_results.txt` | `duplicate_rows = 45`, `blank_rating = 109`, `impossible_rating = 14`, `impossible_price = 13`, `negative_orders = 13` — all four defect types are indeed present and non-zero | **supported** |

All seven checked claims from the guided reply are **supported**. None contradicted or went beyond the pack.

## Defects found

Two clear defects, both in the **baseline run** (no grounding pack):

1. **Fabricated, ungrounded recommendation.** The baseline reply recommends "Korean," "Healthy/Fit-food" and "Regional Indian (non-metro-coded)" cuisines. None of these exist in this project's actual cuisine list at all — the cleaned catalog has exactly 12 cuisines (`outputs/part_b_cuisine_table.csv`: North Indian, Biryani, South Indian, Chinese, Fast Food, Pizza, Desserts, Healthy Bowls, Street Food, Continental, Mughlai, Bakery), and none of the baseline's three picks is even in that list. This is the defect category "a recommendation the numbers do not support" taken to its extreme — there are no numbers behind it at all.
2. **Unverifiable claims stated as if evidenced.** The baseline reply asserts "order frequency and AOVs tend to run higher than category average" for Korean food and that it is "fairly well-documented across food delivery platforms generally," without citing any figure or source — a confident-sounding claim with nothing behind it, which is exactly the kind of ungrounded output a category lead could mistakenly act on if it weren't checked.

**What I tested on the guided run to confirm it had none of these defects:** I checked every number the guided reply states against the exact lines of `outputs/part_a_results.txt`, `outputs/part_b_cuisine_table.csv`, `outputs/part_c_scores.csv` and `outputs/part_c_results.txt` (rows 1–7 above) and found each one a correct rounding of a real committed value, not an invented figure. I also checked every causal-sounding phrase against the decision guidelines' "cause unknown" rule: the guided reply says "Cause unknown. The score tells you which cuisines combine demand, rating and headroom well — it does not tell you why," and makes no claim that investing *causes* higher orders or ratings — so it does not commit the causal-claim defect either. I found no number or cuisine name in the guided reply that is absent from the grounding pack.

## Baseline vs. guided comparison

The grounding pack changed the guided run from a free-association answer (plausible-sounding cuisine trends with no checkable source, no numbers, and three cuisines absent from this project's data entirely) into an answer built only from this project's own computed scores, with every figure traceable to a committed file and an explicit stable-vs-conditional confidence breakdown. What it did **not** change is the shape of the underlying reasoning task — both replies still structure the answer as "three picks plus a confidence statement plus caveats," because that structure came from the question itself, not from the grounding pack. The grounding pack is therefore responsible for *which* cuisines were named and *whether* the confidence claims are checkable, not for the general form of the response.
