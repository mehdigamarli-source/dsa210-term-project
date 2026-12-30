"""Shared chart style so every figure in the report looks the same."""
import matplotlib.pyplot as plt

PERIOD_ORDER = ["break", "normal", "exam"]
PERIOD_LABEL = {"break": "Summer break", "normal": "Normal weeks", "exam": "Exam weeks"}
PERIOD_COLOR = {"normal": "#257de0", "exam": "#f47230", "break": "#00b894"}

TEXT = "#191919"
MUTED = "#666666"
GRID = "#e6e6e6"


def apply():
    plt.rcParams.update({
        "figure.dpi": 100, "savefig.dpi": 200, "savefig.bbox": "tight",
        "font.size": 11, "axes.titlesize": 13, "axes.titleweight": "bold",
        "axes.titlelocation": "left", "axes.labelcolor": MUTED,
        "axes.edgecolor": GRID, "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
        "xtick.color": MUTED, "ytick.color": MUTED, "text.color": TEXT,
        "legend.frameon": False,
    })


def clock_label(hour):
    """26.5 -> '02:30' (hours past midnight of the evening the day belongs to)."""
    h = int(hour) % 24
    m = int(round((hour - int(hour)) * 60)) % 60
    return f"{h:02d}:{m:02d}"
