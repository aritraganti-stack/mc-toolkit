import math
from mc.stock import gbm_price
from statistics import NormalDist


S0 = 100  # starting stock price
K = 100  # strike
R = 0.05  # risk-free interest rate
SIGMA = 0.20  # volatility
T = 1.0  # time to expiry in years


def discounted_call_payoff(rng):
    z = rng.gauss(0, 1)
    s_T = gbm_price(S0, R, SIGMA, T, z)
    payoff = max(s_T - K, 0)
    return payoff * math.exp(-R * T)


def black_scholes_call(s0, k, r, sigma, T):
    d1 = (math.log(s0/k)+(r+(sigma**2)/2)*T)/(sigma*math.sqrt(T))
    d2 = d1 - sigma*math.sqrt(T)
    return s0*NormalDist().cdf(d1) - k*math.exp(-r*T)*NormalDist().cdf(d2)
