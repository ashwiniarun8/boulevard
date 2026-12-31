# A Matter of Time
**Predictive Analytics Using Survival Analysis · VITMAS Data Science · ASHWINI ARUNKUMAR**

## Abstract

In 1,978 eligible METABRIC breast cancer records, Kaplan–Meier survival was 78.0% at 60 months and 59.2% at 120 months. The estimated 60-month survival gap between oestrogen receptor (ER) groups was about 20 percentage points. By 180 months their estimates nearly coincided. Time trends in Cox residuals make a constant ER hazard ratio unsuitable as a lasting description. This exploratory study estimates associations and does not validate individual predictions.

## Introduction and questions

METABRIC links tumour characteristics with clinical follow-up. How does estimated overall survival change with time? Do groups defined by measured ER status follow similar trajectories? How stable are adjusted associations with receptor status, age, grade and nodal burden? ER provides a recorded biological grouping without choosing a threshold from outcomes.

## Data and endpoint audit

Source: Gunes Evitan, [Breast Cancer (METABRIC)](https://www.kaggle.com/datasets/gunesevitan/breast-cancer-metabric), Breast Cancer METABRIC.csv. The archive contains 2,509 rows and 34 fields, 2,509 distinct Patient ID values and no duplicate rows. The included field inventory gives types, distinct counts and missingness. The digest in exports/results.txt identifies the exact CSV.

| Source field | Meaning and coding |
|---|---|
| Overall Survival (Months) | Recorded duration in months, used as supplied |
| Overall Survival Status | Deceased = 1, all-cause death. Living = 0, right censored |
| Patient's Vital Status | Independent coding cross-check within the same file |
| Cancer Type | Restrict to Breast Cancer |
| ER Status | Positive versus Negative, separate from the IHC column |
| Age at Diagnosis | Years, scaled to decades |
| Neoplasm Histologic Grade | Categories 1, 2, 3 with grade 1 as reference |
| Lymph nodes examined positive | Positive node count, transformed as log base 2 of (1 + count) |

Both endpoint fields are missing together in 528 records. All 837 Living labels agree with vital status. Of 1,144 deaths, 646 are coded as disease deaths and 497 as other causes. One death has missing secondary status and is retained using the primary endpoint. Relapse status measures a different event. The CSV specifies months but does not establish the precise time origin independently. Interpret times on the supplied overall-survival scale, without assuming a specific treatment date.

## Preprocessing and exploratory analysis

Removing three breast sarcomas leaves 2,506 breast cancer records. The only zero-duration observation was a censored sarcoma. There were no negative durations. Excluding the 528 records without an endpoint leaves 1,978 people, including 1,144 deaths (57.8%) and 834 right-censored observations (42.2%). Missing outcomes were never classified as censored.

![Distributions and missingness](figures/cohort.png)

Median recorded duration was 116.5 months (range 0.1–355.2). This combines deaths and last contacts. An ordinary average treats observed times as finished lifetimes and ignores the unknown remainder for censored individuals. Age ranged from 21.93 to 96.29 years with median 61.86. ER-positive participants were older at the median (63.95 vs 54.46 years), so the unadjusted comparison mixes different age distributions.

In the full file, 745 classifier values and 721 stage values were missing. Neither field was required. Cohorts 6–9 contributed no observed endpoints, so selection could affect generalisability. Within the eligible cohort, 85 grades and 74 node counts were missing, with 14 missing both. Only the Cox analysis excludes their union of 145 records, leaving 1,833 people and 1,054 deaths. Complete cases may systematically differ from excluded cases.

## Survival methodology

Let T be time to death. S(t) = P(T > t) is survival beyond time t. A censored person is known to have survived through their last observed time and leaves subsequent risk sets. Kaplan–Meier multiplies the conditional probabilities of surviving each event time up to t.

**Ŝ(t) = ∏ (1 − dᵢ/nᵢ)** over times tᵢ ≤ t, where dᵢ counts deaths and nᵢ counts people at risk just before tᵢ. A death reduces the curve. Censoring alone reduces the later denominator. Estimates assume independent individuals and non-informative censoring within the population being estimated. The shaded bands are pointwise 95% log-log intervals from lifelines using Greenwood variance.

## Kaplan–Meier results

![Overall survival and numbers at risk](figures/overall.png)

| Months | Overall survival (95% CI) | ER negative | ER positive |
|---:|---:|---:|---:|
| 60 | 78.00% (76.09–79.78) | 62.78% | 82.75% |
| 120 | 59.23% (56.94–61.45) | 51.38% | 61.72% |
| 180 | 44.49% (42.03–46.92) | 44.80% | 44.54% |

Median survival is the first time the estimated curve reaches or drops below 0.5. Here it is 156.33 months. If the curve stayed above 0.5, the median would be unestimable from this follow-up. At 300 months only 13 remain at risk, making the tail fragile.

## Group comparison

![Survival by ER status with pointwise intervals](figures/groups.png)

ER-negative records contributed 262 deaths among 472 people. ER-positive records contributed 882 among 1,506. Their estimated medians were 130.87 and 161.13 months respectively. Raw death proportions ignore the timing of events and the different observation windows.

The two-sided log-rank test compares observed deaths with those expected from the risk sets under equal survival curves, against a difference in survival distributions. χ²(1) = 4.5831, p = 0.03229. Under the null and test assumptions, a statistic at least this large occurs with probability about 3.2%. This is nominal evidence at 5%. Convergence and crossing can offset early differences in this test. It establishes neither a uniform advantage nor causality.

## Cox model and interpretation

Hazard is the instantaneous event rate among those still at risk. Cumulative hazard integrates this rate over time. The Cox model h(t|x) = h₀(t) exp(β·x) leaves the baseline hazard unspecified. For an untied death i, the partial likelihood contribution is exp(β·xᵢ) divided by the sum of exp(β·xⱼ) over everyone still at risk. Multiplication over deaths compares who died with who could have died, cancelling the common baseline. The fit uses Efron's method for ties.

Age captures demographic variation, ER and grade describe tumour features, and nodes reflect burden. Counts ranged from 0 to 45. Adding one retains zeros and the logarithm limits the leverage of the long right tail. We retained extreme observed values. Grade uses indicator columns to avoid assuming equal increments. Treatment and outcome-derived fields are excluded to avoid conflating post-baseline information with baseline associations.

![Adjusted hazard ratio estimates](figures/forest.png)

| Contrast | β | HR (95% CI) | Wald p | PH test p |
|---|---:|---:|---:|---:|
| Age +10 years | 0.390 | 1.477 (1.398–1.561) | <0.001 | <0.001 |
| ER positive vs negative | −0.349 | 0.705 (0.601–0.827) | <0.001 | <0.001 |
| Grade 2 vs 1 | 0.155 | 1.168 (0.913–1.495) | 0.217 | 0.956 |
| Grade 3 vs 1 | 0.320 | 1.377 (1.073–1.767) | 0.012 | 0.149 |
| Doubling 1 + nodes | 0.298 | 1.347 (1.283–1.414) | <0.001 | <0.001 |

Holding other included variables fixed, grade 3 has an estimated 38% higher instantaneous hazard than grade 1 under this model. The grade 2 interval includes unity. Age and nodal burden have positive fitted coefficients and ER positivity a negative one. Hazard ratios do not directly quantify changes in survival probability. Intervals and tests are model-based, exploratory and unadjusted for multiplicity.

## Diagnostics

![Mean scaled Schoenfeld residuals across ordered death times](figures/diagnostics.png)

Proportional hazards requires each covariate contrast to have a constant hazard ratio over time. Rank-time Schoenfeld tests flag ER (p = 3.57 × 10⁻¹²), age (2.91 × 10⁻¹⁰) and node burden (0.000387). The residual means rise over time for ER and age and generally decline for nodes. Deciles contain roughly equal numbers of deaths, not equal months. Treat the corresponding coefficients as time-averaged descriptions with potentially unreliable constant-effect inference.

The two grade indicators correlate at −0.83 because they are mutually exclusive and grade 1 is infrequent. Other absolute pairwise correlations were below 0.40. The largest approximate absolute deletion change relative to coefficient standard error was 0.40 for nodes. This warrants sensitivity analysis rather than automatic deletion. Next steps include flexible age terms, time interactions, cohort stratification and missing-data sensitivity checks.

## Findings, limitations and conclusion

Early separation by ER largely disappears by 180 months. This makes time-specific estimates more informative here than a universal hazard ratio. Unmeasured confounding, cohort composition, missing outcomes, limited late follow-up, censoring assumptions and model misspecification constrain interpretation. Statistical significance alone does not measure practical importance. No external validation or individual prediction was undertaken. Observational associations do not establish causation. This academic analysis offers no clinical advice.

## References

- Curtis et al. (2012), [The genomic and transcriptomic architecture of 2,000 breast tumours reveals novel subgroups](https://doi.org/10.1038/nature10983).
- Kaplan and Meier (1958), [Nonparametric Estimation from Incomplete Observations](https://doi.org/10.1080/01621459.1958.10501452).
- Cox (1972), [Regression Models and Life-Tables](https://doi.org/10.1111/j.2517-6161.1972.tb00899.x).
- [lifelines documentation](https://lifelines.readthedocs.io/) and the Kaggle release linked above.
