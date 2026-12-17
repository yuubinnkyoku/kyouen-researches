"""W65: collect the 1M-budget and alternate-solver receipts into one JSON."""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import w64_c4_p2207 as W  # noqa: E402


def main() -> int:
    out = {"p": W.P, "h": W.H, "class": list(W.CLASS), "size": W.SIZE,
           "cnf_sha256": "e49ea0cb69f7a1b5977c027a97798184"
                         "efe03782a050dc2fa8201f4003700f1a",
           "sweep": {}}
    for path in sorted(glob.glob(str(W.FULL / "d*" / "receipt_*.json"))):
        rec = json.loads(Path(path).read_text(encoding="utf-8"))
        key = rec.get("solver") or "cadical195"
        budget = rec["budget"]
        out["sweep"].setdefault(key, {}).setdefault(str(budget), []).append(rec)
    for key in out["sweep"]:
        for budget in out["sweep"][key]:
            out["sweep"][key][budget].sort(key=lambda r: r["k"])
    dest = W.OUT / "w65_budget_alt_solver.json"
    W.save(dest, out)
    for key, by_budget in sorted(out["sweep"].items()):
        for budget, recs in sorted(by_budget.items(), key=lambda kv: int(kv[0])):
            counts = {}
            for r in recs:
                counts[r["status"]] = counts.get(r["status"], 0) + 1
            print(f"{key:11s} budget={budget:>8s} n={len(recs):2d} {counts}")
            for r in recs:
                print(f"  k={r['k']:2d} d={r['d']} {r['status']:12s} "
                      f"conf={r.get('conflicts')} secs={r['seconds']} "
                      f"proof={r.get('proof_bytes')} "
                      f"check={(r.get('check') or {}).get('verdict')}")
    print(f"written {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
