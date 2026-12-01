"""Decisive run: the 7 pair-orbit representatives, two encodings.

RELAXED  : units force e1,e2 in C; >=1 point per spread class; capacity 1+#extras
           per class; all 130 non-spread lines hit.  Models = blocking sets of size
           <= 28 containing both extras (a superset of the 28-sets, so UNSAT here is
           the STRONGER statement).
STRICT   : RELAXED + at least one non-extra point in each extras' class, i.e.
           exactly 2 (or 3) points in those classes => |C| = 28 exactly and the
           transversal point is never the extra.

Both are sound; SAT models are verified directly against all 156 lines.
"""
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, __file__.rsplit("\\", 1)[0])
import os  # noqa: E402
sys.path.insert(0, os.path.join(os.environ["TEMP"], "pysatenv"))
from pysat.solvers import Cadical153  # noqa: E402

from satcore import build_cnf, CLASSES, var  # noqa: E402
from gq import LINE_SETS, verify_blocking, NP  # noqa: E402

HERE = Path(__file__).resolve().parent
REPS = [(0, 1), (0, 6), (0, 7), (0, 9), (0, 31), (0, 36), (0, 51)]
ORBIT_SIZES = [78, 156, 156, 1950, 1950, 3900, 3900]


def solve_one(args):
    rep, mode = args
    a, b = rep
    cls, nv = build_cnf([a, b])
    if mode == "strict":
        for e in (a, b):
            # at least one NON-extra point in the class holding e
            ci = [i for i, pts in enumerate(CLASSES) if e in pts][0]
            extra = [p for p in (a, b) if p in CLASSES[ci]]
            clause = [var(p) for p in CLASSES[ci] if p not in extra]
            assert len(clause) >= 4
            cls.append(clause)
    s = Cadical153(bootstrap_with=cls, use_timer=True)
    t0 = time.time()
    r = s.solve()
    dt = time.time() - t0
    st = s.accum_stats()
    rec = {"pair": list(rep), "mode": mode,
           "status": "SAT" if r else "UNSAT",
           "sec": round(dt, 2), "conflicts": st.get("conflicts"),
           "conflicts_total_vars": nv}
    if r:
        model = set(s.get_model())
        C = {p for p in range(NP) if var(p) in model}
        ok, miss = verify_blocking(C)
        hist = {}
        for L in LINE_SETS:
            hist[len(L & C)] = hist.get(len(L & C), 0) + 1
        rec.update({"size": len(C), "blocking": ok, "miss": miss[:10],
                    "contains_extras": {a, b} <= C,
                    "line_histogram": {str(k): v for k, v in sorted(hist.items())},
                    "points": sorted(C)})
    s.delete()
    return rec


if __name__ == "__main__":
    jobs = [(r, m) for r in REPS for m in ("relaxed", "strict")]
    t0 = time.time()
    with Pool(14) as pool:
        res = pool.map(solve_one, jobs)
    el = time.time() - t0
    for r in res:
        print(f"{str(r['pair']):10s} {r['mode']:8s} {r['status']:6s} "
              f"{r['sec']:7.2f}s conf={r['conflicts']}"
              + (f" | size={r['size']} blocking={r['blocking']} extras={r['contains_extras']}"
                 f" hist={r['line_histogram']} miss={r['miss']}" if r["status"] == "SAT" else ""),
              flush=True)
    n_unsat = {m: sum(1 for r in res if r["mode"] == m and r["status"] == "UNSAT")
               for m in ("relaxed", "strict")}
    sats = [r for r in res if r["status"] == "SAT" and r.get("blocking") and r.get("size", 99) <= 28]
    out = {"representatives": [list(r) for r in REPS],
           "orbit_sizes": ORBIT_SIZES,
           "orbit_sizes_sum": sum(ORBIT_SIZES),
           "results": res,
           "unsat_counts": n_unsat,
           "n_reps": len(REPS),
           "seconds": round(el, 1),
           "verdict": None}
    if n_unsat["relaxed"] == len(REPS):
        out["verdict"] = "EXHAUSTIVE-UNSAT: no blocking set of size <= 28 in W(3,5); tau = 29"
    elif sats:
        out["verdict"] = "WITNESS: verified blocking set of size <= 28 found"
    else:
        out["verdict"] = "PARTIAL"
    (HERE / "reps_result.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("\nVERDICT:", out["verdict"], "| unsat:", n_unsat, "| total %.1fs" % el)
