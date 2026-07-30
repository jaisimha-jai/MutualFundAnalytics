import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("mutual_fund.db")

fund_master = pd.read_sql(
    "SELECT * FROM '01_fund_master'",
    conn
)
sip = pd.read_sql(
    "SELECT * FROM '04_monthly_sip_inflows'",
    conn
)

print(sip.head())
print(sip.columns.tolist())