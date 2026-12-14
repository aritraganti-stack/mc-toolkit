import math
import pytest
import statistics
from mc.core import estimate_mean
from mc.stock import (
    terminal_price, simulate_prices, var_cvar,
    exact_var, exact_var_se, S0, MU, exact_cvar, terminal_prices_pair,
    S0_B, MU_B, simulate_portfolio, exact_portfolio_var_rho1, exact_portfolio_variance
)


@pytest.mark.parametrize("T", [1.0, 0.5])
def test_mean_matches_exact(T):
    trial = lambda rng: terminal_price(rng, T=T)
    est = estimate_mean(trial, n=200_000, seed=42)
    exact = S0 * math.exp(MU * T)
    assert abs(est.value - exact) <= 4 * est.se


@pytest.mark.parametrize("T", [1.0, 0.5])
def test_var_matches_exact(T):
    n = 200_000
    prices = simulate_prices(n, seed=42, T=T)
    var, cvar = var_cvar(prices)
    exact = exact_var(T=T)
    tolerance = 4 * exact_var_se(n, T=T)
    assert abs(var - exact) <= tolerance


def test_cvar_matches_exact():
    n = 200_000
    prices = simulate_prices(n, seed=42, T=1.0)
    var, cvar = var_cvar(prices)
    exact = exact_cvar(T=1.0)
    tolerance = 4 * 0.08  # 4x the std dev of simulated CVaR across 10 seeds (n=200,000, T=1.0)
    assert abs(cvar - exact) <= tolerance


@pytest.mark.parametrize("rho", [0.0, 0.6, 1.0])
def test_portfolio_mean_matches_exact(rho):
    def trial(rng):
        price_a, price_b = terminal_prices_pair(rng, rho)
        return 50 * price_a / S0 + 50 * price_b / S0_B

    est = estimate_mean(trial, n=200_000, seed=42)
    exact = 50 * math.exp(MU * 1.0) + 50 * math.exp(MU_B * 1.0)
    assert abs(est.value - exact) <= 4 * est.se


def test_portfolio_var_rho1_matches_exact():
    values = simulate_portfolio(200_000, 1.0, seed=42)
    var, cvar = var_cvar(values)
    exact = exact_portfolio_var_rho1()
    tolerance = 4 * 0.08  # 4x the std dev of simulated portfolio VaR across 10 seeds (rho=1.0, n=200,000, T=1.0)
    assert abs(var - exact) <= tolerance


@pytest.mark.parametrize("rho", [0.0, 0.6, 1.0])
def test_portfolio_variance_matches_exact(rho):
    values = simulate_portfolio(200_000, rho, seed=42)
    simulated = statistics.variance(values)
    exact = exact_portfolio_variance(rho)
    tolerance = 4 * 2.2  # 4x the largest seed-to-seed std dev I measured (n=200,000, T=1.0)
    assert abs(simulated - exact) <= tolerance

