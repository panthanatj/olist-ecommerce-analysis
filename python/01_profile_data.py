import pandas as pd
from pathlib import Path

raw_dir = Path("data/raw")

for file in sorted(raw_dir.glob("*.csv")):
    df = pd.read_csv(file)
    print("=" * 60)
    print(file.name, "| rows:", len(df), "| columns:", len(df.columns))
    print("Exact duplicate rows:", df.duplicated().sum())
    print("Data types:")
    print(df.dtypes.to_string())
    missing = df.isna().sum()
    missing = missing[missing > 0]
    if len(missing) > 0:
        print("Missing values:")
        print(missing.to_string())