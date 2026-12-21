"""SAT helpers: Minicard native-cardinality encoding, watchdog, witness checks.

Depends only on my own w37_geom.py (built from the definition) and PySAT.
"""
import json
import threading
import time

from pysat.solvers import Minicard

import w37_geom as G

Q = G.Q
LINE_SIZE = Q + 1  # 8


class Watchdog:
    """Interrupt a PySAT solver after `seconds` of wall clock."""

    def __init__(self, solver, seconds):
        self.solver = solver
        self.seconds = seconds
        self.fired = False
        self._timer = threading.Timer(seconds, self._fire)

    def _fire(self):
        self.fired = True
        try:
            self.solver.interrupt()
        except Exception:
            pass

    def __enter__(self):
        self._timer.daemon = True
        self._timer.start()
        return self

    def __exit__(self, *exc):
        self._timer.cancel()
        return False


def new_encoder():
    """Minicard instance with one Boolean var per point (var id = point index + 1)."""
    return Minicard(bootstrap_with=[])


def point_var(i):
    return i + 1


def add_exactly_on_each_line(solver, lines, m, verbose=False):
    """For every line L:  at_most(L, m)  AND  at_most(complement(L), q+1-m).

    Both constraints together are equivalent to |S cap L| = m.
    """
    t0 = time.perf_counter()
    for L in lines:
        solver.add_atmost([p + 1 for p in L], m)
        solver.add_atmost([-(p + 1) for p in L], LINE_SIZE - m)
    if verbose:
        print(
            f"encoded {len(lines)} lines, {solver.nof_vars()} vars, "
            f"{solver.nof_clauses()} clauses in {time.perf_counter() - t0:.2f}s"
        )


def stats(solver):
    s = solver.accum_stats()
    return {k: int(s[k]) for k in ("conflicts", "decisions", "propagations", "restarts")}


def model_set(solver, n_points):
    model = solver.get_model()
    pos = {l for l in model if l > 0}
    return {i for i in range(n_points) if point_var(i) in pos}


def verify_ovoid(S, lines, m):
    """Independent check against my own line list.  Returns a dict of facts."""
    S = set(S)
    counts = [len(S.intersection(L)) for L in lines]
    hist = {}
    for c in counts:
        hist[c] = hist.get(c, 0) + 1
    return {
        "size": len(S),
        "expected_size_50m": 50 * m,
        "size_ok": len(S) == 50 * m,
        "num_lines": len(lines),
        "per_line_count_histogram": {str(k): v for k, v in sorted(hist.items())},
        "all_lines_exactly_m": all(c == m for c in counts),
        "points_in_S": len(S),
        "min_count": min(counts),
        "max_count": max(counts),
    }


def dump(path, obj):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=2, sort_keys=True)
        fh.write("\n")
