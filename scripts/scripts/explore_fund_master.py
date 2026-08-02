import pandas as pd

# Load fund master
df = pd.read_csv("data/raw/01_fund_master.csv")

print("=" * 50)
print("Unique Fund Houses")
print("=" * 50)
print(df["fund_house"].unique())

print("\nTotal:", df["fund_house"].nunique())

print("\n" + "=" * 50)
print("Categories")
print("=" * 50)
print(df["category"].unique())

print("\n" + "=" * 50)
print("Sub Categories")
print("=" * 50)
print(df["sub_category"].unique())

print("\n" + "=" * 50)
print("Risk Categories")
print("=" * 50)
print(df["risk_category"].unique())