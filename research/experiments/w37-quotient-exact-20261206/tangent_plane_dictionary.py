"""The tangent-plane dictionary at a fixed point, and the p3_01 pair count.

K1738 used the plane Pi = ker(g-1) of a (2,1,1) element: Pi is tangent, its
radical is the point r, and the eight isotropic lines inside Pi are the spokes
through r.  Nothing in that argument needs every point of Pi to be fixed.  What
it needs is:

  (T1) Pi = q^perp is tangent with radical q, so the only isotropic lines inside
       Pi are the eight lines through q;
  (T2) the polar map X -> l_X = X^perp cap Pi sends the (q^3) points outside Pi
       onto the lines of Pi not through q, seven points per line;
  (T3) for P in Pi, P != q, the seven isotropic lines L with L cap Pi = {P} map
       L \\ Pi bijectively onto the seven lines of Pi through P other than the
       spoke Pq.

Then for a g-invariant 3-ovoid S with T = S cap Pi and C = {l_X : X in S \\ Pi},

    3 = |S cap L| = [P in T] + #{l in C : P in l} = [P in T] + c_P

for every P != q, and summing C(c_P, 2) over P != q counts the pairs of lines
of C, giving C(|C|, 2).  If q is not in S then |T| is forced by the spokes and
|C| by |S| = 150, and the two sides disagree.

For the order-3 class p3_01 the fixed points split as an 8-point line P(E_1)
plus two isolated points q2, q4, and each of the sixteen fixed lines carries
exactly two fixed points, so the fixed-line lemma forces S to avoid every fixed
point.  Taking q = q2 the hypothesis of the argument holds and the count gives

    |T| = 24,  |C| = 18,  sum = 24*1 + 32*3 = 120  !=  153 = C(18,2).

This script checks (T1)-(T3) and the pair identity for q = q2, q4 on p3_01, and
for q = r on q7_211a as a consistency check on the (2,1,1) case.
"""
import json
from itertools import product
from pathlib import Path

Q = 7
HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "w37-odd-order-symmetry-20261206" / "output"


def bilin(x, y, q=Q):
    return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % q


def canon(v, q=Q):
    for x in v:
        if x % q:
            inv = pow(x, q - 2, q)
            return tuple((y * inv) % q for y in v)
    raise ValueError


def geometry(q=Q):
    pts = sorted({canon(v, q) for v in product(range(q), repeat=4) if any(v)})
    pos = {p: i for i, p in enumerate(pts)}
    lines = set()
    for i, a in enumerate(pts):
        for b in pts[i + 1:]:
            if bilin(a, b, q) == 0:
                span = set()
                for s in range(q):
                    for t in range(q):
                        if s or t:
                            span.add(pos[canon(tuple((s * a[k] + t * b[k]) % q
                                                     for k in range(4)), q)])
                if len(span) == q + 1:
                    lines.add(frozenset(span))
    return pts, sorted(lines, key=sorted), pos


def apply(m, x, q=Q):
    return tuple(sum(m[4 * i + k] * x[k] for k in range(4)) % q for i in range(4))


def check(name, m, q, pts, lines, pos):
    Pi = frozenset(Y for Y in range(len(pts)) if bilin(pts[q], pts[Y]) == 0)
    assert len(Pi) == 57, len(Pi)
    assert q in Pi
    # (T1) radical of Pi is q, and the isotropic lines inside Pi are the spokes
    rad = [p for p in Pi if all(bilin(pts[p], pts[y]) == 0 for y in Pi)]
    assert rad == [q], (name, rad)
    inside = [li for li, L in enumerate(lines) if L <= Pi]
    spokes = [li for li in inside if q in lines[li]]
    assert len(inside) == 8 and len(spokes) == 8, (len(inside), len(spokes))
    # every spoke is g-invariant
    pp = [pos[canon(apply(m, x))] for x in pts]
    lindex = {s: i for i, s in enumerate(lines)}
    lp = [lindex[frozenset(pp[i] for i in s)] for s in lines]
    spokes_fixed = all(lp[li] == li for li in spokes)

    # lines of the projective plane Pi, split by whether they pass through q
    plane_lines = set()
    idx = sorted(Pi)
    for i in idx:
        for j in idx:
            if i < j:
                span = set()
                for s in range(Q):
                    for t in range(Q):
                        if s or t:
                            span.add(pos[canon(tuple((s * pts[i][k] + t * pts[j][k]) % Q
                                                     for k in range(4)))])
                if len(span) == Q + 1 and span <= Pi:
                    plane_lines.add(frozenset(span))
    others = [L for L in plane_lines if q not in L]
    assert (len(plane_lines), len(others)) == (57, 49), (len(plane_lines), len(others))

    # (T2) the polar map off Pi
    fibers = {}
    for X in range(len(pts)):
        if X in Pi:
            continue
        lx = frozenset(Y for Y in Pi if bilin(pts[X], pts[Y]) == 0)
        assert len(lx) == Q + 1 and lx in plane_lines, (X, len(lx))
        fibers.setdefault(lx, []).append(X)
    assert set(fibers) == set(others), (len(fibers), len(others))
    sizes = {len(v) for v in fibers.values()}
    assert sizes == {Q}, sizes
    # fibres are g-invariant sets (g need not act transitively on them here)
    ginv = all({pp[x] for x in pre} == set(pre) for pre in fibers.values())

    # (T3) the bijection for every P != q
    bij, checked = True, 0
    for P in idx:
        if P == q:
            continue
        for li, L in enumerate(lines):
            if P in L and len(L & Pi) == 1:
                off = sorted(L - Pi)
                imgs = {frozenset(Y for Y in Pi if bilin(pts[X], pts[Y]) == 0)
                        for X in off}
                targets = {l for l in others if P in l}
                if imgs != targets or len(imgs) != Q or len(targets) != Q:
                    bij = False
                checked += 1
    # pair identity on the real plane
    sample = others[:18]
    rows = [{P: sum(1 for l in sample if P in l) for P in idx if P != q}]
    pair_sum = sum(v * (v - 1) // 2 for v in rows[0].values())
    assert pair_sum == 18 * 17 // 2, pair_sum

    print(f"{name} q={q}: Pi 57, radical q, spokes 8 (all g-fixed {spokes_fixed}), "
          f"fibres 49x7 g-invariant {ginv}, (T3) {checked} lines bijective {bij}, "
          f"pair identity {pair_sum}")
    return dict(name=name, q=q, spokes_fixed=spokes_fixed, fibers_g_invariant=ginv,
                T3_checked=checked, T3_bijection=bij, pair_identity=pair_sum)


def main():
    pts, lines, pos = geometry()
    reps = {}
    for f in ("classes.json", "extra_classes.json"):
        d = json.load(open(SRC / f))
        rows = d["classes"] if isinstance(d, dict) else d
        for r in rows:
            reps[r["name"]] = [x for row in r["matrix"] for x in row]

    out = {"checks": []}
    for name, qpts in (("p3_01", None), ("q7_211a", None)):
        m = reps[name]
        pp = [pos[canon(apply(m, x))] for x in pts]
        fixed = [i for i in range(len(pts)) if pp[i] == i]
        if name == "p3_01":
            # q2 and q4 are the isolated fixed points (not on the 8-point line)
            iso = [p for p in fixed
                   if sum(1 for r in fixed
                          if bilin(pts[p], pts[r]) == 0) == 9]
            assert len(iso) == 2, iso
            targets = iso
        else:
            # the radical point of the fixed plane
            targets = [p for p in fixed
                       if all(bilin(pts[p], pts[y]) == 0 for y in fixed)]
        for q in targets:
            out["checks"].append(check(name, m, q, pts, lines, pos))

    # the arithmetic, single branch for p3_01 because S avoids every fixed point
    out["p3_01_count"] = dict(T=24, C=18, forced=24 * 1 + 32 * 3,
                              required=18 * 17 // 2,
                              contradiction=(24 * 1 + 32 * 3 != 18 * 17 // 2))
    print(f"p3_01: |T| = 24, |C| = 18, {24*1 + 32*3} != {18*17//2} -> "
          f"excluded {24*1 + 32*3 != 18*17//2}")
    json.dump(out, open(HERE / "output" / "tangent_plane_dictionary.json", "w"),
              indent=1)


if __name__ == "__main__":
    main()
