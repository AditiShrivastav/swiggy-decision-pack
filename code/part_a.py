"""Part A: clean the raw restaurant file in the pinned order.

Run from the repository root after `python generate_data.py`.
Writes outputs/fingerprint.txt, outputs/part_a_results.txt, docs/kpi_tree.md and docs/data_dictionary.md.
Other parts import build() to get the cleaned Tier-1 table.
"""
import sys

sys.path.insert(0, ".")

import os

import numpy as np
import pandas as pd

from helpers import count_distinct, drop_exact_duplicates, fmt, load_csv

DATA, OUT, DOCS = "data", "outputs", "docs"
TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]
CITY_SYNONYMS = {"bangalore": "Bengaluru", "new delhi": "Delhi", "bombay": "Mumbai",
                 "calcutta": "Kolkata", "madras": "Chennai"}


def clean_city(x):
    if pd.isna(x):
        return x
    s = str(x).strip().lower()
    return CITY_SYNONYMS.get(s, s.title())


def clean_cuisine(x):
    if pd.isna(x):
        return x
    s = str(x).strip().lower().replace("-", " ").replace("fastfood", "fast food")
    return s.title()


def clean_chain(x):
    return 1 if str(x).strip().lower() in ("yes", "y") else 0


def price_tier(p):
    if p < 300:
        return "Budget"
    if p < 600:
        return "Mid"
    if p < 1000:
        return "Premium"
    return "Luxe"


def build():
    """Return (tier1_table, results_dict_in_order, extras_dict)."""
    raw = load_csv(f"{DATA}/restaurants_raw.csv")
    for c in ("rating", "price_for_two", "monthly_orders"):
        raw[c] = pd.to_numeric(raw[c], errors="coerce")
    raw_rows = len(raw)

    # 1. duplicates
    df = drop_exact_duplicates(raw).reset_index(drop=True)
    rows_after = len(df)

    # 2. count defects (after dedupe, before any replacement)
    blank_rating = int(df["rating"].isna().sum())
    impossible_rating = int((df["rating"] > 5).sum())
    impossible_price = int((df["price_for_two"] > 3000).sum())
    negative_orders = int((df["monthly_orders"] < 0).sum())
    city_before = count_distinct(df["city"])
    cuisine_before = count_distinct(df["cuisine"])
    chain_nonstandard = int((~df["is_chain"].isin(["Yes", "No"])).sum())

    # 3. standardise text
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)
    city_after = count_distinct(df["city"])
    cuisine_after = count_distinct(df["cuisine"])
    if city_after != 12 or cuisine_after != 12:
        print("WARNING: expected 12 cities and 12 cuisines, got", city_after, cuisine_after)

    # 4. impossible values -> median of valid values (all cities, before any replacement)
    med_rating = df.loc[df["rating"] <= 5, "rating"].median()
    med_price = df.loc[df["price_for_two"] <= 3000, "price_for_two"].median()
    med_orders = df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median()
    df.loc[df["rating"] > 5, "rating"] = med_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = med_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = med_orders

    # 5. blank ratings -> mean of non-blank ratings (after step 4, before filling)
    mean_rating_obs = df["rating"].mean()
    df["rating"] = df["rating"].fillna(mean_rating_obs)

    # 6. scope: Tier-1 cities only
    tier1 = df[df["city"].isin(TIER1)].copy()
    tier2_excluded = len(df) - len(tier1)

    # 7. price tier
    tier1["price_tier"] = tier1["price_for_two"].map(price_tier)
    counts = tier1["price_tier"].value_counts()

    R = {
        "raw_rows": raw_rows,
        "duplicate_rows": raw_rows - rows_after,
        "rows_after_dedupe": rows_after,
        "blank_rating": blank_rating,
        "impossible_rating": impossible_rating,
        "impossible_price": impossible_price,
        "negative_orders": negative_orders,
        "distinct_city_spellings_before": city_before,
        "distinct_cuisine_spellings_before": cuisine_before,
        "distinct_city_after": city_after,
        "distinct_cuisine_after": cuisine_after,
        "median_valid_rating": med_rating,
        "median_valid_price": med_price,
        "median_valid_orders": med_orders,
        "mean_rating_observed": mean_rating_obs,
        "tier1_rows": len(tier1),
        "tier2_rows_excluded": tier2_excluded,
        "chain_restaurants": int((tier1["is_chain"] == 1).sum()),
        "tier_Budget": int(counts.get("Budget", 0)),
        "tier_Mid": int(counts.get("Mid", 0)),
        "tier_Premium": int(counts.get("Premium", 0)),
        "tier_Luxe": int(counts.get("Luxe", 0)),
        "total_monthly_orders": tier1["monthly_orders"].sum(),
        "mean_monthly_orders": tier1["monthly_orders"].mean(),
        "mean_rating_clean": tier1["rating"].mean(),
    }
    # whole-number order totals print as integers
    if float(R["total_monthly_orders"]).is_integer():
        R["total_monthly_orders"] = int(R["total_monthly_orders"])
    extras = {"chain_nonstandard": chain_nonstandard, "raw": raw}
    return tier1.reset_index(drop=True), R, extras


def write_docs(R, X):
    f = fmt
    chain_share = R["chain_restaurants"] / R["tier1_rows"]
    blank_share = R["blank_rating"] / R["rows_after_dedupe"]
    prem_share = R["tier_Premium"] / R["tier1_rows"]
    product = R["tier1_rows"] * R["mean_monthly_orders"]
    tree = [
        "# KPI tree", "",
        f"**North Star: total_monthly_orders = {f(R['total_monthly_orders'])}** (orders in one month across the "
        f"{f(R['tier1_rows'])} Tier-1 listings, after cleaning).", "",
        "## Influencing metrics", "",
        f"1. **Listings in scope** (`tier1_rows`) = {f(R['tier1_rows'])}. More active listings give more places to order from. "
        "Owner: Restaurant Onboarding Lead.",
        f"2. **Orders per listing** (`mean_monthly_orders`) = {f(R['mean_monthly_orders'])}. Better discovery and conversion raise "
        "it directly. Owner: Customer Growth Lead.",
        f"3. **Premium share of listings** (`tier_Premium / tier1_rows`) = {f(R['tier_Premium'])} / {f(R['tier1_rows'])} = "
        f"{f(prem_share)}. The price mix shifts which listings carry the volume. Owner: Pricing and Category Manager.", "",
        "Check: North Star = tier1_rows x mean_monthly_orders = "
        f"{f(R['tier1_rows'])} x {f(R['mean_monthly_orders'])} = {f(product)}; the printed total is {f(R['total_monthly_orders'])}. "
        "Any gap is rounding only.", "",
        "## Guardrails", "",
        f"1. **Average rating** (`mean_rating_clean`) = {f(R['mean_rating_clean'])}. Pushing orders through discounts or "
        "weaker listings can lower ratings. Owner: Customer Quality Lead.",
        f"2. **Chain share** (`chain_restaurants / tier1_rows`) = {f(R['chain_restaurants'])} / {f(R['tier1_rows'])} = "
        f"{f(chain_share)}. Chasing volume can crowd out independent restaurants. Owner: Partnerships Lead.",
        f"3. **Blank-rating share** (`blank_rating / rows_after_dedupe`) = {f(R['blank_rating'])} / {f(R['rows_after_dedupe'])} = "
        f"{f(blank_share)}. Rapid listing growth can add restaurants with no rating history. Owner: Data Quality Lead.", "",
        "## Classification", "",
        "This tree is descriptive: it explains what the monthly order total is made of. Part C adds a prescriptive step, "
        "a scored ranking of cuisines that says where to invest next."]
    with open(f"{DOCS}/kpi_tree.md", "w") as fh:
        fh.write("\n".join(tree) + "\n")

    rows = [
        ("restaurant_id", "Listing number", "integer, unique per listing",
         "Catalog Operations", f"Exact duplicate rows repeat the same id ({f(R['duplicate_rows'])} rows removed)."),
        ("restaurant_name", "Name of the restaurant", "text",
         "Catalog Operations", "Names are not unique across outlets, so the name cannot identify a listing."),
        ("city", "City of the listing", "12 cities after cleaning (8 Tier-1, 4 Tier-2)",
         "Catalog Operations",
         f"Inconsistent spellings: {f(R['distinct_city_spellings_before'])} distinct raw strings reduce to "
         f"{f(R['distinct_city_after'])} cities."),
        ("cuisine", "Main cuisine", "12 cuisines after cleaning",
         "Category Team",
         f"Inconsistent spellings: {f(R['distinct_cuisine_spellings_before'])} distinct raw strings reduce to "
         f"{f(R['distinct_cuisine_after'])} cuisines."),
        ("price_for_two", "Typical price for two people", "INR, valid 0 to 3000",
         "Pricing Team", f"{f(R['impossible_price'])} values above INR 3000, replaced by the median INR {f(R['median_valid_price'])}."),
        ("rating", "Average customer rating", "0 to 5",
         "Customer Quality",
         f"{f(R['blank_rating'])} blank cells and {f(R['impossible_rating'])} values above 5."),
        ("rating_count", "Number of ratings behind rating", "integer, 0 or more",
         "Customer Quality", "A rating built on few ratings is noisy, and this analysis does not weight by rating_count."),
        ("monthly_orders", "Orders received in one month", "integer, 0 or more",
         "Growth Analytics", f"{f(R['negative_orders'])} negative values, replaced by the median {f(R['median_valid_orders'])}."),
        ("is_chain", "Chain membership", "Yes or No (1 or 0 after cleaning)",
         "Partnerships",
         f"{f(X['chain_nonstandard'])} rows are anything other than exactly Yes or No (spelling variants)."),
    ]
    d = ["# Data dictionary", "", "| table | column | meaning | unit or allowed values | owning team | data-quality risk |",
         "|---|---|---|---|---|---|"]
    for r in rows:
        d.append("| restaurants_raw.csv | " + " | ".join(r) + " |")
    with open(f"{DOCS}/data_dictionary.md", "w") as fh:
        fh.write("\n".join(d) + "\n")


def main():
    for d in (OUT, DOCS):
        os.makedirs(d, exist_ok=True)
    tier1, R, X = build()
    raw = X["raw"]
    with open(f"{OUT}/fingerprint.txt", "w") as fh:
        fh.write(f"restaurants_raw.csv rows = {len(raw)}\n")
        fh.write(f"sum of monthly_orders = {int(raw['monthly_orders'].sum())}\n")
        fh.write(f"sum of price_for_two = {int(raw['price_for_two'].sum())}\n")
    with open(f"{OUT}/part_a_results.txt", "w") as fh:
        for k, v in R.items():
            fh.write(f"{k} = {fmt(v)}\n")
    write_docs(R, X)
    print("part_a done")


if __name__ == "__main__":
    main()
