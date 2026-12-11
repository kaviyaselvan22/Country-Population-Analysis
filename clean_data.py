import pandas as pd
import numpy as np

df = pd.read_csv(
    "output/country_population_raw.csv"
)

print("Original dataset:")
print(df.head())

print("\nColumn names:")
print(df.columns.tolist())

df.columns = [
    "Country",
    "Population",
    "World_Percentage",
    "Estimate_Date",
    "Population_Source",
    "Notes"
]

print(df.columns.tolist())

df["Country"] = (
    df["Country"]
    .str.replace(r"\[\w+\]", "", regex=True)
    .str.strip()
)

df["Population"] = (
    df["Population"]
    .str.replace(",", "", regex=False)
)

df["World_Percentage"] = (
    df["World_Percentage"]
    .str.replace("%", "", regex=False)
)

print(df.head(10))

df["Population"] = pd.to_numeric(
    df["Population"],
    errors="coerce"
)

df["World_Percentage"] = pd.to_numeric(
    df["World_Percentage"],
    errors="coerce"
)

print(df.dtypes)

df = df[
    df["Country"].str.lower() != "world"
].copy()

df = df.dropna(
    subset=["Country", "Population"]
)

df = df.drop_duplicates(
    subset=["Country"]
)

df = df.reset_index(drop=True)

print("Cleaned records:", len(df))

df = df.sort_values(
    by="Population",
    ascending=False
)

df["Rank"] = np.arange(1, len(df) + 1)

print(df.head(10))

df.to_csv(
    "output/country_population_cleaned.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Cleaned CSV saved successfully!")

