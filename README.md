# Week 1 | Iris classification with MLflow

## Day 1 · Windows setup

From the project directory in PowerShell, create a virtual environment and start the local tracking UI.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
mlflow ui --host 127.0.0.1 --port 5000 --backend-store-uri sqlite:///mlflow.db
```

Leave that terminal running. Open http://127.0.0.1:5000 and capture the UI as `docs/day1_mlflow.png`. In another PowerShell window in this directory, run `.\venv\Scripts\python.exe main.py`. Select **Week 1 Iris** and open **logistic-regression** to inspect parameters, metrics and artifacts. Save the run screenshot as `docs/week1_output.png`. Stop the server with Ctrl+C.

**Execution status** — Python 3.14 on Windows. PyPI was unreachable from pip, so the local run uses a virtual environment with access to installed packages (`python -m venv --system-site-packages venv`). MLflow installation, tracking and UI screenshots remain pending. Run `python main.py --offline` to reproduce the CSV and chart without a server.

## Day 2 · Project map

Use `Get-ChildItem -Force` to include hidden folders.

| Directory | Purpose |
|---|---|
| data/ | Iris observations exported by the loader. |
| docs/ | Evidence captured from the application. |
| results/ | Evaluation metrics, predictions and feature plot. |
| venv/ | Local Python interpreter and dependencies, ignored by Git. |
| .git/ | Local commits and branch metadata. |
| mlartifacts/ | Local artifact directory when created by the tracking server. |
| mlruns/ | Optional local MLflow storage, depending on server settings. |

The entry point is `main.py`. It splits the data, trains the model and writes evaluation files. `dataset.py` exports and checks the Iris CSV. `tracking.py` sends parameters, metrics and files to MLflow. The server command selects the SQLite database. The client reads `MLFLOW_TRACKING_URI` from the environment and defaults to http://127.0.0.1:5000. No .env file is needed.

## Day 3 · Experiment lifecycle

```text
scikit-learn Iris -> data/sample_dataset.csv -> pandas checks
                                                     |
                                           stratified split
                                             /           \
                              120 training rows       30 test rows
                                     |                    |
                          scale + fit classifier ---> predictions
                                                          |
                                          metrics + CSVs + plot
                                             /            \
                                      local report     MLflow run
                                                        (online)
```

The four inputs measure sepal and petal length and width in centimetres. The target is the species. The scaler learns only from training rows. The test labels are used to score predictions.

**Tracking** groups runs into an experiment and records settings and scores under a run ID. **Artifact storage** keeps files such as the dataset, predictions and chart linked to that run. The **model registry** can give a logged model a name and version for later review or deployment. Registration is a separate step outside this exercise.

## Day 4 · Inspect the dataset

Run `python dataset.py` for the terminal summary or `python preview.py` for the local Tkinter window. On Windows, `python preview.py --capture` saves the window using Pillow. The CSV has four float64 columns and one species label, with 50 observations per species and no missing values. The first five rows are all setosa because the source is ordered by species.

![First five rows of the local Iris CSV](docs/day4_data.png)

## Day 5 · Results

The project uses logistic regression to predict a flower’s species from four measurements. It trained on 120 of the 150 scikit-learn Iris observations and evaluated 30 held-out flowers, ten per species. The offline run classified 28 of 30 correctly (93.33% accuracy and 0.9333 macro F1), with parameters and scores in [the results CSV](results/week1_results.csv).

![Petal measurements for all three species](results/petals.png)

[Review the individual predictions](results/predictions.csv). The row_id column uses zero-based CSV row numbers excluding the header.
