# Part C findings

## (a) Recommended cuisines

1. **Biryani**: mean_orders 590.3534, mean_rating 4.1004, restaurants 116, score 0.8050
2. **South Indian**: mean_orders 442.5410, mean_rating 4.1838, restaurants 122, score 0.3730
3. **Mughlai**: mean_orders 332.2267, mean_rating 4.2032, restaurants 75, score 0.2326

Score = 0.50 x z_mean_orders + 0.30 x z_mean_rating - 0.20 x z_restaurants, with z-scores across the 12 cuisines. The negative weight on restaurant count is deliberate: a crowded cuisine has less room for new listings.

## (b) Stability under the three alternative weight sets

Top three under demand weights: Biryani; North Indian; South Indian. Under quality weights: Desserts; Bakery; Biryani. Under headroom weights: Biryani; Mughlai; Bakery.

Stable picks (in the base top three and in the top three of all three alternatives): Biryani (1 of 3).
Not stable: South Indian; Mughlai. Treat an unstable pick as conditional: invest in it only after the assumption that moves it out of the top three (for example, the weight on demand or headroom) is checked.

## (c) Gap between third and fourth

The base score of Mughlai is 0.2326 and of Desserts is 0.2063, a gap of 0.2326 - 0.2063 = 0.0263; a gap this small means the third place is a close call and should be read as conditional.

## (d) Caveats

Correlation is not causation: a cuisine with high mean orders may sit in busier areas or have more chains, so the data does not show that investing in it will raise orders; cause unknown. Data limitation: the data is a single monthly snapshot of listings, so it cannot show trends or seasonality.
