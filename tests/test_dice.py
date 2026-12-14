"""
Checks every simulation against its exact answer.

Pass rule: the exact answer must lie within 4 standard errors of the estimate.
(4 SE, not 1.96, so a correct solution essentially never fails by bad luck:
a 4-sigma miss happens about 6 times in 100,000.)
Unfinished problems are skipped, not failed.
"""

import pytest

from mc.core import estimate_probability, estimate_mean
from mc.dice import PROBLEMS


@pytest.mark.parametrize("name,kind,trial,exact", PROBLEMS, ids=[p[0] for p in PROBLEMS])
def test_matches_exact(name, kind, trial, exact):
    if exact is None:
        pytest.skip("exact answer not filled in yet")
    estimator = estimate_probability if kind == "prob" else estimate_mean
    try:
        est = estimator(trial, n=200_000, seed=42)
    except NotImplementedError:
        pytest.skip("trial not implemented yet")
    assert abs(est.value - float(exact)) <= 4 * est.se, (
        f"{name}: simulated {est.value:.5f} +/- {est.se:.5f}, exact {float(exact):.5f}"
    )
