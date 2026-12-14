# Chart Specification

No chart images are submitted. The following specifications define the visuals and the underlying tables a dashboard would use.

## Chart 1 — State-level growth comparison

- **Question:** Which states have the highest average Tier-2 population growth?
- **Type and rule:** Horizontal bar chart; bars compare a quantitative value across discrete state categories.
- **Axes:** Y = state; X = mean population growth (percent).
- **Baseline:** Zero baseline is required because bar length encodes magnitude; truncating the axis would exaggerate differences (lie factor above 1).
- **Colour:** One colour-blind-friendly sequential hue; use saturation for ordered magnitude, not a rainbow. State names are categories, not a second colour scale.
- **Table of values:** Source `outputs/part_b_state_table.csv`; selected values: Tamil Nadu 15.7766%, Odisha 13.3074%, West Bengal 12.2599%, Madhya Pradesh 11.7846%, Rajasthan 11.0295%, Kerala 10.8830%, Punjab 10.7597%, Gujarat 10.4663%, Uttar Pradesh 9.9677%, Karnataka 9.9246%, Maharashtra 9.7517%, Bihar 9.7468%.

## Chart 2 — Indicator correlation matrix

- **Question:** Which indicators overlap enough to create a double-counting risk?
- **Type and rule:** Correlation heatmap; it displays relationships between pairs of numeric variables.
- **Axes:** Rows and columns = growth (%), literacy (%), internet users (%), per-capita income (INR/person/year); cells = Pearson correlation coefficient (unitless, -1 to +1).
- **Baseline:** A zero midpoint is meaningful because it separates negative from positive association; use a symmetric scale from -1 to +1 so magnitudes are comparable.
- **Colour:** Colour-blind-friendly diverging palette centred at zero; saturation represents absolute correlation, with no rainbow.
- **Table of values:** Source `outputs/part_b_correlation.csv`: growth-literacy 0.1664; growth-internet -0.0237; literacy-internet 0.4018; internet-income 0.8077; literacy-income 0.3111; growth-income 0.0356.

## Chart 3 — Ranked district shortlist

- **Question:** Which ten Tier-2 districts rank highest under the base weights, and how close is the cut-off?
- **Type and rule:** Horizontal ranked bar chart; bars compare district scores and make rank order legible.
- **Axes:** Y = district name and state; X = weighted z-score (unitless).
- **Baseline:** Zero baseline is appropriate because scores are weighted combinations of z-scores; positive and negative values have meaning relative to the Tier-2 pool. Do not truncate the axis in a way that inflates the rank-10/rank-11 gap.
- **Colour:** Use a single colour-blind-friendly sequential hue for score magnitude; use a distinct outline or annotation (not red/green alone) to identify the six stable districts.
- **Table of values:** Source `outputs/part_c_top10.csv`: Jainagar 1.9207; Jaigarh 1.5845; Surnagar 1.5521; Shivgarh 1.3984; Devora 1.2279; Devganj 1.1946; Bhaur 1.0724; Lakpally 1.0523; Laknagar 0.9229; Ramwada 0.8868. The rank-11 score is 0.7915 in `outputs/part_c_results.txt`.

## Dashboard arrangement

Use a tiled layout with the state growth comparison on the left, the correlation heatmap on the upper right and the ranked shortlist across the lower section. The state chart acts as the geographic filter for the shortlist and correlation view; the reader can select one or more states. The shortlist remains ranked within the selected state filter, and a clear reset control restores all 12 states. The dashboard is a proposed design only; no dashboard or image is part of the submission.
