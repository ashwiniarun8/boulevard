# THE ART OF CHANCE

BOULEVARD · VITMAS · ASHWINI ARUNKUMAR

[PDF report](REPORT.pdf) · [Investigation notebook](notebooks/Investigation.ipynb) · [Python driver](run.py) · [Results](exports/results.txt)

[Foundations notebook](notebooks/00_mathematical_foundations.ipynb) · [Birthday comparison](exports/birthdays.csv) · [Repeated-trial errors](exports/precision.csv)

Open [REPORT.html](REPORT.html) locally for the self-contained illustrated submission, or read [REPORT.md](REPORT.md) for methods, results, limitations and references.

Four simulations investigate the Law of Large Numbers through coin flips, birthday collisions, Monte Carlo estimation of π and informed door selection. Seed 3112 produced a head frequency of 0.50225 and a switching win rate of 0.6664. Sampling uncertainty decreases with trial count, although individual errors can grow. No external data is required.

![Birthdays](figures/birthdays.png)

The left panel changes the number of people. The right panel increases independent repetitions with group size held at 23.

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

To explore a different budget, import run from run.py and call run(n=50000, groups=10000, seed=42) from the project directory. This replaces the generated local exhibits. Run python run.py again to restore defaults. The report describes the default run only.

## Use and attribution

Academic evaluation copy. No general redistribution licence is granted here. Third-party materials retain their own terms.
