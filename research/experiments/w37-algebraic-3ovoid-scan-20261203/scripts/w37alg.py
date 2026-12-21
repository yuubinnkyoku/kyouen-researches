"""Shared machinery for the algebraic 3-ovoid scan on W(3,7).

Reuses research/experiments/w37-polar-line-histogram-20261203/scripts/w37geom.py
(points = sorted canonical vectors, 400 points; 400 isotropic lines; 2450 polar lines).

Conventions fixed here
----------------------
* point id  = index in the sorted list of canonical vectors (first nonzero coordinate 1);
* `planes`  = the 400 hyperplanes of PG(3,7) (each with 57 points), stored both as
              frozensets of point ids and as bit masks;
* a *candidate* is a subset S of the 400 points, encoded as a Python int bitmask
  (bit p set <=> point p in S) and/or as a numpy boolean vector of length 400;
* `profile(S)` = the multiset { |S n L| : L one of the 400 isotropic lines };
  a 3-ovoid is a candidate whose profile is exactly {3:400} (which forces |S| = 150,
  since sum_L |S n L| = 8|S| = 3*400).

Character table: chi = quadratic character of F_7, chi(0) = 0, chi(x) = +1 for
x in {1,2,4} (the three nonzero squares), -1 for x in {3,5,6}.
"""

from __future__ import annotations

import json
import os
import sys
from collections import Counter

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
_GEOM_DIR = os.path.abspath(
    os.path.join(_HERE, "..", "..", "w37-polar-line-histogram-20261203", "scripts")
)
if _GEOM_DIR not in sys.path:
    sys.path.insert(0, _GEOM_DIR)

sys.dont_write_bytecode = True  # keep the reused experiment's tree untouched (.pyc)
import w37geom as _wg  # noqa: E402  (the reused, pre-existing model)

OUT = os.path.abspath(os.path.join(_HERE, "..", "output"))
CONTROL = os.path.abspath(
    os.path.join(
        _HERE,
        "..",
        "..",
        "w37-k53-20261202",
        "independent_audit101",
        "audit_movoid_q7_m2_verified.json",
    )
)

Q = 7
N = 400
NPOLAR = 2450

# chi = quadratic character of F_7 (three nonzero squares 1,2,4)
CHI = np.zeros(Q, dtype=np.int64)
for _v in (1, 2, 4):
    CHI[_v] = 1
for _v in (3, 5, 6):
    CHI[_v] = -1

SQUARES = frozenset((1, 2, 4))


# --------------------------------------------------------------------------- #
# geometry
# --------------------------------------------------------------------------- #
class Geom:
    def __init__(self, build_=True):
        if build_:
            self.points, self.iso, self.polar = _wg.build(Q)
        self.pts = self.points
        self.n = len(self.pts)
        self.pts_arr = np.array(self.pts, dtype=np.int64)
        self.iso = [tuple(sorted(L)) for L in self.iso]
        self.polar = [tuple(sorted(L)) for L in self.polar]
        self.iso_idx = np.array(self.iso, dtype=np.int64)      # (400, 8)
        self.iso_masks = [sum(1 << p for p in L) for L in self.iso]
        self.polar_masks = [sum(1 << p for p in L) for L in self.polar]
        self.all_points_mask = (1 << self.n) - 1
        # incidence matrix (400 lines x 400 points), int8
        self.inc = np.zeros((len(self.iso), self.n), dtype=np.int8)
        for i, L in enumerate(self.iso):
            self.inc[i, list(L)] = 1
        self.planes = None

    # ---- planes (hyperplanes) -------------------------------------------- #
    def build_planes(self):
        """The 400 hyperplanes of PG(3,7): zero sets of the 400 (dual) points."""
        seen = {}
        for v in self.pts:
            zero = tuple(
                i
                for i in range(self.n)
                if sum(a * b for a, b in zip(v, self.pts[i])) % Q == 0
            )
            seen.setdefault(zero, v)
        self.planes = sorted(seen)
        self.plane_masks = [sum(1 << p for p in P) for P in self.planes]
        return self.planes

    def plane_through(self):
        """for each point, the 57 planes containing it (as sorted id tuples)."""
        at = [[] for _ in range(self.n)]
        for li, P in enumerate(self.planes):
            for p in P:
                at[p].append(li)
        return at


_GEOM = None


def geom() -> Geom:
    global _GEOM
    if _GEOM is None:
        _GEOM = Geom()
    return _GEOM


# --------------------------------------------------------------------------- #
# profiles
# --------------------------------------------------------------------------- #
def profile_mask(g: Geom, mask: int) -> Counter:
    """|S n L| histogram over the 400 isotropic lines, S given as a bitmask."""
    return Counter(bin(mask & lm).count("1") for lm in g.iso_masks)


def counts_np(g: Geom, mask: np.ndarray) -> np.ndarray:
    """mask: (400,) bool or (400,k) bool -> per-line counts (400,) or (400,k)."""
    return mask[g.iso_idx].sum(axis=1)


def summarize(counts) -> dict:
    """Summary of one candidate's per-line counts."""
    c = np.asarray(counts)
    hist = Counter(int(x) for x in c.tolist())
    return {
        "min": int(c.min()),
        "max": int(c.max()),
        "hist": {str(k): v for k, v in sorted(hist.items())},
        "bad_lines": int((c != 3).sum()),
        "is_3ovoid": bool((c == 3).all()),
    }


def size_of(mask: int) -> int:
    return bin(mask).count("1")


def mask_of(ids) -> int:
    m = 0
    for p in ids:
        m |= 1 << p
    return m


def np_of(mask: int, n: int = N) -> np.ndarray:
    a = np.zeros(n, dtype=bool)
    for p in range(n):
        if mask >> p & 1:
            a[p] = True
    return a


# --------------------------------------------------------------------------- #
# positive control
# --------------------------------------------------------------------------- #
def positive_control(g: Geom) -> dict:
    """Replay the verified 2-ovoid witness; must give |S n L| = 2 on all 400 lines."""
    with open(CONTROL, encoding="utf-8") as fh:
        d = json.load(fh)
    S = set(int(p) for p in d["2ovoid_points"])
    m = mask_of(sorted(S))
    prof = profile_mask(g, m)
    ok = (len(S) == 100) and (prof == Counter({2: 400}))
    S6 = set(range(g.n)) - S
    prof6 = profile_mask(g, mask_of(sorted(S6)))
    rec = {
        "witness": os.path.relpath(CONTROL, os.path.abspath(os.path.join(OUT, ".."))),
        "size": len(S),
        "iso_profile": dict(prof),
        "polar_profile": dict(
            Counter(len(S & set(L)) for L in g.polar)
        ),
        "complement_size": len(S6),
        "complement_iso_profile": dict(prof6),
        "PASS_2_per_line_on_all_400": ok,
    }
    if not ok:
        raise SystemExit(f"POSITIVE CONTROL FAILED: {rec}")
    return rec


# --------------------------------------------------------------------------- #
# homogeneous forms
# --------------------------------------------------------------------------- #
def monomials(d: int, nv: int = 4):
    """all exponent tuples of degree d in nv variables (lexicographic)."""
    out = []

    def rec(pre, left, idx):
        if idx == nv - 1:
            out.append(tuple(pre + [left]))
            return
        for e in range(left + 1):
            rec(pre + [e], left - e, idx + 1)

    rec([], d, 0)
    return out


def vandermonde(g: Geom, d: int, pts=None) -> tuple:
    """(monomial list, V) with V[i,k] = monomial_k(point_i) mod 7, shape (400, nmono)."""
    M = monomials(d)
    P = g.pts_arr if pts is None else np.asarray(pts, dtype=np.int64)
    V = np.ones((P.shape[0], len(M)), dtype=np.int64)
    for k, ex in enumerate(M):
        for j in range(4):
            if ex[j]:
                V[:, k] = V[:, k] * pow_small(P[:, j], ex[j])
    return M, V % Q


def pow_small(a: np.ndarray, e: int) -> np.ndarray:
    out = np.ones_like(a)
    for _ in range(e):
        out = out * a
    return out % Q


def eval_form(V: np.ndarray, coeffs: np.ndarray) -> np.ndarray:
    """V: (400,nmono) mod 7; coeffs: (nmono,) or (nmono,k) -> values (400,) or (400,k)."""
    return (V @ coeffs) % Q


def rand_coeffs(rng, nmono, k):
    return rng.integers(0, Q, size=(nmono, k), dtype=np.int64)


# --------------------------------------------------------------------------- #
# io
# --------------------------------------------------------------------------- #
def dump(name: str, obj: dict):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=False)
        fh.write("\n")
    return path


def banner(title: str):
    print("=" * 78)
    print(title)
    print("=" * 78)
