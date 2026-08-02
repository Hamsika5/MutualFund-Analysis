import requests
import pandas as pd
import os

# Create output folder if it doesn't exist
os.makedirs("data/raw/live_nav", exist_ok=True)

# Scheme codes
schemes = {
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

for name, code in schemes.items():

    url = f"https://api.mfapi.in/mf/{code}"

    print(f"\nFetching {name}...")

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        print("Scheme:", data["meta"]["scheme_name"])

        nav_df = pd.DataFrame(data["data"])

        filename = f"data/raw/live_nav/{name}.csv"

        nav_df.to_csv(filename, index=False)

        print(f"Saved to {filename}")

    else:
        print("Failed to fetch data.")