import pandas as pd

df = pd.read_csv("data/raw/07_scheme_performance.csv")

return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct"
]

for col in return_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df[
    (df["expense_ratio_pct"] >= 0.1) &
    (df["expense_ratio_pct"] <= 2.5)
]

df = df.drop_duplicates()

df.to_csv(
    "data/processed/07_scheme_performance.csv",
    index=False
)

print("Scheme performance cleaned successfully!")
    

print(df.head())

print(df.dtypes)