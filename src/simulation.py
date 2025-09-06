import numpy as np

def monte_carlo_sim(port_ret, n_sims=10000, horizon=252):
    """
    Monte Carlo simulation using Geometric Brownian Motion.
    horizon = number of trading days (default 252 = 1 year)
    """
    mu = port_ret.mean().values[0] * 252
    sigma = port_ret.std().values[0] * np.sqrt(252)

    sims = np.zeros((horizon, n_sims))
    sims[0] = 1  # starting NAV = 1

    for t in range(1, horizon):
        z = np.random.standard_normal(n_sims)
        sims[t] = sims[t-1] * np.exp((mu - 0.5*sigma**2)/252 + sigma*np.sqrt(1/252)*z)

    return sims