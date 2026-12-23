from . import DATA
from hashlib import sha256
import pandas as pd


def load():
    p = DATA / "stops.csv"
    if (
        sha256(p.read_bytes()).hexdigest()
        != "2d664215b2266492867d042251c42deb4d16486947bf6fe26adb1a3c573dd8ba"
    ):
        raise ValueError("Unexpected dataset version")
    d = pd.read_csv(p)
    if d.isna().any().any() or d.duplicated(["stop_id"]).any():
        raise ValueError("Missing cells or duplicate keys")
    return d
