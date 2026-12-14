import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt, count_distinct
from part_a import build_cleaned_pool


def run_part_c():
    tier2, _ = build_cleaned_pool()
    criteria = ["growth_pct", "literacy_pct", "internet_users_pct"]
    z_names = ["z_growth", "z_literacy", "z_internet"]
    for col, zcol in zip(criteria, z_names):
        tier2[zcol] = (tier2[col] - tier2[col].mean()) / tier2[col].std()

    def ranked(weights):
        scored = tier2.copy()
        scored["score"] = weights[0] * scored["z_growth"] + weights[1] * scored["z_literacy"] + weights[2] * scored["z_internet"]
        return scored.sort_values("score", ascending=False)

    base = ranked((0.40, 0.30, 0.30))
    top10 = base.head(10)[["district_id", "state", "district", "z_growth", "z_literacy", "z_internet", "score"]].copy()
    top10.to_csv("outputs/part_c_top10.csv", index=False, float_format="%.4f")
    base_ids = set(base.head(10)["district_id"])
    alternatives = {
        "growth": (0.60, 0.20, 0.20),
        "literacy": (0.20, 0.50, 0.30),
        "digital": (0.25, 0.25, 0.50),
    }
    alt_top_ids = {}
    for name, weights in alternatives.items():
        alt_top_ids[name] = set(ranked(weights).head(10)["district_id"])
    stable = sorted(base_ids.intersection(*alt_top_ids.values()))
    results = {
        "rank_1_district_id": int(base.iloc[0]["district_id"]),
        "rank_1_score": base.iloc[0]["score"],
        "rank_2_district_id": int(base.iloc[1]["district_id"]),
        "rank_2_score": base.iloc[1]["score"],
        "rank_3_district_id": int(base.iloc[2]["district_id"]),
        "rank_3_score": base.iloc[2]["score"],
        "rank_10_district_id": int(base.iloc[9]["district_id"]),
        "rank_10_score": base.iloc[9]["score"],
        "rank_11_score": base.iloc[10]["score"],
        "overlap_with_base_growth": len(base_ids.intersection(alt_top_ids["growth"])),
        "overlap_with_base_literacy": len(base_ids.intersection(alt_top_ids["literacy"])),
        "overlap_with_base_digital": len(base_ids.intersection(alt_top_ids["digital"])),
        "stable_in_all_four_count": len(stable),
        "stable_in_all_four_ids": "; ".join(str(x) for x in stable) if stable else "none",
        "top10_states_distinct": count_distinct(top10["state"]),
    }
    with open("outputs/part_c_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")
    return top10, results


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    _, result = run_part_c()
    print("Wrote Part C outputs; stable districts:", result["stable_in_all_four_ids"])
