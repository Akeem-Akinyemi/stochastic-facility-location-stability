"""Tests for the separable-control development pilot."""

from dataclasses import replace
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest
from scipy.stats import norm

from src.city import make_city
from src.demand import DemandModel
from src.pilot_separable import (PREDICTORS, adequacy_table, all_plans, build_demand_model, build_problem, classify,
                                 contrast_shape, contrast_sd, gap_over_sd, pairwise_prediction, pool_summary,
                                 population_moments, psd_factor, run_pilot, scaled_city, scan_difficulty,
                                 score_predictors, separable_rates, simulate_bootstrap, simulate_gaussian,
                                 simulate_saa, stream, thresholds, write_outputs)


def small_city(seed=5):
    return make_city(n_sites=4, n_zones=6, seed=seed)


def toy_city():
    """A fully specified 4-site, 6-zone city with a unique optimum and moderate separation (gap/sd about 0.2)."""
    base = make_city(n_sites=4, n_zones=6, seed=5)
    zone_xy = np.array([[0, 0], [1, 0], [2, 0], [3, 0], [4, 0], [5, 0]], float)
    service = np.array([[1, 2, 6, 9, 9, 9], [6, 1, 2, 6, 9, 9], [9, 6, 1, 2, 6, 9], [9, 9, 6, 1, 2, 6]], float)
    return replace(base, zone_xy=zone_xy, mean_demand=np.full(6, 10.0), service_cost=service,
                   open_cost=np.array([120.0, 130.0, 140.0, 150.0]), penalty=40.0)


# ------------------------------------------------------------------ the control and its moments

def test_all_plans_enumerates_every_opening_pattern():
    plans = all_plans(4)
    assert plans.shape == (16, 4) and len({tuple(r) for r in plans}) == 16
    assert plans[0].tolist() == [0, 0, 0, 0] and plans[15].tolist() == [1, 1, 1, 1] and plans[5].tolist() == [1, 0, 1, 0]


def test_rates_match_a_direct_loop():
    city = small_city()
    plans = all_plans(4)
    rates = separable_rates(city, plans)
    for p, plan in enumerate(plans):
        for j in range(city.mean_demand.size):
            open_costs = [city.service_cost[i, j] for i in range(4) if plan[i]]
            assert rates[p, j] == pytest.approx(min([city.penalty] + open_costs))
    assert np.allclose(rates[0], city.penalty)


def test_expected_cost_formula_matches_simulation():
    city = small_city()
    problem = build_problem(city)
    model = build_demand_model(city, 3.0)
    d = model.sample(400_000, np.random.default_rng(1))
    cost = problem.fixed + d @ problem.rates.T
    se = cost.std(axis=0) / np.sqrt(len(d))
    assert np.all(np.abs(cost.mean(axis=0) - problem.expected) < 5 * se + 1e-9)


def test_population_covariance_matches_simulation():
    city = small_city()
    model = build_demand_model(city, 3.0)
    m, cov = population_moments(model)
    d = model.sample(600_000, np.random.default_rng(2))
    assert np.allclose(d.mean(axis=0), m, rtol=0.01)
    emp = np.cov(d, rowvar=False)
    assert np.allclose(np.diag(emp), np.diag(cov), rtol=0.05)
    scale = np.sqrt(np.outer(np.diag(cov), np.diag(cov)))
    assert np.abs(emp - cov).max() / scale.max() < 0.03


def test_moments_follow_the_general_lognormal_formula_for_a_non_unit_factor():
    city = small_city()
    base = build_demand_model(city, 3.0)
    scaled = DemandModel(mu=base.mu, sigma=base.sigma, chol=base.chol * 1.3)          # diagonal of R is 1.69
    m, cov = population_moments(scaled)
    R = scaled.chol @ scaled.chol.T
    assert np.allclose(m, np.exp(base.mu + base.sigma ** 2 * 1.69 / 2), rtol=1e-6)
    assert np.allclose(cov, np.outer(m, m) * np.expm1(base.sigma ** 2 * R))
    d = scaled.sample(800_000, np.random.default_rng(3))
    assert np.allclose(d.mean(axis=0), m, rtol=0.01)


def test_marginals_are_identical_across_correlation_lengths():
    city = small_city()
    ref_m, ref_cov = population_moments(build_demand_model(city, None))
    for cl in (0.5, 3.0, 100.0, 1e6):
        m, cov = population_moments(build_demand_model(city, cl))
        assert np.allclose(m, city.mean_demand, rtol=1e-12, atol=1e-12) and np.allclose(m, ref_m, rtol=1e-12, atol=1e-12)
        assert np.allclose(np.diag(cov), np.diag(ref_cov), rtol=1e-12, atol=1e-12)


def test_independent_zones_have_diagonal_covariance_with_the_right_cv():
    city = small_city()
    m, cov = population_moments(build_demand_model(city, None))
    assert np.allclose(cov - np.diag(np.diag(cov)), 0.0)
    assert np.allclose(np.diag(cov), (0.4 * m) ** 2, rtol=1e-9)


def test_very_long_correlation_length_still_builds_a_valid_model():
    model = build_demand_model(small_city(), 1e6)
    assert np.linalg.eigvalsh(model.chol @ model.chol.T).min() > -1e-6
    assert np.isfinite(model.sample(10, np.random.default_rng(3))).all()


def test_psd_factor_reproduces_a_covariance_clips_rounding_noise_and_rejects_indefinite_input():
    rng = np.random.default_rng(4)
    a = rng.normal(size=(6, 3))
    cov = a @ a.T
    assert np.allclose(psd_factor(cov) @ psd_factor(cov).T, cov, atol=1e-9)
    assert np.isfinite(psd_factor(cov - 1e-12 * np.eye(6))).all()                       # rounding level: accepted
    indefinite = np.diag([1.0, 1.0, -0.5])
    with pytest.raises(ValueError, match="indefinite"):
        psd_factor(indefinite)


def test_the_analytical_optimum_does_not_depend_on_the_correlation_length():
    city = toy_city()
    stars = []
    for cl in (None, 0.5, 3.0, 100.0):
        m, _ = population_moments(build_demand_model(city, cl))
        problem = build_problem(city, m)
        stars.append(problem.star)
    assert len(set(stars)) == 1


def test_contrast_sd_matches_simulation():
    city = small_city()
    problem = build_problem(city)
    model = build_demand_model(city, 3.0)
    _, cov = population_moments(model)
    sd = contrast_sd(problem, cov)
    d = model.sample(400_000, np.random.default_rng(5))
    diff = d @ (problem.rates - problem.rates[problem.star]).T
    for p in (0, 3, 7, 12):
        assert sd[p] == pytest.approx(diff[:, p].std(), rel=0.03)
    assert sd[problem.star] == pytest.approx(0.0, abs=1e-9)


# ------------------------------------------------------------------ zero-variance competitors

def test_a_positive_gap_with_zero_contrast_variance_is_infinitely_separated():
    ratio = gap_over_sd(np.array([100.0, 8.0, 3.0]), np.array([0.0, 4.0, 1.5]))
    assert np.isinf(ratio[0]) and ratio[1] == pytest.approx(2.0) and ratio[2] == pytest.approx(2.0)


def test_scan_does_not_flag_a_dominated_extra_site_as_the_hardest_competitor():
    city = toy_city()
    # make site 3 useless: it is never the cheapest for any zone, so opening it only adds cost
    city = replace(city, service_cost=np.vstack([city.service_cost[:3], np.full(6, 39.0)]))
    problem = build_problem(city)
    _, cov = population_moments(build_demand_model(city, 3.0))
    sd = contrast_sd(problem, cov)
    comp = ~problem.optimal
    assert (sd[comp] == 0).any()                                                          # such competitors exist
    assert gap_over_sd(problem.excess[comp], sd[comp]).min() > 0


def test_contrast_shape_reports_skewness_and_scaling_with_n():
    city = toy_city()
    problem = build_problem(city)
    model = build_demand_model(city, 3.0)
    _, cov = population_moments(model)
    shape = contrast_shape(problem, model.sample(5000, np.random.default_rng(6)), contrast_sd(problem, cov), (10, 100), k=3)
    assert 1 <= len(shape) <= 3
    assert shape[0]["skew_of_mean"][10] == pytest.approx(shape[0]["skew"] / np.sqrt(10))


# ------------------------------------------------------------------ predictors

def test_pairwise_prediction_properties():
    fake = SimpleNamespace(excess=np.array([0.0, 5.0, 20.0]), optimal=np.array([True, False, False]))
    sd = np.array([0.0, 50.0, 100.0])
    values = [pairwise_prediction(fake, sd, N, 1e-9) for N in (1, 10, 100, 1000)]
    assert all(0 <= v <= 1 for v in values) and values == sorted(values)
    assert pairwise_prediction(fake, sd, 10, 1e6) == 1.0
    assert pairwise_prediction(fake, np.zeros(3), 10, 1e-9) == 1.0
    one = SimpleNamespace(excess=np.array([0.0, 5.0]), optimal=None)
    assert pairwise_prediction(one, np.array([0.0, 50.0]), 25, 1e-9) == pytest.approx(norm.cdf(0.5))


def test_zero_noise_gaussian_selects_the_optimum():
    city = small_city()
    problem = build_problem(city)
    m, _ = population_moments(build_demand_model(city, 3.0))
    sel = simulate_gaussian(problem, m, np.zeros((6, 6)), 10, 50, np.random.default_rng(6))
    assert np.all(problem.optimal[sel])


def test_selection_improves_with_sample_size_in_a_fixed_seed_sanity_check():
    city = toy_city()
    problem = build_problem(city)
    model = build_demand_model(city, 3.0)
    small = simulate_saa(problem, model, 5, 400, np.random.default_rng(7))
    large = simulate_saa(problem, model, 400, 400, np.random.default_rng(8))
    assert problem.excess[large].mean() <= problem.excess[small].mean()
    assert problem.optimal[large].mean() >= problem.optimal[small].mean()


@pytest.mark.parametrize("N", [60, 200])
def test_gaussian_and_bootstrap_agree_with_fresh_saa(N):
    city = toy_city()
    problem = build_problem(city)
    thr = thresholds(problem, (0.01,))
    model = build_demand_model(city, 3.0)
    m, cov = population_moments(model)
    emp = classify(simulate_saa(problem, model, N, 3000, np.random.default_rng(9)), problem, thr)
    orc = classify(simulate_gaussian(problem, m, psd_factor(cov), N, 10000, np.random.default_rng(10)), problem, thr)
    pool = model.sample(20000, np.random.default_rng(11))
    boo = classify(simulate_bootstrap(problem, pool, N, 3000, np.random.default_rng(12)), problem, thr)
    for name in thr:
        assert abs(emp[name] - orc[name]) < 0.05
        assert abs(emp[name] - boo[name]) < 0.05


# ------------------------------------------------------------------ scoring and adequacy

def _cells(truth, B=100, seed=13, R=20000):
    rng = np.random.default_rng(seed)
    emp = rng.binomial(B, truth) / B
    cells = pd.DataFrame({"B": B, "empirical": emp, "pool": 0, "outcome": "PCS", "R_oracle": R, "R_estimated": R,
                          "R_bootstrap": R})
    for name in PREDICTORS:
        cells[name] = truth
    for name in PREDICTORS:
        cells[f"se_{name}"] = np.sqrt(emp * (1 - emp) / B)
    return cells


def test_scoring_matches_direct_formulas_and_removes_binomial_noise():
    truth = np.random.default_rng(14).uniform(0.05, 0.95, 600)
    cells = _cells(truth)
    s = score_predictors(cells).set_index("predictor").loc["oracle"]
    emp = cells["empirical"].to_numpy()
    assert s["Brier"] == pytest.approx(np.mean((truth - emp) ** 2 + emp * (1 - emp)))
    assert s["RMSE"] > 0.03 and s["RMSE_debiased"] < 0.5 * s["RMSE"]
    constant = score_predictors(cells.assign(oracle=0.5)).set_index("predictor").loc["oracle"]
    assert constant["Brier_skill"] == pytest.approx(0.0, abs=1e-12)
    vs_pair = score_predictors(cells, reference="pairwise").set_index("predictor")
    assert vs_pair.loc["pairwise", "Brier_skill"] == pytest.approx(0.0, abs=1e-12)


def test_adequacy_requires_the_interval_not_just_the_point_to_fit_the_margin():
    truth = np.full(400, 0.5)
    cells = _cells(truth, B=100)                                   # noisy validation: SE about 0.05
    tab = adequacy_table(cells, accept=0.03).set_index("predictor")
    assert tab.loc["oracle", "share_interval_within"] == 0.0         # noise alone makes the interval wider than the margin
    precise = _cells(truth, B=200000)
    tab2 = adequacy_table(precise, accept=0.03).set_index("predictor")
    assert tab2.loc["oracle", "share_interval_within"] > 0.99        # enough precision and an exact predictor pass


def test_pool_summary_reports_variability_across_pools():
    a = _cells(np.random.default_rng(15).uniform(0.1, 0.9, 200), seed=16)
    b = a.copy(); b["pool"] = 1; b["bootstrap"] = (b["bootstrap"] + 0.05).clip(0, 1)
    summary = pool_summary(pd.concat([a, b], ignore_index=True))
    assert summary.loc["bootstrap", ("MAE", "std")] > 0 and summary.loc["oracle", ("MAE", "std")] == pytest.approx(0, abs=1e-12)


# ------------------------------------------------------------------ the pilot as a whole

KW = dict(sizes=(10,), tolerances=(0.01,), r_val=100, r_pred=500, r_boot=200, m_est=500, fixed_scale=0.25)


def test_run_pilot_smoke_and_reproducibility():
    cells, info = run_pilot(2024, corr_lengths=(None, 3.0), n_pools=2, **KW)
    again, _ = run_pilot(2024, corr_lengths=(None, 3.0), n_pools=2, **KW)
    pd.testing.assert_frame_equal(cells, again)
    assert len(cells) == 2 * 1 * 2 * 2 and set(PREDICTORS) <= set(cells.columns)       # lengths x sizes x outcomes x pools
    assert cells[["empirical", *PREDICTORS]].apply(lambda c: c.between(0, 1)).all().all()
    assert info["optimal_sites"] and len(info["correlation_diagnostics"]) == 2


def test_results_for_a_setting_do_not_depend_on_its_position_in_the_grid():
    first, _ = run_pilot(2024, corr_lengths=(None, 3.0), n_pools=1, **KW)
    second, _ = run_pilot(2024, corr_lengths=(3.0, None), n_pools=1, **KW)
    a = first[first["corr_length"] == 3.0].reset_index(drop=True)
    b = second[second["corr_length"] == 3.0].reset_index(drop=True)
    pd.testing.assert_frame_equal(a, b)


def test_streams_do_not_depend_on_the_correlation_length_and_the_pilot_reports_the_true_optimum():
    cells, info = run_pilot(2024, corr_lengths=(None, 3.0), n_pools=1, **KW)
    expected = build_problem(scaled_city(2024, 0.25))
    assert info["optimal_sites"] == np.flatnonzero(expected.plans[expected.star]).tolist()
    assert not np.allclose(stream(1, 10, "validation").standard_normal(3), stream(1, 10, "oracle").standard_normal(3))
    assert np.allclose(stream(1, 10, "validation").standard_normal(3), stream(1, 10, "validation").standard_normal(3))
    assert set(cells["corr_length"].dropna()) == {3.0} and cells["corr_length"].isna().sum() == len(cells) / 2


def test_outputs_are_not_silently_overwritten(tmp_path):
    cells, info = run_pilot(2024, corr_lengths=(None,), n_pools=2, **KW)
    prefix = tmp_path / "out" / "pilot"
    written = write_outputs(prefix, cells, info)
    assert all(p.exists() for p in written)
    with pytest.raises(FileExistsError):
        write_outputs(prefix, cells, info)
    write_outputs(prefix, cells, info, overwrite=True)


def test_scan_reports_one_row_per_setting_and_counts_zero_variance_competitors():
    scan = scan_difficulty([2024], [0.25, 1.0])
    assert len(scan) == 2 and (scan["min_gap_over_sd"] > 0).all() and (scan["n_optimal"] >= 1).all()
    assert "zero_variance_competitors" in scan.columns


def test_adequacy_at_boundary_retains_sampling_uncertainty():
    cells = _cells(np.ones(1), B=10, R=10)
    tab = adequacy_table(cells, accept=0.03)
    assert (tab["share_interval_within"] == 0).all()
    cells = _cells(np.ones(1), B=5000, R=20000)
    assert (adequacy_table(cells, accept=0.03)["share_interval_within"] == 1).all()


# ------------------------------------------------------------------ difficulty design

def _toy_at(scale):
    return replace(toy_city(), open_cost=toy_city().open_cost * scale)


def test_lower_envelope_matches_a_brute_force_minimum():
    from src.pilot_separable import lower_envelope
    rng = np.random.default_rng(21)
    F = rng.uniform(0, 10, 60)
    G = rng.uniform(0, 50, 60)
    pieces = lower_envelope(F, G, 0.1, 5.0)
    for s in np.linspace(0.1, 5.0, 400):
        brute = (s * F + G).min()
        plan = [p for p, a, b in pieces if a - 1e-12 <= s <= b + 1e-12][0]
        assert s * F[plan] + G[plan] == pytest.approx(brute, abs=1e-9)
    assert all(a < b for _, a, b in pieces) and pieces[0][1] == pytest.approx(0.1) and pieces[-1][2] == pytest.approx(5.0)


def test_design_scales_hits_the_requested_difficulty_exactly():
    from src.pilot_separable import design_scales
    table = design_scales(_toy_at, targets=(0.05, 0.3), lo=0.05, hi=5.0)
    exact = table[table["exact"]]
    assert len(exact) > 0 and set(exact["target_ratio"]) <= {0.05, 0.3}
    for _, row in exact.iterrows():
        problem = build_problem(_toy_at(row["scale"]))
        _, cov = population_moments(build_demand_model(_toy_at(row["scale"]), 3.0))
        comp = ~problem.optimal
        assert gap_over_sd(problem.excess[comp], contrast_sd(problem, cov)[comp]).min() == pytest.approx(row["target_ratio"], rel=1e-6)
    assert (table["achieved_min_ratio"] <= table["target_ratio"] + 1e-9).all()      # no candidate is easier than asked


def test_scan_reports_the_effective_separation_at_small_and_large_samples():
    scan = scan_difficulty([2024], [0.25])
    assert scan.loc[0, "z_at_N10"] == pytest.approx(scan.loc[0, "min_gap_over_sd"] * np.sqrt(10))
    assert scan.loc[0, "z_at_N200"] == pytest.approx(scan.loc[0, "min_gap_over_sd"] * np.sqrt(200))


def test_printed_tables_are_comma_separated_with_full_precision():
    import io
    from src.pilot_separable import table_text
    scan = scan_difficulty([2024], [0.25, 0.5])
    text = table_text(scan)
    back = pd.read_csv(io.StringIO(text), float_precision="round_trip")
    assert list(back.columns) == list(scan.columns)
    assert len(back) == len(scan)

    np.testing.assert_array_equal(
        back["min_gap_over_sd"].to_numpy(),
        scan["min_gap_over_sd"].to_numpy()
)