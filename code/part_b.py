"""Part B: where the orders are, and two hypothesis tests.

Run from the repository root after code/part_a.py.
"""
import sys

sys.path.insert(0, ".")

import os

import numpy as np
import pandas as pd

from helpers import fmt, welch_test
from part_a import build

OUT, DOCS = "outputs", "docs"


def tables(t1):
    """Cuisine, tier and cell tables at full precision (rounding happens only when writing)."""
    cu = (t1.groupby("cuisine")
            .agg(restaurants=("restaurant_id", "count"), total_orders=("monthly_orders", "sum"),
                 mean_orders=("monthly_orders", "mean"), mean_rating=("rating", "mean"))
            .reset_index().sort_values("total_orders", ascending=False).reset_index(drop=True))
    ti = (t1.groupby("price_tier")
            .agg(restaurants=("restaurant_id", "count"), total_orders=("monthly_orders", "sum"),
                 mean_orders=("monthly_orders", "mean"))
            .reset_index().sort_values("mean_orders", ascending=False).reset_index(drop=True))
    t = t1.copy()
    t["cell"] = t["cuisine"] + " | " + t["price_tier"]
    ce = (t.groupby("cell")
            .agg(restaurants=("restaurant_id", "count"), mean_orders=("monthly_orders", "mean"))
            .reset_index())
    ce = ce[ce["restaurants"] >= 10].sort_values("mean_orders", ascending=False).reset_index(drop=True)
    return cu, ti, ce


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(DOCS, exist_ok=True)
    t1, _, _ = build()
    cu, ti, ce = tables(t1)
    cu.to_csv(f"{OUT}/part_b_cuisine_table.csv", index=False, float_format="%.4f")
    ti.to_csv(f"{OUT}/part_b_tier_table.csv", index=False, float_format="%.4f")
    ce.to_csv(f"{OUT}/part_b_cell_table.csv", index=False, float_format="%.4f")

    by_mean = cu.sort_values("mean_orders", ascending=False).reset_index(drop=True)
    tier_mean = ti.set_index("price_tier")["mean_orders"]
    R = {
        "top_cuisine_by_total_orders": cu.loc[0, "cuisine"],
        "top_cuisine_total_orders": cu.loc[0, "total_orders"],
        "top_cuisine_by_mean_orders": by_mean.loc[0, "cuisine"],
        "top_cuisine_mean_orders": by_mean.loc[0, "mean_orders"],
        "top_price_tier_by_mean_orders": ti.loc[0, "price_tier"],
        "mean_orders_Budget": tier_mean["Budget"],
        "mean_orders_Mid": tier_mean["Mid"],
        "mean_orders_Premium": tier_mean["Premium"],
        "mean_orders_Luxe": tier_mean["Luxe"],
        "cells_with_10_or_more": len(ce),
        "best_cell": ce.loc[0, "cell"],
        "best_cell_mean_orders": ce.loc[0, "mean_orders"],
    }
    if float(R["top_cuisine_total_orders"]).is_integer():
        R["top_cuisine_total_orders"] = int(R["top_cuisine_total_orders"])

    def run_test(name, a, b):
        ma, mb, t, dof, p = welch_test(a, b)
        R[f"{name}_mean_a"], R[f"{name}_mean_b"], R[f"{name}_t"] = ma, mb, t
        R[f"{name}_df"], R[f"{name}_p_one_tail"] = dof, p
        R[f"{name}_reject_h0"] = bool(p < 0.05)

    o = t1["monthly_orders"]
    run_test("test1", o[t1["price_tier"] == "Premium"], o[t1["price_tier"] == "Mid"])
    run_test("test2", o[t1["cuisine"] == "Pizza"], o[t1["cuisine"] == "Mughlai"])

    with open(f"{OUT}/part_b_results.txt", "w") as fh:
        for k, v in R.items():
            fh.write(f"{k} = {fmt(v)}\n")

    f = fmt
    top_t = cu.loc[0]
    L = ["# Part B findings", ""]
    # (a)
    if R["top_cuisine_by_total_orders"] == R["top_cuisine_by_mean_orders"]:
        L.append(f"**(a)** {R['top_cuisine_by_total_orders']} ranks first both by total orders ({f(top_t['total_orders'])}) "
                 f"and by mean orders per restaurant ({f(R['top_cuisine_mean_orders'])}), so the two rankings agree at the top. "
                 "They can still differ lower down, because total orders = restaurants x mean orders.")
    else:
        mrow = cu[cu["cuisine"] == R["top_cuisine_by_mean_orders"]].iloc[0]
        L.append(f"**(a)** {R['top_cuisine_by_total_orders']} ranks first by total orders ({f(R['top_cuisine_total_orders'])}), "
                 f"while {R['top_cuisine_by_mean_orders']} ranks first by mean orders per restaurant "
                 f"({f(R['top_cuisine_mean_orders'])}). The rankings differ because total orders = restaurants x mean orders: "
                 f"{R['top_cuisine_by_total_orders']} has {f(top_t['restaurants'])} restaurants at a mean of {f(top_t['mean_orders'])}, "
                 f"while {R['top_cuisine_by_mean_orders']} has {f(mrow['restaurants'])} restaurants.")
    L.append("")
    L.append(f"**(b)** {R['top_price_tier_by_mean_orders']} leads on mean orders "
             f"(Budget {f(R['mean_orders_Budget'])}, Mid {f(R['mean_orders_Mid'])}, Premium {f(R['mean_orders_Premium'])}, "
             f"Luxe {f(R['mean_orders_Luxe'])}). The best cuisine and price cell is {R['best_cell']} at "
             f"{f(R['best_cell_mean_orders'])} orders per restaurant, among {f(R['cells_with_10_or_more'])} cells with at least 10 restaurants.")
    L.append("")
    d1 = "reject H0" if R["test1_reject_h0"] else "fail to reject H0"
    L.append("**(c)** Test 1. H0: mean orders of Premium restaurants are at least those of Mid-tier restaurants. "
             "H1: Premium restaurants receive fewer orders on average than Mid-tier ones. "
             f"Premium mean {f(R['test1_mean_a'])}, Mid mean {f(R['test1_mean_b'])}, one-tailed p = {f(R['test1_p_one_tail'])}"
             + (" (below 0.00005, so it prints as 0.0000)" if R["test1_p_one_tail"] < 0.00005 else "") + ". "
             f"At alpha 0.05 we {d1}. A Type I error would mean concluding that Premium restaurants get fewer orders "
             "when they do not, and cutting Premium catalog effort for no reason.")
    L.append("")
    d2 = "reject H0" if R["test2_reject_h0"] else "fail to reject H0"
    extra = ("Rejecting H0 supports H1 at the 5 percent level, but it does not show why the gap exists; cause unknown. "
             if R["test2_reject_h0"] else
             "Failing to reject H0 does not prove that Pizza does at least as well as Mughlai, or that the two are equal. "
             "It only says this sample does not give enough evidence of a gap, and a small sample or high spread can hide a real one. ")
    L.append(f"**(d)** Test 2 (Pizza mean {f(R['test2_mean_a'])}, Mughlai mean {f(R['test2_mean_b'])}, "
             f"one-tailed p = {f(R['test2_p_one_tail'])}): we {d2} at alpha 0.05. {extra}"
             "A Type II error here would mean missing a real order gap between Pizza and Mughlai, "
             "and so treating the two cuisines as equally attractive for catalog investment.")
    L.append("")
    L.append("**(e)** Chain membership is a lurking variable: chain restaurants may be both priced higher and better known, "
             "so the price-tier pattern can appear without price causing it. The data shows correlation, not causation; cause unknown.")
    with open(f"{DOCS}/part_b_findings.md", "w") as fh:
        fh.write("\n".join(L) + "\n")
    print("part_b done")


if __name__ == "__main__":
    main()
