
import sqlite3
import pandas as pd
import numpy as np

conn = sqlite3.connect("mutual_fund.db")

nav = pd.read_sql(
    "SELECT * FROM '02_nav_history'",
    conn
)

print(nav.head())

print(nav.columns.tolist())

nav["date"] = pd.to_datetime(nav["date"])

nav = nav.sort_values("date")

print("\nDate converted successfully!")

nav["daily_return"] = nav["nav"].pct_change()

print("\nDaily Returns:")
print(nav[["date", "nav", "daily_return"]].head(10))
volatility = nav["daily_return"].std()

print("\nVolatility")
print(volatility)

risk_free_rate = 0.05

sharpe_ratio = (
    nav["daily_return"].mean() - (risk_free_rate / 252)
) / nav["daily_return"].std()

print("\nSharpe Ratio")
print(sharpe_ratio)

nav["cummax"] = nav["nav"].cummax()

nav["drawdown"] = (
    nav["nav"] - nav["cummax"]
) / nav["cummax"]

max_drawdown = nav["drawdown"].min()

print("\nMaximum Drawdown")
print(max_drawdown)

start_nav = nav["nav"].iloc[0]
end_nav = nav["nav"].iloc[-1]

years = (
    nav["date"].iloc[-1] -
    nav["date"].iloc[0]
).days / 365

cagr = (end_nav / start_nav) ** (1 / years) - 1

print("\nCAGR")
print(cagr)

conn.close()