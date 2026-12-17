"""Re-verify the stored UNSAT proofs of w64 against CNF ∧ B_d."""
from __future__ import annotations
import gzip, json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import w64_c4_p2207 as W

H = W.H
agg = json.loads(W.AGG.read_text(encoding="utf-8"))
for rec in agg["records"]:
    if rec["status"] != "SOLVER_UNSAT":
        continue
    d = rec["d"]
    dd = W.FULL / f"d{d}"
    cnf_bytes = gzip.decompress((dd / "input.cnf.gz").read_bytes())
    raw = gzip.decompress((dd / "proof.drat.gz").read_bytes())
    cnfp, prfp = dd / "recheck.cnf", dd / "recheck.drat"
    cnfp.write_bytes(W.cnf_plus_unit(cnf_bytes, W.v(d, "B")))
    prfp.write_bytes(raw)
    try:
        verdict, tail, secs = W.run_drat_trim(cnfp, prfp, 3600.0)
    finally:
        cnfp.unlink(missing_ok=True)
        prfp.unlink(missing_ok=True)
    rec["check"] = {"checker": "drat-trim", "checker_sha256": W.DRAT_TRIM_SHA,
                    "assumption_unit": W.v(d, "B"), "verdict": verdict,
                    "check_seconds": round(secs, 3), "tail": tail}
    W.save(dd / "receipt.json", rec)
    print(f"k={rec['k']} d={d} {verdict} {secs:.2f}s", flush=True)
W.save(W.AGG, agg)
print("aggregate updated")
