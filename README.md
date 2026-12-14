# India Tier-2 Opportunity Map

**Domain:** Consumer Brand Market Expansion (India)

**Project:** India Tier-2 Opportunity Map — Scoring Districts for a Consumer-Brand Launch Shortlist

**Purpose:** Build a reproducible, synthetic-data decision pack to shortlist ten Tier-2 districts for a hypothetical consumer-brand launch.

> **Data limitation:** All district names, populations and indicators are synthetic and generated for this exercise. They are not real Indian district statistics and must not be used for an actual market-entry decision.

## Repository layout

This repository currently keeps the project files directly in the root of the `main` branch (rather than inside separate `code/`, `docs/`, `outputs/` and `agent/` folders).

### Python files
- `generate_data.py` — deterministic synthetic-data generator (random seed: 5050).
- `helpers.py` — reusable functions for loading, de-duplication, formatting and statistical procedures.
- `part_a.py` — data-quality diagnosis, cleaning, inner join, derived population growth and Part A results.
- `part_b.py` — state-level aggregation, correlation matrix and Part B results.
- `part_c.py` — z-score scoring, alternative-weight sensitivity analysis and the top-10 shortlist.

### Project documentation and evidence
- `kpi_tree.md` — KPI tree.
- `data_dictionary.md` — field definitions and data notes.
- `part_b_findings.md` — Part B findings.
- `part_c_findings.md` — Part C findings.
- `chart_spec.md` — chart specifications.
- `executive_memo.md` — executive summary.
- `agent_spec.md` — AI assistant specification.
- `grounding_pack.md` — facts and project context supplied to the AI assistant.
- `baseline_run.md` — baseline AI experiment record.
- `run_1.md` — guided AI experiment record.
- `verification_log.md` — claim-verification record.
- `fingerprint.txt` — data fingerprint record.
- `part_a_results.txt`, `part_b_results.txt`, `part_c_results.txt` — analysis result summaries.
- `part_b_state_table.csv` — state-level summary table.
- `part_b_correlation.csv` — indicator correlation matrix.
- `part_c_top10.csv` — ranked top-10 district shortlist.

`outputs/` and `data/` are created automatically when the scripts run. The raw synthetic CSV files are generated in `data/`; analysis outputs are written into `outputs/`.

## Requirements

Python 3.9 or newer. Install dependencies from the repository root:

```bash
python -m pip install -r requirements.txt
```

The required packages are listed in `requirements.txt` (`pandas`, `numpy`, and `scipy`).

## Run the project

Open a terminal in the repository root, or clone the repository and enter its folder:

```bash
git clone https://github.com/Oindrella/India-Tier2-Opportunity-Map.git
cd India-Tier2-Opportunity-Map
```

Then run these commands in order:

```bash
python -m pip install -r requirements.txt
python generate_data.py
python part_a.py
python part_b.py
python part_c.py
```

The generator creates:
- `data/demographics_raw.csv`
- `data/digital_economy_raw.csv`

The analysis scripts create the `outputs/` folder and write:
- `outputs/part_a_results.txt`
- `outputs/part_b_results.txt`
- `outputs/part_b_state_table.csv`
- `outputs/part_b_correlation.csv`
- `outputs/part_c_results.txt`
- `outputs/part_c_top10.csv`

Run all commands from the repository root. Do not change into a subfolder before running the scripts.

## Data fingerprint checks

The deterministic generator should report:

```text
data/demographics_raw.csv: 248 rows
data/digital_economy_raw.csv: 246 rows
```

The project fingerprint values to verify are:

```text
demographics_raw.csv rows = 248
digital_economy_raw.csv rows = 246
sum of population_2011 = 375457282
sum of per_capita_income_inr = 20888529
```

If any expected value does not match, stop and investigate before interpreting the results.

## Analysis approach

### Part A — Data cleaning and preparation
The cleaning workflow removes exact duplicate demographic rows, standardises state names, repairs impossible literacy values, fills missing internet and smartphone percentages using observed means, inner-joins the demographic and digital-economy tables on `district_id`, removes records with zero 2021 population, and calculates population growth:

`growth_pct = (population_2021 - population_2011) / population_2011 * 100`

### Part B — State-level analysis
The analysis aggregates Tier-2 districts by state, compares mean population growth, literacy and internet adoption, and calculates correlations across growth, literacy, internet use and per-capita income. Correlations with an absolute value above 0.70 are flagged for review to avoid double-counting closely related indicators.

### Part C — District scoring and shortlist
The base score is:

`score = 0.40 * z_growth + 0.30 * z_literacy + 0.30 * z_internet`

Each z-score is calculated across the cleaned Tier-2 district pool. Sensitivity analysis compares the base weights with three alternative weight sets:
- Growth-focused: `(0.60, 0.20, 0.20)`
- Literacy-focused: `(0.20, 0.50, 0.30)`
- Digital-focused: `(0.25, 0.25, 0.50)`

The resulting top-10 list is a model output from synthetic data, not a real-world district recommendation.

## Part D — AI experiment evidence

The AI experiment files are included in the repository. Before submission:
1. Complete the baseline experiment in a fresh chat and paste the exact prompt and verbatim response into `baseline_run.md`.
2. Complete the guided experiment in a separate fresh chat using the agent specification and grounding pack; paste the exact prompt and verbatim response into `run_1.md`.
3. Complete `verification_log.md` by checking at least five claims from the actual guided response against the project outputs.

Do not submit invented or reconstructed chat transcripts. Clearly label any illustrative examples as illustrative.

## AI assistance disclosure

An AI assistant helped draft and debug Python scripts and written project materials. The data generator and helper functions are included as project files. Numerical findings should be treated as valid only after the scripts have been run and the generated outputs and fingerprint checks have been reviewed by the student.

## Submission checklist

- [ ] Install the dependencies successfully.
- [ ] Run the generator and confirm the 248-row and 246-row counts.
- [ ] Run `part_a.py`, `part_b.py` and `part_c.py` from the repository root.
- [ ] Confirm the expected fingerprint values.
- [ ] Review the generated CSVs and result summaries.
- [ ] Complete the baseline and guided AI experiment records with exact evidence.
- [ ] Complete the verification log using at least five claims from the actual guided response.
- [ ] Ensure the documentation and results agree with the code outputs.
- [ ] Keep the repository public and submit the GitHub URL for the `main` branch.
