import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt, count_distinct
from part_a import build_cleaned_pool


def run_part_b():
    tier2, _ = build_cleaned_pool()
    grouped = tier2.groupby("state")
    state_table = pd.DataFrame({
        "districts": grouped["district_id"].count(),
        "mean_growth_pct": grouped["growth_pct"].mean(),
        "mean_literacy_pct": grouped["literacy_pct"].mean(),
        "mean_internet_pct": grouped["internet_users_pct"].mean(),
    }).reset_index().sort_values("mean_growth_pct", ascending=False)
    state_table.to_csv("outputs/part_b_state_table.csv", index=False, float_format="%.4f")

    growth_top = state_table.sort_values("mean_growth_pct", ascending=False).iloc[0]
    literacy_top = state_table.sort_values("mean_literacy_pct", ascending=False).iloc[0]
    internet_top = state_table.sort_values("mean_internet_pct", ascending=False).iloc[0]

    indicators = ["growth_pct", "literacy_pct", "internet_users_pct", "per_capita_income_inr"]
    corr = tier2[indicators].corr()
    corr_out = corr.reset_index().rename(columns={"index": "indicator"})
    corr_out.to_csv("outputs/part_b_correlation.csv", index=False, float_format="%.4f")
    pairs = []
    for i in range(len(indicators)):
        for j in range(i + 1, len(indicators)):
            if abs(corr.iloc[i, j]) > 0.70:
                pairs.append(f"{indicators[i]} & {indicators[j]}")
    results = {
        "state_count_tier2": count_distinct(tier2["state"]),
        "top_state_by_growth": growth_top["state"],
        "top_state_growth_pct": growth_top["mean_growth_pct"],
        "top_state_by_literacy": literacy_top["state"],
        "top_state_literacy_pct": literacy_top["mean_literacy_pct"],
        "top_state_by_internet": internet_top["state"],
        "top_state_internet_pct": internet_top["mean_internet_pct"],
        "corr_growth_literacy": corr.loc["growth_pct", "literacy_pct"],
        "corr_growth_internet": corr.loc["growth_pct", "internet_users_pct"],
        "corr_literacy_internet": corr.loc["literacy_pct", "internet_users_pct"],
        "corr_internet_income": corr.loc["internet_users_pct", "per_capita_income_inr"],
        "corr_literacy_income": corr.loc["literacy_pct", "per_capita_income_inr"],
        "pairs_above_0_70": "; ".join(pairs) if pairs else "none",
        "pairs_above_0_70_count": len(pairs),
    }
    with open("outputs/part_b_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")
    return tier2, state_table, corr, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    _, _, _, result = run_part_b()
    print("Wrote Part B outputs; high-correlation pairs:", result["pairs_above_0_70"])
