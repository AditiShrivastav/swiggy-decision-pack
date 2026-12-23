"""Part C: score the 12 cuisines, test stability of the top three, write the recommendation and Part D tables.

Run from the repository root after code/part_b.py.
"""
import sys

sys.path.insert(0, ".")

import os

import numpy as np
import pandas as pd

from helpers import fmt
from part_a import build
from part_b import tables

OUT, DOCS, AGENT = "outputs", "docs", "agent"
BASE = (0.50, 0.30, -0.20)
ALTS = {"demand": (0.70, 0.20, -0.10), "quality": (0.30, 0.50, -0.20), "headroom": (0.40, 0.20, -0.40)}


def read_kv(path):
    return dict(line.rstrip("\n").split(" = ", 1) for line in open(path))


def main():
    for d in (OUT, DOCS, AGENT):
        os.makedirs(d, exist_ok=True)
    t1, _, _ = build()
    cu, ti, ce = tables(t1)
    z = cu[["cuisine"]].copy()
    for src, dst in (("mean_orders", "z_mean_orders"), ("mean_rating", "z_mean_rating"), ("restaurants", "z_restaurants")):
        z[dst] = (cu[src] - cu[src].mean()) / cu[src].std()

    def ranked(w):
        d = z.copy()
        d["score"] = w[0] * d["z_mean_orders"] + w[1] * d["z_mean_rating"] + w[2] * d["z_restaurants"]
        return d.sort_values("score", ascending=False).reset_index(drop=True)

    base = ranked(BASE)
    base.to_csv(f"{OUT}/part_c_scores.csv", index=False, float_format="%.4f")
    picks = list(base["cuisine"].head(3))
    top3 = {k: list(ranked(w)["cuisine"].head(3)) for k, w in ALTS.items()}
    stable = [p for p in picks if all(p in top3[k] for k in ALTS)]
    R = {"pick_1": picks[0], "pick_2": picks[1], "pick_3": picks[2],
         "pick_1_score": base.loc[0, "score"], "pick_2_score": base.loc[1, "score"], "pick_3_score": base.loc[2, "score"],
         "top3_demand": "; ".join(top3["demand"]), "top3_quality": "; ".join(top3["quality"]),
         "top3_headroom": "; ".join(top3["headroom"]),
         "stable_in_all_four": "; ".join(stable) if stable else "none",
         "count_stable_in_all_four": len(stable)}
    with open(f"{OUT}/part_c_results.txt", "w") as fh:
        for k, v in R.items():
            fh.write(f"{k} = {fmt(v)}\n")

    f = fmt
    A, B = read_kv(f"{OUT}/part_a_results.txt"), read_kv(f"{OUT}/part_b_results.txt")
    cmeta = cu.set_index("cuisine")
    unstable = [p for p in picks if p not in stable]
    # difference of the printed (4-decimal) scores, so the shown arithmetic adds up exactly
    gap = round(float(base.loc[2, "score"]), 4) - round(float(base.loc[3, "score"]), 4)

    # ---- findings ----
    L = ["# Part C findings", "", "## (a) Recommended cuisines", ""]
    for i, p in enumerate(picks):
        r = cmeta.loc[p]
        L.append(f"{i + 1}. **{p}**: mean_orders {f(r['mean_orders'])}, mean_rating {f(r['mean_rating'])}, "
                 f"restaurants {int(r['restaurants'])}, score {f(base.loc[i, 'score'])}")
    L += ["", "Score = 0.50 x z_mean_orders + 0.30 x z_mean_rating - 0.20 x z_restaurants, with z-scores across the 12 cuisines. "
          "The negative weight on restaurant count is deliberate: a crowded cuisine has less room for new listings.", "",
          "## (b) Stability under the three alternative weight sets", "",
          f"Top three under demand weights: {R['top3_demand']}. Under quality weights: {R['top3_quality']}. "
          f"Under headroom weights: {R['top3_headroom']}.", ""]
    L.append(f"Stable picks (in the base top three and in the top three of all three alternatives): {R['stable_in_all_four']} "
             f"({f(R['count_stable_in_all_four'])} of 3).")
    if unstable:
        L.append(f"Not stable: {'; '.join(unstable)}. Treat an unstable pick as conditional: invest in it only after the "
                 "assumption that moves it out of the top three (for example, the weight on demand or headroom) is checked.")
    else:
        L.append("All three picks are stable, so the recommendation does not depend on which of the four weight sets is used.")
    L += ["", "## (c) Gap between third and fourth", "",
          f"The base score of {base.loc[2, 'cuisine']} is {f(base.loc[2, 'score'])} and of {base.loc[3, 'cuisine']} "
          f"is {f(base.loc[3, 'score'])}, a gap of {f(round(float(base.loc[2, 'score']), 4))} - {f(round(float(base.loc[3, 'score']), 4))} = {f(gap)}; "
          + ("a gap this small means the third place is a close call and should be read as conditional."
             if gap < 0.25 else
             "a gap of this size means the third place is clearly ahead of the fourth on these weights."), "",
          "## (d) Caveats", "",
          "Correlation is not causation: a cuisine with high mean orders may sit in busier areas or have more chains, "
          "so the data does not show that investing in it will raise orders; cause unknown. "
          "Data limitation: the data is a single monthly snapshot of listings, so it cannot show trends or seasonality."]
    with open(f"{DOCS}/part_c_findings.md", "w") as fh:
        fh.write("\n".join(L) + "\n")

    # ---- chart spec (three charts, table of values from outputs) ----
    def tbl(df, cols):
        lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
        for _, r in df.iterrows():
            cells = []
            for c in cols:
                v = r[c]
                if isinstance(v, str):
                    cells.append(v)
                elif pd.api.types.is_integer_dtype(df[c]):
                    cells.append(str(int(v)))
                else:
                    cells.append(f(float(v)))
            lines.append("| " + " | ".join(cells) + " |")
        return lines
    cuo = pd.read_csv(f"{OUT}/part_b_cuisine_table.csv")
    tio = pd.read_csv(f"{OUT}/part_b_tier_table.csv")
    sco = pd.read_csv(f"{OUT}/part_c_scores.csv")
    C = ["# Chart specification", "", "Three charts. None is drawn or submitted; each is specified and backed by its table of values.", "",
         "## Chart 1: Which cuisines carry the orders?", "",
         "- Question: how are total monthly orders spread across the 12 cuisines?",
         "- Type: horizontal bar chart. Rule: comparison of one measure across categories.",
         "- Axes: x is total monthly orders (orders per month); y is cuisine, sorted by total orders, largest at the top.",
         "- Baseline: zero, because bar length encodes the value; a truncated baseline would give a lie factor above 1.",
         "- Colour: one hue for all bars (categories are not compared by colour); the three recommended cuisines in a darker shade of the same hue; colour-blind-friendly palette, no rainbow.",
         "- Table of values (outputs/part_b_cuisine_table.csv):", ""]
    C += tbl(cuo, ["cuisine", "restaurants", "total_orders", "mean_orders", "mean_rating"])
    C += ["", "## Chart 2: Does a higher price tier get more orders per restaurant?", "",
          "- Question: how do mean monthly orders per restaurant differ by price tier?",
          "- Type: vertical bar chart, tiers in price order (Budget, Mid, Premium, Luxe). Rule: comparison across ordered categories.",
          "- Axes: x is price tier (price for two in INR: below 300, 300 to 599, 600 to 999, 1000 or more); y is mean orders per restaurant per month.",
          "- Baseline: zero, to keep the lie factor at 1.",
          "- Colour: saturation rises with price tier (ordered magnitude), single hue, colour-blind-friendly.",
          "- Table of values (outputs/part_b_tier_table.csv):", ""]
    C += tbl(tio, ["price_tier", "restaurants", "total_orders", "mean_orders"])
    C += ["", "## Chart 3: Where is the headroom and the demand?", "",
          "- Question: which cuisines combine high demand with room to add listings?",
          "- Type: scatter plot, one point per cuisine, point label is the cuisine name. Rule: relationship between two measures.",
          "- Axes: x is restaurants (count of listings); y is mean orders per restaurant per month. Both axes may start above zero because points, not bar lengths, carry the value; the axis start is stated on the chart.",
          "- Colour: hue marks recommended versus not recommended (two hues, colour-blind-friendly); no rainbow.",
          "- Table of values (outputs/part_b_cuisine_table.csv, outputs/part_c_scores.csv):", ""]
    mer = cuo.merge(sco[["cuisine", "score"]], on="cuisine")
    C += tbl(mer, ["cuisine", "restaurants", "mean_orders", "score"])
    C += ["", "## Dashboard layout", "",
          "The layout is tiled, not floating: three fixed panels that do not overlap, so the reader can compare them side by side. Chart 1 is on the left as the main view, Chart 2 at the top right and Chart 3 at the bottom right. "
          "Chart 1 filters the others: clicking a cuisine bar highlights that cuisine's point in Chart 3 and shows its price-tier split in Chart 2. "
          "The reader gets one filter, a city selector for the eight Tier-1 cities, which re-computes all three charts for that city."]
    with open(f"{DOCS}/chart_spec.md", "w") as fh:
        fh.write("\n".join(C) + "\n")

    # ---- executive memo (at most 300 words) ----
    parts = []
    for p in unstable:
        out = [k for k in ALTS if p not in top3[k]]
        parts.append(f"{p} leaves the top three under {' and '.join(out)} weights")
    moves = "; ".join(parts) if parts else "all three picks hold under every weight set tested"
    r0 = cmeta.loc[picks[0]]
    M = ["# Executive memo", "", "To: Category Lead", "",
         f"**Problem.** The category team must choose three cuisines to invest in next across eight Tier-1 cities. "
         f"The cleaned data covers {f(A['tier1_rows'])} listings and {f(A['total_monthly_orders'])} orders a month; "
         "onboarding and catalog effort is limited, so each pick has to earn its place, and we need to know which cuisines to back and how sure we are.", "",
         f"**Challenge.** The raw extract had {f(A['duplicate_rows'])} duplicate rows, {f(A['blank_rating'])} blank ratings and "
         f"{f(A['impossible_price'])} impossible prices, all repaired by fixed rules. The statistical caution is that the data is one monthly "
         "snapshot and shows association only; why a cuisine sells more is cause unknown.", "",
         f"**Resolution.** Invest in {picks[0]}, {picks[1]} and {picks[2]}, scored {f(base.loc[0, 'score'])}, "
         f"{f(base.loc[1, 'score'])} and {f(base.loc[2, 'score'])}. "
         f"Only {R['stable_in_all_four']} stays in the top three under every alternative weight set, so the other two picks are conditional. "
         f"The gap between third place and fourth place ({cmeta.index[0] if False else base.loc[3, 'cuisine']}) is {f(gap)}. "
         f"Caveat that could change the answer: the third slot is close, and {picks[2]} leaves the top three under the "
         + " and ".join(k for k in ALTS if picks[2] not in top3[k]) + " weights. "
         f"Next step: the Category Analytics Manager will compare {picks[2]} with {base.loc[3, 'cuisine']} on a four-week listing test in two cities and report by 31 January 2027."]
    memo = "\n".join(M)
    assert len(memo.split()) <= 300, "memo too long"
    with open(f"{DOCS}/executive_memo.md", "w") as fh:
        fh.write(memo + "\n")

    # ---- grounding pack ----
    t1p = ti.set_index("price_tier")["mean_orders"]
    G = ["# Grounding pack", "", "Synthetic data only. No personal information. Treat the facts below as true; use nothing else.", "",
         "## Grounding facts (value, source file)", "",
         f"1. Tier-1 restaurants after cleaning: {f(A['tier1_rows'])} (outputs/part_a_results.txt, tier1_rows)",
         f"2. Total monthly orders in Tier-1: {f(A['total_monthly_orders'])} (outputs/part_a_results.txt, total_monthly_orders)",
         f"3. Duplicate rows removed from the raw file: {f(A['duplicate_rows'])} (outputs/part_a_results.txt, duplicate_rows)",
         f"4. Mean rating after cleaning: {f(A['mean_rating_clean'])} (outputs/part_a_results.txt, mean_rating_clean)",
         f"5. Top cuisine by total orders: {B['top_cuisine_by_total_orders']}, {B['top_cuisine_total_orders']} orders (outputs/part_b_results.txt)",
         f"6. Top cuisine by mean orders per restaurant: {B['top_cuisine_by_mean_orders']}, {B['top_cuisine_mean_orders']} (outputs/part_b_results.txt)",
         f"7. Price tier with the highest mean orders: {B['top_price_tier_by_mean_orders']} (outputs/part_b_results.txt)",
         f"8. Test 1, Premium below Mid: one-tailed p = {B['test1_p_one_tail']}, reject H0 = {B['test1_reject_h0']} (outputs/part_b_results.txt)",
         f"9. Test 2, Pizza below Mughlai: one-tailed p = {B['test2_p_one_tail']}, reject H0 = {B['test2_reject_h0']} (outputs/part_b_results.txt)",
         f"10. Final ranking, top three by score: {R['pick_1']} ({f(R['pick_1_score'])}); {R['pick_2']} ({f(R['pick_2_score'])}); "
         f"{R['pick_3']} ({f(R['pick_3_score'])}) (outputs/part_c_results.txt)",
         f"11. Stable picks across all four weight sets: {R['stable_in_all_four']} (outputs/part_c_results.txt)",
         f"12. Fourth-ranked cuisine: {base.loc[3, 'cuisine']}, score {f(base.loc[3, 'score'])}; gap to third place = "
         f"{f(round(float(base.loc[2, 'score']), 4))} - {f(round(float(base.loc[3, 'score']), 4))} = {f(gap)} (outputs/part_c_scores.csv)",
         f"13. Top three under the alternative weights: demand {R['top3_demand']}; quality {R['top3_quality']}; "
         f"headroom {R['top3_headroom']} (outputs/part_c_results.txt)", "",
         "## Decision guidelines", "",
         "1. Read the ranking by score, highest first; the score is 0.50 x z_mean_orders + 0.30 x z_mean_rating - 0.20 x z_restaurants.",
         "2. A difference counts as real only when a test rejects H0 at alpha 0.05; otherwise say the evidence is not enough.",
         "3. A pick that leaves the top three under any alternative weight set is conditional, not firm.",
         "4. Never recommend on one number alone; give the score, the stability result and the gap to the next cuisine together.",
         "5. Say \"cause unknown\" wherever the data shows association only; the data is one monthly snapshot.",
         "6. Money is written in INR; if a figure is not in this pack, say it is not available."]
    with open(f"{AGENT}/grounding_pack.md", "w") as fh:
        fh.write("\n".join(G) + "\n")
    print("part_c done")


if __name__ == "__main__":
    main()
