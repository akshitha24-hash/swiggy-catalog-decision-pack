# KPI Tree — North Star: Monthly Orders Across Tier-1 Listings

## North Star

**`total_monthly_orders` = 480255.0000** (`outputs/part_a_results.txt`) — the sum of `monthly_orders` across all 1,257 Tier-1 restaurant listings in the cleaned catalog, for one month.

The North Star decomposes exactly into two influencing metrics:

```
total_monthly_orders = tier1_rows × mean_monthly_orders
                 480255.0000 ≈ 1257 × 382.0644 = 480254.9508
```

(The two factors are printed to 4 decimals, so the product differs from the North Star only by rounding — INR 0.05 out of 480,255, i.e. a 0.0001% rounding gap, not a data error.)

## Influencing metrics

| Metric | Formula / source | Value | How it moves the North Star |
|---|---|---|---|
| **Catalog size** (`tier1_rows`) | count of cleaned Tier-1 rows | `outputs/part_a_results.txt` → `tier1_rows = 1257` | Every restaurant onboarded in a Tier-1 city adds its own `monthly_orders` to the total; this is the "more listings" lever. |
| **Demand per restaurant** (`mean_monthly_orders`) | `total_monthly_orders / tier1_rows` | `outputs/part_a_results.txt` → `mean_monthly_orders = 382.0644` | Even with a fixed catalog, getting existing restaurants more orders (better placement, promotions, menu quality) raises the North Star without adding a single listing. |
| **Cuisine mix** (`top_cuisine_total_orders` share) | `top_cuisine_total_orders / total_monthly_orders` | `outputs/part_b_results.txt`: `97609 / 480255 = 0.2032` (North Indian) | A catalog skewed toward high-demand cuisines (Part C's scoring target) raises the North Star even at a constant restaurant count; a catalog skewed toward low-demand cuisines drags it down. |
| **Price-tier mix** (`mean_orders` by `price_tier`) | `outputs/part_b_tier_table.csv` | Mid = 433.1409, Budget = 361.4941, Premium = 325.3695, Luxe = 172.4222 | Onboarding more restaurants into the Mid tier (which already carries the highest mean orders) lifts the North Star faster per new listing than onboarding into Luxe. |

## Guardrails

Pushing catalog size or cuisine/price mix must not come at the cost of these:

| Guardrail | Value | How the North Star push could damage it |
|---|---|---|
| **Average customer rating** (`mean_rating_clean`) | `outputs/part_a_results.txt` → `mean_rating_clean = 4.0872` | Chasing order volume by onboarding any restaurant regardless of quality (or pressuring existing restaurants to cut corners to raise throughput) would pull average rating down, which eventually depresses demand itself (Part B shows orders are higher where ratings and rating-driven demand multipliers are higher). |
| **Chain share** (`chain_restaurants / tier1_rows`) | `245 / 1257 = 0.1949` | Over-indexing onboarding on large chains (easier to sign, predictable volume) could crowd out independent restaurants, narrowing the catalog's variety even as total orders rise — a catalog-health risk the North Star alone does not see. |
| **Blank-rating share** (`blank_rating / rows_after_dedupe`, all de-duplicated rows, all cities) | `109 / 1620 = 0.0673` | A push to onboard restaurants fast (to grow `tier1_rows`) could mean more new restaurants go live before they accumulate enough ratings, raising this share and weakening the trustworthiness of the catalog's rating signal that customers and this analysis both rely on. |

## Owners

| Metric | Owning team |
|---|---|
| `total_monthly_orders` (North Star) | Category team lead (Swiggy restaurant catalog) |
| `tier1_rows` | City onboarding / business development team |
| `mean_monthly_orders` | Category team (merchandising, in-app placement, promotions) |
| Cuisine mix / `top_cuisine_total_orders` share | Category team (catalog curation) |
| Price-tier mix | Category team jointly with onboarding (which restaurants are signed) |
| `mean_rating_clean` | Restaurant partner-quality / operations team |
| Chain share | Onboarding / business development team |
| Blank-rating share | Onboarding team (ramp-up process for new listings) |

## Nature of this tree

This KPI tree is **descriptive**: every value in it is a fact about last month's cleaned catalog, not a forecast or a plan. Part C adds a **prescriptive** layer on top of it — a scored ranking of which three cuisines the category team should actively invest catalog effort in next, going beyond "what happened" to "what to do."
