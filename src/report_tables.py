"""
report_tables.py: Markdown tables for the baseline report, generated from saved results.

Every number in the generated tables is read from a committed result file; nothing is
typed by hand. Before any table is written, the inputs are checked against the
experimental design and against each other (see validate_inputs). The statistical
functions of the analysis modules are reused to recompute what is checked.

Inputs (results folder): cross_city_full.csv, cross_city_paired.csv,
exploratory_share_contrasts.csv, exploratory_share_trends.csv, and for each city
plans_<city>.json and main_<city>_summary.json. Output: a Markdown file that is not
inside the results folder.
"""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from src.analyze import wilson_interval
from src.exploratory_share_analysis import cochran_armitage, newcombe_difference

CITIES = (2024, 2025, 2026)
EXPECTED_SIZES = {2024: (10, 20, 50, 100, 200), 2025: (10, 50, 100), 2026: (10, 50, 100)}
RUNS_PER_SIZE = 50
N_SITES = 12
N_EVALUATION = 10000
FAMILY_ALPHA = 0.05
COMPARISONS = ("most frequent non-reference plan", "mean-demand plan", "greedy rule")

FULL_COLUMNS = ("city", "N", "runs", "runs_status0", "completion_rate", "p_reference", "p_reference_lo",
                "p_reference_hi", "distinct_plans", "mean_hamming", "promised_mean", "promised_sd",
                "promised_mean_lo", "promised_mean_hi", "realized_mean", "realized_sd", "realized_mean_lo",
                "realized_mean_hi", "gap_mean", "gap_se", "gap_mean_lo", "gap_mean_hi", "gap_negative_share",
                "rel_excess_mean", "rel_excess_median", "rel_excess_median_lo", "rel_excess_median_hi",
                "rel_excess_p95", "rel_excess_max", "promised_sd_times_sqrt_n", "reference_cost",
                "gap_pct_of_reference_cost")
PAIRED_COLUMNS = ("city", "comparison", "reference_plan", "alternative_plan", "alternative_selection_count",
                  "reference_cost", "alternative_cost", "mean_difference", "paired_se", "ci95_lower",
                  "ci95_upper", "relative_difference_percent", "n_scenarios",
                  "same_alternative_as_another_label")
CONTRAST_COLUMNS = ("city", "N_from", "N_to", "k_from", "n_from", "k_to", "n_to", "difference", "family_size",
                    "adjusted_confidence", "ci_lo_adjusted", "ci_hi_adjusted", "excludes_zero_adjusted")
TREND_COLUMNS = ("city", "sizes", "counts", "z", "p_one_sided_increasing")
PLAN_KEYS = ("city_seed", "reference_plan", "screen_rank", "screen_margin", "screen_min_z", "runner_up_gap",
             "runner_up_se", "reference_cost_on_reference_sample", "mean_demand_plan", "greedy_plan")
SUMMARY_KEYS = ("city_seed", "evaluation_set", "evaluation_seed", "n_evaluation_scenarios", "reference_plan",
                "reference_realized_cost", "benchmarks")


# ---------------------------------------------------------------- validation helpers

def _require(frame, columns, label):
    missing = [c for c in columns if c not in frame.columns]
    if missing:
        raise ValueError(f"{label}: missing columns {missing}")


def _finite(frame, columns, label):
    values = frame[list(columns)].apply(pd.to_numeric, errors="coerce").to_numpy(dtype=float)
    if not np.isfinite(values).all():
        raise ValueError(f"{label}: non-finite or non-numeric values in {list(columns)}")


def _bool(frame, column, label):
    if frame[column].dtype != bool:
        raise ValueError(f"{label}: column {column} must contain only True/False")


def _close(a, b, label, rel=1e-6, abs_=1e-6):
    if not np.isclose(a, b, rtol=rel, atol=abs_):
        raise ValueError(f"{label}: inconsistent values {a} and {b}")


def _parse_plan(value, label="plan"):
    """A plan as a sorted tuple of unique integer site indices in 0..N_SITES-1; anything else is an error."""
    parts = list(value) if isinstance(value, (list, tuple)) else str(value).split("-")
    sites = []
    for part in parts:
        try:
            x = float(part)
        except (TypeError, ValueError):
            raise ValueError(f"{label}: invalid facility index {part!r}") from None
        if not x.is_integer():
            raise ValueError(f"{label}: facility index {part!r} is not an integer")
        sites.append(int(x))
    if not sites or len(set(sites)) != len(sites) or any(not 0 <= s < N_SITES for s in sites):
        raise ValueError(f"{label}: invalid facility plan {value!r}")
    return tuple(sorted(sites))


def _plan_text(sites, label="plan"):
    """Canonical text of a plan: site numbers sorted numerically, joined by '-'."""
    return "-".join(str(s) for s in _parse_plan(sites, label))


def _count(p, n, label):
    k = p * n
    if abs(k - round(k)) > 1e-6:
        raise ValueError(f"{label}: share {p} of {n} runs is not a whole number of runs")
    return int(round(k))


def validate_plans(plans, summaries):
    for city in CITIES:
        p, s = plans[city], summaries[city]
        missing = [k for k in PLAN_KEYS if k not in p]
        if missing:
            raise ValueError(f"plans_{city}.json: missing keys {missing}")
        missing = [k for k in SUMMARY_KEYS if k not in s]
        if missing:
            raise ValueError(f"main_{city}_summary.json: missing keys {missing}")
        if p["city_seed"] != city or s["city_seed"] != city:
            raise ValueError(f"{city}: files belong to another city")
        if s["evaluation_set"] != "final" or s["evaluation_seed"] != 202 or s["n_evaluation_scenarios"] != N_EVALUATION:
            raise ValueError(f"{city}: the summary does not describe the final evaluation set")
        for key in ("reference_plan", "mean_demand_plan", "greedy_plan"):
            _parse_plan(p[key], f"plans_{city}.json {key}")
        _parse_plan(s["reference_plan"], f"main_{city}_summary.json reference_plan")
        if _plan_text(p["reference_plan"]) != _plan_text(s["reference_plan"]):
            raise ValueError(f"{city}: reference plan differs between plans and summary files")
        for key in ("reference_cost_on_reference_sample", "screen_margin", "screen_min_z", "runner_up_gap",
                    "runner_up_se"):
            if not np.isfinite(p[key]):
                raise ValueError(f"{city}: {key} is not finite")


def validate_full(full, summaries):
    _require(full, FULL_COLUMNS, "cross_city_full.csv")
    _finite(full, [c for c in FULL_COLUMNS if c != "city"], "cross_city_full.csv")
    if full.duplicated(["city", "N"]).any():
        raise ValueError("cross_city_full.csv: duplicated (city, N) settings")
    for city in CITIES:
        sizes = tuple(sorted(full.loc[full["city"] == city, "N"]))
        if sizes != EXPECTED_SIZES[city]:
            raise ValueError(f"cross_city_full.csv: city {city} has scenario counts {sizes}, "
                             f"expected {EXPECTED_SIZES[city]}")
    if set(full["city"]) != set(CITIES) or len(full) != sum(len(v) for v in EXPECTED_SIZES.values()):
        raise ValueError("cross_city_full.csv: unexpected cities or number of settings")
    if not ((full["runs"] == RUNS_PER_SIZE) & (full["runs_status0"] == RUNS_PER_SIZE)
            & np.isclose(full["completion_rate"], 1.0)).all():
        raise ValueError("cross_city_full.csv: every setting needs 50 runs, all completed")
    if not full["p_reference"].between(0, 1).all() or not full["gap_negative_share"].between(0, 1).all():
        raise ValueError("cross_city_full.csv: shares must lie in [0, 1]")
    for r in full.itertuples():
        label = f"city {r.city}, N={r.N}"
        k = _count(r.p_reference, r.runs_status0, label)
        _count(r.gap_negative_share, r.runs_status0, label + " (negative gaps)")
        lo, hi = wilson_interval(k, int(r.runs_status0))
        _close(r.p_reference_lo, lo, label + " Wilson lower bound", rel=1e-9, abs_=1e-9)
        _close(r.p_reference_hi, hi, label + " Wilson upper bound", rel=1e-9, abs_=1e-9)
        reference = summaries[r.city]["reference_realized_cost"]
        _close(r.reference_cost, reference, label + " reference cost")
        _close(r.gap_mean, r.realized_mean - r.promised_mean, label + " gap = realized - promised")
        _close(r.gap_pct_of_reference_cost, 100 * r.gap_mean / reference, label + " gap percentage")
        _close(r.promised_sd_times_sqrt_n, r.promised_sd * np.sqrt(r.N), label + " SD times sqrt(N)")
        _close(r.rel_excess_mean, 100 * (r.realized_mean - reference) / reference,
               label + " mean relative excess", rel=1e-6, abs_=1e-7)
        if r.promised_sd < 0 or r.realized_sd < 0 or r.gap_se < 0:
            raise ValueError(f"{label}: standard deviations and errors must not be negative")
        # Structural-stability metrics must be possible given the share choosing the reference plan.
        n, nonref = int(r.runs_status0), 1 - r.p_reference
        if abs(r.mean_hamming * n - round(r.mean_hamming * n)) > 1e-6:
            raise ValueError(f"{label}: the mean Hamming distance is not an average of whole numbers")
        if not (nonref - 1e-9 <= r.mean_hamming <= N_SITES * nonref + 1e-9):
            raise ValueError(f"{label}: mean Hamming distance is impossible for this reference share")
        fewest = 1 if k in (0, n) else 2
        most = (n - k) + (1 if k > 0 else 0)
        if not fewest <= r.distinct_plans <= most or r.distinct_plans != round(r.distinct_plans):
            raise ValueError(f"{label}: number of distinct plans is impossible for this reference share")
        for lo_, hi_, name in [(r.promised_mean_lo, r.promised_mean_hi, "promised mean"),
                               (r.realized_mean_lo, r.realized_mean_hi, "realized mean"),
                               (r.gap_mean_lo, r.gap_mean_hi, "gap"),
                               (r.rel_excess_median_lo, r.rel_excess_median_hi, "median relative excess")]:
            if lo_ > hi_:
                raise ValueError(f"{label}: interval for {name} is reversed")


def validate_paired(paired, plans, summaries, full):
    _require(paired, PAIRED_COLUMNS, "cross_city_paired.csv")
    if set(paired["city"]) != set(CITIES) or len(paired) != len(CITIES) * len(COMPARISONS):
        raise ValueError("cross_city_paired.csv: expected exactly three comparisons for each of the three cities")
    _bool(paired, "same_alternative_as_another_label", "cross_city_paired.csv")
    finite = [c for c in PAIRED_COLUMNS if c not in ("city", "comparison", "reference_plan", "alternative_plan",
                                                     "alternative_selection_count",
                                                     "same_alternative_as_another_label")]
    _finite(paired, finite, "cross_city_paired.csv")
    for city in CITIES:
        rows = paired[paired["city"] == city]
        if tuple(rows["comparison"]) != COMPARISONS:
            raise ValueError(f"city {city}: the paired comparisons must be exactly {COMPARISONS}")
        reference = summaries[city]["reference_realized_cost"]
        reference_text = _plan_text(plans[city]["reference_plan"])
        canonical = [_plan_text(p, f"city {city} alternative plan") for p in rows["alternative_plan"]]
        duplicated = [canonical.count(p) > 1 for p in canonical]
        for r, dup in zip(rows.itertuples(), duplicated):
            label = f"city {city}, {r.comparison}"
            if _plan_text(r.reference_plan, label + " reference plan") != reference_text:
                raise ValueError(f"{label}: reference plan differs from the plans file")
            _close(r.reference_cost, reference, label + " reference cost")
            _close(r.mean_difference, r.alternative_cost - r.reference_cost, label + " cost difference")
            _close(r.relative_difference_percent, 100 * r.mean_difference / reference, label + " percentage")
            _close(r.ci95_lower, r.mean_difference - 1.96 * r.paired_se, label + " lower bound")
            _close(r.ci95_upper, r.mean_difference + 1.96 * r.paired_se, label + " upper bound")
            if r.n_scenarios != N_EVALUATION or r.paired_se < 0:
                raise ValueError(f"{label}: invalid sample size or standard error")
            if bool(r.same_alternative_as_another_label) != dup:
                raise ValueError(f"{label}: the duplicate-plan flag is inconsistent with the plans")
        first, second, third = rows.itertuples()
        if canonical[0] == reference_text:
            raise ValueError(f"city {city}: the most frequent non-reference plan equals the reference plan")
        sub_full = full[full["city"] == city]
        non_reference = int((sub_full["runs_status0"] - (sub_full["p_reference"] * sub_full["runs_status0"]).round()).sum())
        count = first.alternative_selection_count
        if not (np.isfinite(count) and float(count).is_integer() and 1 <= count <= non_reference):
            raise ValueError(f"city {city}: the selection count must be a whole number from 1 to "
                             f"{non_reference} (the non-reference selections of this city)")
        if rows["alternative_selection_count"].iloc[1:].notna().any():
            raise ValueError(f"city {city}: benchmark rows must have no selection count")
        for row, key in [(second, "mean_demand_plan"), (third, "greedy_plan")]:
            if _plan_text(row.alternative_plan) != _plan_text(plans[city][key]):
                raise ValueError(f"city {city}: the {key} differs from the plans file")
            _close(row.alternative_cost, summaries[city]["benchmarks"][key], f"city {city} {key} cost")


def _reconcile_duplicates(paired):
    for city in CITIES:
        rows = paired[paired["city"] == city]
        seen = {}
        for r in rows.itertuples():
            plan = _plan_text(r.alternative_plan)
            if plan in seen:
                first = seen[plan]
                for name in ("alternative_cost", "mean_difference", "paired_se", "ci95_lower", "ci95_upper"):
                    _close(getattr(r, name), getattr(first, name), f"city {city} identical plans {plan}: {name}")
            else:
                seen[plan] = r


def validate_contrasts(contrasts, full):
    _require(contrasts, CONTRAST_COLUMNS, "exploratory_share_contrasts.csv")
    _bool(contrasts, "excludes_zero_adjusted", "exploratory_share_contrasts.csv")
    _finite(contrasts, [c for c in CONTRAST_COLUMNS if c not in ("city", "excludes_zero_adjusted")],
            "exploratory_share_contrasts.csv")
    expected = [(c, a, b) for c in CITIES for a, b in zip(EXPECTED_SIZES[c], EXPECTED_SIZES[c][1:])]
    found = list(zip(contrasts["city"], contrasts["N_from"], contrasts["N_to"]))
    if found != expected:
        raise ValueError(f"exploratory_share_contrasts.csv: the contrasts must be exactly {expected}")
    counts = {(r.city, r.N): _count(r.p_reference, r.runs_status0, "reference share")
              for r in full.itertuples()}
    for r in contrasts.itertuples():
        label = f"city {r.city}, {r.N_from} to {r.N_to}"
        if (r.k_from, r.k_to) != (counts[(r.city, r.N_from)], counts[(r.city, r.N_to)]) or \
                (r.n_from, r.n_to) != (RUNS_PER_SIZE, RUNS_PER_SIZE):
            raise ValueError(f"{label}: counts differ from the full results table")
        family = len(EXPECTED_SIZES[r.city]) - 1
        confidence = 1 - FAMILY_ALPHA / family
        if r.family_size != family or not np.isclose(r.adjusted_confidence, confidence):
            raise ValueError(f"{label}: wrong Bonferroni family size or confidence level")
        d, lo, hi = newcombe_difference(r.k_from, r.n_from, r.k_to, r.n_to, confidence)
        for saved, value, name in [(r.difference, d, "difference"), (r.ci_lo_adjusted, lo, "lower bound"),
                                   (r.ci_hi_adjusted, hi, "upper bound")]:
            _close(saved, value, f"{label} {name}", rel=1e-9, abs_=1e-9)
        if bool(r.excludes_zero_adjusted) != bool(r.ci_lo_adjusted > 0 or r.ci_hi_adjusted < 0):
            raise ValueError(f"{label}: excludes-zero flag contradicts the interval")


def validate_trends(trends, full):
    _require(trends, TREND_COLUMNS, "exploratory_share_trends.csv")
    _finite(trends, ["z", "p_one_sided_increasing"], "exploratory_share_trends.csv")
    if list(trends["city"]) != list(CITIES):
        raise ValueError("exploratory_share_trends.csv: expected one trend test per city, in city order")
    for r in trends.itertuples():
        sizes = EXPECTED_SIZES[r.city]
        counts = [_count(full[(full["city"] == r.city) & (full["N"] == N)]["p_reference"].iloc[0],
                         RUNS_PER_SIZE, "reference share") for N in sizes]
        if str(r.sizes).split() != [str(n) for n in sizes] or str(r.counts).split() != [str(k) for k in counts]:
            raise ValueError(f"city {r.city}: trend-test sizes or counts differ from the full results table")
        z, p_one, _ = cochran_armitage(counts, [RUNS_PER_SIZE] * len(sizes), np.log(sizes))
        _close(r.z, z, f"city {r.city} trend statistic", rel=1e-9, abs_=1e-9)
        _close(r.p_one_sided_increasing, p_one, f"city {r.city} trend p-value", rel=1e-6, abs_=1e-30)


def validate_inputs(inputs):
    validate_plans(inputs["plans"], inputs["summaries"])
    validate_full(inputs["full"], inputs["summaries"])
    validate_paired(inputs["paired"], inputs["plans"], inputs["summaries"], inputs["full"])
    _reconcile_duplicates(inputs["paired"])
    validate_contrasts(inputs["contrasts"], inputs["full"])
    validate_trends(inputs["trends"], inputs["full"])


def check_output_path(out_path, results_dir):
    out, folder = Path(out_path).resolve(), Path(results_dir).resolve()
    if out.suffix != ".md":
        raise ValueError("the output file must end in .md")
    if folder == out or folder in out.parents:
        raise ValueError("the output file must not be inside the results folder")


def load_inputs(results_dir):
    folder = Path(results_dir)

    def read(name):
        return json.loads((folder / name).read_text(encoding="utf-8"))

    return {"full": pd.read_csv(folder / "cross_city_full.csv"),
            "paired": pd.read_csv(folder / "cross_city_paired.csv"),
            "contrasts": pd.read_csv(folder / "exploratory_share_contrasts.csv"),
            "trends": pd.read_csv(folder / "exploratory_share_trends.csv"),
            "plans": {c: read(f"plans_{c}.json") for c in CITIES},
            "summaries": {c: read(f"main_{c}_summary.json") for c in CITIES}}


# ---------------------------------------------------------------- formatting

def md_table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        if len(row) != len(headers):
            raise ValueError("a table row has the wrong number of cells")
        lines.append("| " + " | ".join(str(cell) for cell in row) + " |")
    return "\n".join(lines)


def _plan_set(sites):
    return "{" + ",".join(str(s) for s in _parse_plan(sites)) + "}"


def _plan_string(value):
    return _plan_set(value)


def _pct(x):
    return f"{100 * x:.0f}%"


def _signed(x, decimals=1):
    return f"{x:+.{decimals}f}"


def _ci(lo, hi, decimals=1):
    return f"{lo:.{decimals}f} to {hi:.{decimals}f}"


def design_table(full):
    rows = [[r.city, r.N, int(r.runs), int(r.runs_status0), f"{100 * r.completion_rate:.0f}%"]
            for r in full.sort_values(["city", "N"]).itertuples()]
    table = md_table(["City", "N", "Runs", "Completed (status 0)", "Completion"], rows)
    return (table + f"\n\nTotal: {len(full)} settings, {int(full['runs'].sum())} runs, "
            f"{int(full['runs_status0'].sum())} completed.")


def diagnostics_table(plans, summaries):
    rows = [[c, _plan_set(plans[c]["reference_plan"]), plans[c]["screen_rank"], f"{plans[c]['screen_margin']:.1f}",
             f"{plans[c]['screen_min_z']:.2f}", f"{plans[c]['runner_up_gap']:.1f} ({plans[c]['runner_up_se']:.1f})",
             f"{plans[c]['reference_cost_on_reference_sample']:.1f}",
             f"{summaries[c]['reference_realized_cost']:.1f}"] for c in CITIES]
    return md_table(["City", "Reference plan", "Screening rank (of 4,096)", "Screening margin",
                     "Smallest z among excluded plans", "Runner-up gap (paired SE)",
                     "Reference cost, reference sample (5,000 scenarios)",
                     "Reference cost, final set (10,000 scenarios)"], rows)


def benchmark_table(plans, summaries):
    rows = []
    for c in CITIES:
        ref, b = summaries[c]["reference_realized_cost"], summaries[c]["benchmarks"]
        rows.append([c, f"{ref:.1f}", _plan_set(plans[c]["mean_demand_plan"]), f"{b['mean_demand_plan']:.1f}",
                     f"{100 * (b['mean_demand_plan'] / ref - 1):.2f}%", _plan_set(plans[c]["greedy_plan"]),
                     f"{b['greedy_plan']:.1f}", f"{100 * (b['greedy_plan'] / ref - 1):.2f}%"])
    return md_table(["City", "Reference plan cost", "Mean-demand plan", "Cost", "% above reference",
                     "Greedy plan", "Cost", "% above reference"], rows)


def decision_table(full):
    rows = []
    for r in full.sort_values(["city", "N"]).itertuples():
        k = _count(r.p_reference, r.runs_status0, "reference share")
        rows.append([r.city, r.N, f"{k}/{int(r.runs_status0)}", _pct(r.p_reference),
                     f"{_pct(r.p_reference_lo)} to {_pct(r.p_reference_hi)}", int(r.distinct_plans),
                     f"{r.mean_hamming:.2f}"])
    return md_table(["City", "N", "Runs choosing the reference plan", "Share", "Wilson 95% interval",
                     "Distinct plans", "Mean Hamming distance"], rows)


def cost_table(full):
    rows = []
    for r in full.sort_values(["city", "N"]).itertuples():
        rows.append([r.city, r.N, f"{r.promised_mean:.1f} ({_ci(r.promised_mean_lo, r.promised_mean_hi)})",
                     f"{r.promised_sd:.1f}", f"{r.promised_sd_times_sqrt_n:.1f}",
                     f"{r.realized_mean:.1f} ({_ci(r.realized_mean_lo, r.realized_mean_hi)})",
                     f"{r.realized_sd:.1f}"])
    return md_table(["City", "N", "Promised cost, mean (bootstrap 95%)", "Promised SD", "Promised SD x sqrt(N)",
                     "Realized cost, mean (bootstrap 95%)", "Realized SD"], rows)


def gap_table(full):
    rows = []
    for r in full.sort_values(["city", "N"]).itertuples():
        rows.append([r.city, r.N, f"{r.gap_mean:.1f}", f"{r.gap_se:.1f}", _ci(r.gap_mean_lo, r.gap_mean_hi),
                     f"{r.gap_pct_of_reference_cost:.2f}%", _pct(r.gap_negative_share)])
    return md_table(["City", "N", "Mean gap", "SE", "Bootstrap 95% interval", "% of reference cost",
                     "Runs with negative gap"], rows)


def excess_table(full):
    rows = []
    for r in full.sort_values(["city", "N"]).itertuples():
        rows.append([r.city, r.N, f"{r.rel_excess_mean:.4f}",
                     f"{r.rel_excess_median:.4f} ({_ci(r.rel_excess_median_lo, r.rel_excess_median_hi, 4)})",
                     f"{r.rel_excess_p95:.4f}", f"{r.rel_excess_max:.4f}"])
    return md_table(["City", "N", "Mean (%)", "Median (%) (bootstrap 95%)", "95th percentile (%)", "Maximum (%)"], rows)


def paired_table(paired):
    rows = []
    for r in paired.sort_values("city", kind="stable").itertuples():
        count = "" if pd.isna(r.alternative_selection_count) else int(r.alternative_selection_count)
        plan = _plan_string(r.alternative_plan) + (" †" if r.same_alternative_as_another_label else "")
        rows.append([r.city, r.comparison, plan, count, f"{r.reference_cost:.1f}", f"{r.alternative_cost:.1f}",
                     f"{r.mean_difference:.2f}", f"{r.paired_se:.2f}", _ci(r.ci95_lower, r.ci95_upper, 2),
                     f"{r.relative_difference_percent:.3f}%", int(r.n_scenarios)])
    table = md_table(["City", "Comparison", "Alternative plan", "Runs choosing it", "Reference cost",
                      "Alternative cost", "Mean difference", "Paired SE", "95% interval", "% of reference cost",
                      "Scenarios"], rows)
    return table + "\n\n† The same plan appears under two comparison labels; the rows are not independent."


def contrast_table(contrasts):
    rows = [[r.city, f"{r.N_from} to {r.N_to}", f"{r.k_from}/{r.n_from} to {r.k_to}/{r.n_to}",
             _signed(100 * r.difference), f"{_signed(100 * r.ci_lo_adjusted)} to {_signed(100 * r.ci_hi_adjusted)}",
             f"{100 * r.adjusted_confidence:.2f}%", "Yes" if r.excludes_zero_adjusted else "No"]
            for r in contrasts.itertuples()]
    return md_table(["City", "Scenario counts", "Runs choosing the reference plan", "Change (percentage points)",
                     "Bonferroni-adjusted interval (percentage points)", "Level", "Excludes zero"], rows)


def trend_table(trends):
    rows = [[r.city, r.sizes, r.counts, f"{r.z:.2f}", f"{r.p_one_sided_increasing:.1e}"]
            for r in trends.itertuples()]
    return md_table(["City", "Scenario counts", "Runs choosing the reference plan (of 50 each)",
                     "Cochran-Armitage z", "One-sided p (share increases with N)"], rows)


def build_tables(results_dir):
    inputs = load_inputs(results_dir)
    validate_inputs(inputs)
    return {
        "1. Experimental design and completion": design_table(inputs["full"]),
        "2. Reference plans and their diagnostics": diagnostics_table(inputs["plans"], inputs["summaries"]),
        "3. Reference and benchmark costs on the final evaluation set":
            benchmark_table(inputs["plans"], inputs["summaries"]),
        "4. Decision stability": decision_table(inputs["full"]),
        "5. Promised and realized costs": cost_table(inputs["full"]),
        "6. Optimism gap (realized minus promised cost)": gap_table(inputs["full"]),
        "7. Cost stability (relative excess over the reference plan)": excess_table(inputs["full"]),
        "8. Paired cost comparisons on the final evaluation set": paired_table(inputs["paired"]),
        "9. Exploratory: change in the share choosing the reference plan": contrast_table(inputs["contrasts"]),
        "10. Exploratory: Cochran-Armitage trend tests (log N scores, one-sided)": trend_table(inputs["trends"]),
    }


def write_report_tables(results_dir, out_path):
    check_output_path(out_path, results_dir)
    tables = build_tables(results_dir)
    parts = ["# Report tables", "",
             "Generated by `src/report_tables.py` from the committed result files, after validating them "
             "against the experimental design and against each other. Do not edit by hand; regenerate instead.", ""]
    for title, table in tables.items():
        parts += [f"## {title}", "", table, ""]
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text("\n".join(parts), encoding="utf-8", newline="\n")
    return tables


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", default="results")
    parser.add_argument("--out", default="docs/report_tables.md")
    args = parser.parse_args()
    tables = write_report_tables(args.results, args.out)
    print(f"Validated the inputs and wrote {len(tables)} tables to {args.out}")