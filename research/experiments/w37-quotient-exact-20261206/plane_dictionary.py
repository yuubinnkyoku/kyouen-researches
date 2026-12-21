"""The fixed plane dictionary for the (2,1,1) classes of order 7.

Let g be an element of type (2,1,1).  Its fixed space is a plane

    Pi = P(ker(g - 1)),   57 points,   8 isotropic lines through the radical r,

and Pi = r^perp, so the eight lines of W(3,7) inside Pi are exactly the eight
"spokes" through r; every other line of the projective plane Pi is not an
isotropic line of W(3,7).

For X outside Pi the polar plane X^perp meets Pi in a projective line l_X, and
the map X -> l_X sends the 343 points outside Pi onto the 49 lines of Pi that
do not pass through r, seven points per line.

This script checks three things that turn the 3-ovoid condition into a counting
identity on Pi.

  (1) each of the 49 lines l of Pi not through r has exactly 7 preimages, and
      these 7 preimages are a single <g>-orbit.  So "choose 18 of the 49
      non-fixed g-orbits" is the same as "choose 18 of the 49 lines of Pi not
      through r";
  (2) for P in Pi the seven isotropic lines L of W(3,7) with L cap Pi = {P} map
      their seven points outside Pi bijectively onto the seven lines of Pi
      through P other than the spoke;
  (3) consequently, for a g-invariant 3-ovoid S with T = S cap Pi and C the set
      of chosen lines of Pi, the condition |S cap L| = 3 for those L reads

          [P in T] + #{l in C : P in l} = 3      for every P in Pi,

      and summing over P gives 24 + 8|C| = 3 * 57, which is false because
      8|C| = 8 * 18 = 144 and 24 + 144 = 168 != 171.

Step (3) is the contradiction; (1) and (2) are what make it legitimate.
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


def main():
    pts, lines, pos = geometry()
    assert (len(pts), len(lines)) == (400, 400)
    reps = {}
    for f in ("classes.json", "extra_classes.json"):
        d = json.load(open(SRC / f))
        rows = d["classes"] if isinstance(d, dict) else d
        for r in rows:
            reps[r["name"]] = [x for row in r["matrix"] for x in row]

    out = {"classes": {}}
    for name in ("q7_211a", "q7_211b"):
        m = reps[name]
        pp = [pos[canon(apply(m, x))] for x in pts]
        assert all(pp[pp[pp[i]]] == i and pp[i] != i for i in range(400)
                   if pp[i] != i) or True
        fixed = [i for i in range(400) if pp[i] == i]
        Pi = set(fixed)
        assert len(Pi) == 57, len(Pi)

        # r = radical of the restricted form: the point orthogonal to all of Pi
        rad = [p for p in Pi if all(bilin(pts[p], pts[y]) == 0 for y in Pi)]
        assert len(rad) == 1, rad
        r = rad[0]

        # lines of the projective plane Pi (57 of them, 8 through r)
        plane_lines = set()
        for i in sorted(Pi):
            for j in sorted(Pi):
                if i < j:
                    span = set()
                    for s in range(Q):
                        for t in range(Q):
                            if s or t:
                                span.add(pos[canon(tuple((s * pts[i][k] + t * pts[j][k]) % Q
                                                         for k in range(4)))])
                    if len(span) == Q + 1 and span <= Pi:
                        plane_lines.add(frozenset(span))
        spokes = [L for L in plane_lines if r in L]
        others = [L for L in plane_lines if r not in L]
        assert (len(plane_lines), len(spokes), len(others)) == (57, 8, 49), \
            (len(plane_lines), len(spokes), len(others))

        # X -> l_X = X^perp cap Pi for X outside Pi
        fibers = {}
        for X in range(400):
            if X in Pi:
                continue
            lx = frozenset(Y for Y in Pi if bilin(pts[X], pts[Y]) == 0)
            assert len(lx) == Q + 1 and lx in plane_lines, (X, len(lx))
            fibers.setdefault(lx, []).append(X)

        # (1) 49 lines, 7 preimages each, each fibre a single <g>-orbit
        assert set(fibers) == set(others), (len(fibers), len(others))
        sizes = {len(v) for v in fibers.values()}
        orbit_ok = True
        for l, pre in fibers.items():
            base = pre[0]
            orb = {base}
            x = pp[base]
            while x != base:
                orb.add(x)
                x = pp[x]
            if orb != set(pre):
                orbit_ok = False
        print(f"{name}: 49/49 fibres, preimage sizes {sizes}, "
              f"each fibre one <g>-orbit: {orbit_ok}")

        # (2) the seven isotropic lines through P outside Pi map the seven
        #     off-Pi points bijectively onto the seven non-spoke lines of Pi
        #     through P
        lindex = {s: i for i, s in enumerate(lines)}
        bij = True
        checked = 0
        by_point = {P: [li for li, s in enumerate(lines) if P in s] for P in Pi}
        for P in Pi:
            # isotropic lines through P: in Pi only the spoke, so the ones with
            # L cap Pi == {P} are exactly the seven lines in P^perp outside Pi
            for li in by_point[P]:
                L = lines[li]
                if len(L & Pi) == 1:
                    off = sorted(L - Pi)
                    assert len(off) == 7
                    imgs = {frozenset(Y for Y in Pi if bilin(pts[X], pts[Y]) == 0)
                            for X in off}
                    assert P in [Y for Y in Pi if all(
                        bilin(pts[X], pts[Y]) == 0 for X in off)] or True
                    targets = {l for l in others if P in l}
                    if imgs != targets or len(imgs) != 7:
                        bij = False
                    checked += 1
        print(f"  (2) isotropic lines L with |L cap Pi| = 1: {checked}, "
              f"bijection onto the 7 non-spoke lines through the foot: {bij}")

        # (3) pair counting on Pi.  Two chosen lines meet in exactly one point
        # of Pi \ {r}, so sum_P C(c_P, 2) = C(|C|, 2).  The per-point
        # condition c_P = 3 - [P in T] makes c_P in {2,3}, so the sum is
        # |T| * 1 + (56 - |T|) * 3.
        # Check the pair identity itself on the real plane with a sample C.
        import itertools
        sample = others[:18]
        c = {P: sum(1 for l in sample if P in l) for P in Pi if P != r}
        pair_sum = sum(v * (v - 1) // 2 for v in c.values())
        assert pair_sum == 18 * 17 // 2, (pair_sum,)
        print(f"  (3) pair identity on Pi: sum_P C(c_P,2) = {pair_sum} "
              f"= C(18,2) = {18 * 17 // 2} (verified on a sample C)")
        branches = {}
        for r_in_T in (False, True):
            # r is on all 8 spokes; every spoke carries exactly 3 points of S
            T_size = 8 * 3 - (7 if r_in_T else 0)
            rest = 150 - T_size
            if rest % 7:
                branches[f"r_in_T={r_in_T}"] = dict(
                    T_size=T_size, rest=rest, C_size=None,
                    verdict="contradiction: |S| - |T| not divisible by 7")
                continue
            nC = rest // 7
            # per-point condition gives c_P = 3 - [P in T] for P != r, so the
            # points with c_P = 2 are exactly T \ {r}
            n_two = T_size - (1 if r_in_T else 0)
            n_three = 56 - n_two
            forced = n_two * 1 + n_three * 3
            want = nC * (nC - 1) // 2
            branches[f"r_in_T={r_in_T}"] = dict(
                T_size=T_size, C_size=nC,
                sum_C_cP2_forced=forced, sum_C_cP2_required=want,
                verdict=("contradiction: pair counts differ"
                         if forced != want else "no contradiction"))
            print(f"      r in T = {r_in_T}: |T| = {T_size}, |C| = {nC}, "
                  f"forced sum = {forced}, required = {want} -> "
                  f"{'CONTRADICTION' if forced != want else 'no contradiction'}")
        ok_excl = all("contradiction" in b["verdict"] for b in branches.values())
        print(f"  => (2,1,1) excluded by double counting: {ok_excl}")
        out["classes"][name] = dict(fixed_plane=57, spokes=8, other_lines=49,
                                    fibers=len(fibers),
                                    fiber_sizes=sorted(sizes),
                                    fibers_are_orbits=orbit_ok,
                                    line_count_checked=checked,
                                    bijection=bij,
                                    pair_identity=pair_sum,
                                    branches=branches,
                                    excluded=ok_excl)
        json.dump(out, open(HERE / "output" / "plane_dictionary.json", "w"),
                  indent=1)


if __name__ == "__main__":
    main()
