import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def build_cleaned_pool():
    demo = load_csv("data/demographics_raw.csv")
    economy = load_csv("data/digital_economy_raw.csv")
    raw_demographic_rows = len(demo)
    duplicate_rows = raw_demographic_rows - len(drop_exact_duplicates(demo))
    demo = drop_exact_duplicates(demo)

    distinct_state_spellings_before = count_distinct(demo["state"])
    impossible_literacy = int((demo["literacy_pct"] > 100).sum())
    zero_population_2021 = int((demo["population_2021"] == 0).sum())
    blank_internet = int(economy["internet_users_pct"].isna().sum())
    blank_smartphone = int(economy["smartphone_users_pct"].isna().sum())

    def standardise_state(value):
        value = value.strip().lower()
        synonyms = {"m.p.": "Madhya Pradesh", "u.p.": "Uttar Pradesh", "tamilnadu": "Tamil Nadu", "w. bengal": "West Bengal"}
        return synonyms[value] if value in synonyms else value.title()

    demo["state"] = demo["state"].map(standardise_state)
    distinct_state_after = count_distinct(demo["state"])
    median_valid_literacy = demo.loc[demo["literacy_pct"] <= 100, "literacy_pct"].median()
    demo.loc[demo["literacy_pct"] > 100, "literacy_pct"] = median_valid_literacy

    mean_internet_observed = economy["internet_users_pct"].mean()
    mean_smartphone_observed = economy["smartphone_users_pct"].mean()
    economy["internet_users_pct"] = economy["internet_users_pct"].fillna(mean_internet_observed)
    economy["smartphone_users_pct"] = economy["smartphone_users_pct"].fillna(mean_smartphone_observed)

    economy_rows = len(economy)
    joined = pd.merge(demo, economy, on="district_id", how="inner")
    inner_merge_rows = len(joined)
    economy_only_rows = economy_rows - inner_merge_rows
    joined = joined[joined["population_2021"] > 0].copy()
    rows_after_dropping_zero_population = len(joined)
    joined["growth_pct"] = (joined["population_2021"] - joined["population_2011"]) / joined["population_2011"] * 100
    tier2 = joined[joined["city_tier"] == "Tier-2"].copy()

    results = {
        "raw_demographic_rows": raw_demographic_rows,
        "duplicate_rows": duplicate_rows,
        "demographic_rows_after_dedupe": len(demo),
        "distinct_state_spellings_before": distinct_state_spellings_before,
        "distinct_state_after": distinct_state_after,
        "impossible_literacy": impossible_literacy,
        "zero_population_2021": zero_population_2021,
        "median_valid_literacy": median_valid_literacy,
        "blank_internet": blank_internet,
        "blank_smartphone": blank_smartphone,
        "mean_internet_observed": mean_internet_observed,
        "mean_smartphone_observed": mean_smartphone_observed,
        "economy_rows": economy_rows,
        "inner_merge_rows": inner_merge_rows,
        "economy_only_rows": economy_only_rows,
        "rows_after_dropping_zero_population": rows_after_dropping_zero_population,
        "districts_Tier_1": int((joined["city_tier"] == "Tier-1").sum()),
        "districts_Tier_2": int((joined["city_tier"] == "Tier-2").sum()),
        "districts_Tier_3": int((joined["city_tier"] == "Tier-3").sum()),
        "tier2_mean_growth_pct": tier2["growth_pct"].mean(),
        "tier2_mean_literacy_pct": tier2["literacy_pct"].mean(),
        "tier2_mean_internet_pct": tier2["internet_users_pct"].mean(),
        "tier2_mean_income_inr": tier2["per_capita_income_inr"].mean(),
    }
    return tier2, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    tier2, results = build_cleaned_pool()
    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")
    print("Wrote outputs/part_a_results.txt; cleaned Tier-2 rows:", len(tier2))
