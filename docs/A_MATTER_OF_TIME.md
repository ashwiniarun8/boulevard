# A MATTER OF TIME
## Data Science — Survival Analysis Using the METABRIC Dataset

### 1. Objective

Conduct a rigorous statistical investigation of survival outcomes using the METABRIC breast cancer dataset.

The project should demonstrate data preparation, exploratory data analysis, survival estimation, statistical hypothesis testing and regression modelling.

The emphasis is on understanding the statistical methods and interpreting their results correctly.

### 2. Dataset

Dataset: METABRIC breast cancer dataset.

Source:
https://www.kaggle.com/datasets/gunesevitan/breastcancermetabric

Before analysis:
- Inspect the actual dataset files.
- Document the dataset dimensions.
- Inspect all column names and data types.
- Identify missing and duplicate observations.
- Identify the survival-time variable.
- Identify the event-status variable.
- Verify how events and censoring are encoded.
- Investigate the meaning and units of relevant variables.

Never assume column names, event definitions or dataset contents.

Do not fabricate observations or results.

Respect the dataset licence and do not commit restricted raw data to GitHub.

### 3. Statistical Foundations

Learn and explain:

- Survival functions.
- Probability distributions.
- Censoring and incomplete observations.
- Right-censored data.
- Hazard functions.
- Cumulative hazard.
- Median survival time.
- Confidence intervals.
- Non-parametric and semi-parametric methods.
- Statistical hypothesis testing.
- Regression coefficients.
- Model assumptions.

Explain the difference between survival probability and hazard.

### 4. Data Cleaning and Preparation

- Load the dataset using Pandas.
- Inspect the schema and data types.
- Quantify missing values.
- Investigate duplicates.
- Check invalid or implausible values.
- Examine categorical and numerical variables.
- Handle missing values using justified methods.
- Document every important preprocessing decision.

Do not silently discard observations.

### 5. Exploratory Data Analysis

Investigate the dataset using appropriate statistical summaries and visualisations.

Include:
- Numerical variable distributions.
- Categorical variable distributions.
- Missing-data patterns.
- Relevant demographic and clinical variables.
- Survival-time distributions.
- Event and censoring proportions.
- Relationships between selected variables.

Every visualisation must have a meaningful title and labelled axes.

Avoid making unsupported clinical interpretations.

### 6. Kaplan–Meier Survival Estimation

Implement Kaplan–Meier estimation using the lifelines library.

Investigate:
- Overall survival curve.
- Confidence intervals.
- Median survival time where estimable.
- Survival probabilities at meaningful time points.
- Survival differences between justified groups.

Explain how the Kaplan–Meier estimator handles right-censored observations.

Do not claim a median exists if the estimated survival curve never reaches 0.5.

### 7. Log-Rank Test

Conduct appropriate log-rank comparisons between selected groups.

Requirements:
- Define the groups being compared.
- State the null and alternative hypotheses.
- Report the test statistic and p-value.
- Explain the interpretation.
- Discuss the limitations of the test.

Do not interpret statistical significance as proof of causation.

### 8. Cox Proportional Hazards Regression

Explore Cox proportional hazards regression.

Investigate:
- Model formulation.
- Covariate selection.
- Coefficients.
- Hazard ratios.
- Confidence intervals.
- Statistical significance.
- Model fitting.
- Proportional hazards assumptions.
- Model diagnostics.

Interpret hazard ratios carefully:

A hazard ratio above 1 indicates a higher instantaneous hazard, conditional on the fitted model and covariates.

A hazard ratio below 1 indicates a lower instantaneous hazard.

A hazard ratio is not a direct percentage change in survival probability.

Test the proportional hazards assumption and report any important violations.

Do not include variables without understanding their meaning and suitability.

### 9. Visualisation and Communication

Produce clear, publication-quality visualisations.

Include:
- Kaplan–Meier curves.
- Confidence intervals.
- Group comparisons.
- Survival-related exploratory plots.
- Cox regression coefficient or hazard-ratio visualisations.

Use consistent styling and explain what each figure communicates.

### 10. Scientific Integrity

This is an academic statistical investigation using observational data.

Explicitly acknowledge:
- Association does not establish causation.
- Dataset quality and missingness affect conclusions.
- Censoring assumptions matter.
- Model assumptions may not hold.
- Statistical significance does not automatically imply practical significance.
- Findings should not be presented as individual medical predictions or clinical advice.

Never invent results or imply clinical validity.

### 11. Engineering Standards

Use:
- Python.
- Pandas.
- NumPy.
- Matplotlib.
- Seaborn.
- SciPy.
- lifelines.
- JupyterLab.

Use modular, readable and documented code.

Separate data preparation, analysis, modelling and visualisation.

Use reproducible workflows.

Keep raw data outside Git unless its licence explicitly permits redistribution.

### 12. Final Deliverables

- Documented source code.
- Jupyter notebook or notebooks.
- Dataset description and provenance.
- Data-cleaning documentation.
- Exploratory data analysis.
- Kaplan–Meier analysis.
- Log-rank tests.
- Cox regression analysis.
- Labelled visualisations.
- Statistical interpretation.
- Limitations and conclusions.
- README with execution instructions.
