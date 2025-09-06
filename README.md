# Monte Carlo Portfolio Risk Dashboard

A **Python & Streamlit** app that allows users to simulate and analyze portfolio risk using real market data. The dashboard calculates key portfolio metrics, visualizes historical and simulated returns, and provides Monte Carlo simulations for Value-at-Risk (VaR) estimation.

## Features

- Fetches live or historical stock prices using the **Yahoo Finance API**.
- Computes **daily returns**, **cumulative returns**, **Sharpe ratio**, and **max drawdown**.
- Performs **Monte Carlo simulations** to project portfolio performance and estimate **95% Value-at-Risk (VaR)**.
- Interactive **Streamlit dashboard**:
  - Enter tickers and weights in the sidebar
  - Visualize historical prices and cumulative returns
  - Plot Monte Carlo simulated portfolio paths
- Modular Python code using **pandas, numpy, matplotlib, and yfinance**.

## Getting Started

### Prerequisites

- Python 3.9+  
- Virtual environment (recommended)  
- Required Python packages:

```bash
pip install -r requirements.txt