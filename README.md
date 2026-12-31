# boulevard

*A portfolio of mathematics, data science and scientific exploration.*

BOULEVARD is an independent scientific and computational portfolio exploring mathematical ideas, statistical reasoning, simulations and data-driven investigation.

Built by ASHWINI ARUNKUMAR.

---

## Projects

### 01 — THE ART OF CHANCE
**Applied Mathematics | Probability and Simulation**

An exploration of probability through computational experiments, Monte Carlo methods and the Law of Large Numbers.

Topics:
- Probability simulations
- Experimental and theoretical probability
- Birthday Problem
- Monte Carlo estimation of π
- Monty Hall problem
- Convergence and statistical interpretation

### 02 — A MATTER OF TIME
**Data Science | Survival Analysis**

A statistical investigation using the METABRIC breast cancer dataset, exploring survival outcomes through classical statistical methods.

Topics:
- Data cleaning and exploratory analysis
- Kaplan–Meier estimation
- Survival curves
- Log-rank tests
- Cox proportional hazards regression
- Statistical interpretation and limitations

---

## Technology

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- SciPy
- lifelines
- scikit-learn
- JupyterLab

---

## Repository Structure

```text
boulevard/
├── projects/
│   ├── the-art-of-chance/
│   └── a-matter-of-time/
├── portfolio/
├── docs/
├── assets/
│   ├── brand/
│   └── references/
├── AGENTS.md
├── README.md
├── requirements.txt
└── .gitignore
```

## Research environment

See the [portfolio build instructions](portfolio/README.md) and the
[VITMAS file map and release checklist](docs/SUBMISSION.md).
Each project has its own code, requirements, notebook and reports.

| Project | Report | Notebook |
|---|---|---|
| [The Art of Chance](projects/the-art-of-chance/) | [PDF](projects/the-art-of-chance/REPORT.pdf) | [Investigation](projects/the-art-of-chance/notebooks/Investigation.ipynb) |
| [A Matter of Time](projects/a-matter-of-time/) | [PDF](projects/a-matter-of-time/REPORT.pdf) | [Investigation](projects/a-matter-of-time/notebooks/Investigation.ipynb) |

Use CPython 3.14.7 on macOS to match the local environment. Run commands from
the repository root in zsh. If `.venv` already exists, skip creation and installation.

### First setup in a fresh checkout

```sh
python3.14 --version
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The requirements file pins the full local environment, including indirect
dependencies. Installation on other platforms has not been verified.

### Returning to the project

```sh
source .venv/bin/activate
python --version
python -m pip check
(cd projects/the-art-of-chance && PYTHONPATH=src python -m unittest discover -s tests -v)
(cd projects/a-matter-of-time && PYTHONPATH=src python -m unittest discover -s tests -v)
```

The seven probability tests check environment, mathematics and simulation rules.
Three of six survival tests require the private Kaggle archive. See the
[download instructions](projects/a-matter-of-time/README.md) before running them.
Use `deactivate` when finished.

## Research outputs

Only the reviewed submission exhibits are exceptions to the Git exclusions.
Keep raw inputs and working data local. Inspect notebooks and generated artifacts
for disclosure before release. Regenerate in a separate working copy to protect
the archived results.
