# Verification log

Every claim below is from the guided reply in agent/run_1.md. Each was checked against a committed output file.

| # | Claim in the guided reply | File and value checked | Verdict |
|---|---|---|---|
| 1 | Final scores are Biryani 0.8050, South Indian 0.3730, Mughlai 0.2326 | outputs/part_c_results.txt, pick_1_score, pick_2_score, pick_3_score | supported |
| 2 | Biryani is the only pick stable across all four weight sets | outputs/part_c_results.txt, stable_in_all_four = Biryani, count_stable_in_all_four = 1 | supported |
| 3 | Demand top three is Biryani; North Indian; South Indian, so Mughlai drops out | outputs/part_c_results.txt, top3_demand | supported |
| 4 | Quality top three is Desserts; Bakery; Biryani, so neither South Indian nor Mughlai is in it | outputs/part_c_results.txt, top3_quality | supported |
| 5 | Headroom top three is Biryani; Mughlai; Bakery, so South Indian drops out | outputs/part_c_results.txt, top3_headroom | supported |
| 6 | Desserts is fourth at 0.2063 and the gap to Mughlai is 0.2326 - 0.2063 = 0.0263 | outputs/part_c_scores.csv, Desserts 0.2063, Mughlai 0.2326 | supported |
| 7 | Biryani minus South Indian is 0.8050 - 0.3730 = 0.4320 | outputs/part_c_results.txt, pick_1_score and pick_2_score; arithmetic checked | supported |
| 8 | Biryani has the highest mean orders per restaurant, 590.3534 | outputs/part_b_results.txt, top_cuisine_mean_orders = 590.3534 | supported |
| 9 | North Indian has the highest total orders, 97609, and is not in the final top three | outputs/part_b_results.txt, 97609; outputs/part_c_results.txt, pick_1 to pick_3 | supported |
| 10 | Pizza below Mughlai has p = 0.4979, reject H0 = no | outputs/part_b_results.txt, test2_p_one_tail = 0.4979, test2_reject_h0 = no | supported |
| 11 | Biryani appears in the top three under every weight set | outputs/part_c_results.txt, Biryani is in top3_demand, top3_quality and top3_headroom | supported |
| 12 | South Indian is "moderately sure" and Mughlai "least sure" | No file holds a confidence grade; the labels are the model's own wording | unsupported (judgement, not a number) |

## Defects found

1. Pack arithmetic defect, found in the first guided run. The first version of grounding fact 12 said the gap was 0.2326 - 0.2063 = 0.0262, which is wrong on its face because the difference of the two printed scores is 0.0263. The cause was that the pack used the gap of the unrounded scores while showing the rounded ones. The guided reply copied the wrong figure, as guardrail 1 tells it to quote the pack exactly. I fixed code/part_c.py so the gap is computed from the printed scores, regenerated every output, and reran the guided chat. This reply uses 0.0263.
2. Overreach in the guided reply (claim 12). The reply grades its confidence as "confident", "moderately sure" and "least sure", which no file contains, and it suggests a follow-up test, which is the model's own idea and is not in the pack. The guardrails do not limit confidence labels or next-step suggestions, so a stricter spec would.
3. Autonomy-level defect in the spec. The first spec said "Level 3 of the seven-level ladder", but the course ladder starts with the chatbot and then the co-pilot, and an assistant that only answers from pasted facts with no tools is a chatbot. I changed the spec to Level 1, chatbot, and reran the guided chat, so run_1.md matches the committed spec.
4. Baseline defects. The baseline names Korean, Lebanese and regional Indian cuisines with no data behind them, and states "about 40 to 50 percent" confidence with no basis. None of its three picks can be checked against any file, and none of them appears in the 12 cuisines in the data.

## Baseline versus guided

The baseline gave three trend-based cuisines that are not in the data and a confidence number with no source, so none of it can be verified. The guided reply named Biryani, South Indian and Mughlai with their scores, said only Biryani is firm, and gave the 0.0263 gap to Desserts, and eleven of its twelve claims matched the files. The guided reply still added one unchecked judgement, so the pack made the answer checkable but did not remove the need for a person to verify it.
