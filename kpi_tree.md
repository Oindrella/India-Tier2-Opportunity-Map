# KPI Tree — Launch Attractiveness of the Shortlist

**North Star — mean weighted score of the ten shortlisted districts:** 1.2813.

The North Star is the mean of `score` in `outputs/part_c_top10.csv` (calculated from the ten displayed scores; unrounded values are used in the script).

## Influencing metrics

| Metric | Formula / source column | Top-10 mean | Owner | How it moves the North Star |
|---|---|---:|---|---|
| Population-growth contribution | `z_growth`; `0.40 × mean(z_growth)` | 1.5227; contribution 0.6091 | Market Strategy Lead | Higher relative population growth raises the growth component of the composite score. |
| Literacy contribution | `z_literacy`; `0.30 × mean(z_literacy)` | 1.2624; contribution 0.3787 | Consumer Insights Lead | Higher relative literacy can support product communication and adoption, raising the literacy component. |
| Internet-adoption contribution | `z_internet`; `0.30 × mean(z_internet)` | 0.9782; contribution 0.2935 | Digital Growth Lead | Higher relative internet adoption raises the digital component and potential reach through digital channels. |

Reconciliation: `0.40 × 1.5227 + 0.30 × 1.2624 + 0.30 × 0.9782 = 1.2813` (minor last-digit differences may arise because the CSV stores z-scores to four decimals; the script calculates the score before rounding).

Raising the Tier-2 pool means (`tier2_mean_growth_pct = 11.3003`, `tier2_mean_literacy_pct = 75.5271`, and `tier2_mean_internet_pct = 27.3951`) would not by itself raise the North Star: z-scores are centred on the pool means, so the pool means set the zero point and only each district's position relative to the pool moves its score.

## Guardrails

| Guardrail | Current value | Owner | How pushing the North Star could damage it |
|---|---:|---|---|
| Tier-2 mean per-capita income (INR) | INR 85,338.1682 | Commercial Finance Lead | A high score on growth, literacy and internet may still select districts with weak purchasing power if income is ignored. |
| Share of imputed internet observations | `14 / 246 = 5.6911%` | Data Quality Lead | More missing digital data would make the digital component less reliable and could make a high score depend on imputation. |
| Economy-only unmatched rows | 10 rows | Data Engineering Lead | An inner join excludes records without demographic matches and may remove potentially relevant districts. |
| Rows removed by zero-population rule | `236 - 234 = 2` rows | Data Quality Lead | Excluding zero-population records protects the growth calculation but may hide source-system completeness problems. |

**Tree type:** This is a prescriptive decision tree: it says what the brand should prioritize, not what has already caused sales or what will certainly happen. Part C adds a transparent weighted ranking and tests whether the recommended ten remain selected when reasonable weights change.
