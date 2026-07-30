import requests
import pandas as pd

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    print("Scheme Name:")
    print(data["meta"]["scheme_name"])

    print("\nFirst 5 NAV Records:")
    print(data["data"][:5])

    df = pd.DataFrame(data["data"])

    df.to_csv("data/raw/live_nav_125497.csv", index=False)

    print("\nLive NAV saved successfully!")
else:
    print("Error:", response.status_code)