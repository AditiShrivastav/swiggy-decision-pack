# Data dictionary

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw.csv | restaurant_id | Listing number | integer, unique per listing | Catalog Operations | Exact duplicate rows repeat the same id (45 rows removed). |
| restaurants_raw.csv | restaurant_name | Name of the restaurant | text | Catalog Operations | Names are not unique across outlets, so the name cannot identify a listing. |
| restaurants_raw.csv | city | City of the listing | 12 cities after cleaning (8 Tier-1, 4 Tier-2) | Catalog Operations | Inconsistent spellings: 24 distinct raw strings reduce to 12 cities. |
| restaurants_raw.csv | cuisine | Main cuisine | 12 cuisines after cleaning | Category Team | Inconsistent spellings: 21 distinct raw strings reduce to 12 cuisines. |
| restaurants_raw.csv | price_for_two | Typical price for two people | INR, valid 0 to 3000 | Pricing Team | 13 values above INR 3000, replaced by the median INR 370.0000. |
| restaurants_raw.csv | rating | Average customer rating | 0 to 5 | Customer Quality | 109 blank cells and 14 values above 5. |
| restaurants_raw.csv | rating_count | Number of ratings behind rating | integer, 0 or more | Customer Quality | A rating built on few ratings is noisy, and this analysis does not weight by rating_count. |
| restaurants_raw.csv | monthly_orders | Orders received in one month | integer, 0 or more | Growth Analytics | 13 negative values, replaced by the median 278.0000. |
| restaurants_raw.csv | is_chain | Chain membership | Yes or No (1 or 0 after cleaning) | Partnerships | 89 rows are anything other than exactly Yes or No (spelling variants). |
