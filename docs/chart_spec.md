# Chart specification

Three charts. None is drawn or submitted; each is specified and backed by its table of values.

## Chart 1: Which cuisines carry the orders?

- Question: how are total monthly orders spread across the 12 cuisines?
- Type: horizontal bar chart. Rule: comparison of one measure across categories.
- Axes: x is total monthly orders (orders per month); y is cuisine, sorted by total orders, largest at the top.
- Baseline: zero, because bar length encodes the value; a truncated baseline would give a lie factor above 1.
- Colour: one hue for all bars (categories are not compared by colour); the three recommended cuisines in a darker shade of the same hue; colour-blind-friendly palette, no rainbow.
- Table of values (outputs/part_b_cuisine_table.csv):

| cuisine | restaurants | total_orders | mean_orders | mean_rating |
|---|---|---|---|---|
| North Indian | 192 | 97609 | 508.3802 | 4.0635 |
| Fast Food | 155 | 72194 | 465.7677 | 3.8124 |
| Biryani | 116 | 68481 | 590.3534 | 4.1004 |
| South Indian | 122 | 53990 | 442.5410 | 4.1838 |
| Chinese | 141 | 53622 | 380.2979 | 3.8902 |
| Pizza | 97 | 32215 | 332.1134 | 4.0125 |
| Mughlai | 75 | 24917 | 332.2267 | 4.2032 |
| Desserts | 96 | 21060 | 219.3750 | 4.5202 |
| Street Food | 72 | 20337 | 282.4583 | 3.9636 |
| Bakery | 70 | 16951 | 242.1571 | 4.3551 |
| Continental | 65 | 10464 | 160.9846 | 4.0751 |
| Healthy Bowls | 56 | 8415 | 150.2679 | 4.2581 |

## Chart 2: Does a higher price tier get more orders per restaurant?

- Question: how do mean monthly orders per restaurant differ by price tier?
- Type: vertical bar chart, tiers in price order (Budget, Mid, Premium, Luxe). Rule: comparison across ordered categories.
- Axes: x is price tier (price for two in INR: below 300, 300 to 599, 600 to 999, 1000 or more); y is mean orders per restaurant per month.
- Baseline: zero, to keep the lie factor at 1.
- Colour: saturation rises with price tier (ordered magnitude), single hue, colour-blind-friendly.
- Table of values (outputs/part_b_tier_table.csv):

| price_tier | restaurants | total_orders | mean_orders |
|---|---|---|---|
| Mid | 582 | 252088 | 433.1409 |
| Budget | 427 | 154358 | 361.4941 |
| Premium | 203 | 66050 | 325.3695 |
| Luxe | 45 | 7759 | 172.4222 |

## Chart 3: Where is the headroom and the demand?

- Question: which cuisines combine high demand with room to add listings?
- Type: scatter plot, one point per cuisine, point label is the cuisine name. Rule: relationship between two measures.
- Axes: x is restaurants (count of listings); y is mean orders per restaurant per month. Both axes may start above zero because points, not bar lengths, carry the value; the axis start is stated on the chart.
- Colour: hue marks recommended versus not recommended (two hues, colour-blind-friendly); no rainbow.
- Table of values (outputs/part_b_cuisine_table.csv, outputs/part_c_scores.csv):

| cuisine | restaurants | mean_orders | score |
|---|---|---|---|
| North Indian | 192 | 508.3802 | 0.0914 |
| Fast Food | 155 | 465.7677 | -0.2628 |
| Biryani | 116 | 590.3534 | 0.8050 |
| South Indian | 122 | 442.5410 | 0.3730 |
| Chinese | 141 | 380.2979 | -0.3842 |
| Pizza | 97 | 332.1134 | -0.1612 |
| Mughlai | 75 | 332.2267 | 0.2326 |
| Desserts | 96 | 219.3750 | 0.2063 |
| Street Food | 72 | 282.4583 | -0.2928 |
| Bakery | 70 | 242.1571 | 0.1634 |
| Continental | 65 | 160.9846 | -0.5259 |
| Healthy Bowls | 56 | 150.2679 | -0.2448 |

## Dashboard layout

The layout is tiled, not floating: three fixed panels that do not overlap, so the reader can compare them side by side. Chart 1 is on the left as the main view, Chart 2 at the top right and Chart 3 at the bottom right. Chart 1 filters the others: clicking a cuisine bar highlights that cuisine's point in Chart 3 and shows its price-tier split in Chart 2. The reader gets one filter, a city selector for the eight Tier-1 cities, which re-computes all three charts for that city.
