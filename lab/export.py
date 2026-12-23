import json
from . import RESULTS, SITE
from .dataset import load


def export():
    runs = json.loads((RESULTS / "scenarios.json").read_text())
    bundle = {"cases": runs}
    bundle["points"] = load()[["stop_lon", "stop_lat"]].values.tolist()
    (SITE / "plans.json").write_text(
        json.dumps(bundle, ensure_ascii=False, separators=(",", ":")) + "\n"
    )


if __name__ == "__main__":
    export()
