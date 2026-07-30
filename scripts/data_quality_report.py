import pandas as pd

fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

print("=" * 70)
print("DATA QUALITY REPORT")
print("=" * 70)

print("\nFund Master Dataset")
print("------------------------")
print("Rows :", fund_master.shape[0])
print("Columns :", fund_master.shape[1])
print("Missing Values :", fund_master.isnull().sum().sum())
print("Duplicate Rows :", fund_master.duplicated().sum())

print("\nNAV History Dataset")
print("------------------------")
print("Rows :", nav_history.shape[0])
print("Columns :", nav_history.shape[1])
print("Missing Values :", nav_history.isnull().sum().sum())
print("Duplicate Rows :", nav_history.duplicated().sum())

print("\nOverall Status")
print("------------------------")

if fund_master.isnull().sum().sum() == 0 and nav_history.isnull().sum().sum() == 0:
    print("No Missing Values")
else:
    print("Missing Values Found")

if fund_master.duplicated().sum() == 0 and nav_history.duplicated().sum() == 0:
    print("No Duplicate Rows")
else:
    print("Duplicate Rows Found")