"""Independent CaDiCaL/Glucose CNF UNSAT cross-check of all 460 eligible cross pairs."""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from solve_cpsat import geometry  # noqa: E402
from verify_unsat_sat import cnf_for_pair  # noqa: E402
from pysat.solvers import Cadical153, Glucose42  # noqa: E402

RES = HERE / "results"


def main():
    lines, pt_lines = geometry()
    recs = [json.loads(l) for l in open(RES / "cross_cpsat.jsonl", encoding="utf-8") if l.strip()]
    out = []
    t0 = time.time()
    for q in recs:
        A, B = int(q["A_hex"], 16), int(q["B_hex"], 16)
        clauses = cnf_for_pair(A, B, q["r_p"], pt_lines)
        rec = {"i": q["i"], "o": q["o"], "clauses": len(clauses)}
        for name, cls in (("cadical153", Cadical153), ("glucose42", Glucose42)):
            t1 = time.time()
            with cls(bootstrap_with=clauses) as s:
                sat = s.solve()
            rec[name] = "SAT" if sat else "UNSAT"
            rec[name + "_s"] = round(time.time() - t1, 3)
            assert not sat, (q["i"], q["o"], name)
        out.append(rec)
        if len(out) % 50 == 0:
            print("checked", len(out), "elapsed", round(time.time() - t0, 1), flush=True)
    payload = {"pairs": out, "count": len(out), "all_unsat_cadical153": all(r["cadical153"] == "UNSAT" for r in out), "all_unsat_glucose42": all(r["glucose42"] == "UNSAT" for r in out), "cadical_max_s": max(r["cadical153_s"] for r in out), "glucose_max_s": max(r["glucose42_s"] for r in out), "elapsed_s": round(time.time() - t0, 3)}
    json.dump(payload, open(RES / "cross_unsat_crosscheck.json", "w", encoding="utf-8"), indent=1)
    print({k: v for k, v in payload.items() if k != "pairs"})


if __name__ == "__main__":
    main()
