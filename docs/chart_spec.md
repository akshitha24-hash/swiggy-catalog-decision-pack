# Chart Specification

Three charts to carry the catalog-investment decision. No images are submitted; each spec below gives the chart's purpose, type, axes, baseline, colour rule and the table of values it would plot (copied from `outputs/`).

## Chart 1 — Mean orders per restaurant, by cuisine

- **Question it answers:** Which cuisines generate the most demand per restaurant, independent of how many restaurants already carry that cuisine?
- **Chart type and rule:** Horizontal bar chart. This is a **comparison** across 12 discrete categories (cuisines), and a bar chart is the right form for comparison across categories because length is the most accurately judged visual encoding.
- **Axes:** Y-axis: `cuisine` (12 categories, no unit). X-axis: `mean_orders` (monthly orders per restaurant, unit: orders/month).
- **Baseline:** The X-axis starts at 0. A bar chart's length encoding only reads correctly from a zero baseline — truncating it would give a lie factor above 1 (visually exaggerating small differences between cuisines).
- **Colour:** A single neutral hue for all bars except the top 3 (Biryani, South Indian, Mughlai per Part C), highlighted in a second, colour-blind-friendly accent hue to flag the recommended cuisines — hue here marks a binary category (recommended vs not), not an ordered magnitude, so saturation is not used to encode value.
- **Table of values** (`outputs/part_b_cuisine_table.csv`, sorted by `mean_orders` descending):

| cuisine | mean_orders |
|---|---|
| Biryani | 590.3534 |
| North Indian | 508.3802 |
| Fast Food | 465.7677 |
| South Indian | 442.5410 |
| Chinese | 380.2979 |
| Mughlai | 332.2267 |
| Pizza | 332.1134 |
| Street Food | 282.4583 |
| Bakery | 242.1571 |
| Desserts | 219.3750 |
| Continental | 160.9846 |
| Healthy Bowls | 150.2679 |

## Chart 2 — Investment score components, by cuisine (base weights)

- **Question it answers:** Why does a cuisine score the way it does — is it driven by demand, by rating, or penalised by restaurant count?
- **Chart type and rule:** Stacked/grouped bar chart. This is a **comparison** of three related sub-measures (the three weighted z-score components) across 12 categories; grouping bars lets a reader compare each component across cuisines without losing the overall score shape.
- **Axes:** Y-axis: `cuisine`. X-axis: the three weighted components, `0.50×z_mean_orders`, `0.30×z_mean_rating`, `−0.20×z_restaurants` (unit: weighted standard-deviation units, dimensionless), summing to `score`.
- **Baseline:** The X-axis is a diverging scale centred at 0 (z-scores are signed), so the "baseline" here is the zero midline, not the chart edge — bars extend left (negative) or right (positive) from it, which is correct because the quantity itself is signed, not a magnitude that could be exaggerated by a non-zero start.
- **Colour:** Three hues, one per component (orders / rating / restaurant-count penalty), consistent across all 12 cuisine rows; a diverging colour-blind-friendly pair (not a rainbow) distinguishes positive from negative values within each component.
- **Table of values** (`outputs/part_c_scores.csv`):

| cuisine | z_mean_orders (×0.50) | z_mean_rating (×0.30) | z_restaurants (×−0.20) | score |
|---|---|---|---|---|
| Biryani | 0.8883 | -0.0293 | -0.0539 | 0.8050 |
| South Indian | 0.3591 | 0.0966 | -0.0827 | 0.3730 |
| Mughlai | -0.0359 | 0.1258 | 0.1427 | 0.2326 |
| Desserts | -0.4399 | 0.6043 | 0.0420 | 0.2063 |
| Bakery | -0.3584 | 0.3551 | 0.1666 | 0.1634 |
| North Indian | 0.5949 | -0.0851 | -0.4184 | 0.0914 |
| Pizza | -0.0363 | -0.1621 | 0.0372 | -0.1612 |
| Healthy Bowls | -0.6874 | 0.2087 | 0.2338 | -0.2448 |
| Fast Food | 0.4423 | -0.4641 | -0.2410 | -0.2628 |
| Street Food | -0.2141 | -0.2358 | 0.1570 | -0.2928 |
| Chinese | 0.1363 | -0.3466 | -0.1738 | -0.3842 |
| Continental | -0.6490 | -0.0675 | 0.1906 | -0.5259 |

(Each cell is the unweighted z-score from `outputs/part_c_scores.csv` multiplied by its weight; rows sum to `score` up to rounding.)

## Chart 3 — Orders by cuisine and price tier (heatmap)

- **Question it answers:** Which specific cuisine-and-price combinations actually carry the volume, since a cuisine's overall mean can hide which price tier within it performs well?
- **Chart type and rule:** Heatmap (cuisine × price tier grid, colour-encoded by mean orders). This shows a **relationship** between two categorical dimensions (cuisine and price tier) and a continuous measure (mean orders) at once — a grid of two categories is the right form when a bar chart would need 26+ side-by-side bars and lose the two-dimensional structure.
- **Axes:** Rows: `cuisine`. Columns: `price_tier` (Budget, Mid, Premium, Luxe, in that fixed left-to-right order so price always reads low-to-high). No numeric axis; the cell colour encodes the value.
- **Baseline:** Not applicable in the zero-baseline sense (no bar length is being compared) — instead, the colour scale's own baseline is stated explicitly in the legend's minimum value so a reader cannot misread a mid-range colour as "low."
- **Colour:** A single-hue **sequential** palette (light → dark, colour-blind-friendly, e.g. a single-hue blue ramp) where saturation/lightness encodes `mean_orders` magnitude — never a rainbow palette, since this is an ordered magnitude, not an unordered category. Cells with fewer than 10 restaurants (excluded from `part_b_cell_table.csv`) are shown as hatched/grey "insufficient data" rather than coloured, so a reader never reads noise as signal.
- **Table of values** (`outputs/part_b_cell_table.csv`, the 10 highest-volume cells):

| cell | restaurants | mean_orders |
|---|---|---|
| Biryani \| Mid | 81 | 627.2469 |
| North Indian \| Mid | 121 | 551.4215 |
| Biryani \| Budget | 22 | 514.5000 |
| Biryani \| Premium | 13 | 488.8462 |
| North Indian \| Premium | 46 | 477.8478 |
| Fast Food \| Budget | 82 | 474.1220 |
| Fast Food \| Mid | 73 | 456.3836 |
| South Indian \| Mid | 36 | 442.6667 |
| South Indian \| Budget | 86 | 442.4884 |
| Chinese \| Mid | 92 | 404.3370 |

## Dashboard layout

The three charts sit on one dashboard in a **tiled** layout (not floating/overlapping), since all three are read together as one argument rather than explored independently: Chart 1 (mean orders by cuisine) spans the top as the primary comparison; Chart 2 (score components) sits beside it so a reader can see *why* the Chart-1 ranking differs from a simple order-count ranking; Chart 3 (the heatmap) spans the bottom as the detail view. **Chart 1 acts as the filter for the other two**: clicking a cuisine bar in Chart 1 highlights that cuisine's row in the Chart 2 component breakdown and that cuisine's row in the Chart 3 heatmap, so the reader's one filter action is "pick a cuisine," and every other view narrows to match it.
