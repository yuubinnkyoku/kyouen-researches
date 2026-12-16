#!/usr/bin/env python3
"""xr_circle70.py — independent re-derivation (third vantage) of K2541
(maxCircle(70) < 70, direction-window closure kit 1905z).

Independence from the published kit scripts/circle70_closure.py:
  * primitives are built per length-class (a^2+b^2 = L2 loop), not by a
    double (a,b) sweep; flo12 floors use Decimal sqrt (prec 60) and are
    cross-checked against isqrt;
  * budgets/windows use Fraction arithmetic, not integer //;
  * enumeration COUNTS are derived combinatorially from class-count
    vectors (the floor-sum depends only on class counts), not by DFS;
  * actual sets are materialised from class vectors (per-class
    combinations); closure by direct summation; cyclicity by a Fraction
    circumcenter (2x2 Cramer), cross-checked per set by a cofactor 4x4
    determinant on the witnessing 4-tuple — independent of the kit's
    fraction-free elimination det4;
  * real-circle corroboration: every lattice circle with >= 5 points on
    boards n = 3..9 (enumerated from point triples, integer arithmetic,
    no half-integer-center assumption) must pass the whole pipeline:
    distinct oriented chord directions, closure, angle-sorted
    accumulation polygon cyclic AND translate-congruent to the true
    polygon, and the CHOP budget sum|chords| <= 4(n-1) - k(2-sqrt2).

stdlib only, deterministic, exact integer/Fraction arithmetic.
"""
import json
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, isqrt

getcontext().prec = 60
E12 = 10**12

PASS = 0
BAD = 0
CHECKS = []


def check(name, fn):
    global PASS, BAD
    try:
        data = fn()
        PASS += 1
        CHECKS.append({"name": name, "pass": True, "data": data})
        print(f" PASS {name}")
    except AssertionError as e:
        BAD += 1
        CHECKS.append({"name": name, "pass": False, "data": None, "error": str(e)})
        print(f" FAIL {name} — {e}")


# ---------- primitives per length class (independent construction) ----------
def build_classes(maxL2=50):
    classes = []
    for l2 in range(1, maxL2 + 1):
        pts = set()
        for a in range(0, isqrt(l2) + 1):
            b2 = l2 - a * a
            if b2 < 0:
                continue
            b = isqrt(b2)
            if b * b != b2:
                continue
            for x, y in ((a, b), (a, -b), (-a, b), (-a, -b),
                         (b, a), (b, -a), (-b, a), (-b, -a)):
                if (x, y) != (0, 0) and gcd(abs(x), abs(y)) == 1:
                    pts.add((x, y))
        if pts:
            classes.append((l2, tuple(sorted(pts))))
    return classes


def flo12_decimal(l2):
    v = Decimal(l2).sqrt() * Decimal(E12)
    return int(v.to_integral_value(rounding='ROUND_FLOOR'))


CLASSES = build_classes(50)
CLASSES53 = build_classes(53)
FLO = {l2: flo12_decimal(l2) for l2, _ in CLASSES53}
MULT = {l2: len(pts) for l2, pts in CLASSES}
PREFIX = [0]
for l2, pts in CLASSES:
    for _ in pts:
        PREFIX.append(PREFIX[-1] + FLO[l2])


def Plo(m):
    return PREFIX[m]


def budget_bound(n, k):
    frac = Fraction(4 * (n - 1) * 408 - 239 * k, 408)
    return int(frac * E12)  # floor


# ---------- class-vector combinatorial counting ----------
def class_vectors(bound, m=70):
    """all class-count vectors (c_1..c_13) with sum c = m and floor-sum
    <= bound; returns (number_of_sets, vectors) where number_of_sets is
    the combinatorial count sum of prod C(mult_i, c_i). Pruning uses the
    suffix-minimal completion cost (exact necessary condition)."""
    cls = [(MULT[l2], FLO[l2]) for l2, _ in CLASSES]
    ncls = len(cls)
    # sufmin[i][need] = minimal floor-sum of `need` elements from classes i..
    sufmin = [[None] * (m + 1) for _ in range(ncls + 1)]
    sufmin[ncls][0] = 0
    for i in range(ncls - 1, -1, -1):
        mult, fl = cls[i]
        for need in range(0, m + 1):
            best = None
            for c in range(0, min(mult, need) + 1):
                sub = sufmin[i + 1][need - c]
                if sub is not None:
                    v = c * fl + sub
                    if best is None or v < best:
                        best = v
            sufmin[i][need] = best
    total = 0
    vecs = []

    def rec(i, cnt, s, vec):
        nonlocal total
        if cnt == m:
            if s <= bound:
                w = 1
                for (mult, _), c in zip(cls, vec):
                    w *= comb(mult, c)
                total += w
                vecs.append(tuple(vec) + (0,) * (ncls - len(vec)))
            return
        if i == ncls:
            return
        need = m - cnt
        comp = sufmin[i][need]
        if comp is None or s + comp > bound:
            return
        mult, fl = cls[i]
        for c in range(0, min(mult, need) + 1):
            s2 = s + c * fl
            if s2 > bound:
                break
            sub = sufmin[i + 1][need - c]
            if sub is None or s2 + sub > bound:
                continue
            vec.append(c)
            rec(i + 1, cnt + c, s2, vec)
            vec.pop()

    rec(0, 0, 0, [])
    return total, vecs


def materialise(vec):
    pools = []
    for (l2, pts), c in zip(CLASSES, vec):
        pools.append(list(combinations(pts, c)) if c else [()])
    for pick in product(*pools):
        yield tuple(sum(pick, ()))


# ---------- cyclicity: Fraction circumcenter with witness ----------
def cyclic_witness(pts):
    """returns (True, None) if all points concyclic/collinear-degenerate,
    else (False, (i1, i2, j)) witnessing 4-tuple (0, i1, i2, j)."""
    p0 = pts[0]
    j1 = next((j for j in range(1, len(pts)) if pts[j] != p0), None)
    if j1 is None:
        return True, None
    p1 = pts[j1]
    j2 = None
    for j in range(j1 + 1, len(pts)):
        cr = (p1[0] - p0[0]) * (pts[j][1] - p0[1]) - (p1[1] - p0[1]) * (pts[j][0] - p0[0])
        if cr != 0:
            j2 = j
            break
    if j2 is None:
        return True, None
    p2 = pts[j2]
    a11, a12 = 2 * (p1[0] - p0[0]), 2 * (p1[1] - p0[1])
    a21, a22 = 2 * (p2[0] - p0[0]), 2 * (p2[1] - p0[1])
    b1 = p1[0] ** 2 + p1[1] ** 2 - p0[0] ** 2 - p0[1] ** 2
    b2 = p2[0] ** 2 + p2[1] ** 2 - p0[0] ** 2 - p0[1] ** 2
    D = Fraction(a11 * a22 - a12 * a21)
    if D == 0:
        return True, None
    cx = Fraction(b1 * a22 - b2 * a12) / D
    cy = Fraction(a11 * b2 - a21 * b1) / D
    r2 = (Fraction(p0[0] ** 2 + p0[1] ** 2)
          - 2 * (cx * p0[0] + cy * p0[1]) + cx * cx + cy * cy)
    for j in range(len(pts)):
        if j in (0, j1, j2):
            continue
        d2 = (Fraction(pts[j][0] ** 2 + pts[j][1] ** 2)
              - 2 * (cx * pts[j][0] + cy * pts[j][1]) + cx * cx + cy * cy)
        if d2 != r2:
            return False, (j1, j2, j)
    return True, None


def det4_cofactor(rows):
    def det3(m):
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    m = [list(r) for r in rows]
    return sum((-1) ** j * m[0][j] * det3([row[:j] + row[j + 1:] for row in m[1:]])
               for j in range(4))


def det4_witness_nonzero(pts, wit):
    j1, j2, j = wit
    p0 = pts[0]

    def row(p):
        x, y = p[0] - p0[0], p[1] - p0[1]
        return (x, y, x * x + y * y, 1)
    return det4_cofactor([row(p0), row(pts[j1]), row(pts[j2]), row(pts[j])]) != 0


def sort_by_angle(chords):
    import functools

    def cmp(p, q):
        def half(v):
            return 0 if (v[1] > 0 or (v[1] == 0 and v[0] > 0)) else 1
        hp, hq = half(p), half(q)
        if hp != hq:
            return hp - hq
        cr = p[0] * q[1] - p[1] * q[0]
        return -1 if cr > 0 else (1 if cr < 0 else 0)

    return sorted(chords, key=functools.cmp_to_key(cmp))


def accumulate(chords):
    sc = sort_by_angle(chords)
    verts = [(0, 0)]
    x = y = 0
    for (a, b) in sc:
        x += a
        y += b
        verts.append((x, y))
    assert verts[-1] == (0, 0), "polygon does not close"
    return verts[:-1]


def translate_congruent(verts, target):
    if len(verts) != len(target):
        return False
    tset = sorted(target)
    for cand in target:
        tx = cand[0] - verts[0][0]
        ty = cand[1] - verts[0][1]
        if sorted((x + tx, y + ty) for x, y in verts) == tset:
            return True
    return False


# ================= checks =================
def xr1_consts():
    assert sum(MULT.values()) == 96, sum(MULT.values())
    assert sum(MULT[l2] for l2, _ in CLASSES if l2 <= 29) == 64
    for l2, _ in CLASSES53:
        assert flo12_decimal(l2) == isqrt(l2 * E12 * E12), l2
    assert [l2 for l2, _ in CLASSES] == [1, 2, 5, 10, 13, 17, 25, 26, 29, 34, 37, 41, 50]
    assert 51 not in MULT and 52 not in MULT
    assert [l2 for l2, _ in CLASSES53][-1] == 53  # next class after 50 is 53
    assert Plo(70) == 273532060494346, Plo(70)
    assert Plo(71) == 279363012389191, Plo(71)
    assert Plo(69) == 267701108599501, Plo(69)
    assert Plo(8) == 9656854249492, Plo(8)
    b = {k: budget_bound(70, k) for k in (2, 3, 4)}
    assert b[2] == 274828431372549 and b[3] == 274242647058823 and b[4] == 273656862745098, b
    w = {k: b[k] - Plo(70) for k in (2, 3, 4)}
    assert (w[2], w[3], w[4]) == (1296370878203, 710586564477, 124802250752), w
    assert Plo(71) - b[2] == 4534581016642
    assert Plo(69) + flo12_decimal(53) > b[2]
    assert w[3] < E12 and w[4] < E12 and w[2] < 2 * E12
    assert FLO[2] > w[2]              # doubling a sqrt2 vector costs 1.414 > window
    assert 2 * E12 > w[2]             # two doublings cost >= 2
    assert flo12_decimal(1) == E12    # unit doubling costs exactly 1
    # kit pins equal Fraction-derived bounds
    assert b[2] == (56065 * E12) // 204 and b[3] == (37297 * E12) // 136 \
        and b[4] == (27913 * E12) // 102
    return {"P70": Plo(70), "P71": Plo(71), "P69": Plo(69), "P8": Plo(8),
            "bounds": b, "windows": w, "m71_margin": Plo(71) - b[2],
            "sqrt53_excess": Plo(69) + flo12_decimal(53) - b[2],
            "classes": {l2: MULT[l2] for l2, _ in CLASSES}}


def xr2_counts():
    b = {k: budget_bound(70, k) for k in (2, 3, 4)}
    out = {}
    for k in (4, 3, 2):
        out[f"k{k}"], _ = class_vectors(b[k])
    out["t2"], _ = class_vectors(b[2] - E12)
    assert out["k4"] == 28, out["k4"]
    assert out["k3"] == 4740, out["k3"]
    assert out["k2"] == 122288, out["k2"]
    assert out["t2"] == 476, out["t2"]
    _, vecs4 = class_vectors(b[4])
    assert len(vecs4) == 1
    expect = [MULT[l2] for l2, _ in CLASSES if l2 <= 29] + [6, 0, 0, 0]
    assert list(vecs4[0]) == expect, (vecs4[0], expect)
    assert FLO[37] - FLO[34] > b[4] - Plo(70)  # cheapest paid swap > k4 window
    return out | {"k4_vector": "64-prefix full + sqrt34 x6",
                  "cheapest_swap": FLO[37] - FLO[34]}


def xr3_closed_cyclic():
    b = {k: budget_bound(70, k) for k in (2, 3, 4)}
    res = {}
    closed_by_k = {}
    for k in (4, 3, 2):
        _, vecs = class_vectors(b[k])
        closed = []
        for vec in vecs:
            for s in materialise(vec):
                if sum(p[0] for p in s) == 0 and sum(p[1] for p in s) == 0:
                    closed.append(s)
        cyc = 0
        for s in closed:
            verts = accumulate(s)
            ok, wit = cyclic_witness(verts)
            if ok:
                cyc += 1
            else:
                # cross-check: cofactor det4 must agree on the witness
                assert det4_witness_nonzero(verts, wit), "method disagreement"
        res[f"k{k}"] = {"closed": len(closed), "cyclic": cyc}
        closed_by_k[k] = closed
    # t=2 sub-case: W with sum(W) = -ud, ud a unit IN W; chords = W + ud
    _, vecs2 = class_vectors(b[2] - E12)
    units = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    t2closed = 0
    t2cyc = 0
    for vec in vecs2:
        for s in materialise(vec):
            sx = sum(p[0] for p in s)
            sy = sum(p[1] for p in s)
            for ud in units:
                if (sx + ud[0], sy + ud[1]) == (0, 0) and ud in s:
                    t2closed += 1
                    chords = list(s)
                    chords[chords.index(ud)] = (2 * ud[0], 2 * ud[1])
                    ok, wit = cyclic_witness(accumulate(chords))
                    if ok:
                        t2cyc += 1
                    else:
                        assert det4_witness_nonzero(accumulate(chords), wit)
    res["t2"] = {"closed": t2closed, "cyclic": t2cyc}
    assert res["k4"] == {"closed": 4, "cyclic": 0}, res["k4"]
    assert res["k3"] == {"closed": 28, "cyclic": 0}, res["k3"]
    assert res["k2"] == {"closed": 184, "cyclic": 0}, res["k2"]
    assert res["t2"] == {"closed": 0, "cyclic": 0}, res["t2"]
    # k=4 closed structure: excluded sqrt34 pair is a complete opposite pair
    all34 = set()
    for l2, pts in CLASSES:
        if l2 == 34:
            all34 = set(pts)
    for s in closed_by_k[4]:
        c34 = set(p for p in s if p[0] ** 2 + p[1] ** 2 == 34)
        excl = all34 - c34
        assert len(c34) == 6 and len(excl) == 2
        (p, q) = tuple(excl)
        assert (p[0] + q[0], p[1] + q[1]) == (0, 0), "excluded pair not opposite"
        small = set(p for p in s if p[0] ** 2 + p[1] ** 2 <= 29)
        assert len(small) == 64, "64-prefix not forced"
    return res | {"total_closed_checked": sum(len(v) for v in closed_by_k.values()),
                  "cyclicity_crosscheck": "cofactor det4 agrees on every witness"}


def xr4_pos_control():
    b4 = budget_bound(4, 4)
    assert b4 == 9656862745098, b4
    assert b4 - Plo(8) == 8495606
    total, vecs = class_vectors(b4, m=8)
    assert total == 1 and len(vecs) == 1, total
    sets = list(materialise(vecs[0]))
    assert len(sets) == 1
    s = sets[0]
    assert sum(p[0] for p in s) == 0 and sum(p[1] for p in s) == 0
    verts = accumulate(s)
    ok, wit = cyclic_witness(verts)
    assert ok is True, "8-point circle NOT detected — false negative"
    oct_pts = [(1, 0), (2, 0), (3, 1), (3, 2), (2, 3), (1, 3), (0, 2), (0, 1)]
    assert translate_congruent(verts, oct_pts), "vertices mismatch"
    # det4 cross-check: every 4-subset of the octagon must be cocircular
    for quad in combinations(verts, 4):
        p0 = quad[0]
        rows = [(p[0] - p0[0], p[1] - p0[1],
                 (p[0] - p0[0]) ** 2 + (p[1] - p0[1]) ** 2, 1) for p in quad]
        assert det4_cofactor(rows) == 0, "det4 disagrees on real octagon"
    return {"window": b4 - Plo(8), "enumerated": 1, "closed": 1, "cyclic": True,
            "vertices": "s=3 chopped square up to translation",
            "det4_crosscheck_quads": comb(8, 4)}


def xr5_real_circles():
    stats = {}
    for n in range(3, 10):
        pts = [(x, y) for x in range(n) for y in range(n)]
        corners = {(0, 0), (n - 1, 0), (0, n - 1), (n - 1, n - 1)}
        circles = {}

        def norm(u, v, d):
            g = gcd(gcd(abs(u), abs(v)), abs(d)) or 1
            u, v, d = u // g, v // g, d // g
            if d < 0 or (d == 0 and (v < 0 or (v == 0 and u < 0))):
                u, v, d = -u, -v, -d
            return (u, v, d)

        for i1 in range(len(pts)):
            x1, y1 = pts[i1]
            s1 = x1 * x1 + y1 * y1
            for i2 in range(i1 + 1, len(pts)):
                x2, y2 = pts[i2]
                s2 = x2 * x2 + y2 * y2
                for i3 in range(i2 + 1, len(pts)):
                    x3, y3 = pts[i3]
                    s3 = x3 * x3 + y3 * y3
                    D = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
                    if D == 0:
                        continue
                    ux = s1 * (y2 - y3) + s2 * (y3 - y1) + s3 * (y1 - y2)
                    uy = s1 * (x3 - x2) + s2 * (x1 - x3) + s3 * (x2 - x1)
                    cu, cv, cd = norm(ux, uy, D)
                    # radius discriminator: mem is constant on a circle, so
                    # (center, mem-value) is a collision-free circle key
                    # (concentric circles have different mem constants)
                    base = cd * s1 - 2 * (cu * x1 + cv * y1)
                    key = (cu, cv, cd, base)
                    if key not in circles:
                        circles[key] = (x1, y1)
        big = []
        for (ux, uy, d, base), (ax, ay) in circles.items():
            assert d * (ax * ax + ay * ay) - 2 * (ux * ax + uy * ay) == base
            on = [p for p in pts
                  if d * (p[0] * p[0] + p[1] * p[1]) - 2 * (ux * p[0] + uy * p[1]) == base]
            if len(on) >= 5:
                big.append(((ux, uy, d), on))
        tested = 0
        max_m = 0
        non_half = 0
        for (ux, uy, d), on in big:
            if ux * 2 % d != 0 or uy * 2 % d != 0:
                non_half += 1
            c = (Fraction(ux, d), Fraction(uy, d))
            import functools

            def ang_cmp(p, q):
                v1 = (p[0] - c[0], p[1] - c[1])
                v2 = (q[0] - c[0], q[1] - c[1])
                h1 = 0 if (v1[1] > 0 or (v1[1] == 0 and v1[0] > 0)) else 1
                h2 = 0 if (v2[1] > 0 or (v2[1] == 0 and v2[0] > 0)) else 1
                if h1 != h2:
                    return h1 - h2
                cr = v1[0] * v2[1] - v1[1] * v2[0]
                return -1 if cr > 0 else (1 if cr < 0 else 0)

            on_sorted = sorted(on, key=functools.cmp_to_key(ang_cmp))
            m = len(on_sorted)
            max_m = max(max_m, m)
            chords = [(on_sorted[(i + 1) % m][0] - on_sorted[i][0],
                       on_sorted[(i + 1) % m][1] - on_sorted[i][1]) for i in range(m)]
            # (i) distinct oriented directions (lemma V)
            prim_dirs = set()
            for (a, b) in chords:
                g = gcd(abs(a), abs(b))
                prim_dirs.add((a // g, b // g))
            assert len(prim_dirs) == m, f"duplicate oriented direction n={n} m={m}"
            # (ii) closure
            assert sum(v[0] for v in chords) == 0 and sum(v[1] for v in chords) == 0
            # (iii) angle-sorted accumulation cyclic AND translate-congruent
            verts = accumulate(chords)
            ok, wit = cyclic_witness(verts)
            assert ok, f"real circle fails cyclic test n={n} m={m}"
            assert translate_congruent(verts, on_sorted), \
                f"accumulation not congruent to true polygon n={n} m={m}"
            # (iv) CHOP budget corroboration (Decimal, true sqrt2)
            k = 4 - sum(1 for p in on if p in corners)
            tot = sum(Decimal(v[0] ** 2 + v[1] ** 2).sqrt() for v in chords)
            bud = Decimal(4 * (n - 1)) - Decimal(k) * (2 - Decimal(2).sqrt())
            assert tot <= bud + Decimal("1e-30"), \
                f"CHOP violated n={n} m={m} k={k} tot={tot} bud={bud}"
            tested += 1
        stats[n] = {"circles_ge5": len(big), "pipeline_tested": tested,
                    "max_m": max_m, "non_half_integer_center": non_half}
    assert sum(v["pipeline_tested"] for v in stats.values()) > 500, "sample too small"
    return stats


def main():
    check("XR1-CONSTS", xr1_consts)
    check("XR2-CLASS-COUNTS", xr2_counts)
    check("XR3-CLOSED-CYCLIC", xr3_closed_cyclic)
    check("XR4-POS-CONTROL-N4M8", xr4_pos_control)
    check("XR5-REAL-CIRCLE-CORROBORATION", xr5_real_circles)
    allpass = BAD == 0
    log = {"meta": {"kit": "circle-70-direction-window-closure-xcheck-1955z-20261216",
                    "generated": __import__("datetime").datetime.now(
                        __import__("datetime").timezone.utc).isoformat().replace("+00:00", "") + "Z",
                    "allPass": allpass, "checks": len(CHECKS)},
           "allPass": allpass,
           "conclusion": "XCHECK1955Z_K2541_XR: independent re-derivation reproduces "
                         "28/4/0, 4740/28/0, 122288/184/0, 476/0/0 and all constants"
                         if allpass else "INCONCLUSIVE",
           "checks": CHECKS}
    with open(sys.argv[1] if len(sys.argv) > 1 else "output/log.json", "w") as f:
        json.dump(log, f, indent=1)
        f.write("\n")
    print(f"allPass={allpass} checks={len(CHECKS)}")
    sys.exit(0 if allpass else 1)


main()
