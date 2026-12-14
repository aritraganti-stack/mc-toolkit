"""
Core Monte Carlo engine.

The idea in one line: if you can't (or don't want to) compute P(A) exactly,
run the random experiment n times and use the fraction of times A happened.

Why this works:
    Let X_i = 1 if trial i succeeds, 0 otherwise. Each X_i ~ Bernoulli(p).
    The estimate is p_hat = (X_1 + ... + X_n) / n.
    E[p_hat] = p                      (unbiased)
    Var(p_hat) = p(1-p)/n             (independent trials)
    By the CLT, p_hat is approximately Normal(p, p(1-p)/n) for large n.

So the standard error is sqrt(p_hat(1-p_hat)/n), and a 95% confidence
interval is p_hat +/- 1.96 * SE. Notice the error shrinks like 1/sqrt(n):
to get 10x more accuracy you need 100x more trials. That fact is the whole
story of Week 2.
"""

import math
import random
from dataclasses import dataclass
from typing import Callable


@dataclass
class Estimate:
    value: float      # the Monte Carlo estimate
    se: float         # standard error of the estimate
    n: int            # number of trials

    @property
    def ci95(self):
        return (self.value - 1.96 * self.se, self.value + 1.96 * self.se)

    def contains(self, exact: float) -> bool:
        lo, hi = self.ci95
        return lo <= exact <= hi


def estimate_probability(trial: Callable[[random.Random], bool],
                         n: int = 100_000,
                         seed: int = 0) -> Estimate:
    """
    `trial` runs ONE random experiment and returns True if the event happened.
    It receives its own random number generator `rng` so results are
    reproducible: same seed -> same answer every time.
    """
    rng = random.Random(seed)
    successes = 0
    for _ in range(n):
        if trial(rng):
            successes += 1
    p_hat = successes / n
    se = math.sqrt(p_hat * (1 - p_hat) / n)
    return Estimate(p_hat, se, n)


def estimate_mean(trial: Callable[[random.Random], float],
                  n: int = 100_000,
                  seed: int = 0) -> Estimate:
    """
    Same idea for expected values: `trial` returns a number (e.g. how many
    rolls it took to see a 6) and we average them.
    SE = sample standard deviation / sqrt(n).
    """
    rng = random.Random(seed)
    total = 0.0
    total_sq = 0.0
    for _ in range(n):
        x = trial(rng)
        total += x
        total_sq += x * x
    mean = total / n
    var = (total_sq - n * mean * mean) / (n - 1)   # sample variance
    se = math.sqrt(max(var, 0.0) / n)
    return Estimate(mean, se, n)
