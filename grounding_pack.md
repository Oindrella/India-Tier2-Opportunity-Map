# Grounding Pack

## Grounding facts

Treat these facts as the complete quantitative evidence for the response. The data is synthetic.

1. The cleaned Tier-2 analysis pool contains **107 districts** — `outputs/part_a_results.txt`, `districts_Tier_2`.
2. Mean Tier-2 population growth is **11.3003%** — `outputs/part_a_results.txt`, `tier2_mean_growth_pct`.
3. Mean Tier-2 literacy is **75.5271%** — `outputs/part_a_results.txt`, `tier2_mean_literacy_pct`.
4. Mean Tier-2 internet use is **27.3951%** — `outputs/part_a_results.txt`, `tier2_mean_internet_pct`.
5. Mean Tier-2 per-capita income is **INR 85,338.1682** — `outputs/part_a_results.txt`, `tier2_mean_income_inr`.
6. The highest-growth state is **Tamil Nadu at 15.7766%** — `outputs/part_b_results.txt`.
7. The highest-literacy state is **Tamil Nadu at 81.8444%** — `outputs/part_b_results.txt`.
8. The highest-internet-use state is **Kerala at 46.9667%** — `outputs/part_b_results.txt`.
9. Internet use and per-capita income correlation is **0.8077**, the only pair above the absolute 0.70 threshold — `outputs/part_b_results.txt` and `outputs/part_b_correlation.csv`.
10. Base-score weights are **40% growth, 30% literacy and 30% internet adoption** — `code/part_c.py` and `docs/part_c_findings.md`.
11. Rank 1 is **Jainagar, West Bengal (district ID 1225), score 1.9207** — `outputs/part_c_top10.csv`.
12. Rank 10 is **Ramwada, Punjab (district ID 1167), score 0.8868** — `outputs/part_c_top10.csv`.
13. Six districts are stable across all four weight sets: **1123, 1130, 1146, 1148, 1150 and 1225** — `outputs/part_c_results.txt`.
14. Base top-ten overlap is **9/10** under growth-heavy weights, **9/10** under literacy-heavy weights and **7/10** under digital-heavy weights — `outputs/part_c_results.txt`.
15. The base top ten spans **five states** — `outputs/part_c_results.txt`.
16. The score gap between ranks 10 and 11 is **0.0953** (0.8868 − 0.7915) — `outputs/part_c_results.txt`.

## Decision guidelines

1. Treat the base top ten as a screening shortlist, not a final launch approval.
2. Prioritize the six stable districts for the first round of field validation because they remain in the top ten under all four tested weighting schemes.
3. Treat the other four base-list districts as weight-sensitive or borderline; compare them using local demand and distribution evidence before choosing between them.
4. Do not add per-capita income as a fourth weighted criterion without addressing its 0.8077 correlation with internet adoption; retain income as a purchasing-power guardrail.
5. A 0.0953 gap between ranks 10 and 11 is not a strong basis for treating those two districts as commercially distinct.
6. Do not infer causation from correlations or future sales from the composite score.
7. Do not describe any simulated district or metric as real Indian market data.

## Guardrails

- State that the dataset is synthetic in every decision-facing summary.
- Do not invent missing data or use outside facts not supplied in this pack.
- Do not recommend a launch without human validation of category demand, competitors, channel reach, logistics and economics.
- Never request or expose personally identifiable information (PII). If PII is pasted, instruct the user to remove it and exclude it from the analysis.
