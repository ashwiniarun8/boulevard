# VITMAS submission map · ASHWINI ARUNKUMAR

Reference: original VITMAS Technical Tasks PDF, Data Science Task 1 pp. 5–6 and Applied Maths Task 1 pp. 16–17. These tasks ask for GitHub or Drive access. The printable PDFs supplement the required analysis and code. The Data Science task also asks for a screenshot of outputs.

## Shared structure inside each project

| Path | Purpose |
|---|---|
| README.md, requirements.txt | Standalone setup, commands, input policy and tested direct dependencies |
| run.py | Reproduce results and labelled figures from the project directory |
| src/*/__init__.py | Importable package |
| notebooks/Investigation.ipynb | Runs the driver and displays the results alongside interpretation. Use the original default settings for the written conclusions. |
| REPORT.md, REPORT.html, REPORT.pdf | Same research in source, illustrated offline and printable formats. HTML and PDF include the survival field inventory. |
| exports/results.txt | Verified numerical summary |
| tests/test_environment.py | Local package and dependency checks |
| .gitkeep files | Empty-directory markers only, excluded from archives |

## 01 · [The Art of Chance](../projects/the-art-of-chance/)

The task requires at least two simulations. All four are implemented in src/art_of_chance/experiments.py with NumPy and Python random. run.py creates the Matplotlib panels. The [report](../projects/the-art-of-chance/REPORT.pdf) contains the theoretical derivations, figure explanations and conclusions.

| Requirement | Evidence |
|---|---|
| Law of Large Numbers | Report pp. 1–2. running and simulate, figures/coin.png and exports/precision.csv. Heads 0.50225 against 0.5. Repeated estimates measure the decline in error. |
| Birthday groups 1–80 | Report p. 3. birthday and collisions, figures/birthdays.png and exports/birthdays.csv. Both curves first exceed 50% at 23. The right panel holds group size fixed. |
| Monte Carlo π | Report p. 4. inside, figures/pi.png. Quarter-circle estimate 3.14292 with error plotted against sample size. |
| Host and two strategies | Report p. 5. game, figures/doors.png. Stay 0.3336 vs 1/3, switch 0.6664 vs 2/3. |
| Mathematical background | notebooks/00_mathematical_foundations.ipynb and report pp. 1–5 |
| Validation | tests/test_math.py covers exact cases, host rules, replay and sampling tolerances |

No input dataset is needed. Seed 3112 reproduces the run. Animation, sliders and Gambler's Ruin are optional bonus items, not claimed here.

## 02 · [A Matter of Time](../projects/a-matter-of-time/)

The [report](../projects/a-matter-of-time/REPORT.pdf) documents coding, missingness, cohort selection, interpretation and limits. The actual source slug uses breast-cancer-metabric. Follow the project README for the original Kaggle ZIP. The raw file data/raw/source.zip stays private and outside Git, downloads and deployment.

| Requirement | Evidence |
|---|---|
| Preprocessing, encoding and censoring | src/matter_of_time/analysis.py functions read, prepare and design. Report pp. 1–3 and 7, exports/schema.md. 1,978 eligible records, 1,144 deaths, 834 right-censored. |
| Exploratory analysis | figures/cohort.png shows missingness, age, follow-up and endpoint by receptor group. |
| Mandatory survival estimation | analyse, figures/overall.png and figures/groups.png, report pp. 3–4. Median 156.33 months, confidence bands and risk tables. ER comparison log-rank p = 0.0322884. |
| Bonus Cox model | Report p. 5, exports/coefficients.csv and figures/forest.png. Grade 3 vs 1 HR 1.377 (95% CI 1.073–1.767). |
| Feature associations | feature_plot.py and figures/feature-impact.png show log hazard ratios from the same model. Different units preclude simple ranking. |
| Diagnostics and limits | Report p. 6, figures/diagnostics.png. Age, ER and node burden show evidence against proportional hazards. No validated individual predictions or causal claims. |
| Output screenshot | figures/output.png captures the saved stdout of the verified default run. |
| Validation | tests/test_analysis.py verifies event coding, exclusions, invalid input rejection and survival estimators. |

## Publication checklist

- [x] Verify academic outputs and tests against private input locally. Review PDF figures, screenshot and archive manifests.
- [x] Provide project READMEs, source, plots, reports, notebooks, dependencies and direct source downloads.
- [ ] Obtain owner approval before committing, pushing, changing visibility or uploading any files.
- [ ] Share each v2 ZIP separately via accessible Drive links, or publish the reviewed tree and use the two GitHub directory links below. No separate repositories are required.
- [ ] Test both links in a signed-out window. Check that each README, report, notebook and source directory opens. Attach the Data Science screenshot separately if the form has an upload field.
- [ ] Publish only the [static build](../portfolio/README.md), verify live links and submit through the VITMAS form.

Prospective GitHub locations, inactive while the remote is empty or private:

```text
https://github.com/ashwiniarun8/boulevard/tree/main/projects/the-art-of-chance
https://github.com/ashwiniarun8/boulevard/tree/main/projects/a-matter-of-time
```

## Repository notes

AGENTS.md contains project instructions. docs/THE_ART_OF_CHANCE.md and docs/A_MATTER_OF_TIME.md preserve the original specifications. The root README and requirements.txt describe shared development. The .venv and backup folders, dependency caches and generated build remain local. assets/brand and assets/references are empty. Earlier visual studies and the supplied briefs live outside this repository and are not website dependencies. The original submissions/VITMAS-*.zip files are historical snapshots. Use submissions/v2 for delivery.
