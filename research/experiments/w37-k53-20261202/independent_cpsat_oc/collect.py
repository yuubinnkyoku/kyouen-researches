"""Collect all run_*.json / sa_*.json into results.json and print a table."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEYS_ORDER = ["q", "m", "mode", "extra", "status", "size", "valid_m_ovoid",
              "wall_s", "branches", "conflicts", "vars", "lines", "workers",
              "time_limit", "seed", "line_sum_histogram", "iters", "attempt",
              "attempts", "best_cost", "seconds", "note"]


def main():
    rows = []
    for p in sorted(HERE.glob("run_*.json")) + sorted(HERE.glob("sa_*.json")):
        d = json.loads(p.read_text())
        d["file"] = p.name
        rows.append(d)
    rows.sort(key=lambda d: (d.get("q", 0), d.get("mode", "sa"), d.get("seed", 0)))
    (HERE / "results.json").write_text(json.dumps(rows, indent=1))
    cols = ["file"] + [k for k in KEYS_ORDER if any(k in r for r in rows)]
    lines = [" | ".join(cols), " | ".join("-" * len(c) for c in cols)]
    for r in rows:
        cells = []
        for c in cols:
            v = r.get(c, "")
            if isinstance(v, dict):
                v = ",".join(f"{k}:{vv}" for k, vv in v.items())
            elif isinstance(v, float):
                v = f"{v:.2f}"
            cells.append(str(v))
        lines.append(" | ".join(cells))
    txt = "\n".join(lines)
    (HERE / "results_table.md").write_text(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
