# Data Dictionary

| Table | Column | Meaning | Unit / allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| demographics_raw | `district_id` | Unique district join key | Integer identifier | Data Engineering | Unmatched economy records: 10 economy rows are not represented in the demographic join (`economy_only_rows = 10`). |
| demographics_raw | `state` | State associated with the district | Indian state name | Data Engineering | Inconsistent case, whitespace and abbreviations; 19 distinct raw spellings are standardized to 12 states. |
| demographics_raw | `district` | Synthetic district name | Text | Consumer Insights | Invented labels do not identify real markets and can be mistaken for real geography. |
| demographics_raw | `city_tier` | Market tier classification | Tier-1, Tier-2, Tier-3 | Market Strategy | Tier definitions are supplied by the simulation and may not match a real commercial classification. |
| demographics_raw | `population_2011` | Simulated base population | Persons | Data Quality | A stale or inconsistent base population would distort the growth calculation; zero/negative denominators must be checked. |
| demographics_raw | `population_2021` | Simulated 2021 population estimate | Persons; zero means not recorded | Data Quality | Two records contain zero as a missing-value code and are excluded after the join (`zero_population_2021 = 2`). |
| demographics_raw | `literacy_pct` | Literate share of population | Percent, 0–100 | Consumer Insights | Three values exceed 100 and are replaced with the valid-value median (`impossible_literacy = 3`). |
| demographics_raw | `urban_pct` | Urban share of population | Percent, 0–100 | Market Strategy | District average may conceal rural/urban concentration within a district. |
| digital_economy_raw | `district_id` | Join key for digital-economy indicators | Integer identifier | Data Engineering | Six economy-only IDs are intentionally added and four demographic IDs are absent from economy data; net unmatched economy rows after join = 10. |
| digital_economy_raw | `per_capita_income_inr` | Average annual income per person | INR per person per year | Commercial Finance | Averages can conceal inequality and do not directly measure category spending or disposable income. |
| digital_economy_raw | `internet_users_pct` | Share of people using the internet | Percent, 0–100 | Digital Growth | Fourteen blanks are filled using the observed economy-table mean (`blank_internet = 14`). |
| digital_economy_raw | `smartphone_users_pct` | Share of people using a smartphone | Percent, 0–100 | Digital Growth | Eleven blanks are filled using the observed economy-table mean (`blank_smartphone = 11`); device access does not prove purchase intent. |

All rows and values are synthetic. Counts above are taken from `outputs/part_a_results.txt`.
