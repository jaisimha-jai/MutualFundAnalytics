import pandas as pd
from sqlalchemy import create_engine
import os

engine = create_engine("sqlite:///bluestock_mf.db")

folder_path = "data/processed"

files = os.listdir(folder_path)

for file in files:

    if file.endswith(".csv"):

        table_name = file.replace(".csv", "")

        print(f"Loading {file}...")

        df = pd.read_csv(os.path.join(folder_path, file))

        df.to_sql(
            table_name,
            engine,
            if_exists="replace",
            index=False
        )

        print(f"{table_name} loaded successfully.")

print("\nAll datasets loaded into SQLite successfully!")