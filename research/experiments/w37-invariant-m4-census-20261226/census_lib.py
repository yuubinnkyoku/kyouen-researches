"""Shared exact verification / invariant / split machinery for the m=4 census.

Line indices are exactly those of quotient.geometry(7), the same ordering used
by quotient.model_for and by the tracked w37-symmetric-m4-covers-20261226
covers (verified by equality with their saved line lists).
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from collections import Counter
from itertools import combinations
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
QUOTIENT_DIR = ROOT / "research/experiments/w37-quotient-exact-20261206"
if str(QUOTIENT_DIR) not in sys.path:
    sys.path.insert(0, str(QUOTIENT_DIR))
import quotient as Q  # noqa: E402

Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
KNOWN_DIR = ROOT / "research/experiments/w37-symmetric-m4-covers-20261226/output"
KNOWN_NAMES = ["B_pseudo", "p3_00", "p3_01", "p5_02"]
SINGER_ANALYSIS = ROOT / "research/experiments/w37-nonsinger-m4-20261226/output/cover_analysis.json"
ALL_LINE_MASK = (1 << 400) - 1

from reps import BY_NAME, PRIME_TARGETS, INVOLUTIONS  # noqa: E402


def geometry():
    """Return (pts, lines) from tracked quotient.py; cached per process."""
    global _GEOM
    if "_GEOM" not in globals():
        _GEOM = Q.geometry(7)
    return _GEOM


def model_for(name):
    pts, lines = geometry()
    mod, info, (p, ln, variables, side) = Q.model_for(
        name, BY_NAME[name], q=7, m=4, verbose=False, side="lines")
    assert side == "lines"
    assert p == pts and ln == lines
    return mod, info, variables


def line_set_mask(line_indices):
    m = 0
    for li in line_indices:
        m |= 1 << li
    return m


def mask_to_lines(mask):
    return [li for li in range(400) if (mask >> li) & 1]


def lines_sha256(lines):
    """Canonical hash of the normalised sorted 200-line set."""
    arr = np.array(sorted(lines), dtype="<u2").tobytes()
    return hashlib.sha256(arr).hexdigest()


def loads_of(lines, geom_lines):
    loads = [0] * 400
    for li in lines:
        for p in geom_lines[li]:
            loads[p] += 1
    return loads


def verify_m4_lines(lines, geom_lines, expected_size=200):
    lines = list(lines)
    checks = dict(
        distinct=len(set(lines)) == len(lines),
        size=len(lines) == expected_size,
        indices_in_range=all(isinstance(x, (int, np.integer)) and 0 <= x < 400 for x in lines),
    )
    loads = loads_of(lines, geom_lines)
    checks["loads"] = {str(k): int(v) for k, v in zip(*np.unique(loads, return_counts=True))}
    checks["is_m4_cover"] = (set(loads) == {4})
    checks["all_ok"] = all(checks[k] for k in ("distinct", "size", "indices_in_range", "is_m4_cover"))
    return checks, loads


def line_permutation(M, geom_lines):
    """Permutation li -> image line induced by applying matrix M coordinatewise."""
    M = np.array(M, dtype=int) % 7
    pts, _ = geometry()
    point_idx = {tuple(p): i for i, p in enumerate(pts)}
    pair_to_line = {}
    for li, L in enumerate(geom_lines):
        for a, b in combinations(sorted(L), 2):
            pair_to_line[(a, b)] = li
    inv7 = [0, 1, 4, 5, 2, 3, 6]

    def canonical(v):
        v = [int(x) % 7 for x in v]
        for x in v:
            if x:
                ip = inv7[x]
                return tuple((x * ip) % 7 for x in v)
        raise ValueError("zero")

    perm = []
    for li in range(400):
        L = sorted(geom_lines[li])
        u, v = L[0], L[1]
        iu = point_idx[canonical(M @ np.array(pts[u], dtype=int))]
        iv = point_idx[canonical(M @ np.array(pts[v], dtype=int))]
        perm.append(pair_to_line[(min(iu, iv), max(iu, iv))])
    assert sorted(perm) == list(range(400))
    return perm


def verify_invariance(lines, M, geom_lines):
    """Directly apply matrix M to each line; all images must stay in the set."""
    perm = line_permutation(M, geom_lines)
    S = set(lines)
    return {perm[li] for li in S} == S


def line_incidence_matrix(geom_lines):
    rect = np.zeros((400, 400), dtype=np.int16)
    for li, L in enumerate(geom_lines):
        for p in L:
            rect[li, p] = 1
    return rect


def graph_invariants_and_spectrum(lines, geom_lines, rect=None):
    """Exact skew common-neighbour histogram and coarse adjacency spectrum."""
    if rect is None:
        rect = line_incidence_matrix(geom_lines)
    B = rect[list(lines)]
    A = (B @ B.T).astype(np.int16)
    assert np.all(np.diag(A) == 8)
    np.fill_diagonal(A, 0)
    assert set(np.unique(A)).issubset({0, 1})
    deg = A.sum(axis=1)
    edges = int(deg.sum()) // 2
    A32 = A.astype(np.int32)
    A3 = A32 @ A32 @ A32
    triangles = int(np.trace(A3)) // 6
    cn = A32 @ A32
    iu, ju = np.triu_indices(len(lines), k=1)
    skew_mask = A[iu, ju] == 0
    vals = cn[iu[skew_mask], ju[skew_mask]]
    counts = np.bincount(vals, minlength=9)
    # any count above 8 would mean longer arrays; assert no unexpected value
    assert len(counts) == 9
    hist = {str(k): int(counts[k]) for k in range(9) if counts[k]}
    ev = np.linalg.eigvalsh(A.astype(np.float64))
    spec = [round(float(x), 6) for x in ev[::-1]]
    return dict(
        edges=edges,
        degrees=sorted(int(x) for x in np.unique(deg)),
        triangles=triangles,
        skew_pairs=int(skew_mask.sum()),
        skew_common_neighbor_hist=hist,
        spectrum_desc_rounded6=spec,
    )


def load_tracked_known():
    known = {}
    for name in KNOWN_NAMES:
        d = json.loads((KNOWN_DIR / ("%s_inv_m4.json" % name)).read_text())
        known[name] = (set(d["lines"]), d["matrix"])
    return known


def load_singer_profiles():
    d = json.loads(SINGER_ANALYSIS.read_text())
    records = d["records"]
    known12 = [r for r in records if r["id"].startswith("known_")]
    assert len(known12) == 12
    profiles = []
    for r in known12:
        lines = r["canonical_lines_sorted"]
        inv = graph_invariants_and_spectrum(lines, geometry()[1])
        profiles.append(dict(id=r["id"], hist=inv["skew_common_neighbor_hist"],
                             spectrum=inv["spectrum_desc_rounded6"]))
    return profiles


def load_pysat():
    from pysat.solvers import Solver
    return Solver


def split_test(T, geom_lines, highs_time_limit=60.0, want_witness=True):
    """Test whether 200-line m4 cover T splits into two 100-line 2-covers.

    HiGHS 0/1 with 200 binaries and 400 equalities sum=2, plus an independent
    direct exactly-2-of-4 CaDiCaL195 CNF (200 vars, 4000 clauses).
    """
    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import csr_matrix

    T = sorted(T)
    n = len(T)
    assert n == 200
    idx = {li: i for i, li in enumerate(T)}
    rows_idx, cols_idx = [], []
    point_vars = []
    for p in range(400):
        gvars = [idx[li] for li in T if p in geom_lines[li]]
        assert len(gvars) == 4, (p, gvars)
        point_vars.append(gvars)
        for v in gvars:
            rows_idx.append(p)
            cols_idx.append(v)
    data = np.ones(len(rows_idx), dtype=float)
    A = csr_matrix((data, (rows_idx, cols_idx)), shape=(400, 200))
    t0 = time.time()
    res = milp(c=np.zeros(200), integrality=np.ones(200), bounds=Bounds(0, 1),
               constraints=LinearConstraint(A, np.full(400, 2.0), np.full(400, 2.0)),
               options={"presolve": True, "time_limit": float(highs_time_limit)})
    t_hi = time.time() - t0
    hi = dict(
        status_code=int(res.status),
        status={0: "optimal", 1: "limit", 2: "infeasible", 3: "unbounded",
                4: "other"}.get(int(res.status), str(res.status)),
        seconds=round(t_hi, 4),
    )
    if res.status == 0 and res.x is not None:
        H = [T[i] for i in range(200) if res.x[i] > 0.5]
        hi["witness_indices"] = [i for i in range(200) if res.x[i] > 0.5]
        assert len(H) == 100
        assert all(abs(res.x[i] - (1 if res.x[i] > 0.5 else 0)) < 1e-6 for i in range(200))
        hi["witness_lines"] = H

    # Independent direct exactly-2-of-4 CNF over the four C-lines at each point.
    clauses = []
    for p in range(400):
        g = [idx[li] + 1 for li in T if p in geom_lines[li]]
        assert len(g) == 4
        for a, b, c in combinations(range(4), 3):
            clauses.append([-g[a], -g[b], -g[c]])
        for omit1, omit2 in combinations(range(4), 2):
            clauses.append([g[k] for k in range(4) if k not in (omit1, omit2)])
    Solver = load_pysat()
    t1 = time.time()
    with Solver(name="cadical195", bootstrap_with=clauses) as solver:
        sat = bool(solver.solve())
        model = solver.get_model() if sat else None
    t_cad = time.time() - t1
    cad = dict(sat=sat, variables=200, clauses=len(clauses), seconds=round(t_cad, 4))
    if sat and model is not None:
        pos = {v for v in model if v > 0}
        Hc = [T[i] for i in range(200) if (i + 1) in pos]
        assert len(Hc) == 100
        cad["witness_lines"] = Hc
    out = dict(highs=hi, cadical195_direct=cad)
    # If either found a split, verify and record the witness split halves.
    witness = None
    if hi.get("witness_lines"):
        witness = hi["witness_lines"]
    elif cad.get("witness_lines"):
        witness = cad["witness_lines"]
    if witness is not None:
        H = sorted(witness)
        Z = sorted(set(T) - set(H))
        loadsH = loads_of(H, geom_lines)
        loadsZ = loads_of(Z, geom_lines)
        ok = (len(H) == len(set(H)) == 100 and len(Z) == len(set(Z)) == 100
              and all(0 <= li < 400 for li in H + Z)
              and set(loadsH) == {2} and set(loadsZ) == {2}
              and not (set(H) & set(Z)) and set(H) | set(Z) == set(T))
        out["witness"] = dict(H=H, Z=Z, H_size=len(H), Z_size=len(Z),
                              H_loads={str(k): int(v) for k, v in zip(*np.unique(loadsH, return_counts=True))},
                              Z_loads={str(k): int(v) for k, v in zip(*np.unique(loadsZ, return_counts=True))},
                              H_sha256=lines_sha256(H), Z_sha256=lines_sha256(Z),
                              disjoint=not (set(H) & set(Z)), union_is_T=True,
                              verified=bool(ok))
        assert ok, "split witness failed verification"
    return out
