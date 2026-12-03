"""Tests for the validated report-table generator, using a design-consistent fixture."""

import json

import numpy as np
import pandas as pd
import pytest

from src.analyze import wilson_interval
from src.exploratory_share_analysis import cochran_armitage, newcombe_difference
from src.report_tables import (CITIES, COMPARISONS, EXPECTED_SIZES, build_tables, write_report_tables)

# Real reference-selection counts (runs out of 50) and real reference costs on the final set.
COUNTS = {2024: {10: 9, 20: 14, 50: 16, 100: 28, 200: 40},
          2025: {10: 17, 50: 25, 100: 33},
          2026: {10: 13, 50: 44, 100: 49}}
REFERENCE_COST = {2024: 5973.800423062838, 2025: 5781.944692, 2026: 6287.093679}
REFERENCE_PLAN = [0, 2, 3, 10, 11]
MEAN_DEMAND = {2024: [0, 4, 5, 10], 2025: [1, 3, 7, 9], 2026: [0, 4, 6, 8]}
GREEDY = [3, 7, 8, 11]
SELECTION = {2024: 56, 2025: 25, 2026: 14}        # at most 143, 75 and 44 non-reference selections are possible
FIRST, MEAN_DEMAND_LABEL = COMPARISONS[0], COMPARISONS[1]


def plan_text(sites):
    return "-".join(str(s) for s in sorted(sites))


def full_row(city, N):
    ref, k = REFERENCE_COST[city], COUNTS[city][N]
    lo, hi = wilson_interval(k, 50)
    rel_mean = 10.0 / N                                   # percent
    realized = ref * (1 + rel_mean / 100)
    gap = 3000.0 / N
    nonref = 50 - k                                       # runs that chose another plan
    return dict(city=city, N=N, runs=50, runs_status0=50, completion_rate=1.0, p_reference=k / 50,
                p_reference_lo=lo, p_reference_hi=hi, distinct_plans=1 + min(2, nonref),
                mean_hamming=2.0 * nonref / 50,
                promised_mean=realized - gap, promised_sd=400.0, promised_mean_lo=realized - gap - 100,
                promised_mean_hi=realized - gap + 100, realized_mean=realized, realized_sd=90.0,
                realized_mean_lo=realized - 20, realized_mean_hi=realized + 20, gap_mean=gap, gap_se=20.0,
                gap_mean_lo=gap - 40, gap_mean_hi=gap + 40, gap_negative_share=0.2,
                rel_excess_mean=100 * (realized - ref) / ref, rel_excess_median=0.3,
                rel_excess_median_lo=0.1, rel_excess_median_hi=0.5, rel_excess_p95=1.0, rel_excess_max=2.0,
                promised_sd_times_sqrt_n=400.0 * np.sqrt(N), reference_cost=ref,
                gap_pct_of_reference_cost=100 * gap / ref)


def make_results(folder):
    pd.DataFrame([full_row(c, n) for c in CITIES for n in EXPECTED_SIZES[c]]).to_csv(
        folder / "cross_city_full.csv", index=False)
    paired, contrasts, trends = [], [], []
    for c in CITIES:
        ref = REFERENCE_COST[c]
        benchmark = {"mean_demand_plan": ref * 1.10, "greedy_plan": ref * 1.17}
        first_plan = plan_text(MEAN_DEMAND[c]) if c == 2026 else "0-3-5-10-11"
        first_cost = benchmark["mean_demand_plan"] if c == 2026 else ref + 26.0
        rows = [(first_plan, first_cost, SELECTION[c]),
                (plan_text(MEAN_DEMAND[c]), benchmark["mean_demand_plan"], np.nan),
                (plan_text(GREEDY), benchmark["greedy_plan"], np.nan)]
        plans = [r[0] for r in rows]
        for (alt, cost, count), label in zip(rows, COMPARISONS):
            diff = cost - ref
            paired.append(dict(city=c, comparison=label, reference_plan=plan_text(REFERENCE_PLAN),
                               alternative_plan=alt, alternative_selection_count=count, reference_cost=ref,
                               alternative_cost=cost, mean_difference=diff, paired_se=3.0,
                               ci95_lower=diff - 1.96 * 3.0, ci95_upper=diff + 1.96 * 3.0,
                               relative_difference_percent=100 * diff / ref, n_scenarios=10000,
                               same_alternative_as_another_label=plans.count(alt) > 1))
        sizes = EXPECTED_SIZES[c]
        family = len(sizes) - 1
        confidence = 1 - 0.05 / family
        for a, b in zip(sizes, sizes[1:]):
            ka, kb = COUNTS[c][a], COUNTS[c][b]
            d, lo, hi = newcombe_difference(ka, 50, kb, 50, confidence)
            contrasts.append(dict(city=c, N_from=a, N_to=b, k_from=ka, n_from=50, k_to=kb, n_to=50,
                                  difference=d, family_size=family, adjusted_confidence=confidence,
                                  ci_lo_adjusted=lo, ci_hi_adjusted=hi, excludes_zero_adjusted=bool(lo > 0 or hi < 0)))
        counts = [COUNTS[c][n] for n in sizes]
        z, p_one, p_two = cochran_armitage(counts, [50] * len(sizes), np.log(sizes))
        trends.append(dict(city=c, sizes=" ".join(map(str, sizes)), counts=" ".join(map(str, counts)),
                           z=z, p_one_sided_increasing=p_one))
        (folder / f"plans_{c}.json").write_text(json.dumps(dict(
            city_seed=c, reference_plan=REFERENCE_PLAN, screen_rank=4, screen_margin=202.5, screen_min_z=2.36,
            runner_up_gap=29.2, runner_up_se=4.6, reference_cost_on_reference_sample=ref - 16.4,
            mean_demand_plan=MEAN_DEMAND[c], greedy_plan=GREEDY)))
        (folder / f"main_{c}_summary.json").write_text(json.dumps(dict(
            city_seed=c, evaluation_set="final", evaluation_seed=202, n_evaluation_scenarios=10000,
            reference_plan=REFERENCE_PLAN, reference_realized_cost=ref, benchmarks=benchmark)))
    pd.DataFrame(paired).to_csv(folder / "cross_city_paired.csv", index=False)
    pd.DataFrame(contrasts).to_csv(folder / "exploratory_share_contrasts.csv", index=False)
    pd.DataFrame(trends).to_csv(folder / "exploratory_share_trends.csv", index=False)


@pytest.fixture
def results(tmp_path):
    folder = tmp_path / "results"
    folder.mkdir()
    make_results(folder)
    return folder


def edit_csv(folder, name, fn):
    df = pd.read_csv(folder / name)
    out = fn(df)
    (df if out is None else out).to_csv(folder / name, index=False)


def edit_json(folder, name, fn):
    data = json.loads((folder / name).read_text())
    fn(data)
    (folder / name).write_text(json.dumps(data))


def set_full(folder, city, N, **values):
    def change(df):
        for name, value in values.items():
            df.loc[(df["city"] == city) & (df["N"] == N), name] = value
    edit_csv(folder, "cross_city_full.csv", change)


def set_paired(folder, city, comparison, **values):
    def change(df):
        for name, value in values.items():
            df.loc[(df["city"] == city) & (df["comparison"] == comparison), name] = value
    edit_csv(folder, "cross_city_paired.csv", change)


# ------------------------------------------------------------------ happy path

def test_ten_tables_are_generated_from_consistent_inputs(results, tmp_path):
    out = tmp_path / "docs" / "report_tables.md"
    tables = write_report_tables(results, out)
    text = out.read_text(encoding="utf-8")
    assert len(tables) == 10 and text.count("\n## ") == 10
    assert "Total: 11 settings, 550 runs, 550 completed." in text
    assert "| 2024 | 10 | 9/50 | 18% | 10% to 31% |" in text
    assert "5957.4" in text and "5973.8" in text                      # reference-sample and final-set costs
    assert "Cochran-Armitage" in text and "6.78" in text
    assert "+24.0" in text                                            # 2024: 100 to 200 scenarios
    assert text == (write_report_tables(results, out) and out.read_text(encoding="utf-8"))   # deterministic


def test_duplicate_alternative_is_flagged_only_in_2026(results):
    paired = build_tables(results)["8. Paired cost comparisons on the final evaluation set"].splitlines()
    assert sum("†" in l for l in paired if l.startswith("| 2026")) == 2
    assert not any("†" in l for l in paired if l.startswith("| 2024") or l.startswith("| 2025"))


def test_small_and_negative_excess_are_preserved(results):
    def lower_the_realized_cost(df):
        row = (df["city"] == 2025) & (df["N"] == 100)
        ref = REFERENCE_COST[2025]
        new = ref * (1 - 0.001)                                          # 0.1 percent below the reference plan
        gap = df.loc[row, "gap_mean"].iloc[0]
        df.loc[row, ["realized_mean", "realized_mean_lo", "realized_mean_hi"]] = [new, new - 20, new + 20]
        df.loc[row, "promised_mean"] = new - gap
        df.loc[row, ["promised_mean_lo", "promised_mean_hi"]] = [new - gap - 100, new - gap + 100]
        df.loc[row, "rel_excess_mean"] = 100 * (new - ref) / ref
    edit_csv(results, "cross_city_full.csv", lower_the_realized_cost)
    assert "-0.1000" in "\n".join(build_tables(results).values())
    edit_csv(results, "cross_city_full.csv", lambda df: df.__setitem__("rel_excess_median", 0.0043))
    assert "0.0043 (0.1000 to 0.5000)" in "\n".join(build_tables(results).values())


def test_zero_spread_is_valid_but_negative_spread_is_not(results):
    # Exercise zero realized-cost spread and its point interval.
    ref = REFERENCE_COST[2025]
    gap = 30.0
    set_full(results, 2025, 100, realized_sd=0.0, realized_mean=ref,
             realized_mean_lo=ref, realized_mean_hi=ref,
             promised_mean=ref-gap, promised_mean_lo=ref-gap-100,
             promised_mean_hi=ref-gap+100, rel_excess_mean=0.0,
             rel_excess_median=0.0, rel_excess_median_lo=0.0,
             rel_excess_median_hi=0.0, rel_excess_p95=0.0, rel_excess_max=0.0)
    assert len(build_tables(results)) == 10
    set_full(results, 2025, 100, promised_sd=-1.0, promised_sd_times_sqrt_n=-10.0)
    with pytest.raises(ValueError, match="must not be negative"):
        build_tables(results)


def test_selection_counts_at_the_exact_upper_bounds_are_accepted(results):
    # Tests the arithmetic bound only, not joint plan-frequency consistency.
    for city, bound in {2024: 143, 2025: 75, 2026: 44}.items():
        set_paired(results, city, FIRST, alternative_selection_count=bound)
    assert len(build_tables(results)) == 10


def test_duplicate_plans_are_recognised_whatever_their_site_order(results):
    set_paired(results, 2026, MEAN_DEMAND_LABEL, alternative_plan="8-6-4-0")   # same sites as '0-4-6-8'
    paired = build_tables(results)["8. Paired cost comparisons on the final evaluation set"].splitlines()
    assert sum("†" in line for line in paired if line.startswith("| 2026")) == 2


# ------------------------------------------------------------------ malformed inputs are rejected

def drop_first(df):
    return df.iloc[1:]


def duplicate_first(df):
    return pd.concat([df, df.iloc[[0]]])


def fractional_share(df):
    df.loc[0, "p_reference"] = 0.185


def nan_value(df):
    df.loc[0, "promised_mean"] = np.nan


def break_identity(df):
    df.loc[0, "realized_mean"] += 5


def contrast_count(df):
    df.loc[0, "k_from"] += 1


def contrast_level(df):
    df.loc[0, "adjusted_confidence"] = 0.95


def contrast_missing(df):
    return df.iloc[:-1]


def trend_counts(df):
    df.loc[0, "counts"] = "9 14 16 28 41"


def paired_reference(df):
    df.loc[0, "reference_plan"] = "0-2-3-10-9"


def boolean_with_missing(df):
    df["same_alternative_as_another_label"] = df["same_alternative_as_another_label"].astype(object)
    df.loc[0, "same_alternative_as_another_label"] = np.nan


def benchmark_plan(df):
    df.loc[1, "alternative_plan"] = "0-4-5-11"


def count_missing(df):
    df.loc[0, "alternative_selection_count"] = np.nan


def benchmark_with_count(df):
    df.loc[1, "alternative_selection_count"] = 5


def extra_city(df):
    return pd.concat([df, df.iloc[[0]].assign(city=2027)])


@pytest.mark.parametrize("name, fn, message", [
    ("cross_city_full.csv", drop_first, "scenario counts"),
    ("cross_city_full.csv", duplicate_first, "duplicated"),
    ("cross_city_full.csv", fractional_share, "whole number"),
    ("cross_city_full.csv", nan_value, "non-finite"),
    ("cross_city_full.csv", break_identity, "inconsistent"),
    ("exploratory_share_contrasts.csv", contrast_count, "counts differ"),
    ("exploratory_share_contrasts.csv", contrast_level, "Bonferroni"),
    ("exploratory_share_contrasts.csv", contrast_missing, "exactly"),
    ("exploratory_share_trends.csv", trend_counts, "differ from the full"),
    ("cross_city_paired.csv", paired_reference, "reference plan differs"),
    ("cross_city_paired.csv", boolean_with_missing, "True/False"),
    ("cross_city_paired.csv", benchmark_plan, "differs from the plans file"),
    ("cross_city_paired.csv", count_missing, "selection count"),
    ("cross_city_paired.csv", benchmark_with_count, "no selection count"),
    ("cross_city_paired.csv", extra_city, "exactly three comparisons"),
], ids=["missing_setting", "duplicated_setting", "fractional_count", "nan_value", "broken_identity",
        "contrast_counts", "contrast_level", "missing_contrast", "trend_counts", "paired_reference_plan",
        "boolean_with_missing", "benchmark_plan", "selection_count_missing", "benchmark_with_count",
        "unexpected_city"])
def test_malformed_csv_inputs_are_rejected(results, name, fn, message):
    edit_csv(results, name, fn)
    with pytest.raises(ValueError, match=message):
        build_tables(results)


def test_inconsistent_json_inputs_are_rejected(results):
    edit_json(results, "main_2024_summary.json",
              lambda d: d.__setitem__("reference_realized_cost", d["reference_realized_cost"] + 1))
    with pytest.raises(ValueError, match="inconsistent"):
        build_tables(results)


@pytest.mark.parametrize("name, fn, message", [
    ("plans_2025.json", lambda d: d.pop("reference_cost_on_reference_sample"), "missing keys"),
    ("plans_2025.json", lambda d: d.__setitem__("city_seed", 2024), "another city"),
    ("main_2025_summary.json", lambda d: d.__setitem__("reference_plan", [0, 2, 3, 10, 9]), "differs between"),
    ("main_2025_summary.json", lambda d: d.__setitem__("evaluation_seed", 101), "final evaluation set"),
    ("plans_2025.json", lambda d: d.__setitem__("greedy_plan", [3, 7, 7, 11]), "invalid facility plan"),
], ids=["plans_missing_key", "plans_wrong_city", "reference_plan_disagrees", "wrong_evaluation_set",
        "invalid_plan_in_plans_file"])
def test_inconsistent_plan_and_summary_files_are_rejected(results, name, fn, message):
    edit_json(results, name, fn)
    with pytest.raises(ValueError, match=message):
        build_tables(results)


def test_output_must_not_overwrite_results_or_be_a_non_markdown_file(results, tmp_path):
    with pytest.raises(ValueError, match="inside the results folder"):
        write_report_tables(results, results / "report.md")
    with pytest.raises(ValueError, match=r"\.md"):
        write_report_tables(results, tmp_path / "docs" / "tables.csv")
    assert not (results / "report.md").exists()


# ------------------------------------------------------------------ selection counts, plans, duplicates, stability

@pytest.mark.parametrize("city, count", [(2026, 45), (2026, 0), (2024, 144), (2025, 5.5)],
                         ids=["2026_above_44", "2026_zero", "2024_above_143", "2025_fractional"])
def test_selection_counts_must_be_whole_and_within_the_non_reference_selections(results, city, count):
    set_paired(results, city, FIRST, alternative_selection_count=count)
    with pytest.raises(ValueError, match="whole number from 1 to"):
        build_tables(results)


@pytest.mark.parametrize("plan, message", [("0-2-2-10", "invalid facility plan"), ("0-3-12", "invalid facility plan"),
                                           ("0--1-3", "invalid facility index"), ("0-2.7-3", "not an integer"),
                                           ("0-a-3", "invalid facility index")],
                         ids=["repeated_site", "site_out_of_range", "negative_site", "fractional_site", "not_a_number"])
def test_invalid_facility_plans_are_rejected(results, plan, message):
    set_paired(results, 2024, FIRST, alternative_plan=plan)
    with pytest.raises(ValueError, match=message):
        build_tables(results)


def test_the_most_frequent_alternative_must_differ_from_the_reference(results):
    set_paired(results, 2024, FIRST, alternative_plan="11-10-3-2-0")      # same sites, different order
    with pytest.raises(ValueError, match="equals the reference plan"):
        build_tables(results)


def test_identical_plans_must_have_identical_evaluation_results(results):
    def change(df):
        row = (df["city"] == 2026) & (df["comparison"] == FIRST)
        diff = float(df.loc[row, "mean_difference"].iloc[0])
        df.loc[row, "paired_se"] = 4.0                                    # arithmetic stays consistent,
        df.loc[row, ["ci95_lower", "ci95_upper"]] = [diff - 1.96 * 4.0, diff + 1.96 * 4.0]   # but differs from its twin
    edit_csv(results, "cross_city_paired.csv", change)
    with pytest.raises(ValueError, match="identical plans"):
        build_tables(results)


@pytest.mark.parametrize("values, message", [
    (dict(distinct_plans=3), "distinct plans is impossible"),            # 98% chose the reference: at most 2 plans
    (dict(distinct_plans=1), "distinct plans is impossible"),            # but at least 2
    (dict(mean_hamming=1.0), "Hamming distance is impossible"),          # above 12 * 0.02
    (dict(mean_hamming=0.0), "Hamming distance is impossible"),          # below 0.02
    (dict(mean_hamming=0.125), "whole numbers"),                         # 6.25 summed units
], ids=["too_many_plans", "too_few_plans", "hamming_too_large", "hamming_too_small", "hamming_fractional"])
def test_structural_stability_metrics_must_be_possible(results, values, message):
    set_full(results, 2026, 100, **values)
    with pytest.raises(ValueError, match=message):
        build_tables(results)
