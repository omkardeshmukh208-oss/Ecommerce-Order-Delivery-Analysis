import pandas as pd
from pathlib import Path

DATA_DIR = Path("dataset")

for file in sorted(DATA_DIR.glob("*.csv")):
    print("\n" + "=" * 80)
    print("FILE:", file.name)

    df = pd.read_csv(file)

    print("Shape:", df.shape)
    print("\nColumns:")
    print(list(df.columns))

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:", df.duplicated().sum())

    print("\nFirst 3 Rows:")
    print(df.head(3).to_string(index=False))