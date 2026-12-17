"""Aggregate every 1M-budget receipt for p=2207 candidate-B (1,1,3) size 1102."""
from __future__ import annotations
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PATTERNS = [
    "w65-c4-unknown-1m-20261214/output/cadical195/d*/receipt_budget1000000.json",
    "w65-c4-unknown-1m-final-omp-20261214/output/d*/receipt_final_budget1000000.json",
    "w65-c4-unknown-1m-omp-20261214/final/d*/receipt_cadical195_budget1000000.json",
    "w65-c4-unknown-1m-omp-20261214/output/d*/kissat_receipt_budget1000000.json",
    "w65-c4-unknown-1m-omp-20261214/output/d*/cadical195_receipt_budget1000000.json",
    "w65-c4-unknown-1m-repro-omp-20261214/output/kissat/d*/receipt_budget1000000.json",
    "w65-c4-unknown-followup-omp-20261214/output/p2207-class-113/d*/receipt_w65_cadical195_budget1000000.json",
]


def family(solver: str, protocol: str | None) -> str:
    s = (solver or "").lower()
    if "cadical" in s or "pysat" in s:
        return "cadical195"
    if "kissat" in s:
        return "kissat"
    if "glucose" in s:
        return "glucose4"
    return s


def main() -> int:
    rows = []
    for pat in PATTERNS:
        for p in sorted(ROOT.glob(pat)):
            rec = json.loads(p.read_text())
            rows.append({
                "k": rec.get("k"), "d": rec.get("d"),
                "solver_raw": rec.get("solver"), "family": family(rec.get("solver"), rec.get("protocol")),
                "protocol": rec.get("protocol"), "budget": rec.get("budget"),
                "status": rec.get("status"), "conflicts": rec.get("conflicts"),
                "seconds": rec.get("seconds"),
                "proof_lines": rec.get("proof_lines"), "proof_bytes": rec.get("proof_bytes"),
                "drat": (rec.get("check") or {}).get("verdict"),
                "witness": rec.get("witness_verified"),
                "path": str(p.relative_to(ROOT)),
            })
    rows.sort(key=lambda r: (r["k"] or 0, r["family"], str(r["protocol"])))
    out = HERE / "output/w65_complete_summary.json"
    out.write_text(json.dumps({"rows": rows}, indent=1) + "\n", encoding="utf-8", newline="\n")
    for r in rows:
        print(f"k={r['k']:>2} d={r['d']} {r['family']:<10} {str(r['protocol']):<8} "
              f"{r['status']:<12} conf={r['conflicts']} secs={r['seconds']} "
              f"proof={r['proof_lines']} drat={r['drat']} wit={r['witness']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
