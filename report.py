"""Print a results table: exact vs simulated, with 95% CI. Run: python report.py"""

from mc.core import estimate_probability, estimate_mean
from mc.dice import PROBLEMS

N = 200_000

print(f"{'Problem':32} {'Exact':>9} {'Estimate':>9} {'95% CI':>21}  OK?")
print("-" * 80)
for name, kind, trial, exact in PROBLEMS:
    estimator = estimate_probability if kind == "prob" else estimate_mean
    try:
        est = estimator(trial, n=N, seed=42)
    except NotImplementedError:
        print(f"{name:32} {'TODO':>9}")
        continue
    lo, hi = est.ci95
    ex = "?" if exact is None else f"{float(exact):.5f}"
    ok = "" if exact is None else ("yes" if est.contains(float(exact)) else "NO")
    print(f"{name:32} {ex:>9} {est.value:9.5f} [{lo:.5f}, {hi:.5f}]  {ok}")
