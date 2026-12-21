#!/usr/bin/env python3
"""Independent re-implementation (written from the experiment README spec
only, no reference to the JS code) of the core checks of the excluded-1/3
theorem for lo circles (complete lattice circles with centre in (1/2 Z)^2).

The complete window-count spectrum over ALL window sizes n >= 1 and all
positions is computed by enumerating cut quadruples
  (i, j, k, l) = (#lowest x-levels cut, #highest x-levels cut,
                  #lowest y-levels cut, #highest y-levels cut)
with an exact integer n-interval realizability test: the window x-edges
live in integer intervals whose Minkowski difference gives the achievable n
on the x side; the y side likewise; a quadruple is realizable iff the two
n-intervals intersect in some n >= 1.  (Brute force alone cannot cover all n.)

Checks (fail-closed, rc=1 on any violation):
  1. every lo circle has even m (class-size parity corollary);
  2. tangent <=> unique extreme point, for every lo circle;
  3. tangent parity: lo circle with tangent => m % 8 == 4 or m % 4 == 2;
  4. m == 8 lo circles: tangent-free; complete spectrum never contains
     5 or 7 (the K1828 hole, now for all window sizes);
  5. lo m >= 5 tangent-free: all x/y level sizes == 2, no corner in P,
     m-1 and m-3 absent; lo m >= 5 with tangent: m-1 and m-3 both present;
  6. m == 4 lo: tangent-free => count 1 realised iff a corner in P;
  7. brute-force containment validation: direct sweeps at n = 1..span+3
     only ever produce counts inside the quadruple spectrum (m in {4,6,8});
  8. out-of-sample: same checks on NEW lo circles with 100 < r^2 <= 400.

Population: centre (a/q, b/q), q in {1,2} (exact common denominator),
radius^2 = p/q^2, complete lattice point set, exact integers only.
Window convention matches the published K1828/K1829 convention:
window = [wx, wx+n) x [wy, wy+n).
"""
import sys
from math import gcd, isqrt

INF = 10 ** 9


def points_on(a, b, q, p):
    """All lattice points on centre (a/q, b/q), radius^2 = p/q^2, as
    (x, y, X, Y) with X = q*x - a, Y = q*y - b (so X^2 + Y^2 = p)."""
    pts = []
    r = isqrt(p)
    for X in range(-r, r + 1):
        rem = p - X * X
        if rem < 0:
            continue
        s = isqrt(rem)
        if s * s != rem:
            continue
        for Y in ({s} if s == 0 else {s, -s}):
            if (X + a) % q == 0 and (Y + b) % q == 0:
                pts.append(((X + a) // q, (Y + b) // q, X, Y))
    return pts


def levels(pts, coord):
    idx = 0 if coord == "x" else 1
    buckets = {}
    for p in pts:
        buckets.setdefault(p[idx], []).append(p)
    lv = sorted(buckets)
    return lv, buckets


def n_interval(lv, lo_cut, hi_cut):
    """Achievable window widths n when the lo_cut lowest and hi_cut highest
    levels (of lv) are cut.  Integer interval [nlo, nhi] or None."""
    L = len(lv)
    wx_lo = -INF if lo_cut == 0 else lv[lo_cut - 1] + 1
    wx_hi = INF if lo_cut == L else lv[lo_cut]
    re_lo = lv[L - 1] if hi_cut == 0 else (-INF if hi_cut == L else lv[L - 1 - hi_cut])
    re_hi = INF if hi_cut == 0 else lv[L - hi_cut] - 1
    nlo = max(1, re_lo - wx_hi + 1)
    nhi = re_hi - wx_lo + 1
    return (nlo, nhi) if nlo <= nhi else None


def analyse(pts):
    m = len(pts)
    xlv, xb = levels(pts, "x")
    ylv, yb = levels(pts, "y")
    minx, maxx, miny, maxy = xlv[0], xlv[-1], ylv[0], ylv[-1]
    span_d = max(maxx - minx, maxy - miny)
    pset = set((p[0], p[1]) for p in pts)
    has_corner = any(c in pset for c in
                     [(minx, miny), (minx, maxy), (maxx, miny), (maxx, maxy)])
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ue = []
    if xs.count(minx) == 1:
        ue.append("minx")
    if xs.count(maxx) == 1:
        ue.append("maxx")
    if ys.count(miny) == 1:
        ue.append("miny")
    if ys.count(maxy) == 1:
        ue.append("maxy")
    sizes2 = all(len(v) == 2 for v in xb.values()) and \
             all(len(v) == 2 for v in yb.values())
    # complete spectrum via cut quadruples
    full = {0}
    xints = [(i, j, n_interval(xlv, i, j))
             for i in range(len(xlv) + 1) for j in range(len(xlv) + 1)]
    xints = [t for t in xints if t[2] is not None]
    yints = [(k, l, n_interval(ylv, k, l))
             for k in range(len(ylv) + 1) for l in range(len(ylv) + 1)]
    yints = [t for t in yints if t[2] is not None]
    for i, j, nx in xints:
        left = set()
        for t in range(i):
            left.update(xb[xlv[t]])
        for t in range(j):
            left.update(xb[xlv[len(xlv) - 1 - t]])
        for k, l, ny in yints:
            if max(nx[0], ny[0]) > min(nx[1], ny[1]):
                continue
            ex = set(left)
            for t in range(k):
                ex.update(yb[ylv[t]])
            for t in range(l):
                ex.update(yb[ylv[len(ylv) - 1 - t]])
            full.add(m - len(ex))
    return dict(m=m, span_d=span_d, xb=xb, yb=yb, has_corner=has_corner,
                full=full, ue=ue, sizes2=sizes2, minx=minx, maxx=maxx,
                miny=miny, maxy=maxy)


def brute(pts, A, extra=3):
    """Direct sweep n = 1..span+3, all positions (validation only)."""
    seen = {0}
    for n in range(1, A["span_d"] + 1 + extra):
        for wx in range(A["minx"] - n + 1, A["maxx"] + 1):
            for wy in range(A["miny"] - n + 1, A["maxy"] + 1):
                c = 0
                for x, y, _, _ in pts:
                    if wx <= x < wx + n and wy <= y < wy + n:
                        c += 1
                seen.add(c)
    return seen


def main():
    viol = []
    stats = {"lo_circles": 0, "m_census": {}, "tangent_m": {},
             "m8_lo": 0, "m8_lo_tangent": 0,
             "checked_free": 0, "checked_tan": 0, "brute_validated": 0,
             "m4_tab": {},
             "oos": {"new_m5plus": 0, "tangent": 0, "m8_tangent_free": 0,
                     "m8_hole_viol": 0, "m6_tangent_free": 0,
                     "m6_free_records": []}}

    def check_circle(q, a, b, p, pts, m, phase):
        has_tangent = any(pt[2] == 0 or pt[3] == 0 for pt in pts)
        A = analyse(pts)
        tgt = stats if phase == "main" else stats["oos"]
        if has_tangent != bool(A["ue"]):
            viol.append(f"eq q{q} a{a} b{b} p{p} m{m}")
        if has_tangent and not (m % 8 == 4 or m % 4 == 2):
            viol.append(f"parity q{q} a{a} b{b} p{p} m{m}")
        if phase == "main" and m % 2 == 1:
            viol.append(f"odd-m q{q} a{a} b{b} p{p} m{m}")
        if m >= 5:
            if has_tangent:
                if phase == "main":
                    stats["checked_tan"] += 1
                if not A["full"] >= {m - 1, m - 3}:
                    viol.append(f"spec-tan q{q} a{a} b{b} p{p} m{m}")
            else:
                if phase == "main":
                    stats["checked_free"] += 1
                if not A["sizes2"]:
                    viol.append(f"class q{q} a{a} b{b} p{p} m{m}")
                if A["has_corner"]:
                    viol.append(f"corner q{q} a{a} b{b} p{p} m{m}")
                if (m - 1) in A["full"] or (m - 3) in A["full"]:
                    viol.append(f"spec-free q{q} a{a} b{b} p{p} m{m}")
                if m == 6 and phase == "oos":
                    tgt["m6_tangent_free"] += 1
                    if len(tgt["m6_free_records"]) < 20:
                        tgt["m6_free_records"].append(
                            {"q": q, "a": a, "b": b, "p": p,
                             "spectrum": sorted(A["full"])})
        if m == 8:
            if phase == "main":
                stats["m8_lo"] += 1
                if has_tangent:
                    stats["m8_lo_tangent"] += 1
                if 5 in A["full"] or 7 in A["full"]:
                    viol.append(f"m8hole q{q} a{a} b{b} p{p}")
            else:
                if not has_tangent:
                    tgt["m8_tangent_free"] += 1
                    if 5 in A["full"] or 7 in A["full"]:
                        tgt["m8_hole_viol"] += 1
                        viol.append(f"oos-m8hole q{q} a{a} b{b} p{p}")
        if m == 4 and phase == "main":
            key = ("tangent" if has_tangent else "freetangent") + "_" + \
                  ("corner" if A["has_corner"] else "nocorner") + "_" + \
                  ("count1" if 1 in A["full"] else "nocount1")
            stats["m4_tab"][key] = stats["m4_tab"].get(key, 0) + 1
            if not has_tangent and ((1 in A["full"]) != A["has_corner"]):
                viol.append(f"m4 q{q} a{a} b{b} p{p}")
        if m in (4, 6, 8):
            br = brute(pts, A)
            if phase == "main":
                stats["brute_validated"] += 1
            if not br <= A["full"]:
                viol.append(f"brute-only q{q} a{a} b{b} p{p} m{m} "
                            f"extra={sorted(br - A['full'])[:5]}")

    for phase, pmax, new_above in (("main", {1: 100, 2: 400}, None),
                                   ("oos", {1: 400, 2: 1600}, 100)):
        for q in (1, 2):
            for a in range(q):
                for b in range(q):
                    if gcd(gcd(a, b), q) != 1:
                        continue
                    for p in range(1, pmax[q] + 1):
                        if new_above is not None and p <= new_above * q * q:
                            continue
                        pts = points_on(a, b, q, p)
                        m = len(pts)
                        if m < 2:
                            continue
                        if phase == "main":
                            stats["lo_circles"] += 1
                            stats["m_census"][m] = stats["m_census"].get(m, 0) + 1
                            if any(pt[2] == 0 or pt[3] == 0 for pt in pts):
                                stats["tangent_m"][m] = stats["tangent_m"].get(m, 0) + 1
                        else:
                            if m < 5:
                                continue
                            stats["oos"]["new_m5plus"] += 1
                            if any(pt[2] == 0 or pt[3] == 0 for pt in pts):
                                stats["oos"]["tangent"] += 1
                        check_circle(q, a, b, p, pts, m, phase)

    import json
    print(json.dumps({"violations": len(viol), "first_violations": viol[:10], **stats},
                     indent=1, default=str))
    sys.exit(1 if viol else 0)


if __name__ == "__main__":
    main()
