import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("mutual_fund.db")

fund_master = pd.read_sql(
    "SELECT * FROM '01_fund_master'",
    conn
)
aum = pd.read_sql(
    "SELECT * FROM '03_aum_by_fund_house'",
    conn
)

print(aum.head())
print(aum.columns.tolist())