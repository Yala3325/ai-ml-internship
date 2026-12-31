import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from dataset import CSV, load_data
from tracking import log_run


def main(offline):
    data = load_data()
    params = dict(model="LogisticRegression", C=1.0, seed=42, test_size=0.2, max_iter=500)
    train, test = train_test_split(data, stratify=data.species,
                                   random_state=params["seed"], test_size=params["test_size"])
    model = make_pipeline(StandardScaler(), LogisticRegression(
        C=params["C"], max_iter=params["max_iter"], random_state=params["seed"]))
    model.fit(train.drop(columns="species"), train.species)
    pred = model.predict(test.drop(columns="species"))
    scores = dict(accuracy=accuracy_score(test.species, pred),
                  macro_f1=f1_score(test.species, pred, average="macro"))
    print(params, scores)
    out = Path("results")
    out.mkdir(exist_ok=True)
    metrics = out / "week1_results.csv"
    predictions = out / "predictions.csv"
    plot = out / "petals.png"
    pd.DataFrame([{**params, **scores}]).to_csv(metrics, index=False)
    test.assign(predicted=pred).to_csv(predictions, index_label="row_id")
    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    sns.scatterplot(data=data, x="petal length (cm)", y="petal width (cm)",
                    hue="species", style="species", s=72, alpha=.82,
                    palette=["#008475", "#3054a6", "#c54a20"], ax=ax)
    ax.set_title("Iris petal measurements by species", loc="left", weight="bold")
    fig.savefig(plot, dpi=160)
    if offline:
        print("Local results only. MLflow logging disabled.")
    else:
        log_run(params, scores, [CSV, metrics, predictions, plot])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true")
    main(parser.parse_args().offline)
