#!/usr/bin/env python3
"""Independent RC-theory verification of candidate circles reported by
enum_target_cd.js, plus class analysis for a given (q0, M).

Usage:
  python3 class_verify.py <json-file> <q0>   # verify all m>=5 circles with cd=q0
  python3 class_verify.py --class <q0> <M> [<rho_x> <rho_y>]
"""
import json, sys
from math import isqrt


def reps(M):
    """all z=(x,y) with x^2+y^2 = M, brute force"""
    r = isqrt(M)
    out = []
    for x in range(-r, r + 1):
        y2 = M - x * x
        if y2 < 0:
            continue
        y = isqrt(y2)
        if y * y == y2:
            out.append((x, y))
            if y != 0:
                out.append((x, -y))
    return sorted(set(out))


def class_of(q0, M, rho):
    """all z with |z|^2=M, z ≡ rho (mod q0); returns list of z"""
    out = []
    for z in reps(M):
        if (z[0] - rho[0]) % q0 == 0 and (z[1] - rho[1]) % q0 == 0:
            out.append(z)
    return out


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def verify_file(fn, q0):
    j = json.load(open(fn))
    n = j["n"]
    N = n * n
    circles = j["perTarget"][str(q0)]["circles"]
    print(f"verifying {len(circles)} circles with cd={q0} at n={n}")
    ok = 0
    for c in circles:
        a, b, M, m = c["a"], c["b"], c["M"], c["m"]
        # 1. reduced center denominator really q0
        g = gcd(gcd(abs(q0), abs(a)), abs(b))
        assert q0 // g == q0, (a, b, "center not reduced to denom q0")
        # 2. direct scan: points on circle inside board
        pts = []
        for x in range(n):
            for y in range(n):
                dx = q0 * x - a
                dy = q0 * y - b
                if dx * dx + dy * dy == M:
                    pts.append((x, y))
        assert len(pts) == m, (a, b, M, "m mismatch", len(pts), m)
        assert len(pts) >= 5
        assert sorted(pts) == sorted(tuple(p) for p in c["points"]), (a, b, "points mismatch")
        # 3. RC check: every point gives z with |z|^2 = M, z in one residue class
        zs = [(q0 * p[0] - a, q0 * p[1] - b) for p in pts]
        rho = (zs[0][0] % q0, zs[0][1] % q0)
        for z in zs:
            assert z[0] * z[0] + z[1] * z[1] == M
            assert (z[0] % q0, z[1] % q0) == rho
        # 4. class membership: the circle's points are exactly the class points
        #    that happen to lie in the board (after integer translation)
        # translate: points P = (z + w0)/q0 with w0 = (a, b)
        cls = class_of(q0, M, rho)
        # class circle points: P' = (z + w0)/q0  (w0 = (a,b) only works if rho == -w0 mod q0)
        w0 = ((-rho[0]) % q0, (-rho[1]) % q0)
        # check w0 ≡ (a, b) mod q0
        assert (a - w0[0]) % q0 == 0 and (b - w0[1]) % q0 == 0, (a, b, rho, w0)
        clspts = [((z[0] + a) // q0, (z[1] + b) // q0) for z in cls]
        for z, P in zip(cls, clspts):
            assert z[0] + a == (z[0] + a) // q0 * q0  # divisibility
        inb = [P for P in clspts if 0 <= P[0] < n and 0 <= P[1] < n]
        assert sorted(inb) == sorted(pts), (a, b, "class/board mismatch")
        # class size and full bbox (over ALL class points, not just in-board)
        xs = [P[0] for P in clspts]; ys = [P[1] for P in clspts]
        span = max(max(xs) - min(xs), max(ys) - min(ys)) + 1
        ok += 1
        if ok <= 5 or len(circles) <= 10:
            print(f"  circle a={a} b={b} M={M} m={m} class_size={len(cls)} full_span={span} "
                  f"cut_saved={span - max(max(xs)-min(xs) if False else 0, 0)}")
        if ok <= 3:
            print(f"    class points: {clspts}")
    print(f"ALL {ok} circles verified: points on circle, single residue class, "
          f"class-in-board equality, m>=5")


def class_analysis(q0, M, rho=None):
    allz = reps(M)
    print(f"M={M}: {len(allz)} representations")
    classes = {}
    for z in allz:
        r = (z[0] % q0, z[1] % q0)
        classes.setdefault(r, []).append(z)
    prim = {r: zs for r, zs in classes.items() if gcd(gcd(r[0], r[1]), q0) == 1}
    print(f"{len(classes)} residue classes, {len(prim)} primitive (gcd(rho,q0)=1)")
    rows = []
    for r in sorted(prim):
        zs = prim[r]
        if len(zs) < 5:
            continue
        w0 = ((-r[0]) % q0, (-r[1]) % q0)
        # representative circle: center w0/q0
        pts = [((z[0] + w0[0]) // q0, (z[1] + w0[1]) // q0) for z in zs]
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        spanx = max(xs) - min(xs) + 1; spany = max(ys) - min(ys) + 1
        nfull = max(spanx, spany)
        # cut fit: min board n holding >=5 class points
        from itertools import combinations
        ncut = 10 ** 9
        best = None
        for T in combinations(range(len(pts)), 5):
            tx = [pts[i][0] for i in T]; ty = [pts[i][1] for i in T]
            s = max(max(tx) - min(tx), max(ty) - min(ty)) + 1
            if s < ncut:
                ncut = s; best = T
        rows.append((r, len(zs), nfull, ncut, pts))
        print(f"  rho={r} size={len(zs)} nfull={nfull} (spans {spanx}x{spany}) ncut5={ncut}")
    if rows:
        print(f"  => nfull* (min over classes) = {min(r[2] for r in rows)}; "
              f"min ncut5 = {min(r[3] for r in rows)}")
    return rows


if __name__ == "__main__":
    if sys.argv[1] == "--class":
        q0, M = int(sys.argv[2]), int(sys.argv[3])
        rho = None
        if len(sys.argv) > 4:
            class_of(q0, M, (int(sys.argv[4]), int(sys.argv[5])))
        class_analysis(q0, M)
    else:
        verify_file(sys.argv[1], int(sys.argv[2]))
