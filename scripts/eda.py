import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("mutual_fund.db")

fund_master = pd.read_sql(
    "SELECT * FROM '01_fund_master'",
    conn
)

fund_master["category"].value_counts().plot(kind="bar")

plt.title("Number of Funds by Category")
plt.xlabel("Category")
plt.ylabel("Count")

plt.show()

conn.close()