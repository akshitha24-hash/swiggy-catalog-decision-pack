import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import fmt, welch_test
from part_a import build_clean_table

ALPHA = 0.05


def build_tables(df_tier1):
    cuisine_table = pd.DataFrame({
        "restaurants": df_tier1.groupby("cuisine")["monthly_orders"].count(),
        "total_orders": df_tier1.groupby("cuisine")["monthly_orders"].sum(),
        "mean_orders": df_tier1.groupby("cuisine")["monthly_orders"].mean(),
        "mean_rating": df_tier1.groupby("cuisine")["rating"].mean(),
    })
    cuisine_table = cuisine_table.sort_values(by="total_orders", ascending=False)
    cuisine_table.index.name = "cuisine"

    tier_table = pd.DataFrame({
        "restaurants": df_tier1.groupby("price_tier")["monthly_orders"].count(),
        "total_orders": df_tier1.groupby("price_tier")["monthly_orders"].sum(),
        "mean_orders": df_tier1.groupby("price_tier")["monthly_orders"].mean(),
    })
    tier_table = tier_table.sort_values(by="mean_orders", ascending=False)
    tier_table.index.name = "price_tier"

    df2 = df_tier1.copy()
    df2["cell"] = df2["cuisine"] + " | " + df2["price_tier"]
    cell_table = pd.DataFrame({
        "restaurants": df2.groupby("cell")["monthly_orders"].count(),
        "mean_orders": df2.groupby("cell")["monthly_orders"].mean(),
    })
    cell_table = cell_table[cell_table["restaurants"] >= 10]
    cell_table = cell_table.sort_values(by="mean_orders", ascending=False)
    cell_table.index.name = "cell"

    return cuisine_table, tier_table, cell_table


if __name__ == "__main__":
    df_tier1, _ = build_clean_table()

    cuisine_table, tier_table, cell_table = build_tables(df_tier1)

    cuisine_table.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tier_table.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    cell_table.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    # B.1 keys
    top_cuisine_by_total_orders = cuisine_table.index[0]
    top_cuisine_total_orders = int(cuisine_table.iloc[0]["total_orders"])

    cuisine_by_mean = cuisine_table.sort_values(by="mean_orders", ascending=False)
    top_cuisine_by_mean_orders = cuisine_by_mean.index[0]
    top_cuisine_mean_orders = float(cuisine_by_mean.iloc[0]["mean_orders"])

    top_price_tier_by_mean_orders = tier_table.index[0]
    mean_orders_Budget = float(tier_table.loc["Budget", "mean_orders"])
    mean_orders_Mid = float(tier_table.loc["Mid", "mean_orders"])
    mean_orders_Premium = float(tier_table.loc["Premium", "mean_orders"])
    mean_orders_Luxe = float(tier_table.loc["Luxe", "mean_orders"])

    cells_with_10_or_more = int(len(cell_table))
    best_cell = cell_table.index[0]
    best_cell_mean_orders = float(cell_table.iloc[0]["mean_orders"])

    # B.2 — two tests
    premium_orders = df_tier1[df_tier1["price_tier"] == "Premium"]["monthly_orders"]
    mid_orders = df_tier1[df_tier1["price_tier"] == "Mid"]["monthly_orders"]
    t1_mean_a, t1_mean_b, t1_t, t1_df, t1_p = welch_test(premium_orders, mid_orders)
    test1_reject_h0 = t1_p < ALPHA

    pizza_orders = df_tier1[df_tier1["cuisine"] == "Pizza"]["monthly_orders"]
    mughlai_orders = df_tier1[df_tier1["cuisine"] == "Mughlai"]["monthly_orders"]
    t2_mean_a, t2_mean_b, t2_t, t2_df, t2_p = welch_test(pizza_orders, mughlai_orders)
    test2_reject_h0 = t2_p < ALPHA

    results = {
        "top_cuisine_by_total_orders": top_cuisine_by_total_orders,
        "top_cuisine_total_orders": top_cuisine_total_orders,
        "top_cuisine_by_mean_orders": top_cuisine_by_mean_orders,
        "top_cuisine_mean_orders": top_cuisine_mean_orders,
        "top_price_tier_by_mean_orders": top_price_tier_by_mean_orders,
        "mean_orders_Budget": mean_orders_Budget,
        "mean_orders_Mid": mean_orders_Mid,
        "mean_orders_Premium": mean_orders_Premium,
        "mean_orders_Luxe": mean_orders_Luxe,
        "cells_with_10_or_more": cells_with_10_or_more,
        "best_cell": best_cell,
        "best_cell_mean_orders": best_cell_mean_orders,
        "test1_mean_a": float(t1_mean_a),
        "test1_mean_b": float(t1_mean_b),
        "test1_t": float(t1_t),
        "test1_df": float(t1_df),
        "test1_p_one_tail": float(t1_p),
        "test1_reject_h0": test1_reject_h0,
        "test2_mean_a": float(t2_mean_a),
        "test2_mean_b": float(t2_mean_b),
        "test2_t": float(t2_t),
        "test2_df": float(t2_df),
        "test2_p_one_tail": float(t2_p),
        "test2_reject_h0": test2_reject_h0,
    }

    key_order = [
        "top_cuisine_by_total_orders", "top_cuisine_total_orders", "top_cuisine_by_mean_orders",
        "top_cuisine_mean_orders", "top_price_tier_by_mean_orders", "mean_orders_Budget",
        "mean_orders_Mid", "mean_orders_Premium", "mean_orders_Luxe", "cells_with_10_or_more",
        "best_cell", "best_cell_mean_orders", "test1_mean_a", "test1_mean_b", "test1_t", "test1_df",
        "test1_p_one_tail", "test1_reject_h0", "test2_mean_a", "test2_mean_b", "test2_t", "test2_df",
        "test2_p_one_tail", "test2_reject_h0",
    ]

    with open("outputs/part_b_results.txt", "w") as f:
        for key in key_order:
            f.write(f"{key} = {fmt(results[key])}\n")

    print("Part B complete.")
    for key in key_order:
        print(f"{key} = {fmt(results[key])}")
