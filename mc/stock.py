import math
import random

S0 = 100
MU = 0.08
SIGMA = 0.20
T = 1.0
S0_B = 50
MU_B = 0.05
SIGMA_B = 0.30


def terminal_price(rng, T=1.0):
    Z = rng.gauss(0, 1)
    drift = (MU - SIGMA ** 2 / 2) * T
    shock = SIGMA * math.sqrt(T) * Z
    S1 = S0 * math.exp(drift + shock)
    return S1


def simulate_prices(n, seed=0, T=1.0):
    rng = random.Random(seed)
    prices = []
    for _ in range(n):
        price = terminal_price(rng, T)
        prices.append(price)
    return prices


def var_cvar(prices, level=0.95):
    losses = [S0 - p for p in prices]
    losses.sort()
    k = int(level * len(losses))
    var = losses[k]
    cvar = sum(losses[k:]) / len(losses[k:])
    return var, cvar


from statistics import NormalDist


def exact_var(level=0.95, T=1.0):
    Z = NormalDist().inv_cdf(1 - level)
    drift = (MU - SIGMA ** 2 / 2) * T
    shock = SIGMA * math.sqrt(T) * Z
    low_price = S0 * math.exp(drift + shock)
    return S0 - low_price


def exact_var_se(n, level=0.95, T=1.0):
    p = 1 - level
    z = NormalDist().inv_cdf(p)
    low_price = S0 - exact_var(level, T)  # S0 minus exact_var(level, T)
    density = NormalDist().pdf(z)
    return math.sqrt(p * (1 - p) / n) * SIGMA * math.sqrt(T) * low_price / density


def exact_cvar(level=0.95, T=1.0):
    p = 1 - level
    z = NormalDist().inv_cdf(p)
    s = SIGMA * math.sqrt(T)  # shock size
    growth = math.exp(MU * T)  # e^(MU * T)
    tail_weight = NormalDist().cdf(z - s)  # cdf of (z - s)
    avg_low_price = S0 * growth * tail_weight / p  # S0 * growth * tail_weight / p
    return S0 - avg_low_price


def gbm_price(s0, mu, sigma, T, z):
    drift = (mu - sigma ** 2 / 2) * T
    shock = sigma * math.sqrt(T) * z
    S1 = s0 * math.exp(drift + shock)
    return S1


def terminal_prices_pair(rng, rho, T=1.0):
    z1 = rng.gauss(0, 1)
    z3 = rng.gauss(0, 1)
    z_a = z1
    z_b = rho * z_a + math.sqrt(1 - (rho ** 2)) * z3
    price_a = gbm_price(S0, MU, SIGMA, T, z_a)
    price_b = gbm_price(S0_B, MU_B, SIGMA_B, T, z_b)
    return price_a, price_b


def simulate_portfolio(n, rho, seed=0, T=1.0, dollars_a=50, dollars_b=50):
    rng = random.Random(seed)
    values = []
    for _ in range(n):
        price_a, price_b = terminal_prices_pair(rng, rho, T)
        value = (dollars_a * price_a) / S0 + (dollars_b * price_b) / S0_B
        values.append(value)
    return values


def var_cvar(prices, level=0.95, start=S0):
    losses = [start - p for p in prices]
    losses.sort()
    k = int(level * len(losses))
    var = losses[k]
    cvar = sum(losses[k:]) / len(losses[k:])
    return var, cvar


def exact_portfolio_var_rho1(level=0.95, T=1.0, dollars_a=50, dollars_b=50):
    z = NormalDist().inv_cdf(1 - level)
    price_a = gbm_price(S0, MU, SIGMA, T, z)
    price_b = gbm_price(S0_B, MU_B, SIGMA_B, T, z)
    value = (dollars_a * price_a) / S0 + (dollars_b * price_b) / S0_B
    return (dollars_a + dollars_b) - value


def exact_portfolio_variance(rho, T=1.0, dollars_a=50, dollars_b=50):
    a = dollars_a * math.exp(MU * T)
    b = dollars_b * math.exp(MU_B * T)
    a_part = a ** 2 * (math.exp(SIGMA ** 2 * T) - 1)
    b_part = b ** 2 * (math.exp(SIGMA_B ** 2 * T) - 1)
    corr_part = 2*a*b*(math.exp(rho*SIGMA*SIGMA_B*T)-1)
    return a_part + b_part + corr_part
