import requests
import pandas as pd
import os

schemes = {
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_Large_Cap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

os.makedirs("data/raw/nav_api", exist_ok=True)

for name, code in schemes.items():

    print(f"Downloading {name}...")

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        df = pd.DataFrame(data["data"])

        df.to_csv(f"data/raw/nav_api/{name}.csv", index=False)

        print(f"{name} Saved")

    else:

        print(f"{name} Failed")