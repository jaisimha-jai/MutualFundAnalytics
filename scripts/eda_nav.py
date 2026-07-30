import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("mutual_fund.db")

fund_master = pd.read_sql(
    "SELECT * FROM '01_fund_master'",
    conn
)
nav = pd.read_sql(
    "SELECT * FROM '02_nav_history'",
    conn
)

print(nav.head())
print(nav.columns.tolist())