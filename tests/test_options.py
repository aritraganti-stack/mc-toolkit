from mc.core import estimate_mean
from mc.options import discounted_call_payoff, black_scholes_call, S0, K, R, SIGMA, T


def test_call_price_matches_black_scholes():
    est = estimate_mean(discounted_call_payoff, n=200_000, seed=42)
    exact = black_scholes_call(S0, K, R, SIGMA, T)
    assert abs(est.value - exact) <= 4*est.se