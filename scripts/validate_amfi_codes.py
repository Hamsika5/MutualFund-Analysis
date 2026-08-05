import pandas as pd

# Load datasets
fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

# Get unique AMFI codes
fund_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

# Find missing codes
missing_codes = fund_codes - nav_codes

print("=" * 50)
print("AMFI CODE VALIDATION")
print("=" * 50)

print(f"Total AMFI codes in fund_master: {len(fund_codes)}")
print(f"Total AMFI codes in nav_history: {len(nav_codes)}")

if len(missing_codes) == 0:
    print("\n✅ All AMFI codes are present in nav_history.")
else:
    print("\n❌ Missing AMFI Codes:")
    print(missing_codes)