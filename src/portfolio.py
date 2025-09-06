import pandas as pd
import numpy as np

def portfolio_returns(prices, weights):
    """
    Compute portfolio returns, NAV, and daily returns.
    """
    if prices.empty:
        return None, None, None

    returns = prices.pct_change().dropna()
    
    # Check shape match
    if len(weights) != returns.shape[1]:
        raise ValueError(f"Number of weights ({len(weights)}) does not match number of tickers ({returns.shape[1]})")
    
    port_ret = (returns @ weights).to_frame("Portfolio")
    nav = (1 + port_ret).cumprod()
    return returns, port_ret, nav

def sharpe_ratio(port_ret, risk_free=0.0):
    """
    Annualized Sharpe Ratio.
    """
    if port_ret is None or port_ret.empty:
        return None
    mean = port_ret.mean() * 252
    vol = port_ret.std() * np.sqrt(252)
    return (mean - risk_free) / vol

def max_drawdown(nav):
    """
    Maximum drawdown of portfolio NAV.
    """
    if nav is None or nav.empty:
        return None
    roll_max = nav.cummax()
    drawdown = (nav - roll_max) / roll_max
    return drawdown.min()