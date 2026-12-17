#!/usr/bin/env python3
"""W57: shared machinery for attacking W47 conjectures C1 (short k-window
refutations) and C2 (K1 ~ sqrt(p)).

The CNF is rebuilt directly from a forbidden-edge list with the same
``clauses_for_pair`` reduction used by the audited W21/W47 pipeline:
for edge (i,j,k,l) and complete pair d, skip t=0 and t in {d,p-d}; each
remaining height v=min(t,p-t) asks that not all four chosen sides equal the
edge's side.  A clause is therefore a signed set over heights.

We precompute the d-independent base clauses once per prime, then obtain the
CNF for pair d by deleting literal d from every clause (and deduplicating).
"""
from __future__ import annotations

import itertools
import json
import os
import time
from pathlib import Path


def h_of(p: int) -> int:
    return (p - 1) // 2


def load_edges(path: str | os.PathLike) -> list[tuple[int, int, int, int]]:
    with open(path, encoding="ascii") as f:
        return [tuple(int(x) for x in line.split()) for line in f if line.strip()]


def base_clauses(p: int, edges) -> set[tuple[int, ...]]:
    """All edge clauses before removing the complete pair d."""
    out: set[tuple[int, ...]] = set()
    for edge in edges:
        req: dict[int, bool] = {}
        impossible = False
        for t in edge:
            if t == 0:
                continue
            v = min(t, p - t)
            sign = t > p // 2
            if v in req and req[v] != sign:
                impossible = True
                break
            req[v] = sign
        if not impossible:
            out.add(tuple(-v if sign else v for v, sign in req.items()))
    return out


def cnf_for_d(base: set[tuple[int, ...]], d: int) -> tuple[tuple[int, ...], ...]:
    out = set()
    for c in base:
        out.add(tuple(l for l in c if abs(l) != d))
    return tuple(out)


def _validate_model(p, d, edges, model) -> bool | None:
    """Reconstruct the equality witness from a SAT assignment and test safety."""
    if model is None:
        return None
    h = h_of(p)
    pos = {l for l in model if l > 0}
    ts = sorted([0, d, p - d] + [p - v if v in pos else v
                                 for v in range(1, h + 1) if v != d])
    if len(ts) != h + 2 or len(set(ts)) != len(ts):
        return False
    selected = set(ts)
    return not any(set(e) <= selected for e in edges)


def solve_cnf(p, d, k, clauses, *, budget: int = 100_000, timeout: float = 30.0,
              want_proof: bool = True, edges=None) -> dict:
    from pysat.solvers import Cadical195

    t0 = time.time()
    rec = {"p": p, "d": d, "k": k, "clauses": len(clauses)}
    try:
        with Cadical195(bootstrap_with=[list(c) for c in clauses],
                        with_proof=want_proof) as s:
            s.conf_budget = budget
            sat = s.solve_limited()
            stats = s.accum_stats()
            rec["conflicts"] = stats.get("conflicts")
            if sat is True:
                rec["status"] = "SAT"
                rec["witness_ok"] = _validate_model(p, d, edges, s.get_model()) if edges is not None else None
            elif sat is False:
                rec["status"] = "UNSAT"
                if want_proof:
                    rec["proof_lines"] = len(s.get_proof())
            else:
                rec["status"] = "UNKNOWN"
    except Exception as e:  # solver/runtime failure is UNKNOWN, never UNSAT
        rec["status"] = "UNKNOWN"
        rec["error"] = repr(e)
    rec["seconds"] = round(time.time() - t0, 3)
    return rec


# ---------------------------------------------------------------- window model

def window_model(k: int, W: int) -> set[tuple[int, ...]]:
    """p-free top-anchored window CNF F(k,W).

    Heights 0..W plus the hole height k (if outside the window).  A quadruple
    is forbidden iff +-(2w+1) signs sum to zero over the integers; the clause
    drops the hole height k.  This reproduces clauses_for_pair on the window
    whenever no modular-carry is needed (see carry threshold u*).
    """
    H = list(range(0, W + 1))
    if k > W:
        H = H + [k]
    out: set[tuple[int, ...]] = set()
    for quad in itertools.combinations(H, 4):
        mags = [2 * w + 1 for w in quad]
        for signs in itertools.product((1, -1), repeat=4):
            if sum(s * m for s, m in zip(signs, mags)) != 0:
                continue
            lits = [(w, s) for w, s in zip(quad, signs) if w != k]
            if not lits:
                continue
            out.add(tuple(sorted(-(w + 1) if s > 0 else (w + 1) for w, s in lits)))
    return out


def window_from_base(base: set[tuple[int, ...]], h: int, d: int, W: int) -> set[tuple[int, ...]]:
    """Actual window clauses from the prime-specific CNF, relabelled by height.

    The pair ``d`` is removed exactly as ``clauses_for_pair`` does: delete the
    literal from every clause first, then keep clauses whose remaining literals
    all lie in the top window ``h-W..h``.  (Filtering whole clauses on
    ``abs(l) != d`` would wrongly drop the shortened 3-clauses.)
    """
    lo = h - W
    out: set[tuple[int, ...]] = set()
    for c in base:
        reduced = tuple(l for l in c if abs(l) != d)
        if reduced and all(abs(l) >= lo for l in reduced):
            out.add(tuple(sorted((h - abs(l) + 1) * (1 if l > 0 else -1) for l in reduced)))
    return out


def is_unsat(clauses, *, budget: int = 100_000) -> bool | None:
    from pysat.solvers import Cadical195
    with Cadical195(bootstrap_with=[list(c) for c in clauses]) as s:
        s.conf_budget = budget
        r = s.solve_limited()
    return r if r is None else bool(r)


def mstar(k: int, *, wmax: int = 60, budget: int = 100_000) -> dict:
    """Minimal W with F(k,W) UNSAT, plus clause/var counts at that W."""
    for W in range(0, wmax + 1):
        F = window_model(k, W)
        r = is_unsat(F, budget=budget)
        if r is False:
            return {"k": k, "W": W, "clauses": len(F),
                    "vars": max((abs(l) for c in F for l in c), default=0),
                    "status": "UNSAT"}
        if r is None:
            return {"k": k, "W": W, "clauses": len(F), "status": "UNKNOWN"}
    return {"k": k, "W": None, "status": "SAT_THROUGH_WMAX"}


def mus(clauses) -> list[tuple[int, ...]]:
    """One deletion-based minimal UNSAT subset.  Returns [] if SAT."""
    current = list(clauses)
    if is_unsat(current) is not False:
        return []
    i = 0
    while i < len(current):
        cand = current[:i] + current[i + 1:]
        r = is_unsat(cand)
        if r is False:  # still UNSAT -> clause redundant
            current = cand
        else:
            i += 1
    return current


def json_dump(path, obj):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    tmp = str(path) + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, sort_keys=True)
        f.write("\n")
    os.replace(tmp, path)
