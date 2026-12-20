# Grounding pack

Synthetic data only. No personal information. Treat the facts below as true; use nothing else.

## Grounding facts (value, source file)

1. Tier-1 restaurants after cleaning: 1257 (outputs/part_a_results.txt, tier1_rows)
2. Total monthly orders in Tier-1: 480255 (outputs/part_a_results.txt, total_monthly_orders)
3. Duplicate rows removed from the raw file: 45 (outputs/part_a_results.txt, duplicate_rows)
4. Mean rating after cleaning: 4.0872 (outputs/part_a_results.txt, mean_rating_clean)
5. Top cuisine by total orders: North Indian, 97609 orders (outputs/part_b_results.txt)
6. Top cuisine by mean orders per restaurant: Biryani, 590.3534 (outputs/part_b_results.txt)
7. Price tier with the highest mean orders: Mid (outputs/part_b_results.txt)
8. Test 1, Premium below Mid: one-tailed p = 0.0000, reject H0 = yes (outputs/part_b_results.txt)
9. Test 2, Pizza below Mughlai: one-tailed p = 0.4979, reject H0 = no (outputs/part_b_results.txt)
10. Final ranking, top three by score: Biryani (0.8050); South Indian (0.3730); Mughlai (0.2326) (outputs/part_c_results.txt)
11. Stable picks across all four weight sets: Biryani (outputs/part_c_results.txt)
12. Fourth-ranked cuisine: Desserts, score 0.2063; gap to third place = 0.2326 - 0.2063 = 0.0263 (outputs/part_c_scores.csv)
13. Top three under the alternative weights: demand Biryani; North Indian; South Indian; quality Desserts; Bakery; Biryani; headroom Biryani; Mughlai; Bakery (outputs/part_c_results.txt)

## Decision guidelines

1. Read the ranking by score, highest first; the score is 0.50 x z_mean_orders + 0.30 x z_mean_rating - 0.20 x z_restaurants.
2. A difference counts as real only when a test rejects H0 at alpha 0.05; otherwise say the evidence is not enough.
3. A pick that leaves the top three under any alternative weight set is conditional, not firm.
4. Never recommend on one number alone; give the score, the stability result and the gap to the next cuisine together.
5. Say "cause unknown" wherever the data shows association only; the data is one monthly snapshot.
6. Money is written in INR; if a figure is not in this pack, say it is not available.
