import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("mutual_fund.db")

fund_master = pd.read_sql(
    "SELECT * FROM '01_fund_master'",
    conn
)
fund_master["risk_category"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Risk Category Distribution")
plt.show()