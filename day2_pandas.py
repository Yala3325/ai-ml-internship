import pandas as pd

df = pd.read_csv("data/sample_dataset.csv")

print("First 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())

print("\nStatistical summary:")
print(df.describe())

print("\nSpecies count:")
print(df["species"].value_counts())

print("\nAverage measurements by species:")
print(df.groupby("species").mean())