"""Wilson intervals and chi-square against values worked out by hand."""
import math

import pytest

from stats_utils import chi_square, format_p, wilson_ci, diff_ci, mde, n_per_arm


def test_wilson_half_proportion():
    # p = 0.5, n = 10: the textbook Wilson 95% interval is 23.66%–76.34%.
    lo, hi = wilson_ci(5, 10)
    assert lo == pytest.approx(23.66, abs=0.01)
    assert hi == pytest.approx(76.34, abs=0.01)


def test_wilson_zero_successes_stays_inside_0_100():
    # Unlike the normal approximation, Wilson gives a usable upper bound at 0/n.
    lo, hi = wilson_ci(0, 10)
    assert lo == pytest.approx(0.0, abs=1e-9)
    assert hi == pytest.approx(27.75, abs=0.01)


def test_wilson_is_symmetric_around_complement():
    lo, hi = wilson_ci(3, 40)
    clo, chi = wilson_ci(37, 40)
    assert lo == pytest.approx(100 - chi)
    assert hi == pytest.approx(100 - clo)


def test_wilson_narrows_with_sample_size():
    small = wilson_ci(8, 1_000)
    large = wilson_ci(800, 100_000)
    assert (large[1] - large[0]) < (small[1] - small[0])


def test_wilson_empty_sample_is_nan():
    assert all(math.isnan(x) for x in wilson_ci(0, 0))


def test_chi_square_two_by_two():
    # 10/100 vs 20/100. By hand: chi2 = 200·(10·80 − 90·20)² / (30·170·100·100) = 3.9216.
    r = chi_square([10, 20], [100, 100])
    assert r["chi2"] == pytest.approx(3.9216, abs=1e-4)
    assert r["dof"] == 1
    assert r["p"] == pytest.approx(0.0477, abs=1e-4)
    assert r["cramers_v"] == pytest.approx(math.sqrt(3.9216 / 200), abs=1e-4)


def test_chi_square_identical_rates_is_not_significant():
    r = chi_square([50, 100, 25], [1_000, 2_000, 500])
    assert r["chi2"] == pytest.approx(0.0, abs=1e-12)
    assert r["p"] == pytest.approx(1.0)
    assert r["dof"] == 2


@pytest.mark.parametrize("p, text", [(0.2587, "p = 0.259"), (0.001, "p = 0.001"), (0.0009, "p < 0.001"), (0.0, "p < 0.001")])
def test_format_p(p, text):
    assert format_p(p) == text


def test_diff_ci_matches_newcombes_worked_example():
    # Newcombe (1998), method 10: 56/70 vs 48/80 → 0.2000 (0.0524, 0.3339)
    d, lo, hi = diff_ci(56, 70, 48, 80)
    assert round(d, 2) == 20.0
    assert round(lo / 100, 4) == 0.0524 and round(hi / 100, 4) == 0.3339


def test_diff_ci_is_symmetric_in_sign():
    d, lo, hi = diff_ci(48, 80, 56, 70)
    assert round(d, 2) == -20.0 and round(lo / 100, 4) == -0.3339 and round(hi / 100, 4) == -0.0524



# ── E13: sample size and minimum detectable effect ───────────────────────────
def test_n_per_arm_matches_the_textbook_value():
    # Fleiss without continuity correction: 10% vs 15%, alpha 0.05 two-sided,
    # 80% power -> 686 per arm.
    assert n_per_arm(0.10, 0.15) == 686


def test_n_per_arm_is_symmetric_and_grows_as_the_gap_shrinks():
    assert n_per_arm(0.10, 0.15) == n_per_arm(0.15, 0.10)
    assert n_per_arm(0.10, 0.12) > n_per_arm(0.10, 0.15)
    assert n_per_arm(0.10, 0.15, power=0.90) > n_per_arm(0.10, 0.15)


def test_n_per_arm_rejects_degenerate_rates():
    for p1, p2 in [(0.1, 0.1), (0.0, 0.1), (0.1, 1.0)]:
        with pytest.raises(ValueError):
            n_per_arm(p1, p2)


def test_mde_inverts_n_per_arm():
    d = mde(0.10, 686)
    assert d == pytest.approx(0.05, abs=2e-4)
    # The detectable lift really is detectable with that n, and a smaller one is not.
    assert n_per_arm(0.10, 0.10 + d) <= 686
    assert n_per_arm(0.10, 0.10 + d * 0.98) > 686


def test_mde_is_nan_when_nothing_is_detectable():
    assert math.isnan(mde(0.10, 0))
    assert math.isnan(mde(0.10, 1))
