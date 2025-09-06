import pandas as pd

def buy_and_hold(prices, weights):
    """
    Buy & hold portfolio NAV.
    """
    returns = prices.pct_change().dropna()
    port_ret = (returns @ weights).to_frame("Portfolio")
    nav = (1 + port_ret).cumprod()
    return nav

def equal_weight_rebalance(prices):
    """
    Quarterly equal weight rebalance NAV.
    """
    n_assets = prices.shape[1]
    weights = pd.DataFrame(1/n_assets, index=prices.index, columns=prices.columns)

    nav = pd.Series(index=prices.index)
    nav.iloc[0] = 1

    for i in range(1, len(prices)):
        daily_ret = (prices.iloc[i] / prices.iloc[i-1] - 1)
        nav.iloc[i] = nav.iloc[i-1] * (1 + (daily_ret * weights.iloc[i-1]).sum())
        # Quarterly rebalance
        if i % 63 == 0:  # ~63 trading days per quarter
            weights.iloc[i] = 1/n_assets

    return nav.to_frame("Portfolio")