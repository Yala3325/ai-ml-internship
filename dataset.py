from pathlib import Path
import pandas as pd
from sklearn.datasets import load_iris

CSV = Path("data/sample_dataset.csv")


def load_data():
    if not CSV.exists():
        iris = load_iris(as_frame=True)
        data = iris.data.copy()
        data["species"] = iris.target.map(dict(enumerate(iris.target_names)))
        CSV.parent.mkdir(exist_ok=True)
        data.to_csv(CSV, index=False)
    frame = pd.read_csv(CSV)
    if frame.isna().any().any() or frame.shape != (150, 5):
        raise ValueError("Expected 150 complete rows with five columns")
    print(f"{len(frame)} rows, {len(frame.columns)} columns")
    print(frame.dtypes)
    print(frame.head().to_string(index=False))
    print(frame.species.value_counts())
    return frame


if __name__ == "__main__":
    load_data()
