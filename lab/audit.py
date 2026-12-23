from .dataset import load
import pandas as pd


def audit():
    d = load()
    report = {
        "rows": len(d),
        "columns": list(d),
        "summary": d.describe().round(4).to_dict(),
    }

    report["without_midday"] = int((d.midday == 0).sum())
    assert d.stop_lat.between(29, 31).all() and d.stop_lon.between(30, 32).all()

    return report
