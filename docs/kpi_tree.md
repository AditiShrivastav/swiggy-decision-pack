# KPI tree

**North Star: total_monthly_orders = 480255** (orders in one month across the 1257 Tier-1 listings, after cleaning).

## Influencing metrics

1. **Listings in scope** (`tier1_rows`) = 1257. More active listings give more places to order from. Owner: Restaurant Onboarding Lead.
2. **Orders per listing** (`mean_monthly_orders`) = 382.0644. Better discovery and conversion raise it directly. Owner: Customer Growth Lead.
3. **Premium share of listings** (`tier_Premium / tier1_rows`) = 203 / 1257 = 0.1615. The price mix shifts which listings carry the volume. Owner: Pricing and Category Manager.

Check: North Star = tier1_rows x mean_monthly_orders = 1257 x 382.0644 = 480255.0000; the printed total is 480255. Any gap is rounding only.

## Guardrails

1. **Average rating** (`mean_rating_clean`) = 4.0872. Pushing orders through discounts or weaker listings can lower ratings. Owner: Customer Quality Lead.
2. **Chain share** (`chain_restaurants / tier1_rows`) = 245 / 1257 = 0.1949. Chasing volume can crowd out independent restaurants. Owner: Partnerships Lead.
3. **Blank-rating share** (`blank_rating / rows_after_dedupe`) = 109 / 1620 = 0.0673. Rapid listing growth can add restaurants with no rating history. Owner: Data Quality Lead.

## Classification

This tree is descriptive: it explains what the monthly order total is made of. Part C adds a prescriptive step, a scored ranking of cuisines that says where to invest next.
