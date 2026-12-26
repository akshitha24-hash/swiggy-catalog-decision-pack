import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1_CITIES = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]

CITY_SYNONYMS = {
    "bangalore": "Bengaluru",
    "new delhi": "Delhi",
    "bombay": "Mumbai",
    "calcutta": "Kolkata",
    "madras": "Chennai",
}


def clean_city(value):
    v = str(value).strip().lower()
    if v in CITY_SYNONYMS:
        return CITY_SYNONYMS[v]
    return v.title()


def clean_cuisine(value):
    v = str(value).strip().lower().replace("-", " ")
    if v == "fastfood":
        v = "fast food"
    return v.title()


def clean_is_chain(value):
    v = str(value).strip().lower()
    return 1 if v in ("yes", "y") else 0


def price_tier(price):
    if price < 300:
        return "Budget"
    if price < 600:
        return "Mid"
    if price < 1000:
        return "Premium"
    return "Luxe"


def build_clean_table():
    """Runs the full Part A pipeline and returns (clean_df_tier1, results_dict)."""
    raw = load_csv("data/restaurants_raw.csv")
    raw_rows = len(raw)

    deduped = drop_exact_duplicates(raw)
    rows_after_dedupe = len(deduped)
    duplicate_rows = raw_rows - rows_after_dedupe

    df = deduped.copy()

    # is_chain defect count: de-duplicated rows whose value is anything other than
    # exactly "Yes" or "No", counted before is_chain is standardised below.
    is_chain_nonstandard = int((~df["is_chain"].isin(["Yes", "No"])).sum())
    assert is_chain_nonstandard == 89, f"expected 89 non-standard is_chain values, got {is_chain_nonstandard}"

    blank_rating = int(df["rating"].isna().sum() + (df["rating"].astype(str).str.strip() == "").sum())
    # rating column may be read as object due to blanks; coerce for numeric checks
    rating_numeric = pd.to_numeric(df["rating"], errors="coerce")
    valid_rating_mask = rating_numeric <= 5
    impossible_rating = int(((rating_numeric > 5)).sum())
    impossible_price = int((df["price_for_two"] > 3000).sum())
    negative_orders = int((df["monthly_orders"] < 0).sum())

    distinct_city_spellings_before = count_distinct(df["city"])
    distinct_cuisine_spellings_before = count_distinct(df["cuisine"])

    # standardise text
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_is_chain)

    distinct_city_after = count_distinct(df["city"])
    distinct_cuisine_after = count_distinct(df["cuisine"])
    assert distinct_city_after == 12, f"expected 12 distinct cities, got {distinct_city_after}"
    assert distinct_cuisine_after == 12, f"expected 12 distinct cuisines, got {distinct_cuisine_after}"

    # medians of VALID values, computed on the de-duplicated table (all cities), before replacing anything
    rating_numeric = pd.to_numeric(df["rating"], errors="coerce")
    valid_rating = rating_numeric[rating_numeric <= 5]
    valid_price = df["price_for_two"][df["price_for_two"] <= 3000]
    valid_orders = df["monthly_orders"][df["monthly_orders"] >= 0]

    median_valid_rating = float(valid_rating.median())
    median_valid_price = float(valid_price.median())
    median_valid_orders = float(valid_orders.median())

    # replace impossible values with the medians of valid values
    df["rating"] = rating_numeric
    df.loc[df["rating"] > 5, "rating"] = median_valid_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = median_valid_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = median_valid_orders

    # mean of non-blank ratings, computed after step 4 and before filling
    mean_rating_observed = float(df["rating"].dropna().mean())
    df["rating"] = df["rating"].fillna(mean_rating_observed)

    tier1_rows = int((df["city"].isin(TIER1_CITIES)).sum())
    tier2_rows_excluded = int((~df["city"].isin(TIER1_CITIES)).sum())

    df_tier1 = df[df["city"].isin(TIER1_CITIES)].copy()

    df_tier1["price_tier"] = df_tier1["price_for_two"].map(price_tier)

    chain_restaurants = int((df_tier1["is_chain"] == 1).sum())

    tier_counts = df_tier1["price_tier"].value_counts()
    tier_Budget = int(tier_counts.get("Budget", 0))
    tier_Mid = int(tier_counts.get("Mid", 0))
    tier_Premium = int(tier_counts.get("Premium", 0))
    tier_Luxe = int(tier_counts.get("Luxe", 0))

    total_monthly_orders = float(df_tier1["monthly_orders"].sum())
    mean_monthly_orders = float(df_tier1["monthly_orders"].mean())
    mean_rating_clean = float(df_tier1["rating"].mean())

    results = {
        "raw_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "is_chain_nonstandard": is_chain_nonstandard,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_rating": blank_rating,
        "impossible_rating": impossible_rating,
        "impossible_price": impossible_price,
        "negative_orders": negative_orders,
        "distinct_city_spellings_before": distinct_city_spellings_before,
        "distinct_cuisine_spellings_before": distinct_cuisine_spellings_before,
        "distinct_city_after": distinct_city_after,
        "distinct_cuisine_after": distinct_cuisine_after,
        "median_valid_rating": median_valid_rating,
        "median_valid_price": median_valid_price,
        "median_valid_orders": median_valid_orders,
        "mean_rating_observed": mean_rating_observed,
        "tier1_rows": tier1_rows,
        "tier2_rows_excluded": tier2_rows_excluded,
        "chain_restaurants": chain_restaurants,
        "tier_Budget": tier_Budget,
        "tier_Mid": tier_Mid,
        "tier_Premium": tier_Premium,
        "tier_Luxe": tier_Luxe,
        "total_monthly_orders": total_monthly_orders,
        "mean_monthly_orders": mean_monthly_orders,
        "mean_rating_clean": mean_rating_clean,
    }

    return df_tier1, results


if __name__ == "__main__":
    df_tier1, results = build_clean_table()

    key_order = [
        "raw_rows", "duplicate_rows", "rows_after_dedupe", "blank_rating", "impossible_rating",
        "impossible_price", "negative_orders", "distinct_city_spellings_before",
        "distinct_cuisine_spellings_before", "distinct_city_after", "distinct_cuisine_after",
        "median_valid_rating", "median_valid_price", "median_valid_orders", "mean_rating_observed",
        "tier1_rows", "tier2_rows_excluded", "chain_restaurants", "tier_Budget", "tier_Mid",
        "tier_Premium", "tier_Luxe", "total_monthly_orders", "mean_monthly_orders", "mean_rating_clean",
    ]

    with open("outputs/part_a_results.txt", "w") as f:
        for key in key_order:
            f.write(f"{key} = {fmt(results[key])}\n")

    raw = load_csv("data/restaurants_raw.csv")
    with open("outputs/fingerprint.txt", "w") as f:
        f.write(f"restaurants_raw.csv rows = {len(raw)}\n")
        f.write(f"sum of monthly_orders = {int(raw['monthly_orders'].sum())}\n")
        f.write(f"sum of price_for_two = {int(raw['price_for_two'].sum())}\n")

    print("Part A complete.")
    for key in key_order:
        print(f"{key} = {fmt(results[key])}")
    print(f"is_chain_nonstandard = {fmt(results['is_chain_nonstandard'])}  "
          f"(data-dictionary note, not a results-file key)")
