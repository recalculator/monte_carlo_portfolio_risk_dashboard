import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt

# =============================
# Load Data
# =============================
@st.cache_data
def get_data(tickers, start="2018-01-01", end="2025-01-01"):
    """Download clean Adjusted Close prices for the given tickers."""
    data = yf.download(
        tickers, start=start, end=end, progress=False, auto_adjust=False
    )["Adj Close"]

    # Ensure DataFrame
    if isinstance(data, pd.Series):
        data = data.to_frame()

    return data.dropna()


# =============================
# Streamlit App
# =============================
st.title("📊 Monte Carlo Portfolio Risk Dashboard")

tickers_input = st.sidebar.text_input("Enter tickers (comma-separated)", "AAPL, MSFT, GOOG")
tickers = [t.strip().upper() for t in tickers_input.split(",") if t.strip()]

weights_input = st.sidebar.text_input("Enter weights (comma-separated)", "0.33, 0.33, 0.34")
try:
    weights = [float(w) for w in weights_input.split(",")]
except ValueError:
    st.sidebar.error("❌ Please enter valid numeric weights (e.g. 0.5, 0.5)")
    st.stop()

if len(weights) != len(tickers):
    st.sidebar.error("❌ Number of weights must equal number of tickers.")
    st.stop()

if abs(sum(weights) - 1.0) > 1e-6:
    st.sidebar.error("❌ Weights must sum to 1.")
    st.stop()

prices = get_data(tickers)

if prices.empty:
    st.error("⚠️ No price data found for the tickers provided.")
    st.stop()

st.write("### Price Data (first 5 rows)")
st.dataframe(prices.head())

# =============================
# Portfolio Returns
# =============================
returns = prices.pct_change().dropna()
portfolio_returns = returns @ np.array(weights)
cumulative_returns = (1 + portfolio_returns).cumprod()

st.write("### Portfolio Cumulative Returns")
st.line_chart(cumulative_returns)

# =============================
# Metrics
# =============================
sharpe_ratio = np.sqrt(252) * portfolio_returns.mean() / portfolio_returns.std()
max_drawdown = ((cumulative_returns.cummax() - cumulative_returns) / cumulative_returns.cummax()).max()

st.metric("Sharpe Ratio", f"{sharpe_ratio:.2f}")
st.metric("Max Drawdown", f"{max_drawdown:.2%}")

# =============================
# Monte Carlo Simulation
# =============================
st.write("### Monte Carlo Simulation")
n_simulations = 500
n_days = 252

mu = portfolio_returns.mean()
sigma = portfolio_returns.std()

simulations = []
for _ in range(n_simulations):
    sim_returns = np.random.normal(mu, sigma, n_days)
    sim_cumulative = (1 + sim_returns).cumprod()
    simulations.append(sim_cumulative)

simulations = np.array(simulations)

# Plot simulations
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(simulations.T, color="blue", alpha=0.05)
ax.set_title("Monte Carlo Simulations of Portfolio Value")
ax.set_xlabel("Days")
ax.set_ylabel("Portfolio Value")
st.pyplot(fig)

# VaR (95%)
ending_values = simulations[:, -1]
var_95 = np.percentile(ending_values, 5)
st.metric("95% Value-at-Risk (1yr)", f"{var_95:.2f}")