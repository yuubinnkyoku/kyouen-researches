"""Bounded independent CaDiCaL probe (external oracle attempt) for single orbits.

usage: python sat_probe2.py <lo> <hi> <wall_seconds> [solver]
Writes one line per orbit to stdout, flushes immediately.
"""
import os
import sys
import threading
import time

sys.path.insert(0, os.path.join(os.environ["TEMP"], "pysatenv"))
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sat_probe import load, build_cnf, verify  # noqa: E402


def main():
    lo, hi, wall = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    solver_name = sys.argv[4] if len(sys.argv) > 4 else "cadical153"
    g = load()
    from pysat.formula import CNF
    from pysat.solvers import Solver
    for idx in range(lo, min(hi, 86)):
        E = g[6][idx]
        clauses, req = build_cnf(g, E)
        cnf = CNF(from_clauses=clauses)
        holder = {}
        t0 = time.time()
        with Solver(name=solver_name, bootstrap_with=cnf, use_timer=True) as s:
            def killer():
                holder["t"] = threading.Timer(wall, s.interrupt)
                holder["t"].start()
            killer()
            st = s.solve_limited(expect_interrupt=True)
            el = time.time() - t0
            if "t" in holder:
                holder["t"].cancel()
            stats = s.accum_stats()
            model = s.get_model() if st else None
        name = {True: "SAT", False: "UNSAT", None: "UNKNOWN"}[st if st is not None else None]
        print("ORBIT %d E=%s req=%d status=%s wall=%.1fs conflicts=%s decisions=%s props=%s" % (
            idx, E, req, name, el,
            stats.get("conflicts"), stats.get("decisions"), stats.get("propagations")))
        if st and model:
            ms = set(model)
            pts = []
            for c in range(50):
                for j in range(8):
                    v = c * 8 + j + 1
                    if v in ms:
                        pts.append(g[0][g[2][c]][j])
            ok, msg = verify(g, pts)
            print("  n=%d verify=%s %s" % (len(pts), ok, msg))
            print("  PTS " + " ".join(map(str, pts)))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
