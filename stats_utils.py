"""
stats_utils.py
--------------
Small, dependency-light statistics shared by ga4_funnel_analysis.ipynb and
generate_dashboard.py, so both report the same intervals and tests.

- wilson_ci: Wilson score interval for a binomial proportion. Preferred over the
  normal approximation because it stays inside [0, 1] and behaves well for
  small counts and rates near 0 — e.g. a 0.8% purchase rate.
- chi_square: Pearson chi-square test of independence on a groups × outcome
  table of [successes, failures] rows (scipy.stats.chi2_contingency).
- n_per_arm, mde: sample size and minimum detectable effect for a two-arm test
  of two proportions (E13), so each recommendation says how long its test runs.
"""

from math import sqrt

from math import ceil

from scipy.stats import chi2_contingency, norm

Z95 = 1.959963984540054   # two-sided 95%


def wilson_ci(successes: int, n: int, z: float = Z95) -> tuple[float, float]:
    """Wilson score interval for successes / n, returned as percentages."""
    if n <= 0:
        return float("nan"), float("nan")
    p = successes / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (centre - half) * 100, (centre + half) * 100


def diff_ci(k1: int, n1: int, k2: int, n2: int, z: float = Z95) -> tuple[float, float, float]:
    """Difference of two proportions, k1/n1 − k2/n2, with Newcombe's hybrid
    Wilson score interval (method 10, Newcombe 1998) — better behaved than the
    Wald interval for small or extreme rates. Returns (difference, lower,
    upper) in percentage points."""
    if n1 <= 0 or n2 <= 0:
        return float("nan"), float("nan"), float("nan")
    p1, p2 = k1 / n1, k2 / n2
    l1, u1 = (v / 100 for v in wilson_ci(k1, n1, z))
    l2, u2 = (v / 100 for v in wilson_ci(k2, n2, z))
    d = p1 - p2
    lower = d - sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2)
    upper = d + sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
    return d * 100, lower * 100, upper * 100

def chi_square(successes, totals) -> dict:
    """Chi-square test that the success rate is the same in every group.

    successes, totals: per-group counts (same order). Returns chi2, dof, p and
    Cramér's V (effect size: 0 = no association, 1 = perfect), because with
    hundreds of thousands of sessions almost any difference is "significant" —
    the effect size says whether it is big enough to matter.
    """
    table = [[int(s), int(t) - int(s)] for s, t in zip(successes, totals)]
    chi2, p, dof, _ = chi2_contingency(table, correction=False)
    n = sum(int(t) for t in totals)
    cramers_v = sqrt(chi2 / n) if n else float("nan")   # min(rows, cols) - 1 = 1
    return {"chi2": float(chi2), "dof": int(dof), "p": float(p), "cramers_v": float(cramers_v)}


def format_p(p: float) -> str:
    """Readable p-value: exact above 0.001, bounded below it."""
    return f"p = {p:.3f}" if p >= 0.001 else "p < 0.001"


def n_per_arm(p1: float, p2: float, alpha: float = 0.05, power: float = 0.80) -> int:
    """Units per arm for a two-sided test of p1 against p2 (proportions, 0–1),
    equal arms, normal approximation (Fleiss, without continuity correction):
    n = (z_a·√(2·p̄q̄) + z_b·√(p1q1 + p2q2))² / (p2 − p1)²."""
    if not (0 < p1 < 1 and 0 < p2 < 1) or p1 == p2:
        raise ValueError("need two different proportions strictly between 0 and 1")
    za, zb = norm.ppf(1 - alpha / 2), norm.ppf(power)
    pbar = (p1 + p2) / 2
    num = za * sqrt(2 * pbar * (1 - pbar)) + zb * sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    return ceil(num ** 2 / (p2 - p1) ** 2)


def mde(p1: float, n: int, alpha: float = 0.05, power: float = 0.80) -> float:
    """Smallest upward lift (absolute, 0–1) from baseline p1 that n units per
    arm detect — the inverse of n_per_arm, by bisection. nan if even a lift to
    almost 100% needs more than n."""
    if n <= 0 or not 0 < p1 < 1:
        return float("nan")
    hi = 1 - 1e-9
    if n_per_arm(p1, hi, alpha, power) > n:
        return float("nan")
    lo = p1 + 1e-9
    for _ in range(100):
        mid = (lo + hi) / 2
        if n_per_arm(p1, mid, alpha, power) <= n:
            hi = mid
        else:
            lo = mid
    return hi - p1

