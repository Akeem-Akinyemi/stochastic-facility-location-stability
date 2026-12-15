# Separable-Control Pilot Protocol

## 1. Purpose

This pilot examines how well different predictors estimate
selection probabilities in sample average approximation (SAA)
under spatially correlated demand.

The shared capacity constraints of the original facility
location problem are removed. Each demand zone is served
at the lowest available unit cost, including the option
of unmet demand.

This gives a model for which population expected costs
and cost contrast variances can be calculated analytically.

The pilot is exploratory. Its findings will guide the
subsequent investigation of the capacitated model.

## 2. Implementation

- Script: `src/pilot_separable.py`
- Tests: `tests/test_pilot_separable.py`
- Code commit: `<insert commit hash>`
- Pilot tests: 32 passed
- Full test suite: 195 passed

The pilot uses the baseline lognormal demand model with
one numerical adjustment: the rows of the Gaussian factor
are normalized to unit norm. This preserves the specified
marginal demand means and variances across correlation
lengths.

The marginal log-demand variance is log(1 + CV²).
The original demand generator is unchanged.

Random streams use the tag 990. Common random innovations
are used across correlation lengths and opening-cost scales
within each city. Separate streams are used for validation,
estimation and predictor simulations.

## 3. Instance selection

An analytical scan was conducted using three city seeds
and five opening-cost multipliers.

The scan is stored in:

`results/pilot_separable_scan.csv`

Selection difficulty was measured using the smallest
ratio of the expected-cost gap to the standard deviation
of the corresponding single-scenario cost contrast.

Six configurations were selected to cover a range of
difficulty levels, including one relatively easy instance
for comparison.

| City seed | Cost multiplier | Minimum gap/SD | Plans within 0.5% |
|---|---:|---:|---:|
| 2026 | 0.50 | 0.028768 | 4 |
| 2025 | 0.25 | 0.048316 | 2 |
| 2024 | 0.25 | 0.119744 | 4 |
| 2026 | 2.00 | 0.176778 | 2 |
| 2026 | 0.10 | 0.296898 | 3 |
| 2024 | 0.50 | 1.198768 | 1 |

All six configurations have a unique population optimum.

The reported ratios were calculated at a correlation
length of 3 km and a demand coefficient of variation
of 0.4. The ratios may change at other correlation
lengths because the contrast variances change.

City 2025 at scale 0.25 also contains one competitor
with zero contrast variance.

The difficulty-design algorithm was tested separately.
Its output is stored in:

`results/pilot_separable_design.txt`

Engineered configurations are not included in this pilot.

The configurations were selected before examining
simulated predictor performance.

## 4. Experimental settings

### Demand

- Coefficient of variation: 0.4
- Correlation lengths: independent, 0.5, 1, 3, 5,
  10 and 100 km

The 100 km correlation length is included as a stress test.

### Sample sizes

N = 10, 20, 50, 100, 200.

### Predictors

1. Single-competitor Gaussian approximation
2. Joint Gaussian approximation using population moments
3. Joint Gaussian approximation using estimated moments
4. Nonparametric bootstrap

The single-competitor approximation is used as a simple
reference predictor rather than a joint probability model.

### Simulation settings

| Parameter | Value |
|---|---:|
| Validation replications | 5,000 |
| Oracle Gaussian replications | 20,000 |
| Estimated Gaussian replications | 20,000 |
| Bootstrap replications | 5,000 |
| Estimation pool size | 5,000 |
| Number of estimation pools | 5 |

Validation scenarios are generated independently of the
estimation pools and predictor simulations.

Estimation pools are reused across sample sizes.
Validation and oracle results are shared across pools.

A reduced-replication benchmark will be conducted before
the full pilot to assess runtime. Any subsequent changes
to the simulation settings will be documented.

## 5. Selection outcomes

Two measures of selection reliability are considered:

- Probability of correct selection (PCS)
- Probability of good selection (PGS)

PCS measures the probability of selecting a
population-optimal configuration.

PGS measures the probability of selecting a configuration
whose expected cost is within a specified tolerance
of the population-optimal cost.

The relative tolerances considered are:

0.01%, 0.05%, 0.1%, 0.25%, 0.5%, 1% and 2%.

These tolerances are used to examine sensitivity to
different levels of acceptable economic loss.

Population expected costs are calculated analytically.
Selection probabilities are estimated by simulation.

## 6. Predictor evaluation

The predictors are compared using:

- Mean absolute error (MAE)
- Root mean squared error (RMSE)
- Noise-adjusted RMSE
- Prediction bias
- Brier score
- Brier skill relative to a constant forecast of 0.5
- Brier skill relative to the pairwise predictor

PCS and PGS results will also be examined separately.

The oracle Gaussian predictor uses population moments.
Its underlying prediction error is therefore due to
the Gaussian approximation rather than moment estimation.
Observed errors also contain Monte Carlo noise.

Variation across estimation pools will be examined
for the estimated Gaussian and bootstrap predictors.

Skewness and excess kurtosis of the hardest cost
contrasts will be recorded to help interpret the
accuracy of the Gaussian approximation.

## 7. Adequacy criterion

An absolute probability error of 0.03 is used as
the acceptance margin.

A prediction is considered adequate when the entire
pointwise 95% uncertainty interval for the difference
between predicted and empirical probability lies
within [-0.03, 0.03].

Wilson intervals are used for comparisons involving
the deterministic pairwise predictor. Newcombe intervals
are used for differences between independently
simulated proportions.

For the estimated Gaussian and bootstrap predictors,
these intervals are conditional on the estimation pool.

The acceptance margin is a criterion for this pilot,
not a general standard for prediction accuracy.

## 8. Reporting and limitations

Results will be reported for all six configurations,
including cases where the predictors perform poorly.

The configurations were deliberately selected to cover
different levels of selection difficulty. They are not
intended to represent a population of real cities.

Shared random innovations and validation samples
introduce dependence across experimental cells.

The results apply to the separable control.
Further investigation is required to determine whether
the same findings hold when shared capacity constraints
are introduced.

Changes to the recorded experimental settings will
be documented in `docs/deviations.md`.