# Swiggy restaurant catalog: Decision Pack

Which three cuisines deserve more catalog investment in Tier-1 cities, and how sure are we. Synthetic data only.

## Run order (from the repository root, Python 3.9+)

```
pip install -r requirements.txt
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

`data/` is generated and is not committed.

## Fingerprint

```
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

`outputs/fingerprint.txt` is written by `code/part_a.py` from the generated file and must match the lines above.

## Why each cleaning rule is reasonable

1. Exact duplicate rows are dropped (first kept) because a repeated listing would count the same orders twice.
2. Defects are counted after dedupe and before any replacement so the counts describe the file we actually use.
3. City, cuisine and chain labels are standardised so that spelling variants fall into one group each (12 cities, 12 cuisines).
4. Impossible values are replaced by the median of valid values, which is not pulled by outliers; the medians were computed on all de-duplicated rows before any replacement was made.
5. Blank ratings are kept and filled with the mean of the non-blank ratings, computed after step 4 and before filling, so no restaurant is lost for a missing rating.
6. Only the eight Tier-1 cities are kept, because the question is about Tier-1 and the four Tier-2 cities behave differently.
7. Price tiers use fixed cut points on the cleaned price so every restaurant lands in exactly one tier.

## Layout

- `code/` part_a.py (cleaning, KPI tree, data dictionary), part_b.py (tables and two tests), part_c.py (scores, stability, findings, chart spec, memo, grounding pack)
- `outputs/` fingerprint, three results files, and the CSVs for Parts B and C
- `docs/` kpi_tree, data_dictionary, part_b_findings, part_c_findings, chart_spec, executive_memo
- `agent/` agent_spec, grounding_pack, baseline_run, run_1, verification_log

## Our own choices where the brief is silent

- Ties in the sorted tables are left to pandas `sort_values` order.
- Executive memo date for the next step is a proposal and should be adjusted by the author.

## AI assistance disclosure

Claude (an AI assistant) helped with these parts: `code/part_a.py`, `code/part_b.py`, `code/part_c.py` (including the generated findings, chart spec, memo and grounding pack), this README, and the first draft of `agent/agent_spec.md`. `generate_data.py` and `helpers.py` are the files supplied with the brief, unchanged. Every number comes from running the code. For Part D, the baseline run and run 1 were done with fresh Claude instances and pasted verbatim; the verification log checks every claim against the committed outputs. No personal information was used.
