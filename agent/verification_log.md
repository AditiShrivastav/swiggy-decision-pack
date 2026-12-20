# Verification log

Every claim below is from the guided reply in agent/run_1.md. Each was checked against a committed output file.

| # | Claim in the guided reply | File and value checked | Verdict |
|---|---|---|---|
| 1 | Biryani score is 0.8050 | outputs/part_c_results.txt, pick_1_score = 0.8050 | supported |
| 2 | Biryani is the only pick stable across all four weight sets | outputs/part_c_results.txt, stable_in_all_four = Biryani, count_stable_in_all_four = 1 | supported |
| 3 | Biryani has the top mean orders per restaurant, 590.3534 | outputs/part_b_results.txt, top_cuisine_mean_orders = 590.3534 | supported |
| 4 | South Indian is in the top three only under the demand weights | outputs/part_c_results.txt, top3_demand has South Indian; top3_quality and top3_headroom do not | supported |
| 5 | Mughlai is in the top three only under the headroom weights | outputs/part_c_results.txt, top3_headroom has Mughlai; top3_demand and top3_quality do not | supported |
| 6 | Desserts is fourth at 0.2063 and the gap to Mughlai is 0.2326 - 0.2063 = 0.0263 | outputs/part_c_scores.csv, Desserts 0.2063, Mughlai 0.2326; 0.2326 - 0.2063 = 0.0263 | supported |
| 7 | Premium below Mid is a real difference, p = 0.0000, reject H0 = yes | outputs/part_b_results.txt, test1_p_one_tail = 0.0000, test1_reject_h0 = yes | supported |
| 8 | Pizza below Mughlai is not supported, p = 0.4979 | outputs/part_b_results.txt, test2_p_one_tail = 0.4979, test2_reject_h0 = no | supported |
| 9 | 1257 Tier-1 restaurants and 480255 total monthly orders | outputs/part_a_results.txt, tier1_rows = 1257, total_monthly_orders = 480255 | supported |
| 10 | North Indian has the most total orders, 97609, but is not in the top three by score | outputs/part_b_results.txt, 97609; outputs/part_c_results.txt, pick_1 to pick_3 do not include North Indian | supported |
| 11 | A small change in the data or weights could swap Mughlai and Desserts | Not in any file. The gap of 0.0263 is small, but no test of this was run | unsupported (reasonable reading of a small gap, but not checked) |

## Defects found

1. Pack arithmetic defect, found in the first guided run. The first version of grounding fact 12 said the gap was 0.2326 - 0.2063 = 0.0262, which is wrong on its face because the difference of the two printed scores is 0.0263. The cause was that the pack used the gap of the unrounded scores while showing the rounded ones. The guided reply copied the wrong figure, as guardrail 1 tells it to quote the pack exactly. I fixed code/part_c.py so the gap is computed from the printed scores, regenerated every output, and reran the guided chat. This reply uses 0.0263.
2. Overreach in the guided reply (claim 11). The reply says a small change could swap the two cuisines, which no file shows. It also suggests a follow-up test on three cuisines, which is the model's own idea and is not in the pack. The guardrails say nothing about suggesting next steps, so a stricter spec would limit the reply to the pack.
3. Baseline defects. The baseline names Korean, Lebanese and regional Indian cuisines with no data behind them, and states "about 40 to 50 percent" confidence with no basis. None of its three picks can be checked against any file, and none of them appears in the 12 cuisines in the data.

## Baseline versus guided

The baseline gave three trend-based cuisines that are not in the data and a confidence number with no source, so none of it can be verified. The guided reply named Biryani, South Indian and Mughlai with their scores, said only Biryani is firm, and gave the 0.0263 gap to Desserts, and ten of its eleven claims matched the files. The guided reply still added one unchecked claim, so the pack made the answer checkable but did not remove the need for a person to verify it.
