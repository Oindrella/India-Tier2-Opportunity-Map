# Part B — State View and Indicator Overlap

The cleaned Tier-2 pool contains 12 states. Tamil Nadu has the highest mean population growth at 15.7766% and the highest mean literacy at 81.8444%. Kerala has the highest mean internet use at 46.9667%. No single state leads on all three measures: Tamil Nadu leads on growth and literacy, while Kerala leads on digital adoption.

The only pair above the absolute 0.70 warning threshold is `internet_users_pct & per_capita_income_inr`, with correlation 0.8077. Per-capita income therefore receives no weight in the composite score; it remains a guardrail in the KPI tree because purchasing power still matters. Weighting both internet use and income would count substantially overlapping digital/economic readiness twice and could overwhelm the other dimensions. The scoring formula retains growth, literacy and internet adoption as its three criteria, as prescribed by the brief.

Population growth and internet adoption are close to independent in this pool (correlation -0.0237), and growth and literacy are also weakly related (0.1664). These measures therefore add different information rather than simply repeating one another. Literacy and internet adoption have a moderate positive relationship (0.4018), but it is below the specified warning threshold.

A lurking variable such as household income, urban infrastructure or public investment could help explain why a district with higher literacy also has higher internet use; this correlation does not establish that literacy causes internet adoption.

A district average is an imperfect proxy for the shoppers a brand can actually reach: it hides within-district variation by neighbourhood, age, income, channel access and category preference. The dataset is also synthetic, so the results are an exercise in method rather than evidence about actual markets.
