"""Display the local CSV and optionally capture only this window on Windows."""
import sys
import tkinter as tk
from pathlib import Path
from dataset import load_data

data = load_data()
app = tk.Tk()
app.title("Iris | Dataset inspector")
app.configure(bg="white", padx=32, pady=24)
ink = "#132c43"
teal = "#007668"


def label(text, row, col=0, span=5, size=12, color=ink, bg="white", bold=False):
    widget = tk.Label(app, text=text, bg=bg, fg=color, padx=12, pady=9,
                      anchor="w", font=("Segoe UI", size, "bold" if bold else "normal"))
    widget.grid(row=row, column=col, columnspan=span, sticky="ew")


label("WEEK 01     /     DAY 04                                      LOCAL CSV INSPECTOR", 0,
      color=teal, bold=True)
label("Iris measurements", 1, size=23, bold=True)
label(f"data/sample_dataset.csv    |    {len(data)} rows    |    {data.shape[1]} columns    |    "
      f"{data.isna().sum().sum()} missing values", 2)
label("First five observations", 3, bold=True, color=teal)
for i, col in enumerate(data.columns):
    label(col, 4, i, 1, 11, "white", ink, True)
    label(str(data[col].dtype), 5, i, 1, 10, teal, "#e4f4f0")
    for j, value in enumerate(data[col].head()):
        label(str(value), j+6, i, 1, 12, ink, "#f2f6fa" if j%2 == 0 else "white")
label("     |     ".join(f"{name}   {n}" for name, n in data.species.value_counts().items()),
      11, bold=True, color=teal)


def capture():
    from PIL import ImageGrab
    import ctypes
    handle = ctypes.windll.user32.GetParent(app.winfo_id()) or app.winfo_id()
    Path("docs").mkdir(exist_ok=True)
    ImageGrab.grab(window=handle).save("docs/day4_data.png")
    app.destroy()


if "--capture" in sys.argv:
    app.after(1400, capture)
app.mainloop()
