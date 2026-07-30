import pandas as pd

# Read both datasets
fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

# Get unique AMFI codes
master_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

# Find missing codes
missing_codes = master_codes - nav_codes

print("=" * 60)
print("AMFI CODE VALIDATION")
print("=" * 60)

print("Total AMFI Codes in Fund Master :", len(master_codes))
print("Total AMFI Codes in NAV History :", len(nav_codes))
print("Missing AMFI Codes :", len(missing_codes))

if len(missing_codes) == 0:
    print("\n All AMFI Codes are valid.")
else:
    print("\nMissing AMFI Codes:")
    print(missing_codes)