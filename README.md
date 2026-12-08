# Road to the World Series — MSBA 604 Assignment 6

**Public dashboard:** https://smeasley14-lab.github.io/mlb-world-series-analysis/

**Source repository:** https://github.com/smeasley14-lab/mlb-world-series-analysis

## Business decision
Compare a winning-percentage-only baseline (Model A) with a four-feature logistic regression (Model B: winning percentage, OPS, ERA, run differential) to identify MLB World Series finalists.

The dataset contains 180 team-season records from 2020–2025. Models train on 2020–2023 and are tested on 2024–2025. With the top two predictions selected per test season, Model A identified 1/4 actual finalists (25% recall) and Model B identified 2/4 (50% recall). The test is small and the results should not be treated as a guarantee.

## Files
- `model_before.malloy`: initial semantic model snapshot.
- `datasets/mlb-world-series/index.malloy`: improved semantic model with field documentation and model-evaluation measures.
- `datasets/mlb-world-series/dashboards/`: Malloy dashboard definitions and experimental Vega-Lite, React, and Plotly component files.
- `datasets/mlb-world-series/*.csv`: team-level data and model results.
- `compare_models.py`: trains and evaluates the two models.
- `docs/`: deployed standalone interactive dashboard, including the three visualization technologies.
- `REFLECTION.md`: decision brief and technical reflection.

## Run and verification
- `python compare_models.py` to regenerate model predictions (requires pandas and scikit-learn).
- `malloyyo lint` to validate the Malloyyo project; **must be run locally before claiming a passing result**.
- `malloyyo dashboard dev` to preview native Malloyyo dashboards.
- `malloyyo dashboard bundle` to build a Malloyyo static site. The checked-in `docs/` site is a standalone web dashboard, not a verified output of this command.

**Known limitation:** The custom `.jsx` files are reference implementations and have not been verified as registered Malloyyo custom components. The public website uses Vega-Lite, React, and Plotly independently. A verified Malloyyo bundle and AI display are still outstanding.

## Data limitations
The 2020 MLB season was shortened. The 2024–2025 holdout includes just four finalists. Model B's observed advantage is preliminary, and predictive associations do not establish causation.
