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
