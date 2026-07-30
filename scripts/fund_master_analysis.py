import pandas as pd

df = pd.read_csv("data/raw/01_fund_master.csv")

print("="*70)
print("DATASET SHAPE")
print("="*70)
print(df.shape)

print("\n")

print("="*70)
print("UNIQUE FUND HOUSES")
print("="*70)
print(df["fund_house"].unique())

print("\nTotal Fund Houses:", df["fund_house"].nunique())

print("\n")

print("="*70)
print("UNIQUE CATEGORIES")
print("="*70)
print(df["category"].unique())

print("\n")

print("="*70)
print("UNIQUE SUB CATEGORIES")
print("="*70)
print(df["sub_category"].unique())

print("\n")

print("="*70)
print("RISK CATEGORIES")
print("="*70)
print(df["risk_category"].unique())

print("\n")

print("="*70)
print("TOP 10 FUND MANAGERS")
print("="*70)
print(df["fund_manager"].value_counts().head(10))