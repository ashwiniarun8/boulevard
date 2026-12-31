# A MATTER OF TIME

BOULEVARD · VITMAS · ASHWINI ARUNKUMAR

[PDF report](REPORT.pdf) · [Investigation notebook](notebooks/Investigation.ipynb) · [Python driver](run.py) · [Results](exports/results.txt)

[Output screenshot](figures/output.png) · [Feature associations](figures/feature-impact.png) · [Survival curves](figures/overall.png) · [Hazard ratios](figures/forest.png) · [Diagnostics](figures/diagnostics.png)

The screenshot captures the default run output. The feature chart uses the same saved model as the forest plot, with coefficients on the log hazard scale. Contrasts have different units and do not rank causal importance. Run `python feature_plot.py` after `python run.py` to reproduce it.

Open [REPORT.html](REPORT.html) locally for the self-contained illustrated submission, or read [REPORT.md](REPORT.md) for methods, results, limitations and references.

This METABRIC investigation estimates overall survival and examines ER groups with Kaplan–Meier curves, a log-rank test and Cox regression. The 1,978 eligible records give a 60-month survival estimate of 78.0%. ER curves converge and several proportional hazards tests fail. These observational associations cannot establish causation or guide individual treatment.

![Group curves](figures/groups.png)

The gap narrows by month 180. Read the diagnostic discussion before interpreting hazard ratios.

## Required private input for reproduction

Download [Breast Cancer (METABRIC) by Gunes Evitan](https://www.kaggle.com/datasets/gunesevitan/breast-cancer-metabric). Check applicable access and reuse terms. Create data/raw under this project and save the unchanged ZIP as data/raw/source.zip. The ZIP must contain Breast Cancer METABRIC.csv. No credentials belong in this folder. The source file is excluded from the submission. Reports and aggregate exhibits open without downloading it.

The script checks the uncompressed CSV digest against the analysed version and stops on changes. You can also run python run.py "path/to/Breast Cancer METABRIC.csv" with the original extracted CSV. Tests and notebook expect the ZIP at the default location. Three integration tests skip if it is missing.

## Reproduce from this directory

Tested with CPython 3.14.7 on macOS. Use the existing active BOULEVARD environment if available. In an independent copy, create and activate an environment first.

```sh
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Then run from the directory containing run.py.

```sh
python run.py
PYTHONPATH=src python -m unittest discover -s tests -v
python -m jupyterlab
```

Open notebooks/Investigation.ipynb in the same environment and run all cells in order. The notebook invokes the same pipeline. The driver prints results and refreshes figures/ and exports/. The included HTML and Markdown reports are fixed snapshots. Source functions live in src/ and checks in tests/. Direct dependencies are pinned to the tested environment. Transitive dependencies may vary.

The field inventory is in exports/schema.md. Full coefficients, rank-time diagnostics and influence summaries are in exports/coefficients.csv. The report documents cohort exclusions, endpoint checks and limitations.

## Use and attribution

Academic evaluation copy. No general redistribution licence is granted here. Third-party materials retain their own terms.
