"""
Separable facility-location model for studying SAA selection reliability.

The model removes the capacity constraints but retains opening costs,
transportation costs and unmet-demand penalties. Each demand zone is
served by the cheapest open facility or left unserved at the penalty cost.

For an opening plan y and demand vector D,

    cost(y, D) = f'y + sum_j a_j(y) D_j,

where a_j(y) is the minimum of the penalty and the unit service costs
of the open facilities.

The expected cost is f'y + a(y)'m, where m is the mean demand vector.
It does not depend on the spatial correlation when marginal means
are fixed. The SAA objective values for all plans are computed as

    b + A @ mean(D).

The variance of the cost difference between plans y and z is

    (a(y) - a(z))' Cov(D) (a(y) - a(z)).

This allows all opening plans to be evaluated without solving
linear programs.

Four predictors are compared against independent SAA replications:

    pairwise  - Gaussian approximation using the closest unacceptable
                competitor in standardized cost terms.
    oracle    - Joint Gaussian approximation using population moments.
    estimated - Joint Gaussian approximation using sample moments.
    bootstrap - Resampling from the same estimation pool.

Random streams use the tag 990 to separate them from the baseline
experiments. The same random innovations are used across correlation
lengths to allow paired comparisons. Each estimation pool has its
own random stream.

The experiments are exploratory rather than confirmatory.
"""

import argparse
import json
import time
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import kurtosis, norm, skew

from src.city import make_city
from src.demand import DemandModel, make_demand_model

STREAM_TAG = 990
STREAMS = {"validation": 1, "estimation": 2, "oracle": 3, "estimated": 4, "bootstrap": 5}
TOLERANCES = (1e-4, 5e-4, 1e-3, 2.5e-3, 5e-3, 1e-2, 2e-2)      # relative to the optimal cost
SIZES = (10, 20, 50, 100, 200)
CORR_LENGTHS = (None, 0.5, 1.0, 3.0, 5.0, 10.0, 100.0)            # None = independent zones
TIE = 1e-9
PREDICTORS = ("pairwise", "oracle", "estimated", "bootstrap")


def stream(city_seed, n, kind, index=0):
    """A reproducible stream for one purpose. Independent of the correlation length by design."""
    return np.random.default_rng([STREAM_TAG, int(city_seed), int(n), STREAMS[kind], int(index)])


# ------------------------------------------------------------------ the separable control

def all_plans(n_sites):
    """All 2**n_sites opening plans as an (2**n_sites, n_sites) 0/1 array; plan i is the bit pattern of i."""
    return ((np.arange(2 ** n_sites)[:, None] >> np.arange(n_sites)[None, :]) & 1).astype(np.int8)


def separable_rates(city, plans):
    """a[p, j] = cheapest unit cost for zone j under plan p, capped by the penalty."""
    masked = np.where(plans[:, :, None] == 1, city.service_cost[None, :, :], np.inf)
    return np.minimum(masked.min(axis=1), city.penalty)


@dataclass
class SeparableProblem:
    plans: np.ndarray
    rates: np.ndarray        # (P, J)
    fixed: np.ndarray        # (P,) opening cost of each plan
    expected: np.ndarray     # (P,) exact expected total cost
    v_star: float
    excess: np.ndarray       # (P,) expected cost above the optimum
    tie: float               # absolute tolerance defining "optimal"
    optimal: np.ndarray      # (P,) bool
    star: int                # index of the first optimal plan


def build_problem(city, mean_demand=None):
    m = city.mean_demand if mean_demand is None else mean_demand
    plans = all_plans(city.open_cost.size)
    rates = separable_rates(city, plans)
    fixed = plans @ city.open_cost
    expected = fixed + rates @ m
    v_star = float(expected.min())
    tie = TIE * max(1.0, abs(v_star))
    excess = expected - v_star
    optimal = excess <= tie
    return SeparableProblem(plans, rates, fixed, expected, v_star, excess, tie, optimal,
                            int(np.flatnonzero(optimal)[0]))


# ------------------------------------------------------------------ demand moments

def corr_matrix(city, corr_length):
    """Log-demand correlation: identity for None, otherwise the baseline exponential kernel."""
    J = city.zone_xy.shape[0]
    if corr_length is None:
        return np.eye(J)
    d = np.linalg.norm(city.zone_xy[:, None, :] - city.zone_xy[None, :, :], axis=2)
    return np.exp(-d / corr_length)


def build_demand_model(city, corr_length, cv=0.4):
    """The baseline demand model; identity factor for None; an eigen factor if Cholesky fails."""
    if corr_length is not None:
        try:
            model = make_demand_model(city, cv=cv, corr_length=corr_length)
            factor = model.chol / np.linalg.norm(model.chol, axis=1, keepdims=True)
            return replace(model, chol=factor)
        except np.linalg.LinAlgError:
            pass
    sigma2 = np.log(1 + cv ** 2)
    mu = np.log(city.mean_demand) - sigma2 / 2
    R = corr_matrix(city, corr_length)
    factor = psd_factor(R)
    factor = factor / np.linalg.norm(factor, axis=1, keepdims=True)
    return DemandModel(mu=mu, sigma=float(np.sqrt(sigma2)), chol=factor)


def population_moments(model):
    """Exact mean vector and covariance of the lognormal demand vector, for ANY factor.

    With R = chol chol' (its diagonal may differ from 1 by the generator's jitter):
    m_j = exp(mu_j + sigma^2 R_jj / 2),  Cov(D_j, D_k) = m_j m_k (exp(sigma^2 R_jk) - 1).
    """
    R = model.chol @ model.chol.T
    m = np.exp(model.mu + model.sigma ** 2 * np.diag(R) / 2)
    return m, np.outer(m, m) * np.expm1(model.sigma ** 2 * R)


def psd_factor(cov, rel_tol=1e-8):
    """A factor F with F F' = cov. Rounding-level negative eigenvalues are clipped; material ones are an error."""
    w, V = np.linalg.eigh((cov + cov.T) / 2)
    if w.min() < -rel_tol * max(1.0, float(w.max())):
        raise ValueError(f"covariance is materially indefinite (smallest eigenvalue {w.min():.3g})")
    return (V * np.sqrt(np.clip(w, 0.0, None))) @ V.T


def contrast_sd(problem, cov):
    """Standard deviation of cost(y, D) - cost(optimum, D) for every plan y."""
    diff = problem.rates - problem.rates[problem.star]
    return np.sqrt(np.maximum(((diff @ cov) * diff).sum(axis=1), 0.0))


def gap_over_sd(excess, sd):
    """Standardized separation. A positive gap with zero contrast variance cannot be overturned: +inf."""
    return np.divide(excess, sd, out=np.full(np.shape(excess), np.inf), where=np.asarray(sd) > 0)


def contrast_shape(problem, pool, sd, sizes, k=5):
    """Sample skewness and excess kurtosis of the k hardest-to-separate contrasts, from an independent pool."""
    ratio = gap_over_sd(problem.excess, sd)
    ratio[problem.optimal] = np.inf
    out = []
    for y in np.argsort(ratio)[:k]:
        if not np.isfinite(ratio[y]):
            continue
        x = pool @ (problem.rates[y] - problem.rates[problem.star])
        g = float(skew(x))
        out.append({"plan": int(y), "gap": float(problem.excess[y]), "sd": float(sd[y]), "gap_over_sd": float(ratio[y]),
                    "skew": g, "excess_kurtosis": float(kurtosis(x)),
                    "skew_of_mean": {int(N): g / np.sqrt(N) for N in sizes}})
    return out


# ------------------------------------------------------------------ outcomes and predictors

def thresholds(problem, tolerances=TOLERANCES):
    """Absolute excess-cost thresholds by outcome name: PCS (optimal) and PGS at each relative tolerance."""
    out = {"PCS": problem.tie}
    for eps in tolerances:
        out[f"PGS_{eps:g}"] = max(eps * problem.v_star, problem.tie)
    return out


def classify(selected, problem, thr):
    ex = problem.excess[selected]
    return {name: float((ex <= t).mean()) for name, t in thr.items()}


def pairwise_prediction(problem, sd, N, tol_abs):
    """1 - Phi(-sqrt(N) gap / sd) for the closest unacceptable competitor; 1 if none exists."""
    mask = problem.excess > tol_abs
    if not mask.any():
        return 1.0
    z = np.sqrt(N) * gap_over_sd(problem.excess[mask], sd[mask])
    return float(1.0 - norm.cdf(-z).max())


def _batch(N, J, cap):
    return int(max(1, min(cap, 2_000_000 // max(N * J, 1))))


def simulate_saa(problem, model, N, R, rng):
    """Selected plan of R independent SAA problems with N fresh scenarios each."""
    J = model.mu.size
    sel = np.empty(R, dtype=np.int64)
    step = _batch(N, J, 2000)
    for s in range(0, R, step):
        r = min(step, R - s)
        dbar = model.sample(r * N, rng).reshape(r, N, J).mean(axis=1)
        sel[s:s + r] = (problem.fixed + dbar @ problem.rates.T).argmin(axis=1)
    return sel


def simulate_gaussian(problem, mean, factor, N, R, rng):
    """Selected plan when the sample mean of demand is replaced by its Gaussian approximation."""
    J = mean.size
    sel = np.empty(R, dtype=np.int64)
    for s in range(0, R, 2000):
        r = min(2000, R - s)
        dbar = mean + rng.standard_normal((r, J)) @ factor.T / np.sqrt(N)
        sel[s:s + r] = (problem.fixed + dbar @ problem.rates.T).argmin(axis=1)
    return sel


def simulate_bootstrap(problem, pool, N, R, rng):
    """Selected plan when N scenarios are resampled with replacement from an independent pool."""
    M, J = pool.shape
    sel = np.empty(R, dtype=np.int64)
    step = _batch(N, J, 500)
    for s in range(0, R, step):
        r = min(step, R - s)
        dbar = pool[rng.integers(0, M, size=(r, N))].mean(axis=1)
        sel[s:s + r] = (problem.fixed + dbar @ problem.rates.T).argmin(axis=1)
    return sel


# ------------------------------------------------------------------ the pilot

def scaled_city(city_seed, fixed_scale=1.0):
    """The baseline city with opening costs multiplied by fixed_scale (a difficulty knob for the control)."""
    city = make_city(seed=city_seed)
    return replace(city, open_cost=city.open_cost * fixed_scale)


def scan_difficulty(seeds, scales, corr_length=3.0, cv=0.4):
    """How hard is selection? Uses only expected costs and moments, never simulated outcomes."""
    rows = []
    for seed in seeds:
        for scale in scales:
            city = scaled_city(seed, scale)
            problem = build_problem(city)
            _, cov = population_moments(build_demand_model(city, corr_length, cv))
            sd = contrast_sd(problem, cov)
            comp = ~problem.optimal
            ratio = gap_over_sd(problem.excess[comp], sd[comp])
            k = int(np.argmin(ratio))
            rows.append({"city_seed": seed, "fixed_scale": scale,
                         "optimal_sites": " ".join(map(str, np.flatnonzero(problem.plans[problem.star]))),
                         "n_optimal": int(problem.optimal.sum()), "min_gap_over_sd": float(ratio[k]),
                         "gap_at_min_ratio": float(problem.excess[comp][k]),
                         "z_at_N10": float(ratio[k] * np.sqrt(10)), "z_at_N200": float(ratio[k] * np.sqrt(200)),
                         "zero_variance_competitors": int((sd[comp] == 0).sum()),
                         "plans_within_0.5pct": int((problem.excess < 0.005 * problem.v_star).sum())})
    return pd.DataFrame(rows)


def lower_envelope(F, G, lo, hi):
    """Plans on the lower envelope of the lines E_y(s) = s*F_y + G_y over s in [lo, hi].

    Returns (plan, start, end) pieces from left to right. Opening costs scale linearly with s, so
    this is the optimal plan as a function of the opening-cost scale."""
    order = np.lexsort((G, -F))                         # slope descending, then intercept ascending
    keep, last = [], None
    for y in order:
        if last is None or F[y] != last:
            keep.append(int(y))
            last = F[y]
    hull = []
    for y in keep:
        while len(hull) >= 2:
            a, b = hull[-2], hull[-1]
            if (G[y] - G[a]) / (F[a] - F[y]) <= (G[b] - G[a]) / (F[a] - F[b]):
                hull.pop()
            else:
                break
        hull.append(y)
    pieces = []
    for k, y in enumerate(hull):
        start = -np.inf if k == 0 else (G[y] - G[hull[k - 1]]) / (F[hull[k - 1]] - F[y])
        end = np.inf if k == len(hull) - 1 else (G[hull[k + 1]] - G[y]) / (F[y] - F[hull[k + 1]])
        if end > lo and start < hi:
            pieces.append((int(y), float(max(start, lo)), float(min(end, hi))))
    return pieces


def design_scales(city_fn, targets=(0.05, 0.1, 0.3), lo=0.02, hi=5.0, corr_length=3.0, cv=0.4):
    """Opening-cost scales that give a prescribed smallest gap/sd ratio.

    The optimal plan switches at the breakpoints of the lower envelope. Just beside a breakpoint the
    runner-up is the neighbouring plan, with gap = |dF| * |s - s_break| and a contrast sd that does not
    depend on the scale; so s = s_break -+ r*sd/|dF| gives ratio r for that pair. Each candidate is then
    checked against ALL plans (`exact` = no other plan is closer). Uses moments only, never outcomes.

    city_fn(scale) must return the city with its opening costs multiplied by `scale`."""
    base = city_fn(1.0)
    plans = all_plans(base.open_cost.size)
    rates = separable_rates(base, plans)
    F, G = plans @ base.open_cost, rates @ base.mean_demand
    _, cov = population_moments(build_demand_model(base, corr_length, cv))
    pieces = lower_envelope(F, G, lo, hi)
    rows = []
    for (y1, _, _), (y2, _, _) in zip(pieces[:-1], pieces[1:]):
        dF = F[y1] - F[y2]
        d = rates[y1] - rates[y2]
        pair_sd = float(np.sqrt(max(d @ cov @ d, 0.0)))
        if pair_sd == 0:
            continue
        s_break = (G[y2] - G[y1]) / dF
        for r in targets:
            for side, s in (("left", s_break - r * pair_sd / dF), ("right", s_break + r * pair_sd / dF)):
                if not lo <= s <= hi:
                    continue
                problem = build_problem(city_fn(s))
                sd = contrast_sd(problem, cov)
                comp = ~problem.optimal
                ratio = float(gap_over_sd(problem.excess[comp], sd[comp]).min())
                rows.append({"breakpoint_scale": float(s_break), "target_ratio": r, "scale": float(s), "side": side,
                             "achieved_min_ratio": ratio, "exact": bool(abs(ratio - r) <= 1e-6 * max(1.0, r)),
                             "n_optimal": int(problem.optimal.sum()),
                             "optimal_sites": " ".join(map(str, np.flatnonzero(problem.plans[problem.star])))})
    return pd.DataFrame(rows)


def run_pilot(city_seed=2024, corr_lengths=CORR_LENGTHS, sizes=SIZES, tolerances=TOLERANCES,
              r_val=5000, r_pred=20000, r_boot=5000, m_est=5000, cv=0.4, fixed_scale=1.0, n_pools=1):
    city = scaled_city(city_seed, fixed_scale)
    problem = build_problem(city)
    thr = thresholds(problem, tolerances)
    timings = {"validation": 0.0, "oracle": 0.0, "estimated": 0.0, "bootstrap": 0.0, "pairwise": 0.0}
    rows, diag = [], []
    for cl in corr_lengths:
        model = build_demand_model(city, cl, cv)
        m, cov = population_moments(model)
        factor = psd_factor(cov)
        sd = contrast_sd(problem, cov)
        pools = [model.sample(m_est, stream(city_seed, 0, "estimation", p)) for p in range(n_pools)]
        moments = [(pool.mean(axis=0), psd_factor(np.cov(pool, rowvar=False))) for pool in pools]
        eig = np.linalg.eigvalsh(model.chol @ model.chol.T)
        comp = ~problem.optimal
        ratio = gap_over_sd(problem.excess[comp], sd[comp])
        diag.append({"corr_length": cl, "min_eig": float(eig.min()), "max_eig": float(eig.max()),
                     "total_demand_sd": float(np.sqrt(np.ones(cov.shape[0]) @ cov @ np.ones(cov.shape[0]))),
                     "closest_gap": float(problem.excess[comp].min()), "min_gap_over_sd": float(ratio.min()),
                     "zero_variance_competitors": int((sd[comp] == 0).sum()),
                     "contrast_shape": contrast_shape(problem, pools[0], sd, sizes)})
        for N in sizes:
            t = time.perf_counter()
            emp = classify(simulate_saa(problem, model, N, r_val, stream(city_seed, N, "validation")), problem, thr)
            timings["validation"] += time.perf_counter() - t
            t = time.perf_counter()
            orc = classify(simulate_gaussian(problem, m, factor, N, r_pred, stream(city_seed, N, "oracle")), problem, thr)
            timings["oracle"] += time.perf_counter() - t
            t = time.perf_counter()
            pair = {name: pairwise_prediction(problem, sd, N, tol) for name, tol in thr.items()}
            timings["pairwise"] += time.perf_counter() - t
            for p, (pool, (mean_hat, factor_hat)) in enumerate(zip(pools, moments)):
                t = time.perf_counter()
                est = classify(simulate_gaussian(problem, mean_hat, factor_hat, N, r_pred,
                                                 stream(city_seed, N, "estimated", p)), problem, thr)
                timings["estimated"] += time.perf_counter() - t
                t = time.perf_counter()
                boo = classify(simulate_bootstrap(problem, pool, N, r_boot, stream(city_seed, N, "bootstrap", p)), problem, thr)
                timings["bootstrap"] += time.perf_counter() - t
                for name in thr:
                    e = emp[name]
                    se = lambda q, R: float(np.sqrt(e * (1 - e) / r_val + (q * (1 - q) / R if R else 0.0)))
                    rows.append({"corr_length": np.nan if cl is None else cl, "N": N, "pool": p, "outcome": name,
                                 "B": r_val, "R_oracle": r_pred, "R_estimated": r_pred, "R_bootstrap": r_boot,
                                 "empirical": e, "pairwise": pair[name], "oracle": orc[name], "estimated": est[name],
                                 "bootstrap": boo[name], "se_pairwise": se(pair[name], 0), "se_oracle": se(orc[name], r_pred),
                                 "se_estimated": se(est[name], r_pred), "se_bootstrap": se(boo[name], r_boot)})
    info = {"city_seed": city_seed, "fixed_scale": fixed_scale, "v_star": problem.v_star,
            "optimal_plans": np.flatnonzero(problem.optimal).tolist(),
            "optimal_sites": np.flatnonzero(problem.plans[problem.star]).tolist(), "thresholds_abs": thr,
            "settings": {"r_val": r_val, "r_pred": r_pred, "r_boot": r_boot, "m_est": m_est, "cv": cv, "n_pools": n_pools,
                         "sizes": list(sizes), "corr_lengths": [None if c is None else float(c) for c in corr_lengths]},
            "timings_seconds": timings, "correlation_diagnostics": diag}
    return pd.DataFrame(rows), info


# ------------------------------------------------------------------ scoring

def score_predictors(cells, reference=0.5, by=None):
    """MAE, RMSE, debiased RMSE, bias, Brier and Brier skill. `reference` is a constant forecast or a predictor name.

    The debiased MSE subtracts the binomial noise of the validation shares and of simulated predictors."""
    groups = [(None, cells)] if by is None else list(cells.groupby(by, dropna=False))
    out = []
    for key, g in groups:
        e, B = g["empirical"].to_numpy(), g["B"].to_numpy()
        noise_val = e * (1 - e) / np.maximum(B - 1, 1)
        brier = {name: float(np.mean((g[name].to_numpy() - e) ** 2 + e * (1 - e))) for name in PREDICTORS}
        bs_ref = brier[reference] if isinstance(reference, str) else float(np.mean((reference - e) ** 2 + e * (1 - e)))
        for name in PREDICTORS:
            p = g[name].to_numpy()
            err = p - e
            noise = noise_val.copy()
            if f"R_{name}" in g:
                R = g[f"R_{name}"].to_numpy()
                noise = noise + p * (1 - p) / np.maximum(R - 1, 1)
            out.append({"group": key, "predictor": name, "cells": len(g), "MAE": float(np.abs(err).mean()),
                        "RMSE": float(np.sqrt((err ** 2).mean())),
                        "RMSE_debiased": float(np.sqrt(max((err ** 2 - noise).mean(), 0.0))),
                        "bias": float(err.mean()), "Brier": brier[name], "Brier_skill": 1 - brier[name] / bs_ref if bs_ref > 0 else np.nan})
    return pd.DataFrame(out)


def pool_summary(cells, reference=0.5):
    """Scores by pool; validation and oracle draws are shared across pools."""
    per_pool = score_predictors(cells, reference=reference, by="pool")
    metrics = ["MAE", "RMSE", "RMSE_debiased", "bias", "Brier_skill"]
    return per_pool.groupby("predictor")[metrics].agg(["mean", "std"]).reindex(PREDICTORS)


def wilson_interval(p, n, z=1.96):
    """Pointwise Wilson score interval for a binomial proportion."""
    den = 1 + z**2 / n
    centre = (p + z**2 / (2*n)) / den
    half = z * np.sqrt(p*(1-p)/n + z**2/(4*n**2)) / den
    return np.maximum(0, centre-half), np.minimum(1, centre+half)


def adequacy_table(cells, accept=0.03, z=1.96, by=None):
    """Pointwise Newcombe intervals for independent simulated proportions.

    Estimated and bootstrap intervals are conditional on the estimation pool.
    The deterministic pairwise forecast uses validation uncertainty only.
    """
    groups = [(None, cells)] if by is None else list(cells.groupby(by, dropna=False))
    out = []
    for key, g in groups:
        e = g["empirical"].to_numpy()
        el, eu = wilson_interval(e, g["B"].to_numpy(), z)
        for name in PREDICTORS:
            p = g[name].to_numpy()
            diff = p - e
            if name == "pairwise":
                lo, hi = p - eu, p - el
            else:
                pl, pu = wilson_interval(p, g[f"R_{name}"].to_numpy(), z)
                lo = diff - np.hypot(p-pl, eu-e)
                hi = diff + np.hypot(pu-p, e-el)
            out.append({"group": key, "predictor": name, "cells": len(g), "accept": accept,
                        "share_point_within": float((np.abs(diff) <= accept).mean()),
                        "share_interval_within": float(((lo >= -accept) & (hi <= accept)).mean())})
    return pd.DataFrame(out)


def table_text(df):
    """A table as comma-separated text with full precision. Printed this way, adjacent columns cannot run
    together when the output is copied from a terminal (a space-aligned table can)."""
    return df.to_csv(index=False, float_format="%.17g")


def write_outputs(prefix, cells, info, overwrite=False, accept=0.03):
    prefix = Path(prefix)
    targets = [Path(f"{prefix}_{s}") for s in ("cells.csv", "scores.csv", "scores_by_outcome.csv", "pool_summary.csv",
                                                "adequacy.csv", "info.json", "scores_vs_pairwise.csv")]
    existing = [str(t) for t in targets if t.exists()]
    if existing and not overwrite:
        raise FileExistsError(f"refusing to overwrite {existing}; use a new prefix or overwrite=True")
    prefix.parent.mkdir(parents=True, exist_ok=True)
    cells.to_csv(targets[0], index=False)
    score_predictors(cells).to_csv(targets[1], index=False)
    score_predictors(cells, by="outcome").to_csv(targets[2], index=False)
    pool_summary(cells).to_csv(targets[3])
    adequacy_table(cells, accept=accept).to_csv(targets[4], index=False)
    metadata = {**info, "accept": accept, "adequacy_interval": "pointwise Wilson/Newcombe"}
    targets[5].write_text(json.dumps(metadata, indent=2, default=float) + "\n")
    score_predictors(cells, reference="pairwise").to_csv(targets[6], index=False)
    return targets


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--city", type=int, default=2024)
    ap.add_argument("--corr-lengths", default="none,0.5,1,3,5,10,100")
    ap.add_argument("--sizes", default="10,20,50,100,200")
    ap.add_argument("--r-val", type=int, default=5000)
    ap.add_argument("--r-pred", type=int, default=20000)
    ap.add_argument("--r-boot", type=int, default=5000)
    ap.add_argument("--m-est", type=int, default=5000)
    ap.add_argument("--n-pools", type=int, default=1)
    ap.add_argument("--accept", type=float, default=0.03, help="accepted absolute prediction error, fixed in advance")
    ap.add_argument("--fixed-scale", type=float, default=1.0, help="multiplier on opening costs (difficulty knob)")
    ap.add_argument("--scan", action="store_true", help="print difficulty diagnostics and exit (no simulation)")
    ap.add_argument("--scan-seeds", default="2024,2025,2026")
    ap.add_argument("--scan-scales", default="0.1,0.25,0.5,1,2")
    ap.add_argument("--design", action="store_true", help="find opening-cost scales with prescribed difficulty and exit")
    ap.add_argument("--design-targets", default="0.05,0.1,0.3", help="target smallest gap/sd ratios")
    ap.add_argument("--design-top", type=int, default=3, help="candidates shown per seed and target")
    ap.add_argument("--out-prefix", default="results/pilot_separable")
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--quick", action="store_true", help="small settings for a smoke run")
    a = ap.parse_args()
    if a.design:
        targets = [float(t) for t in a.design_targets.split(",")]
        for seed in [int(t) for t in a.scan_seeds.split(",")]:
            table = design_scales(lambda sc, seed=seed: scaled_city(seed, sc), targets=targets)
            table = table[table["exact"]] if len(table) else table
            print(f"city {seed}: {len(table)} exact candidates")
            for r, g in table.groupby("target_ratio"):
                g = g.assign(distance_from_baseline=np.abs(np.log(g["scale"]))).sort_values("distance_from_baseline")
                print(table_text(g.head(a.design_top).drop(columns="distance_from_baseline")))
        return
    if a.scan:
        seeds = [int(t) for t in a.scan_seeds.split(",")]
        scales = [float(t) for t in a.scan_scales.split(",")]
        print(table_text(scan_difficulty(seeds, scales)))
        return
    cls = [None if t.strip().lower() in ("none", "independent") else float(t) for t in a.corr_lengths.split(",")]
    sizes = [int(t) for t in a.sizes.split(",")]
    kw = dict(r_val=a.r_val, r_pred=a.r_pred, r_boot=a.r_boot, m_est=a.m_est, n_pools=a.n_pools)
    if a.quick:
        cls, sizes, kw = cls[:2], sizes[:2], dict(r_val=300, r_pred=2000, r_boot=500, m_est=1000, n_pools=2)
    prefix = Path(a.out_prefix)
    if not a.overwrite and any(Path(f"{prefix}_{s}").exists() for s in ("cells.csv", "info.json")):
        raise SystemExit(f"outputs with prefix {prefix} already exist; choose another --out-prefix or pass --overwrite")
    t0 = time.perf_counter()
    cells, info = run_pilot(a.city, cls, sizes, fixed_scale=a.fixed_scale, **kw)
    info["total_seconds"] = time.perf_counter() - t0
    write_outputs(prefix, cells, info, overwrite=a.overwrite, accept=a.accept)
    pd.set_option("display.width", 220)
    print(json.dumps({k: info[k] for k in ("v_star", "optimal_sites", "timings_seconds", "total_seconds")}, indent=2))
    print(table_text(pd.DataFrame(info["correlation_diagnostics"]).drop(columns="contrast_shape")))
    print(table_text(score_predictors(cells)))
    print(table_text(adequacy_table(cells, accept=a.accept)))


if __name__ == "__main__":
    main()
