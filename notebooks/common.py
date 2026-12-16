"""Helper bersama untuk semua notebook analisis SPORTZ."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from statsmodels.stats.proportion import proportion_confint

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
FIG = ROOT / "figures"
RES = ROOT / "data" / "results"
for p in (PROC, FIG, RES):
    p.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({"figure.dpi": 110, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.alpha": .25, "font.size": 10})
ACCENT, GREY = "#2563eb", "#9ca3af"
BRAND_COLORS = {"Nike": "#111827", "adidas": "#2563eb", "Reebok": "#dc2626", "Ardiles": "#f59e0b",
                "910 Nineten": "#10b981", "SPORTZ": "#7c3aed"}


def rupiah(x):
    return f"Rp{x:,.0f}".replace(",", ".")


def wilson(k, n):
    lo, hi = proportion_confint(k, n, method="wilson")
    return k / n, lo, hi


def save(fig, name):
    fig.tight_layout()
    fig.savefig(FIG / f"{name}.png", dpi=150, bbox_inches="tight")


def load_trends(name):
    d = pd.read_csv(RAW / "trends" / f"iot_{name}.csv", parse_dates=["date"]).set_index("date")
    return d.drop(columns="isPartial", errors="ignore")
