"""W65: collect every 1M-budget status (both solvers) into one table.

Reads receipts from
  research/experiments/w65-c4-unknown-1m-omp-20261214/output/d<d>/            (this work)
  research/experiments/w65-c4-unknown-1m-20261214/output/<solver>/d<d>/       (earlier lane)
  research/experiments/w64-c4-encoding-independence-omp-20261213/output/p2207-class-113/d<d>/ (W64)

and writes output/w65_table.json plus a Markdown table on stdout.
Every row is an observed run; missing (k, solver) pairs stay missing -- no fill-in.
"""
from __future__ import annotations

import glob
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
W64 = EXP / "w64-c4-encoding-independence-omp-20261213"
EARLY = EXP / "w65-c4-unknown-1m-20261214"

# canonical solver key -> (long name, protocol note)
SOLVERS = {
    "kissat": "Kissat 4.0.0",
    "cadical195": "CaDiCaL 1.95 (pysat)",
    "glucose4": "Glucose 4.1 (pysat)",
}

ROWS: dict[tuple[int, str], dict] = {}


def add(solver_key: str, rec: dict, source: str) -> None:
    k = rec.get("k")
    if not isinstance(k, int):
        return
    if rec.get("budget") != 1_000_000:
        return
    row = {
        "k": k,
        "d": rec.get("d"),
        "solver": SOLVERS.get(solver_key, solver_key),
        "protocol": rec.get("protocol", "assump" if solver_key != "kissat" else "unit"),
        "status": rec.get("status"),
        "conflicts": rec.get("conflicts"),
        "seconds": rec.get("seconds"),
        "proof_lines": rec.get("proof_lines"),
        "proof_bytes": rec.get("proof_bytes"),
        "check": (rec.get("check") or {}).get("verdict"),
        "witness_verified": rec.get("safe_against_edges"),
        "source": source,
    }
    # Prefer a decisive status (SAT/UNSAT) over UNKNOWN when duplicates exist.
    prev = ROWS.get((k, solver_key))
    rank = {"SAT": 3, "SOLVER_UNSAT": 2, "UNKNOWN": 1}
    if prev is None or rank.get(row["status"], 0) > rank.get(prev["status"], 0):
        ROWS[(k, solver_key)] = row
    elif prev is not None and rank.get(row["status"], 0) == rank.get(prev["status"], 0):
        ROWS[(k, solver_key)] = prev  # keep first observation for ties


def scan_this_and_early() -> None:
    for pat, key in (
        (HERE / "output" / "d*" / "kissat_receipt_budget1000000.json", "kissat"),
        (HERE / "output" / "d*" / "receipt_budget1000000.json", "cadical195"),
        (HERE / "output" / "d*" / "receipt_w65_cadical195_budget1000000.json", "cadical195"),
        (EARLY / "output" / "cadical195" / "d*" / "receipt_budget1000000.json", "cadical195"),
        (EARLY / "output" / "glucose4" / "d*" / "receipt_budget1000000.json", "glucose4"),
    ):
        for f in glob.glob(str(pat)):
            rec = json.loads(Path(f).read_text())
            add(key, rec, str(Path(f).relative_to(EXP)))


def scan_w64() -> None:
    for f in glob.glob(str(W64 / "output" / "p2207-class-113" / "d*" / "receipt_budget1000000.json")):
        rec = json.loads(Path(f).read_text())
        add("cadical195", rec, str(Path(f).relative_to(EXP)))


def main() -> int:
    scan_this_and_early()
    scan_w64()
    rows = sorted(ROWS.values(), key=lambda r: (r["k"], r["solver"]))
    out = HERE / "output" / "w65_table.json"
    out.write_text(json.dumps({"budget": 1_000_000, "rows": rows}, indent=1) + "\n",
                   encoding="utf-8", newline="\n")
    print("| k | d | solver | proto | status | conflicts | secs | proof lines | drat-trim | witness |")
    print("|---:|---:|---|---|---|---:|---:|---:|---|---|")
    for r in rows:
        print("| {k} | {d} | {solver} | {protocol} | {status} | {conflicts} | {seconds} "
              "| {proof_lines} | {check} | {witness_verified} |".format(
                  **{**r, "conflicts": r["conflicts"] if r["conflicts"] is not None else "-",
                     "proof_lines": r["proof_lines"] if r["proof_lines"] is not None else "-",
                     "check": r["check"] or "-",
                     "witness_verified": r["witness_verified"] if r["witness_verified"] is not None else "-",
                     "seconds": r["seconds"] if r["seconds"] is not None else "-"}))
    print(f"\n{len(rows)} rows -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
