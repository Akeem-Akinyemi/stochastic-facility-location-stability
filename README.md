# Stability of Scenario-Based Stochastic Facility Location: Scenario Generation and Stabilization

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Solver](https://img.shields.io/badge/Solver-HiGHS-blue)
![Tests](https://img.shields.io/badge/Tests-163%20passed-brightgreen)
![Experiments](https://img.shields.io/badge/Optimization%20runs-550-blue)
![License](https://img.shields.io/badge/License-MIT-green)

## Overview

Facility location under uncertain demand involves deciding which facilities to open before demand is realized. When the expected operating cost is approximated using a finite sample of demand scenarios, different samples can lead to different facility configurations and objective values.

This project investigates the sensitivity of facility-opening decisions to scenario sampling, the economic consequences of that sensitivity, and the reliability of the objective values obtained from sampled optimization problems.

A central question is whether instability in facility selection necessarily translates into instability in expected economic performance. Two substantially different facility configurations may have nearly identical expected costs, while configurations selected from small scenario samples may occasionally perform poorly when evaluated on new demand realizations.

The project combines stochastic mixed-integer optimization, spatial demand modelling, repeated computational experiments, independent out-of-sample evaluation and statistical analysis.

## Research objectives

The investigation addresses three broader research questions:

1. **Scenario sample size and solution stability:** How do the number and realization of sampled demand scenarios affect facility selection, out-of-sample cost and the discrepancy between the optimized training objective and independently evaluated cost?

2. **Scenario generation:** How do alternative scenario-generation and reduction methods affect structural decision stability, economic performance and computational requirements?

3. **Decision stabilization:** Can consensus-based decisions, regularization and risk-averse optimization improve solution reliability, and what economic and computational trade-offs do these methods introduce?

The first question has been investigated through the completed baseline computational study. The second and third questions remain subjects of subsequent research.

## Mathematical formulation

The problem is formulated as a two-stage capacitated stochastic facility location problem.

In the first stage, binary decision variables determine which candidate facilities to open. In the second stage, realized demand is allocated to the selected facilities, subject to their available capacities. Unmet demand incurs a penalty.

The objective is to minimize the sum of facility-opening costs and expected operating costs:


```math
\min_{\boldsymbol{y}\in\{0,1\}^{|I|}}
\left\{
\sum_{i\in I}f_i y_i
+
\mathbb{E}_{\boldsymbol{D}}
\left[Q(\boldsymbol{y},\boldsymbol{D})\right]
\right\}.
```


Here, $f_i$ is the opening cost of facility $i$, $y_i$ indicates whether the facility is opened, and $Q(\boldsymbol{y},\boldsymbol{D})$ denotes the optimal second-stage transportation and unmet-demand cost.

Using sample average approximation (SAA), the expected recourse cost is replaced by its empirical average over $N$ sampled demand scenarios:


```math
\min_{\boldsymbol{y}\in\{0,1\}^{|I|}}
\left\{
\sum_{i\in I}f_i y_i
+
\frac{1}{N}
\sum_{s=1}^{N}
Q(\boldsymbol{y},\boldsymbol{d}^{(s)})
\right\}.
```


The resulting deterministic equivalent is implemented using sparse constraint matrices and solved with the HiGHS mixed-integer programming solver through SciPy.

The complete formulation, recourse constraints and verification examples are provided in [Mathematical Model Notes](docs/model_notes.md).

## Synthetic city and demand model

The computational experiments use synthetic city instances generated under a common geographical and economic specification.

| Parameter | Value |
|---|---:|
| Geographical area | 10 km × 10 km |
| Candidate facility locations | 12 |
| Demand zones | 40 |
| Facility capacity range | 80–160 |
| Transportation cost per unit per kilometre | 2 |
| Unmet-demand penalty per unit | 40 |
| Marginal demand distribution | Lognormal |
| Demand coefficient of variation | 0.4 |
| Log-demand correlation length | 3 km |

Mean demand is higher near the city centre, while facility-opening costs depend on capacity, geographical location and an additional random cost component.

Demand uncertainty is represented by a spatially correlated multivariate lognormal distribution. The correlation between log-demand at two zones decreases exponentially with their geographical separation:


```math
\operatorname{Corr}(\log D_j,\log D_k)
=
\exp\left(-\frac{h_{jk}}{\lambda}\right),
\qquad \lambda=3\text{ km},
```


where $h_{jk}$ denotes the distance between demand zones $j$ and $k$.

Demand scenarios are generated using a Cholesky-based sampling procedure. Scenarios are sampled independently, while demand values within each scenario retain their spatial dependence.

## Baseline experimental design

The baseline investigation consists of 550 stochastic mixed-integer optimization runs across three synthetic city instances.

| City seed | Training scenario counts | Repetitions per count | Optimization runs |
|---:|---|---:|---:|
| 2024 | 10, 20, 50, 100, 200 | 50 | 250 |
| 2025 | 10, 50, 100 | 50 | 150 |
| 2026 | 10, 50, 100 | 50 | 150 |
| **Total** | **11 experimental settings** | | **550** |

All 550 runs completed successfully with solver status 0, indicating optimal termination within the specified solver tolerances.

Separate demand samples are used for optimization, development, reference-plan construction and final evaluation.

| Sample | Number of scenarios | Purpose |
|---|---:|---|
| Training | $N$ | Optimization of facility configurations |
| Development | 1,000 | Implementation checks |
| Reference | 5,000 | Construction of reference configurations |
| Final evaluation | 10,000 | Independent out-of-sample cost estimation |

Within each city, all selected configurations and benchmark plans are evaluated on the same final demand scenarios. This permits consistent cost comparisons and paired statistical analysis.

### Reference and benchmark configurations

Three comparison configurations are constructed for each city:

- **Large-sample reference:** all 4,096 possible facility configurations are screened using 100 reference scenarios. The best 50 candidates are subsequently evaluated on the full 5,000-scenario reference sample.
- **Mean-demand benchmark:** a deterministic facility location problem obtained by replacing uncertain demand with its expected value.
- **Greedy benchmark:** facilities are selected in increasing order of opening cost per unit of capacity until aggregate mean demand is covered.

The reference configuration is the best configuration identified through the implemented screening and refinement procedure. It is not a certified global optimum of the population expected-cost problem.

### Performance measures

The analysis distinguishes three aspects of solution reliability:

- **Structural decision stability:** reference-selection frequency, number of distinct configurations, Hamming distance and individual facility-selection frequencies.
- **Economic stability:** mean, median, upper-tail and maximum relative excess costs over the reference configuration.
- **Objective-value reliability:** the difference between the optimized training objective and the independently evaluated cost, together with the variability of the training objective across repetitions.

The difference between independently evaluated cost and the optimized training objective is referred to as the optimism gap.

## Principal findings

![Cross-city comparison of structural stability, optimism gap and relative excess cost](results/cross_city_fig.png)

### Structural stability improves with scenario sample size

The proportion of training repetitions selecting the reference configuration increases across the investigated scenario counts in all three cities.

| City seed | N = 10 | N = 20 | N = 50 | N = 100 | N = 200 |
|---:|---:|---:|---:|---:|---:|
| 2024 | 18% | 28% | 32% | 56% | 80% |
| 2025 | 34% | — | 50% | 66% | — |
| 2026 | 26% | — | 88% | 98% | — |

The number of distinct selected configurations and their mean Hamming distance from the reference configuration also decrease or remain unchanged as the scenario sample size increases.

However, the rate of improvement differs substantially between cities. In city 2024, even at 200 training scenarios, 20% of the repetitions select a configuration other than the reference.

### Structural instability does not necessarily imply economic instability

In city 2025, at 100 training scenarios, 17 of the 50 repetitions select a configuration other than the reference.

Nevertheless, the estimated expected cost difference between the two selected configurations is approximately 0.249 cost units, or 0.0043% of the reference cost.

The paired 95% confidence interval for this difference is approximately [-1.70, 2.20] cost units.

Although this comparison does not establish formal economic equivalence, it illustrates how variation in facility-opening decisions can coexist with very small estimated economic differences.

In contrast, the most frequently selected non-reference configuration in city 2026 has an estimated expected cost approximately 6.32% above the reference cost.

These observations suggest that the economic consequences of structural instability depend on the cost differences between competing configurations.

### Larger scenario samples generally reduce objective-value optimism

The mean optimism gap decreases substantially between 10 scenarios and the largest investigated scenario count in each city.

| City seed | Mean gap at N = 10 | Mean gap at largest N |
|---:|---:|---:|
| 2024 | 298.67 | 29.86 |
| 2025 | 208.60 | 39.89 |
| 2026 | 304.41 | 17.60 |

All values are expressed in synthetic cost units.

The reductions are not strictly monotonic. In particular, the mean gap in city 2024 increases between 100 and 200 scenarios, although an exploratory bootstrap comparison does not establish a clear difference between the corresponding mean gaps.

The findings emphasize the importance of independent out-of-sample evaluation rather than relying exclusively on optimized training objective values.

### Favorable typical performance can conceal unfavorable outcomes

The observed median relative excess cost remains below the pre-specified threshold of 2% at every experimental setting.

However, at 10 training scenarios, some selected configurations have substantially higher estimated expected costs.

| City seed | Median relative excess | 95th percentile | Maximum |
|---:|---:|---:|---:|
| 2024 | 0.4871% | 1.3880% | 8.1125% |
| 2025 | 0.0043% | 7.4293% | 9.3410% |
| 2026 | 1.4791% | 6.3171% | 6.9724% |

These results motivate the examination of upper-tail economic performance alongside mean and median costs when assessing the reliability of scenario-based optimization.

### Scenario-based reference configurations outperform the benchmarks

The reference configurations have lower estimated expected total costs than both benchmark configurations in all three cities.

| City seed | Reference cost | Mean-demand excess | Greedy excess |
|---:|---:|---:|---:|
| 2024 | 5,973.80 | 10.43% | 17.25% |
| 2025 | 5,781.94 | 10.11% | 23.30% |
| 2026 | 6,287.09 | 6.32% | 13.74% |

The average independently evaluated cost of the scenario-based configurations is also lower than the estimated cost of either benchmark at every investigated scenario count.

These comparisons provide evidence of the economic benefits of explicitly representing demand uncertainty in the investigated instances. They do not imply that every individual scenario-based configuration outperforms the benchmarks.

## Statistical analysis and numerical verification

The computational analysis includes:

- Wilson confidence intervals for reference-selection proportions.
- Bootstrap confidence intervals for mean costs, mean optimism gaps and median relative excess costs.
- Paired scenario-level cost comparisons using common evaluation scenarios.
- Exploratory Newcombe confidence intervals for adjacent differences in reference-selection proportions, with within-city Bonferroni adjustment.
- Exploratory Cochran–Armitage trend tests for reference-selection probabilities.

The bootstrap intervals across training repetitions are conditional on the fixed final evaluation sample. Paired scenario-level comparisons separately assess Monte Carlo uncertainty in estimated cost differences between configurations.

The additional trend tests, adjacent proportion comparisons and selected paired comparisons are interpreted as exploratory analyses.

The implementation has been checked through small-instance enumeration, comparisons between recourse evaluation procedures, consistency checks on saved experimental results and automated tests.

At the documented baseline reporting version, the full automated test suite contains 163 passing tests.

## Research documentation

The mathematical methodology, experimental design and detailed results are documented in the following files.

| Document | Description |
|---|---|
| [Baseline computational report](docs/baseline_report.md) | Mathematical formulation, experimental methodology, results, statistical analysis, limitations and future research |
| [Experimental protocol](docs/protocol.md) | Pre-specified experimental design and research hypotheses |
| [Mathematical model notes](docs/model_notes.md) | Detailed formulation and small-instance verification |
| [Generated report tables](docs/report_tables.md) | Numerical tables generated from the saved experimental results |
| [Deviations log](docs/deviations.md) | Documented methodological additions and computational deviations |
| [Stochastic programming notes](docs/notes_stochastic_programming.md) | Supporting theoretical notes |

## Repository structure

```text
stochastic-facility-location-stability/
├── src/
│   ├── city.py
│   ├── demand.py
│   ├── model.py
│   ├── evaluate.py
│   ├── benchmarks.py
│   ├── reference.py
│   ├── prepare_city.py
│   ├── experiment.py
│   ├── evaluate_runs.py
│   ├── analyze.py
│   ├── paired_comparisons.py
│   ├── cross_city.py
│   ├── exploratory_gap.py
│   ├── exploratory_share_analysis.py
│   ├── report_tables.py
│   └── ...
├── tests/
├── notebooks/
├── results/
├── docs/
├── solver_test.py
├── requirements.txt
├── LICENSE
└── README.md
```

The `results/` directory contains the saved optimization runs, independently evaluated costs, reference configurations, statistical summaries, figures and computational metadata.

## Installation and reproducibility

The documented computational environment uses Python 3.14.7, NumPy 2.5.4, SciPy 1.18.1 and highspy 1.15.1.

The dependency file records the Windows environment used for the investigation. Installation on other operating systems may require adjustments to platform-specific dependencies.

### Clone the repository

```powershell
git clone https://github.com/Akeem-Akinyemi/stochastic-facility-location-stability.git
cd stochastic-facility-location-stability
```

### Create and activate a virtual environment

The following commands are intended for Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Run the automated tests

```powershell
python -m pytest -q
```

### Regenerate the baseline analysis

The saved experimental results allow the principal statistical summaries and report tables to be regenerated without repeating the 550 mixed-integer optimization runs.

```powershell
python -m src.cross_city
python -m src.exploratory_share_analysis
python -m src.report_tables
```

To regenerate the main-city analysis from its saved evaluated results:

```powershell
python -m src.analyze --evaluated results/main_2024_evaluated.csv --plans results/plans_2024.json --prefix results/main_2024
```

Detailed instructions for independently repeating the optimization experiments, constructing reference configurations and evaluating the resulting plans are provided in Section 13 of the [baseline computational report](docs/baseline_report.md).

### Version-controlled research records

The original experimental design and completed baseline investigation are preserved under separate Git tags:

- [`protocol-v1`](https://github.com/Akeem-Akinyemi/stochastic-facility-location-stability/tree/protocol-v1): the version-controlled experimental design established before the main experiments.
- [`baseline-v1`](https://github.com/Akeem-Akinyemi/stochastic-facility-location-stability/tree/baseline-v1): the completed baseline investigation and associated exploratory analyses.

The report-generation implementation and subsequent documentation are maintained separately from these preserved versions.

## Scope and limitations

The findings are conditional on the three synthetic city instances, the specified spatially correlated demand distribution and the investigated scenario sample sizes.

The reference configurations are approximate large-sample benchmarks rather than certified population optima. The estimated expected costs remain subject to Monte Carlo sampling error, and the statistical summaries are based on 50 training repetitions per experimental setting.

The investigation does not establish universal scenario sample size requirements, formal convergence rates or the general superiority of a particular scenario-generation method.

Alternative scenario-generation and decision-stabilization methods have not yet been evaluated within the completed baseline investigation.

## Current research status

### Completed

- [x] Mathematical formulation and implementation of the two-stage stochastic facility location model.
- [x] Spatially correlated lognormal demand generation.
- [x] Numerical verification using small-instance enumeration and recourse evaluation checks.
- [x] Version-controlled experimental protocol.
- [x] Reference and benchmark configuration construction.
- [x] 550 stochastic optimization runs across three synthetic cities.
- [x] Independent out-of-sample evaluation.
- [x] Structural stability, economic performance and optimism-gap analysis.
- [x] Cross-city comparisons and exploratory statistical analysis.
- [x] Automated testing and baseline research documentation.

### Subsequent research

- [ ] Review the relevant literature on scenario generation, SAA stability and stochastic facility location.
- [ ] Investigate alternative scenario-generation and reduction methods.
- [ ] Examine the consequences of ignoring spatial demand dependence.
- [ ] Develop and evaluate consensus-based stabilization methods.
- [ ] Investigate regularized and CVaR-based optimization formulations.
- [ ] Compare economic performance, structural stability and computational effort across competing methods.
- [ ] Develop a research manuscript based on the completed comparative investigation.

The preserved baseline provides a common basis for evaluating these extensions.

## Technologies

Python, NumPy, SciPy, HiGHS, pandas, Matplotlib, pytest and Git.

## Author

**Akeem Alabi Akinyemi**

Independent computational research in stochastic optimization and mathematical modelling.

## License

This project is distributed under the [MIT License](LICENSE).