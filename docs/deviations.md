# Protocol Deviations and Implementation Changes

This document records decisions, deviations, implementation changes, and computational observations made after the experimental protocol was frozen.

**Original protocol:** `docs/protocol.md` at Git tag `protocol-v1`
**Protocol freeze:** 14 November 2026

The original frozen protocol remains accessible through the Git tag. Entries below document subsequent developments without retrospectively changing the original experimental design.

## 16 November 2026 — Computational timing decision

**Decision:** Four worker processes and 50 replications at \(N=200\) were selected for the main-city experiment.

**Pilot timing results:**

| Workers | Time for four \(N=200\) replications |
|---|---:|
| 1 | 184 seconds |
| 2 | 93 seconds |
| 4 | 65 seconds |

The four-worker configuration had the shortest observed batch time.

**Memory limitation:** Peak combined memory was not systematically verified for every pilot configuration. An approximate observation of 1.6 GB was recorded, but its scope and peak status were uncertain.

**Protocol implication:** The worker configuration was selected using pilot timing results and available system memory. Strict verification of the pre-specified 70% memory criterion was incomplete at the time of selection. The four-hour fallback was not triggered.

**Scientific impact:** This decision concerned computational execution and did not change the mathematical model, random seeds, evaluation criteria, or hypotheses.

## 16 November 2026 — Generated-output exclusions

**Change:** `.gitignore` was updated after the protocol tag (commit `d9ffc1ee`) to exclude generated experiment outputs by default.

**Reason:** To avoid accidentally staging temporary or generated files.

**Scientific impact:** No change to the experimental design or optimization implementation. Selected final results can still be committed explicitly.

## 16 November 2026 — Main-city experiment completed

**Observation:** The main-city 2024 experiment completed all 250 optimization runs with solver status 0.

- Worker processes: 4
- Total wall-clock time: 1251.8 seconds
- Failed runs: 0
- Retries required: 0

**Scientific impact:** The complete set of pre-specified main-city replications was obtained without excluding failed runs.

## 17 November 2026 — Memory-monitoring evidence

**Observation:** Combined Python-process working-set memory was sampled approximately every two seconds during the four-worker main experiment.

- Highest sampled working-set memory: 1.77 GB
- Reported machine memory: 15.40 GB
- 70% threshold: 10.78 GB
- Approximate idle baseline: 0.05 GB

The highest sampled value was below the monitoring threshold.

**Limitation:** Sampling every two seconds may miss short-lived memory peaks. These observations do not retrospectively establish that the earlier pilot configurations satisfied the memory criterion.

## 17 November 2026 — Unusually long optimization runs

**Observation:** Four \(N=100\) replications (26, 27, 29, and 30) took approximately 279–291 seconds, compared with typical solve times of approximately 10–25 seconds.

All four returned solver status 0.

**Possible explanation:** Temporary system slowdown was suspected but not confirmed.

**Treatment:** The observations were retained in the raw experiment data. Median solution times are reported to reduce sensitivity to unusually long runs.

## 19 November 2026 — Clean-tree validation improvement

**Change:** Updated `_environment()` in `src/experiment.py` to detect untracked files under `src/` and `tests/`, in addition to modifications of tracked files.

The session metadata also records the detected untracked source-file names.

**Reason:** Previously, an experiment could potentially use uncommitted source files that were not represented by the recorded Git commit identifier.

**Main-city experiment:** City 2024 was completed using the earlier clean-tree validation implementation.

**Robustness experiments:** Cities 2025 and 2026 will use the strengthened validation implementation.

**Scientific impact:** The change affects launch validation and environment metadata. It does not modify the mathematical model, demand generation, optimization algorithm, scenario counts, or evaluation methodology.

## Protocol integrity

The changes documented here do not alter the pre-specified scientific hypotheses or experimental settings.

The original protocol remains preserved under `protocol-v1`. Any future departures from the experimental design must be documented explicitly, including their reasons and potential effects on interpretation.

## 21 November 2026 — City 2026 experiment interrupted and resumed

**Observation:** The city 2026 experiment (N = 10, 50, 100; 50 repetitions each) was interrupted after 20 runs (session 1, started 13:10, commit a6d8a3be, no end record) and resumed with the same command (session 2, started 13:18, 130 runs, commit 21a44c4f). The final file has 150 rows, one per (N, repetition), with no duplicates and no failures.

**Code identity:** `git diff a6d8a3be 21a44c4f -- src tests` is empty; the intervening commit changed only result files (city 2025).

**Scientific impact:** None. The runner is resumable by design and each run's training sample depends only on (city, N, repetition). All 150 expected runs were completed without duplicate identifiers or solver failures. The source code and tests were unchanged between sessions.

## 25 November 2026 — Post-hoc paired comparisons and cross-city consolidation

### Change

The paired-comparison and cross-city analysis scripts were developed after the main and robustness experiments had been completed and evaluated.

Reporting paired evaluation uncertainty was specified in the original protocol. The additional comparison involving the most frequently selected non-reference plan was motivated by the near-tie observed in city 2025.

The paired-comparison analysis compares the selected reference plan with:

- The most frequently selected non-reference plan.
- The mean-demand benchmark.
- The greedy benchmark.

All comparisons use common final evaluation scenarios.

The cross-city analysis consolidates the saved per-city metrics, summaries and paired-comparison results into:

- A full results table covering all 11 experimental settings.
- A common-scenario-count table covering nine experimental settings.
- A consolidated paired-comparison table.
- Numerical consistency checks.
- A comparative figure.

The consolidation does not generate additional scenarios or rerun optimization experiments.

### Statistical interpretation

The additional comparisons are exploratory. The compared plans were selected without using the final evaluation scenarios. The paired intervals therefore quantify Monte Carlo uncertainty in the expected cost differences between those specific plans under the specified demand model.

The choice of which comparisons to report was made after examining the experimental results. Potential effects of this post-hoc reporting choice are not adjusted for.

The intervals do not establish global optimality or justify generalization beyond the investigated city instances.

### Scientific impact

No original experimental setting, optimization run, reference plan or research hypothesis was modified.

The additional analyses provide further interpretation of the existing experimental results without changing the original experimental design.

### Validation

The complete test suite passed all 91 tests.

The cross-city consistency checks passed on the saved summaries covering:

- Three synthetic cities.
- 11 experimental settings.
- 550 optimization runs.
- Nine common experimental settings.
- Nine paired-comparison rows.

No validation warnings were reported.

These checks establish consistency between the saved outputs rather than independently revalidating every optimization run.

### Additional observation

In city 2026, the most frequently selected non-reference plan coincides with the mean-demand benchmark.

Both comparison labels are retained for transparency and flagged as referring to the same alternative configuration. They are not treated as independent comparisons.

### Implementation and outputs

Analysis scripts:

- `src/paired_comparisons.py`
- `src/cross_city.py`

Associated tests:

- `tests/test_paired_comparisons.py`
- `tests/test_cross_city.py`

Consolidated outputs:

- `results/cross_city_full.csv`
- `results/cross_city_common.csv`
- `results/cross_city_paired.csv`
- `results/cross_city_checks.json`
- `results/cross_city_fig.png`

## 26 November 2026 — Exploratory reference-selection analysis

### Change

An additional statistical analysis was introduced after completion and examination of the main and robustness experiments to quantify uncertainty in reference-plan selection frequencies.

The analysis includes:

- Newcombe method 10 confidence intervals for differences in reference-selection probabilities between adjacent scenario counts.
- Bonferroni adjustment within each city, using a family-level significance level of 0.05.
- One-sided Cochran–Armitage trend tests using logarithmic scenario-count scores.

The confidence levels for individual adjusted intervals are 98.75% for city 2024 and 97.5% for cities 2025 and 2026.

### Statistical interpretation

The analyses are exploratory and were not specified in the original frozen protocol.

The confidence intervals are approximate. The multiplicity adjustment applies to adjacent comparisons within each city and does not cover the trend tests or the post-hoc selection of the statistical methodology.

The probabilities are conditional on the fixed city instance, selected reference plan and specified scenario-sampling procedure.

### Validation

Reference-selection counts were derived directly from the individual evaluated runs and reconciled with the saved per-city metrics.

Validation covered:

- Three synthetic city instances.
- 11 experimental settings.
- 550 optimization runs.
- 50 unique repetitions per experimental setting.
- Repetition identifiers from 0 to 49.
- Successful solver completion for all runs.
- Eight adjacent scenario-count contrasts.
- Three trend tests.

All 28 additional automated tests passed. The complete project test suite passed all 119 tests.

### Findings

All three cities exhibited positive trends in reference-selection probability under the specified exploratory trend tests.

Two adjacent comparisons had Bonferroni-adjusted confidence intervals that excluded zero:

- City 2024, from 100 to 200 scenarios.
- City 2026, from 10 to 50 scenarios.

The findings provide additional empirical support for structural decision stability improving with scenario count within the investigated instances. They do not establish that every adjacent increase produces a statistically distinguishable improvement.

### Scientific impact

No original optimization run, city instance, reference plan, research hypothesis or experimental setting was modified.

The analysis uses existing experimental outputs and does not generate additional demand scenarios or solve additional optimization models.

### Implementation and outputs

- `src/exploratory_share_analysis.py`
- `tests/test_exploratory_share_analysis.py`
- `results/exploratory_share_contrasts.csv`
- `results/exploratory_share_trends.csv`
- `results/exploratory_share_checks.json`

## 28 November 2026 — Editorial corrections after tag baseline-v1

A sentence in the paired-comparison entry, altered incorrectly in the commit tagged `baseline-v1`, was restored to its original wording.

Three occurrences of "preregistered" were replaced with "pre-specified" to accurately reflect the status of the experimental protocol. The protocol was specified before the relevant experiments and preserved through Git version control, but was not formally preregistered.

These corrections are editorial only. No computational code, experimental result, research hypothesis, protocol or statistical analysis was modified. The published tag `baseline-v1` remains unchanged.

## 4 December 2026 — Dependency specification correction

**Observation:** The original `requirements.txt` did not explicitly list `highspy`, although the package was installed in the computational environment used for recourse evaluation.

**Correction:** Added `highspy==1.15.1` to the dependency specification and converted the file from UTF-16 to UTF-8. A comparison of the dependency entries before and after the correction confirmed that no existing dependencies were removed and that `highspy==1.15.1` was added exactly once.

**Version control:** The correction was committed in `371de4c1`, after the preserved `baseline-v1` tag.

**Scientific impact:** This correction documents an existing computational dependency. It does not introduce a new solver version or change the mathematical formulation, experimental implementation, random seeds, saved results, or statistical analysis.

**Limitation:** A complete reproduction from a newly created environment using the corrected dependency specification has not yet been performed.