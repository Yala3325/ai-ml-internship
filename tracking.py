import os


def log_run(params, scores, files):
    import mlflow

    mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI", "http://127.0.0.1:5000"))
    mlflow.set_experiment("Week 1 Iris")
    with mlflow.start_run(run_name="logistic-regression") as run:
        mlflow.log_params(params)
        mlflow.log_metrics(scores)
        for path in files:
            mlflow.log_artifact(str(path))
        print("MLflow run", run.info.run_id)
