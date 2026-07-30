import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("mutual_fund.db")

fund_master = pd.read_sql(
    "SELECT * FROM '01_fund_master'",
    conn
)
benchmark = pd.read_sql(
    "SELECT * FROM '10_benchmark_indices'",
    conn
)

print(benchmark.head())
print(benchmark.columns.tolist())