# Executive Memo — Catalog Investment Priorities

**To:** Category Lead, Restaurant Catalog **From:** Category Analytics **Re:** Which cuisines get more catalog investment next

## Problem

Our Tier-1 catalog (1,257 restaurants, `outputs/part_a_results.txt`) drives INR-denominated order volume we are not yet allocating deliberately. Today, onboarding effort tends to chase whichever cuisine already has the most listings — which rewards size, not performance, and leaves us unable to say with evidence which three cuisines deserve the next round of catalog investment.

## Challenge

Two things make this hard. First, the raw extract was unreliable: 45 duplicate rows, 109 blank ratings, 14 impossible ratings, 13 impossible prices and 13 negative order counts needed cleaning before any number could be trusted (`outputs/part_a_results.txt`). Second, a popular claim — "Premium restaurants are where the volume is" — fails testing: Mid-tier restaurants earn significantly more orders on average (433.1409 vs 325.3695, one-tailed test, p < 0.0001, `outputs/part_b_results.txt`). A claim that Pizza and Mughlai are equally popular could not be rejected either (p = 0.4979) — an open question, not proof of equality; correlation here is not causation, so why Mid-tier outperforms is cause unknown.

## Resolution

Scoring all 12 cuisines on demand, rating and catalog headroom together (not raw volume), the top three are **Biryani** (score 0.8050, 590 orders/restaurant/month), **South Indian** (0.3730, 443 orders/restaurant/month) and **Mughlai** (0.2326, 332 orders/restaurant/month), from `outputs/part_c_scores.csv`. Only Biryani holds rank under every alternative weighting tested; South Indian and Mughlai are conditional, and could reorder against the fourth-place cuisine if priorities shift. **Caveat:** this is one month's snapshot, not a trend. **Next step:** Category Lead to approve a Biryani onboarding push in the top three metros by 2026-01-15, with South Indian and Mughlai funded at half scale pending a second month's data.
