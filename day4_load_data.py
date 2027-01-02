import pandas as pd
from sklearn.datasets import load_iris
from pathlib import Path

# Load Iris dataset
iris = load_iris(as_frame=True)

df = iris.data.copy()

df["species"] = iris.target.map(
    dict(enumerate(iris.target_names))
)

# Save dataset
Path("data").mkdir(exist_ok=True)
df.to_csv("data/sample_dataset.csv", index=False)

# Load CSV using Pandas
data = pd.read_csv("data/sample_dataset.csv")

print("IRIS DATASET LOADED SUCCESSFULLY")

print("\nNumber of rows:", data.shape[0])
print("Number of columns:", data.shape[1])

print("\nData types:")
print(data.dtypes)

print("\nFirst 5 rows:")
print(data.head().to_string(index=False))

print("\nMissing values:")
print(data.isnull().sum())

print("\nDataset saved successfully.")