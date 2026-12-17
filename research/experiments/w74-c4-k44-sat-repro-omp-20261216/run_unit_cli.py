"""W74 final: solve CNF + unit B_d for real, emit witness to stdout only.

stdout is redirected by the shell into the repo (O_TMPFILE/write paths on this
mount are unreliable for some directory entries).  The CNF on disk is the same
one W73/W65 used; its sha256 is asserted.  Prints a single JSON line, then the
point set when SAT.
"""
from __future__ import annotations
import argparse, hashlib, json, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
W64 = HERE.parent / "w64-c4-encoding-independence-omp-20261213"
sys.path.insert(0, str(W64))
import w64_c4_p2207 as W  # noqa: E402

EDGES_SHA = "d1eb1385dce47715054f71ad4ffe7768dee44071eea5bbd0d5a4f8988e47c7f6"
CNF_SHA = "e49ea0cb69f7a1b5977c027a97798184efe03782a050dc2fa8201f4003700f1a"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--budget", type=int, default=1_000_000)
    ap.add_argument("--cnf", default=None, help="existing input_unit.cnf to reuse")
    ap.add_argument("--emit", choices=["json", "points"], default="json")
    a = ap.parse_args()
    edges = W.load_edges()
    assert hashlib.sha256(W.EDGES.read_bytes()).hexdigest() == EDGES_SHA
    clauses, nv, kept = W.build(W.P, edges, *W.CLASS)
    base = W.dimacs(clauses, nv)
    assert hashlib.sha256(base).hexdigest() == CNF_SHA
    d = W.H - a.k
    b = W.v(d, "B")
    unit = W.cnf_plus_unit(base, b)
    if a.cnf:
        assert Path(a.cnf).read_bytes() == unit, "reused CNF differs from re-derived unit CNF"

    from pysat.solvers import Cadical195
    t0 = time.time()
    s = Cadical195(bootstrap_with=clauses + [[b]])
    s.conf_budget(a.budget)
    r = s.solve_limited()
    secs = round(time.time() - t0, 3)
    conf = s.accum_stats().get("conflicts")
    model = s.get_model() if r else None
    s.delete()
    status = {True: "SAT", False: "SOLVER_UNSAT", None: "UNKNOWN"}[r]
    rec = {"k": a.k, "d": d, "budget": a.budget, "protocol": "unit-clause-no-assumption",
           "solver": "cadical195", "status": status, "conflicts": conf,
           "seconds": secs, "unit_var": b,
           "input_unit_sha256": hashlib.sha256(unit).hexdigest()}
    print(json.dumps(rec), flush=True)
    if a.emit == "points" and r:
        chosen = W.decode(model, W.CLASS[0])
        for p in chosen:
            print(p)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
