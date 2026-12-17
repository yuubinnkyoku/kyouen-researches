"""W65: aggregate the 1M-conflict retries and the Kissat cross-check.

Sources (nothing is re-solved here):
  W64 100k sweep aggregate : w64-.../output/w64_c4_p2207.json
  W64 1M retries (k=7,10,41): w64-.../output/p2207-class-113/d<d>/receipt_budget1000000.json
  W65 CaDiCaL 1M           : w65-.../output/d<d>/receipt_budget1000000.json
  W65 Kissat 1M            : w65-.../output/d<d>/kissat_receipt_budget1000000.json

Writes output/w65_summary.json and prints the per-k status table.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
OUT = HERE / "output"
SUMMARY = OUT / "w65_summary.json"

H = 1103
P = 2207
KS = [7, 8, 9, 10, 11, 12, 41, 42, 43, 44]


def read_json(path: Path):
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return None


def brief(rec, key_prefix=""):
    if rec is None:
        return None
    return {
        "status": rec.get("status"),
        "conflicts": rec.get("conflicts"),
        "seconds": rec.get("seconds"),
        "proof_lines": rec.get("proof_lines"),
        "proof_bytes": rec.get("proof_bytes"),
        "proof_sha256": rec.get("proof_sha256"),
        "check_verdict": (rec.get("check") or {}).get("verdict"),
        "error": rec.get("error"),
        "safe_against_edges": rec.get("safe_against_edges"),
        "witness_size": rec.get("witness_size"),
    }


def main() -> int:
    w64 = read_json(W64 / "output" / "w64_c4_p2207.json")
    base = {}
    if w64:
        for r in w64["records"]:
            base[r["k"]] = r

    rows = []
    for k in KS:
        d = H - k
        cadical = (
            read_json(W64 / "output" / "p2207-class-113" / f"d{d}" / "receipt_budget1000000.json")
            or read_json(OUT / f"d{d}" / "receipt_budget1000000.json")
        )
        kissat = read_json(OUT / f"d{d}" / "kissat_receipt_budget1000000.json")
        rows.append({
            "k": k,
            "d": d,
            "inside_boundary": (2 * k + 1) ** 2 < 3 * P,
            "w64_100k": brief(base.get(k)),
            "cadical_1m": brief(cadical),
            "kissat_1m": brief(kissat),
        })

    doc = {
        "p": P, "h": H,
        "boundary": {"predicate": "(2k+1)^2 < 3p", "k_star": 41,
                     "k_star_minus_1": 40, "3p": 3 * P},
        "budget": 1_000_000,
        "solvers": {"cadical_1m": "pysat Cadical195 (W64 solver, 1M conflicts)",
                    "kissat_1m": "kissat 4.0.0 --conflicts=1000000"},
        "rows": rows,
        "missing": [{"k": r["k"], "missing": [name for name in
                                               ("cadical_1m", "kissat_1m")
                                               if r[name] is None]} for r in rows
                    if r["cadical_1m"] is None or r["kissat_1m"] is None],
    }
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = SUMMARY.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8", newline="\n")
    tmp.replace(SUMMARY)

    print(f"{'k':>3} {'d':>5} {'in':>3} {'100k':<14} {'cadical 1M':<26} {'kissat 1M':<26}")
    for r in rows:
        def fmt(x):
            if x is None:
                return "-"
            s = x["status"] or "?"
            if x["status"] == "SOLVER_UNSAT" and x["check_verdict"]:
                s += f"/{x['check_verdict']}"
            c = x["conflicts"]
            return f"{s} c={c if c is not None else '?'}"
        print(f"{r['k']:>3} {r['d']:>5} {'Y' if r['inside_boundary'] else 'N':>3} "
              f"{fmt(r['w64_100k']):<14} {fmt(r['cadical_1m']):<26} {fmt(r['kissat_1m']):<26}")
    if doc["missing"]:
        print("missing:", doc["missing"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
