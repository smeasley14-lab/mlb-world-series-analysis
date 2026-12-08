# MLB World Series Analysis — Assignment 6 handoff

## What was built
- Preserved the uploaded CSV datasets, `compare_models.py`, original Malloy dashboards and baseline model snapshot.
- Added six model-evaluation measures to `index.malloy`, using weighted aggregation over held-out seasons (2024–2025).
- Added three Malloy query definitions and three JSX implementation examples (`eval_vega`, `eval_react`, `eval_plotly`).
- Built a polished, responsive public dashboard in `docs/index.html` using **actual Vega-Lite, React and Plotly** with embedded project data in `docs/data.js`. It has season, league, outcome and holdout-season filters, model comparison, top-two selection table, geography, and contextual baseball charts.

## IMPORTANT: What has NOT been verified
- The public `docs/` dashboard is a **standalone static website**, not a confirmed Malloyyo-rendered custom-component bundle. Its three visualization libraries are actually used in the standalone site; the six `eval_*` files are **candidate Malloyyo integration files** and require verification of the installed Malloyyo JSX component API. Do not represent them as successfully registered Malloyyo components until tested.
- No local `malloyyo lint` or `malloyyo dashboard bundle` execution was available in this build environment. Run those on your Windows machine before submission.
- No live GitHub Pages deployment, real-person usability tests, or written reflection was performed.
- The standalone dashboard loads JavaScript libraries from CDNs and requires an internet connection.

## Quick preview (Windows PowerShell)
1. Extract the ZIP into a NEW folder to preserve your working project.
2. From the extracted `MLB World Series Analysis` folder run: `python -m http.server 8000 --directory docs`
3. Open `http://localhost:8000` in a browser. Stop the server with Ctrl+C.
4. Run `malloyyo lint` to validate the Malloy query files. If lint rejects `eval_*` syntax, remove only those new `.malloy` files while preserving your originals, and report the exact error.
5. To publish the standalone website, commit the contents of `docs/` to your GitHub repository and configure Pages to deploy from `/docs` on the main branch. Verify the public link in a private browser.

## Model interpretation
- Train: 2020–2023, test: 2024–2025.
- Model A: winning percentage; Model B: win %, OPS, ERA, run differential.
- Top-two correct finalist picks: Model A 1/4 (25%); Model B 2/4 (50%).
- Both missed the two 2025 finalists in their top-two picks. Avoid overclaiming from four positive holdout examples.
- 2020 was shortened. No causal conclusions are supported.

## Remaining required student work
- Verify `malloyyo lint`, check and document the model's AI behavior before/after, and confirm how Malloyyo custom JSX registration works in the local version.
- Ask two real people to perform five-second and decision tests; record authentic feedback and revise at least one thing.
- Write the 650–1000-word Decision Brief and Reflection, including evidence of model choice, three-layer comparison, AI behavior, and actual feedback.
- Publish GitHub repository and live site; verify anonymously.
