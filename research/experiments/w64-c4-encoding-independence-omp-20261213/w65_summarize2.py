"""W65: collect all p=2207 class (1,1,3) receipts into one JSON + markdown table."""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import w64_c4_p2207 as W  # noqa: E402

rows = []
for p in sorted(W.FULL.glob("d*/receipt*.json")):
    r = json.loads(p.read_text())
    d = r.get("d") or int(p.parent.name[1:])
    k = r.get("k") or (W.H - d)
    solver = r.get("solver") or "cadical195"
    rows.append({
        "key": p.name, "k": k, "d": d, "budget": r.get("budget"),
        "solver": solver, "protocol": r.get("protocol"),
        "status": r.get("status"), "conflicts": r.get("conflicts"),
        "seconds": r.get("seconds"),
        "proof_lines": r.get("proof_lines"), "proof_bytes": r.get("proof_bytes"),
        "proof_sha256": r.get("proof_sha256"),
        "check": (r.get("check") or {}).get("verdict"),
        "witness_size": r.get("witness_size"),
        "safe_against_edges": r.get("safe_against_edges"),
        "path": str(p.relative_to(HERE)),
    })
rows.sort(key=lambda x: (x["solver"], x["budget"] or 0, x["k"]))
out = HERE / "output" / "w65_receipts.json"
W.save(out, rows)
print(f"{len(rows)} receipts -> {out}")
for r in rows:
    print(f"{r['solver']:11s} {r['budget']:>8d} k={r['k']:>2d} {r['status']:13s} "
          f"conf={r['conflicts']} secs={r['seconds']} "
          f"proof={(r['proof_lines'], r['proof_bytes'])} check={r['check']} "
          f"sat={r['witness_size']} safe={r['safe_against_edges']}")
