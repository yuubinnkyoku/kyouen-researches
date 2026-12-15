#!/usr/bin/env python3
"""rectlin.py -- RECT-LIN: linear-algebra exclusion test for the 7-vertex
tri/rect polytope types enumerated by polytope7.py, plus n=5,6 consistency.

Necessary conditions used (all proved / cited in K2382 + session lemmas):
  R1 (RECT-DIAG, K2382): every rectangular face with boundary cycle
      (q0,q1,q2,q3) forces q0+q2 = q1+q3 in L (parallelogram; cyclic is
      automatic on a sphere, so the face is a rectangle).
  R2 (distinctness): the 7 on-points are pairwise distinct.
  R3 (no 3 collinear): a line meets the circumsphere in <= 2 points, so
      no 3 distinct on-points are collinear.

Test: build the integer relation matrix M (rows = R1 relations,
columns = 7 vertices, each row sums to 0).  Any vector c in the
Q-row-space of M is a FORCED affine dependence  sum_v c_v q_v = 0
(forced for every realization in every lattice L).  Forced dependences
with support size 2 contradict R2 (coincidence) and support size 3
contradict R3 (collinear).  Such a type is EXCLUDED for every rank-3
lattice.  Absence of small-support forced dependences does NOT imply
realizability (open).

Cross-checks:
  - contracted cube (unique (2,4) type) must be EXCLUDED (K2382
    CONTRACTED-CUBE-IMPOSSIBLE: 4 relations force A = C).
  - box-minus-corner ((4,3) type) must be OPEN-LIN (K2382 excluded it
    geometrically via orthogonality, not linearly).
  - square pyramid (n=5, realizable: r=5 in ach(3)) must be OPEN-LIN.
"""
import json
import itertools
from fractions import Fraction


def rref(mat):
    """Row-reduce a list of lists of Fraction; returns (rows, pivots)."""
    m = [row[:] for row in mat]
    nrows = len(m)
    ncols = len(m[0]) if m else 0
    pivots = []
    r = 0
    for c in range(ncols):
        p = None
        for i in range(r, nrows):
            if m[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        pv = m[r][c]
        m[r] = [x / pv for x in m[r]]
        for i in range(nrows):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        pivots.append(c)
        r += 1
        if r == nrows:
            break
    return m[:r], pivots


def in_rowspace(rows, target):
    """Is target (list of Fraction) in the row space of rows?"""
    if not rows:
        return all(x == 0 for x in target)
    aug = [row[:] + [Fraction(0)] for row in rows]
    t = [Fraction(x) for x in target]
    # solve sum lambda_i row_i = target via rref of transpose-free gauss
    n = len(rows)
    # build system: unknowns lambda_0..n-1; equations per column
    ncols = len(rows[0])
    sysm = [[rows[i][c] for i in range(n)] + [t[c]] for c in range(ncols)]
    red, piv = rref(sysm)
    for row in red:
        if all(x == 0 for x in row[:n]) and row[n] != 0:
            return False
    return True


def kernel_basis(rows, ncols):
    """Basis of the kernel (solutions x with rows·x = 0), as lists."""
    if not rows:
        return [[Fraction(1) if i == j else Fraction(0)
                 for i in range(ncols)] for j in range(ncols)]
    aug = [row[:] + [Fraction(0)] for row in rows]
    red, piv = rref(aug)
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = [Fraction(0)] * ncols
        v[f] = Fraction(1)
        for r, p in enumerate(piv):
            v[p] = -red[r][f]
        basis.append(v)
    return basis


def analyze(name, n, faces, degrees, F3, F4):
    """Run the RECT-LIN test on one type.  Returns result dict."""
    rects = [f for f in faces if len(f) == 4]
    tris = [f for f in faces if len(f) == 3]
    assert len(rects) == F4 and len(tris) == F3
    rows = []
    rels = []
    for f in rects:
        row = [Fraction(0)] * n
        row[f[0]] += 1
        row[f[2]] += 1
        row[f[1]] -= 1
        row[f[3]] -= 1
        rows.append(row)
        rels.append((f[0], f[2], f[1], f[3]))
    red, piv = rref(rows) if rows else ([], [])
    rank = len(red)
    # pair test: forced coincidence
    pair_wit = None
    for i, j in itertools.combinations(range(n), 2):
        t = [Fraction(0)] * n
        t[i], t[j] = Fraction(1), Fraction(-1)
        if in_rowspace(red, t):
            pair_wit = (i, j)
            break
    # triple test: forced collinearity (support exactly 3 within a triple)
    trip_wit = None
    if pair_wit is None:
        for i, j, k in itertools.combinations(range(n), 3):
            # find v in rowspace supported inside {i,j,k}, all 3 nonzero
            sol = small_support(red, n, (i, j, k))
            if sol is not None:
                trip_wit = ((i, j, k), sol)
                break
    ker = kernel_basis(red, n) if red else \
        [[Fraction(1) if a == b else Fraction(0) for a in range(n)]
         for b in range(n)]
    if pair_wit:
        verdict = "EXCLUDED-LIN-COINCIDE"
    elif trip_wit:
        verdict = "EXCLUDED-LIN-COLLINEAR"
    elif F4 == 0:
        verdict = "OPEN-NORECT"
    else:
        verdict = "OPEN-LIN"
    return {
        "name": name, "n": n, "F3": F3, "F4": F4, "degrees": degrees,
        "rect_relations": rels, "rank": rank, "kerneldim": len(ker),
        "pair_witness": pair_wit,
        "triple_witness": (trip_wit[0], [str(x) for x in trip_wit[1]])
        if trip_wit else None,
        "verdict": verdict,
    }


def small_support(red, n, triple):
    """Find nonzero v in rowspace of red with support inside triple and
    all three coordinates nonzero; return v or None."""
    if not red:
        return None
    r = len(red)
    # unknowns lambda_0..r-1; zero out coordinates outside triple
    outside = [c for c in range(n) if c not in triple]
    sysm = []
    for c in outside:
        sysm.append([red[i][c] for i in range(r)] + [Fraction(0)])
    if not sysm:
        sysm = [[Fraction(0)] * r + [Fraction(0)]]
    sols = nullspace_affine(sysm, r)
    for lam in sols:
        v = [sum(lam[i] * red[i][c] for i in range(r)) for c in range(n)]
        if any(x != 0 for x in v):
            if all(v[c] != 0 for c in triple):
                return v
    return None


def nullspace_affine(sysm, nvars):
    """Basis of solutions of the homogeneous system sysm (augmented col
    is all-zero)."""
    red, piv = rref(sysm)
    free = [c for c in range(nvars) if c not in piv]
    out = []
    for f in free:
        v = [Fraction(0)] * nvars
        v[f] = Fraction(1)
        for r_, p in enumerate(piv):
            v[p] = -red[r_][f]
        out.append(v)
    return out


def fmt_vec(v):
    return "(" + ",".join(str(x) for x in v) + ")"


def main():
    with open("polytope7-log.json") as f:
        log = json.load(f)
    results = []
    checks = 0
    failures = []

    def chk(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append(msg)
            print("FAIL: " + msg, flush=True)

    for n, key in ((5, "trirect_5"), (6, "trirect_6"), (7, "trirect_7")):
        for idx, t in enumerate(log[key]):
            res = analyze(f"n{n}-t{idx}", n, t["faces"], t["degrees"],
                          t["F3"], t["F4"])
            results.append(res)
            print(f"{res['name']}: (F3,F4)=({t['F3']},{t['F4']}) "
                  f"deg={t['degrees']} rank={res['rank']} "
                  f"kerdim={res['kerneldim']} -> {res['verdict']}"
                  + (f" pair={res['pair_witness']}" if res['pair_witness']
                     else "")
                  + (f" trip={res['triple_witness'][0]}"
                     if res['triple_witness'] else ""), flush=True)

    # ---------- cross-checks ----------
    by_name = {r["name"]: r for r in results}
    from polytope7 import Graph, canonical_form

    def mask_index(edge_list):
        g7 = Graph(7, 0)
        m = 0
        for (i, j) in edge_list:
            m |= g7.bit(i, j)
        cf = canonical_form(Graph(7, m))
        hits = [k for k, t in enumerate(log["trirect_7"])
                if t["mask"] == cf]
        assert len(hits) == 1
        return hits[0]

    # contracted cube: unique (2,4) type; identify by graph
    cc_edges = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 3), (1, 5), (2, 4),
                (2, 5), (3, 6), (4, 6), (5, 6)]
    i_cc = mask_index(cc_edges)
    cc = by_name[f"n7-t{i_cc}"]
    chk(cc["F3"] == 2 and cc["F4"] == 4, "contracted cube (F3,F4)")
    chk(cc["verdict"] == "EXCLUDED-LIN-COINCIDE",
        "contracted cube must be linearly excluded (K2382)")
    # box-minus-corner: identify by graph
    bmc_edges = [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (0, 4), (2, 4),
                 (1, 5), (2, 5), (3, 6), (4, 6), (5, 6)]
    i_bmc = mask_index(bmc_edges)
    bmc = by_name[f"n7-t{i_bmc}"]
    chk(bmc["F3"] == 4 and bmc["F4"] == 3, "box-minus-corner (F3,F4)")
    chk(bmc["verdict"] == "OPEN-LIN",
        "box-minus-corner is excluded geometrically, not linearly")
    # square pyramid: n=5 (4,1) realizable (r=5 in ach(3))
    pyr = [r for r in results if r["n"] == 5 and r["F3"] == 4
           and r["F4"] == 1]
    chk(len(pyr) == 1, "expected exactly one n=5 (4,1) type")
    if pyr:
        chk(pyr[0]["verdict"] == "OPEN-LIN",
            "square pyramid is realizable; must not be linearly excluded")

    # ---------- Part T: RECT-TAU lemma (session lemma) ----------
    # Rect facet R={a,b,c,d} (cyclic), center m=(a+c)/2, c0 = m + tau*n
    # with n a normal of R's plane.  Point reflection rho(x)=a+c-x=2m-x
    # maps L to L (a+c in L).  Exact identity:
    #     |rho(e)-c0|^2 - |e-c0|^2 = 4*tau*h_e,  h_e=(e-m).n.
    # Empty sphere forces |rho(e)-c0|^2 >= R^2, i.e. tau*h_e >= 0.
    # tau = 0 => rho preserves the sphere and is fixed-point-free on
    # S\R when m not in L => |S|-4 even => r odd => tau != 0, and with
    # h_e > 0 (interior side) tau > 0.
    import itertools as _it
    from fractions import Fraction as F

    def vadd(x, y):
        return tuple(a - 0 + b for a, b in zip(x, y))

    def vsub(x, y):
        return tuple(a - b for a, b in zip(x, y))

    def dot(x, y):
        return sum(a * b for a, b in zip(x, y))

    def cross(u, v):
        return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2],
                u[0] * v[1] - u[1] * v[0])

    def vscale(s, x):
        return tuple(s * a for a in x)

    def vF(x):
        return tuple(F(a) for a in x)

    vecs = [u for u in _it.product(range(-1, 2), repeat=3)
            if any(c != 0 for c in u)]
    taus = [F(-3, 2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(3, 2)]
    ident = 0
    for u in vecs:
        for v in vecs:
            if dot(u, v) != 0 or cross(u, v) == (0, 0, 0):
                continue
            n = cross(u, v)
            a = (0, 0, 0)
            b, c, d = u, vadd(u, v), v
            m = vscale(F(1, 2), vadd(a, c))
            for tau in taus:
                c0 = vadd(m, vscale(tau, vF(n)))
                R2 = dot(vsub(vF(b), c0), vsub(vF(b), c0))
                for e in _it.product(range(-1, 2), repeat=3):
                    h = dot(vsub(vF(e), m), vF(n))
                    if h == 0:
                        continue
                    rho_e = vsub(vscale(2, m), vF(e))
                    lhs = dot(vsub(rho_e, c0), vsub(rho_e, c0))
                    rhs = dot(vsub(vF(e), c0), vsub(vF(e), c0)) \
                        + 4 * tau * h
                    chk(lhs == rhs, f"RECT-TAU identity u={u} v={v}")
                    ident += 1
    chk(ident >= 2000, f"RECT-TAU identity count {ident}")

    # tau = 0: rho preserves the sphere; fixed point is m, not in L
    m0 = (F(1, 2), F(1, 2), F(0))
    R2 = F(1, 2)
    for p in [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (2, 0, 0),
              (0, 2, 0), (1, 1, 1)]:
        rho_p = vsub(vscale(2, m0), vF(p))
        on = dot(vsub(vF(p), m0), vsub(vF(p), m0)) == R2
        rho_on = dot(vsub(rho_p, m0), vsub(rho_p, m0)) == R2
        chk(on == rho_on, "tau=0 rho preserves sphere")
    chk(any(x.denominator != 1 for x in m0), "tau=0 fixed point m not in L")

    # cube witness (Z^3, r=8): face z=1, tau=-1/2 < 0, all non-facet
    # vertices have h_e < 0, so tau*h_e > 0: reflected points outside
    mC = (F(1, 2), F(1, 2), F(1))
    nC = (0, 0, 1)
    c0C = (F(1, 2), F(1, 2), F(1, 2))
    tauC = F(-1, 2)
    R2C = dot(vsub((0, 0, 1), c0C), vsub((0, 0, 1), c0C))
    for e in [(x, y, 0) for x in (0, 1) for y in (0, 1)]:
        h = dot(vsub(vF(e), mC), vF(nC))
        chk(tauC * h > 0, "cube tau*h>0")
        rho_e = vsub(vscale(2, mC), vF(e))
        chk(dot(vsub(rho_e, c0C), vsub(rho_e, c0C)) > R2C,
            "cube reflected vertex strictly outside")

    # pyramid counterexample orientation: base z=0 square (0,0,0),
    # (2,0,0),(2,2,0),(0,2,0), apex (1,1,1): c0=(1,1,-1/2)=m+(-1/2)n,
    # tau*h_apex = -1/2 < 0 => reflected apex strictly INSIDE: any
    # sphere with tau*h_e < 0 has the reflected lattice point inside,
    # so emptiness forces tau*h_e >= 0.
    mP = (F(1), F(1), F(0))
    nP = (0, 0, 1)
    c0P = (F(1), F(1), F(-1, 2))
    tauP = F(-1, 2)
    R2P = dot(vsub((0, 0, 0), c0P), vsub((0, 0, 0), c0P))
    chk(R2P == F(9, 4), "pyramid R2")
    apex = (1, 1, 1)
    chk(dot(vsub(vF(apex), c0P), vsub(vF(apex), c0P)) == R2P,
        "pyramid apex on sphere")
    hP = dot(vsub(vF(apex), mP), vF(nP))
    chk(tauP * hP < 0, "pyramid tau*h<0")
    rho_apex = vsub(vscale(2, mP), vF(apex))
    chk(rho_apex == (F(1), F(1), F(-1)), "pyramid reflection point")
    chk(dot(vsub(rho_apex, c0P), vsub(rho_apex, c0P)) < R2P,
        "pyramid reflected apex strictly inside (empty violation)")
    chk(dot(vsub((1, 1, 0), c0P), vsub((1, 1, 0), c0P)) < R2P,
        "pyramid (1,1,0) also inside: not a Delaunay cell")

    # ---------- summary ----------
    n7 = [r for r in results if r["n"] == 7]
    verdicts = {}
    for r in n7:
        verdicts.setdefault(r["verdict"], []).append(
            (r["name"], (r["F3"], r["F4"])))
    print("\n=== n=7 summary ===", flush=True)
    for v, lst in sorted(verdicts.items()):
        print(f"{v}: {len(lst)}", flush=True)
        for nm, ff in sorted(lst, key=lambda x: (x[1], x[0])):
            print(f"    {nm} (F3,F4)={ff}", flush=True)

    out = {"results": results, "checks": checks, "failures": failures}
    with open("rectlin-log.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print(f"\nchecks={checks} failures={len(failures)}", flush=True)
    return 0 if not failures else 1


if __name__ == "__main__":
    import sys
    sys.exit(main())
