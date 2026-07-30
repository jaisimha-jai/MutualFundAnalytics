import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("mutual_fund.db")

fund_master = pd.read_sql(
    "SELECT * FROM '01_fund_master'",
    conn
)
fund_master["expense_ratio_pct"].plot(
    kind="hist",
    bins=10
)

plt.title("Expense Ratio Distribution")
plt.xlabel("Expense Ratio (%)")
plt.show()