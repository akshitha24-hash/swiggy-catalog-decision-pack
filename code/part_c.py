import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import fmt
from part_a import build_clean_table
from part_b import build_tables

WEIGHT_SETS = {
    "base": (0.50, 0.30, -0.20),
    "demand": (0.70, 0.20, -0.10),
    "quality": (0.30, 0.50, -0.20),
    "headroom": (0.40, 0.20, -0.40),
}


def compute_scores(cuisine_table, weights):
    w_orders, w_rating, w_restaurants = weights
    z_mean_orders = (cuisine_table["mean_orders"] - cuisine_table["mean_orders"].mean()) / cuisine_table["mean_orders"].std()
    z_mean_rating = (cuisine_table["mean_rating"] - cuisine_table["mean_rating"].mean()) / cuisine_table["mean_rating"].std()
    z_restaurants = (cuisine_table["restaurants"] - cuisine_table["restaurants"].mean()) / cuisine_table["restaurants"].std()
    score = w_orders * z_mean_orders + w_rating * z_mean_rating + w_restaurants * z_restaurants
    out = pd.DataFrame({
        "z_mean_orders": z_mean_orders,
        "z_mean_rating": z_mean_rating,
        "z_restaurants": z_restaurants,
        "score": score,
    })
    return out.sort_values(by="score", ascending=False)


if __name__ == "__main__":
    df_tier1, _ = build_clean_table()
    cuisine_table, _, _ = build_tables(df_tier1)

    base_scores = compute_scores(cuisine_table, WEIGHT_SETS["base"])
    base_scores.index.name = "cuisine"
    base_scores.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")

    pick_1, pick_2, pick_3 = base_scores.index[0], base_scores.index[1], base_scores.index[2]
    pick_1_score = float(base_scores.iloc[0]["score"])
    pick_2_score = float(base_scores.iloc[1]["score"])
    pick_3_score = float(base_scores.iloc[2]["score"])
    base_top3 = set([pick_1, pick_2, pick_3])

    alt_top3 = {}
    for set_name in ["demand", "quality", "headroom"]:
        scores = compute_scores(cuisine_table, WEIGHT_SETS[set_name])
        top3 = list(scores.index[:3])
        alt_top3[set_name] = top3

    top3_demand = "; ".join(alt_top3["demand"])
    top3_quality = "; ".join(alt_top3["quality"])
    top3_headroom = "; ".join(alt_top3["headroom"])

    stable = []
    for pick in [pick_1, pick_2, pick_3]:
        if all(pick in alt_top3[s] for s in ["demand", "quality", "headroom"]):
            stable.append(pick)

    stable_in_all_four = "; ".join(stable) if stable else "none"
    count_stable_in_all_four = len(stable)

    results = {
        "pick_1": pick_1,
        "pick_2": pick_2,
        "pick_3": pick_3,
        "pick_1_score": pick_1_score,
        "pick_2_score": pick_2_score,
        "pick_3_score": pick_3_score,
        "top3_demand": top3_demand,
        "top3_quality": top3_quality,
        "top3_headroom": top3_headroom,
        "stable_in_all_four": stable_in_all_four,
        "count_stable_in_all_four": count_stable_in_all_four,
    }

    key_order = [
        "pick_1", "pick_2", "pick_3", "pick_1_score", "pick_2_score", "pick_3_score",
        "top3_demand", "top3_quality", "top3_headroom", "stable_in_all_four", "count_stable_in_all_four",
    ]

    with open("outputs/part_c_results.txt", "w") as f:
        for key in key_order:
            f.write(f"{key} = {fmt(results[key])}\n")

    print("Part C complete.")
    for key in key_order:
        print(f"{key} = {fmt(results[key])}")
