import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("mutual_fund.db")

fund_master = pd.read_sql(
    "SELECT * FROM '01_fund_master'",
    conn
)
fund_master["fund_house"].value_counts().plot(
    kind="bar"
)

plt.title("Funds by Fund House")
plt.xlabel("Fund House")
plt.ylabel("Number of Schemes")
plt.show()