# Monte Carlo Toolkit

This Monte Carlo toolkit simulates stock prices, risk (VaR and CVaR), portfolios and option prices. Every simulated result is checked against an exact answer, either worked out by hand or from a closed-form formula, within a stated tolerance.
## Run

    python3 -m pip install pytest
    python3 -m pytest -v

All tests should pass. Each one compares a simulated result to an exact answer.

## How it works

- `mc/core.py`: the engine. It estimates a probability or a mean from `n` independent trials and reports a standard error and a 95% confidence interval. Runs are seeded, so results are reproducible.
- `mc/dice.py`: warm-up problems. Each has a trial function and an exact answer derived by hand (including expected rolls until two 6s in a row, which is 42).
- `mc/stock.py`: geometric Brownian motion (GBM) prices, VaR and CVaR, a two-stock correlated portfolio, and the exact formulas used to check them.
- `mc/options.py`: Monte Carlo pricing of a European call, and the Black-Scholes formula it is checked against.
- `tests/`: a simulation passes when it is within a stated tolerance of the exact answer.

## What was validated

| Quantity | Checked against | Tolerance |
|---|---|---|
| Dice probabilities and expected values | Exact answers derived by hand | 4 standard errors |
| Stock mean price (T = 1.0 and 0.5) | S0 * e^(mu*T) | 4 standard errors |
| VaR 95% (T = 1.0 and 0.5) | Exact lognormal quantile | 4 x formula standard error |
| CVaR 95% | Closed-form tail average | 4 x measured seed-to-seed std dev |
| Portfolio mean (correlation 0, 0.6, 1) | Sum of exact means | 4 standard errors |
| Portfolio VaR (correlation 1 only) | Exact (portfolio is monotone in one shared shock) | 4 x measured std dev |
| Portfolio variance (correlation 0, 0.6, 1) | Exact lognormal covariance formula | 4 x measured std dev |
| European call price | Black-Scholes | 4 standard errors |

Portfolio VaR and CVaR for correlations below 1 have no closed form, so they are simulation-only and not validated.

## Results

Stock (S0 = 100, mu = 8%, sigma = 20%, 1 year): exact 95% VaR is 23.58 and the simulation gives about 23.7 at 200,000 paths.

Two-stock portfolio ($50 in each), simulated 95% VaR: 21.6 at correlation 0, 27.8 at 0.6, 31.1 at 1.0. Lower correlation cuts the risk by about 30%.

European call (S0 = K = 100, r = 5%, sigma = 20%, 1 year): Black-Scholes 10.4506; simulation 10.487 +/- 0.033 (200,000 paths).

## What was tested / pitfalls 

- First error was in the dice problems in the Markov Chain problem about expected number of rolls until 2 6s. I knew it was a markov chain style question, but I set up the equations wrong with E2 = 1 instead of 0 and that gave me 43. After fixing it I was able to manually work out the expected rolls as 42 and the code provided an answer within 4 standard errors over 200,000 trials.
- In the stock formula S(T) = S0 * exp(drift + shock), T multiplied only part of the drift. The test passed when T = 1.0 because there was no change to the total drift value but with T = 0.5, I could see that my T value was not impacting the total drift. 
- The black_scholes_call used global variables instead of its own inputs. It gave the right price for the default strike, but for a strike of 110 it returned 9.58 instead of 6.04. Testing with non-default inputs caught it.
## Limitations

 - GBM assumes constant volatility and normally distributed returns (no fat tails or jumps)
 - Options are European only since American options can be exercised anytime before maturity and requires a different method 
 - Portfolio VaR at correlation below 1 has no exact check
 - The confidence intervals assume independent trials