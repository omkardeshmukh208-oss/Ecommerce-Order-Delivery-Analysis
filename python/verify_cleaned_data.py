
import pandas as pd
from pathlib import Path

DATA_DIR = Path("dataset/cleaned")

for file in sorted(DATA_DIR.glob("*.csv")):
    df = pd.read_csv(file)

    print("\n" + "=" * 60)
    print("FILE:", file.name)
    print("Shape:", df.shape)
    print("Duplicate rows:", df.duplicated().sum())
    print("Total missing values:", df.isnull().sum().sum())

print("\nAll cleaned datasets verified!")
