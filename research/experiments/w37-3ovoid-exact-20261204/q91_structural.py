"""Q9.1 for W(3,7), m = 3: exactly what the natural methods can and cannot see.

Nothing here decides Q9.1.  It fixes the *reductions* and proves two
"blindness" statements, i.e. it rules out whole families of arguments.  That
is the honest state of the lane after the threshold work of K1650/K1651.

Notation: Omega = points of W(3,q), v = (q+1)(q^2+1), L = v isotropic lines,
q+1 points per line and q+1 lines per point, A the line-point incidence
matrix, B the adjacency matrix of the collinearity graph (SRG(v, q(q+1),
q-1, q+1) with eigenvalues q(q+1), q-1 (multiplicity f) and -(q+1)
(multiplicity g)), x the characteristic vector of S.

  A. Spectral / equitable form (BKL+ 2007; re-derived and checked here).
     S is an m-ovoid  <=>  A x = m 1  <=>  B x = (q+1)(m 1 - x)
     <=>  x - (m/(q+1)) 1 lies in the eigenspace of s = -(q+1)
     <=>  (S, S^c) is an equitable 2-partition with quotient matrix

              [ (q+1)(m-1)    (q+1)(q+1-m) ]
              [ (q+1)m        (q+1)(q-m)   ]

     and the two hyperplane intersection numbers are, for p in S and p not in S,

              h_in  = 1 + (q+1)(m-1) ,      h_out = m(q+1) .

     Consequences: |N(p) cap S| = (q+1)(m-1) for p in S, and every edge of the
     induced subgraph W[S] lies in exactly m-2 triangles (for m = 3: W[S] is
     16-regular, every edge in exactly one triangle, K_4-free, i.e. a partial
     triple system).  All of this is checked on the stored m-ovoids.

  B. Blindness of the two-weight code / Delsarte LP (computed here).
     C = { (<s,v>)_{s in S} : v in F_q^4 } is a projective two-weight
     [m(q^2+1), 4] code over F_q with weights

              w_out = m(q^2+1) - m(q+1)      (v with v^perp not through S),
              w_in  = m(q^2+1) - 1 - (q+1)(m-1)

     and multiplicities (q-1)(v - |S|), (q-1)|S|.  For every (q,m) in the
     grid below the MacWilliams transform of this weight enumerator has
     non-negative integer coefficients -- *including* the impossible pairs
     (q,m) = (3,1), (7,1), (3,3).  So no code/LP/spectral bound of this shape
     can decide existence.  The structural reason is A: S is 1-tight, its
     projection onto the r-eigenspace vanishes, and the LP bound is exactly
     tight (this is the same blindness recorded for linear methods in K1516,
     K1520, K1604, K1644, now in the code formulation).

  C. Blindness of the 2-ovoid-partition counting (computed here, new).
     Let A_1..A_k, k = (q+1)/2, partition Omega into 2-ovoids (every line has
     exactly 2 points in each A_i; such partitions exist for odd q).  For an
     m-ovoid S with m = 3 set f_i(L) = |S cap L cap A_i|, n_i = |S cap A_i|,
     let a be the number of lines with some f_i = 2, a_i the number of those
     with f_i = 2, a0_i the number of those with f_i = 0, b = L - a, and b_i
     the number of lines with no f_i = 2 and f_i = 0.  Then

              (q+1) n_i = a + a_i - a0_i + b - b_i .                        (*)

     (*) is verified on the *existing* q = 5 3-ovoid (a positive control: the
     identity must not contradict a real object) with
     (n_i) = (28,20,30), a = 91, b = 65, a_i = (39,13,39), a0_i = (27,49,15)
     and 6 n_i = 168, 120, 180.  For q = 7 the same system is solvable
     (a = a_i = a0_i = 0, b_i = 400 - 8 n_i, any n_i >= 0 with sum 150), so the
     4-class count is blind as well.  The naive form 8 n_i = L + a_i - b_i is
     *false* -- it forgets the zero classes of type-(2,1,0,0) lines -- and the
     q = 5 control is what exposed that error; see the log.

Status (recorded, not a proof): the exact 0/1 system A x = 3 1 (400 binaries,
400 equalities, every line exactly 3 points) was handed to HiGHS in
exact_cover_probe.py; no solution was found inside 600 s.  The literature
lower bound of Bamberg-Kelly-Law-Penttila,
m >= (-3 + sqrt(9 + 4 q^r)) / (2(q-1)), is < 1 at r = 2 and says nothing for
W(3,q).  Q9.1 therefore remains open; what a proof must use is a genuinely
integral/structural ingredient, since A, B and C are all blind.

Run:  python q91_structural.py       (exit 0 == every assertion passed)
"""

import itertools
import json
import os
import sys
import time
from fractions import Fraction
from math import comb

import numpy as np
import scipy.sparse as sp
from scipy.optimize import Bounds, LinearConstraint, milp

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "..", "w37-collinearity-isoperimetry-20261204")
sys.path.insert(0, os.path.abspath(BASE))

from geom import is_m_ovoid  # noqa: E402
from iso import WITNESSES, geo, line_loads, recover  # noqa: E402


# ---------------------------------------------------------------- part A

def check_tight_structure(q, m, S):
    """A x = m 1  <=>  B x = (q+1)(m 1 - x) and the two intersection numbers."""
    w = geo(q)
    v = len(w.pts)
    loads = line_loads(w, S)
    assert set(loads) == {m}, sorted(set(loads))
    h_in, h_out = 1 + (q + 1) * (m - 1), m * (q + 1)
    deg_in, deg_out = (q + 1) * (m - 1), (q + 1) * m
    for p in range(v):
        nb = sum(1 for r in w.perp[p] if r != p and r in S)
        assert nb == (deg_in if p in S else deg_out), (q, m, p, nb)
        hyp = sum(1 for r in w.perp[p] if r in S)      # p^perp includes p
        assert hyp == (h_in if p in S else h_out), (q, m, p, hyp)
    # every edge of W[S] lies in exactly m-2 triangles
    tri = {}
    for L in w.iso_idx:
        pts = sorted(set(L) & S)
        assert len(pts) == m
        for a, b in itertools.combinations(pts, 2):
            tri[(a, b)] = tri.get((a, b), 0) + 1
    assert set(tri.values()) == {1}, "edge on two lines"
    lam = {}
    for (a, b) in tri:
        lam[(a, b)] = len({r for r in w.perp[a] if r != a and r in S}
                          & {r for r in w.perp[b] if r != b and r in S})
    assert set(lam.values()) == {m - 2}, sorted(set(lam.values()))
    return dict(size=len(S), edges=sum(comb(x, 2) for x in loads),
                h_in=h_in, h_out=h_out, deg_in=deg_in, deg_out=deg_out,
                lam=m - 2)


def part_a():
    rows = []
    for (q, m, path, key) in WITNESSES:
        assert os.path.exists(path), path
        d = json.load(open(path, encoding="utf-8"))
        blocks = ([v for _, v in sorted(d["parts"].items())] if key == "parts"
                  else [d["points"]])
        for bidx, idx in enumerate(blocks):
            order, S = recover(geo(q), q, m, idx)
            assert S is not None and is_m_ovoid(geo(q), S, m), (q, m, bidx)
            info = check_tight_structure(q, m, S)
            rows.append(dict(q=q, m=m, block=bidx, **info))
            print(f"[A] q={q} m={m} block={bidx}: k={info['size']} "
                  f"deg={info['deg_in']} h=({info['h_in']},{info['h_out']}) "
                  f"lambda'={info['lam']}  (tight/equitable form ok)")
    assert len(rows) == 8, len(rows)
    return rows


# ---------------------------------------------------------------- part B

def krawtchouk(j, wgt, n, q):
    lo, hi = max(0, j - (n - wgt)), min(j, wgt)
    return sum((-1) ** s * (q - 1) ** (j - s) * comb(wgt, s) * comb(n - wgt, j - s)
               for s in range(lo, hi + 1))


def code_macwilliams(q, m):
    """Weight enumerator of the two-weight code and of its MacWilliams dual."""
    n = m * (q * q + 1)
    v = (q + 1) * (q * q + 1)
    w_out, w_in = n - m * (q + 1), n - 1 - (q + 1) * (m - 1)
    m_out, m_in = (q - 1) * (v - n), (q - 1) * n
    dual, nonint = [], []
    for j in range(n + 1):
        val = (krawtchouk(j, 0, n, q) + m_out * krawtchouk(j, w_out, n, q)
               + m_in * krawtchouk(j, w_in, n, q))
        if val % q ** 4:
            nonint.append(j)
        else:
            dual.append(val // q ** 4)
    return dict(q=q, m=m, n=n, weights=(w_out, m_out, w_in, m_in), dual=dual,
                nonint=nonint)


def part_b(grid):
    out = []
    for (q, m) in grid:
        r = code_macwilliams(q, m)
        assert not r["nonint"], (q, m, r["nonint"][:8])
        assert sum(r["dual"]) == q ** (r["n"] - 4), (q, m, sum(r["dual"]))
        assert min(r["dual"]) >= 0, (q, m, min(r["dual"]))
        assert r["dual"][0] == 1, (q, m, r["dual"][0])
        out.append(r)
        print(f"[B] q={q:2d} m={m}: n={r['n']:4d} weights "
              f"({r['weights'][0]}^{r['weights'][1]}, "
              f"{r['weights'][2]}^{r['weights'][3]})  dual enumerator >= 0 "
              f"(min 0, support {sum(1 for x in r['dual'] if x)})")
    return out


# ---------------------------------------------------------------- part C

def class_profiles(w, S, classes):
    """Line profiles with respect to a 2-ovoid partition, and the counts of (*)."""
    k = len(classes)
    L = len(w.iso_idx)
    n_i = [len(S & c) for c in classes]
    a = 0
    a_i = [0] * k
    a0_i = [0] * k
    b = 0
    b_i = [0] * k
    for Lst in w.iso_idx:
        f = [len(set(Lst) & c & S) for c in classes]
        assert sum(f) == 3, f
        assert max(f) <= 2, f
        is_a = (max(f) == 2)
        if is_a:
            a += 1
            for j in range(k):
                if f[j] == 2:
                    a_i[j] += 1
                if f[j] == 0:
                    a0_i[j] += 1
        else:
            b += 1
            if k == 3:
                assert f == [1, 1, 1], f   # (1,1,1): the only other profile
            else:
                assert sorted(f) == [0, 1, 1, 1], f   # (1,1,1,0)
                for j in range(k):
                    if f[j] == 0:
                        b_i[j] += 1
    assert a + b == L, (a, b, L)
    assert sum(a_i) == a, (sum(a_i), a)
    assert sum(a0_i) + 0 == a * (2 if k == 4 else 1), (sum(a0_i), a, k)
    assert sum(b_i) == b * (1 if k == 4 else 0), (sum(b_i), b, k)
    ok = [ (w.q + 1) * n_i[i] == a + a_i[i] - a0_i[i] + b - b_i[i]
           for i in range(k) ]
    return dict(n_i=n_i, a=a, b=b, a_i=a_i, a0_i=a0_i, b_i=b_i, identity=ok)


def build_q5_two_ovoid_partition():
    """Extend the stored q=5 2-ovoid to a full (q+1)/2 = 3-class partition."""
    w = geo(5)
    path = os.path.join(BASE, "..", "w37-k53-20261202", "independent_audit109",
                        "ovoid_q5_m2.json")
    path = os.path.abspath(path)
    assert os.path.exists(path), path
    d = json.load(open(path, encoding="utf-8"))
    _, A1 = recover(w, 5, 2, d["points"])
    assert A1 is not None and is_m_ovoid(w, A1, 2)
    pts = sorted(set(range(len(w.pts))) - A1)
    loc = {p: i for i, p in enumerate(pts)}
    rows, cols = [], []
    for li, L in enumerate(w.iso_idx):
        for p in L:
            if p in loc:
                rows.append(li)
                cols.append(loc[p])
    A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)),
                      shape=(len(w.iso_idx), len(pts)))
    res = milp(c=np.zeros(len(pts)),
               constraints=LinearConstraint(A, np.full(len(w.iso_idx), 2.0),
                                            np.full(len(w.iso_idx), 2.0)),
               integrality=np.ones(len(pts)),
               bounds=Bounds(np.zeros(len(pts)), np.ones(len(pts))),
               options={"time_limit": 300})
    assert res.status == 0, res.message
    A2 = {pts[i] for i in range(len(pts)) if round(res.x[i]) == 1}
    A3 = set(pts) - A2
    classes = [A1, A2, A3]
    for c in classes:
        assert is_m_ovoid(w, c, 2)
    assert len(set().union(*classes)) == len(w.pts)
    assert all(len(set(L) & c) == 2 for L in w.iso_idx for c in classes)
    return w, classes


def part_c():
    # positive control: q = 5, m = 3 (a 3-ovoid of W(3,5) exists)
    w, classes = build_q5_two_ovoid_partition()
    d = json.load(open(os.path.abspath(os.path.join(
        BASE, "..", "w37-k53-20261202", "independent_audit109",
        "ovoid_q5_m3.json")), encoding="utf-8"))
    _, S5 = recover(w, 5, 3, d["points"])
    assert S5 is not None and is_m_ovoid(w, S5, 3)
    c5 = class_profiles(w, S5, classes)
    assert all(c5["identity"]), c5
    assert c5["a"] == 91 and c5["b"] == 65, (c5["a"], c5["b"])
    assert (w.q + 1) == 6 and [6 * x for x in c5["n_i"]] == [168, 120, 180]
    print(f"[C] q=5 m=3 (exists): n_i={c5['n_i']} a={c5['a']} b={c5['b']} "
          f"a_i={c5['a_i']} a0_i={c5['a0_i']}  -> 6 n_i = "
          f"{[6 * x for x in c5['n_i']]} and (*) holds: {c5['identity']}")

    # q = 7: the same system is satisfiable, so the 4-class count is blind
    q, m, k, L = 7, 3, 4, 400
    # a = 0 branch: b = L, a_i = a0_i = 0, b_i = L - 8 n_i, any n_i >= 0, sum 150
    for n in ([50, 50, 50, 0], [38, 38, 37, 37], [42, 42, 42, 24]):
        b_i = [L - (q + 1) * x for x in n]
        assert all(x >= 0 for x in b_i), (n, b_i)
        assert sum(b_i) == L and sum(n) == 150, (n, b_i)
        assert all((q + 1) * n[i] == 0 + 0 - 0 + L - b_i[i] for i in range(k))
    print(f"[C] q=7 m=3: a=0 branch is consistent for e.g. n={[50,50,50,0]} "
          f"(b_i={[0,0,0,400]}), so (*) gives no contradiction")
    return c5


# --------------------------------------------------------------------- main

def main():
    t0 = time.time()
    print("== A: m-ovoid <=> equitable 2-partition / two-intersection set")
    out = {"tight": part_a()}

    print("\n== B: the two-weight code LP is blind for every (q,m) in the grid")
    grid = ([(q, m) for q in (3, 5, 7, 9) for m in range(1, q + 1)]
            + [(11, 3), (11, 6), (13, 3), (13, 7)])
    out["code"] = part_b(grid)
    print(f"[B] {len(grid)} parameter pairs: the MacWilliams dual enumerator is "
          f"non-negative and integral in every case (blind)")

    print("\n== C: the 2-ovoid-partition counting is blind too")
    out["partition_count"] = part_c()

    out["seconds"] = round(time.time() - t0, 1)
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "q91_structural.json"), "w",
              encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False, default=str)
    print(f"\nwrote output/q91_structural.json  ({out['seconds']} s)")
    print("Q9.1 remains OPEN: A, B and C are blind, no 3-ovoid found or excluded")
    print("ALL ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
