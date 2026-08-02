import os
import pandas as pd

# Folder containing CSV files
DATA_FOLDER = "data/raw"

# Find all CSV files
csv_files = [file for file in os.listdir(DATA_FOLDER) if file.endswith(".csv")]

print("=" * 60)
print("CSV FILES FOUND")
print("=" * 60)

# Read each CSV
for file in csv_files:

    file_path = os.path.join(DATA_FOLDER, file)

    print("\n" + "=" * 60)
    print(f"FILE NAME: {file}")
    print("=" * 60)

    df = pd.read_csv(file_path)

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())