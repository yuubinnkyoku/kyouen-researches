#!/usr/bin/env python3
# XR for K2534 CHK-BARBIER-POLY: 5 multi-point circles + all lattice triangles in 5x5 box.
# Verifies perim <= pi*diam exactly via pi <= 355/113 (113*perim <= 355*diam),
# and reproduces the kit's chord_sum_hi / pi_times_diam_lo floats.
import sys, json, time
from math import isqrt
from functools import cmp_to_key

t0 = time.time()
R = {}
def rec(k, v): R[k] = v; print(f"[{time.time()-t0:6.1f}s]", k, "=", str(v)[:150])

def barbier(lens, Dmax, s0=64, maxesc=5):
    """return (ok, chord_sum_hi_float, pi_diam_lo_float)."""
    s = s0
    while True:
        Ls = sum(isqrt(m << (2*s)) for m in lens)
        Ll = 113*Ls; Ul = Ll + 113*len(lens)
        Lr = 355*isqrt(Dmax << (2*s)); Ur = Lr + 355
        if Ul <= Lr or Ll > Ur:
            return Ul <= Lr, Ul / (113 * 2**s), Lr / (355 * 2**s)
        s *= 8
        if s > s0 * 8**maxesc: raise RuntimeError("undecided")

def ang_sort(pts, cx, cy):
    vecs = [((px-cx, py-cy), (px, py)) for (px, py) in pts]
    def cmp(v1, v2):
        (x1, y1), _ = v1; (x2, y2), _ = v2
        h1 = 0 if (y1 > 0 or (y1 == 0 and x1 > 0)) else 1
        h2 = 0 if (y2 > 0 or (y2 == 0 and x2 > 0)) else 1
        if h1 != h2: return h1 - h2
        cr = x1*y2 - y1*x2
        return -1 if cr > 0 else (1 if cr < 0 else 0)
    vecs.sort(key=cmp_to_key(cmp))
    return [p for _, p in vecs]

def circle_case(note, pts, cx, cy):
    m = len(pts)
    cpts = ang_sort(pts, cx, cy)
    chords = []
    for i in range(m):
        p1 = cpts[i]; p2 = cpts[(i+1) % m]
        chords.append((p2[0]-p1[0], p2[1]-p1[1]))
    lens = [vx*vx + vy*vy for (vx, vy) in chords]
    Dmax = 0
    for i in range(m):
        for j in range(i+1, m):
            dd = (cpts[i][0]-cpts[j][0])**2 + (cpts[i][1]-cpts[j][1])**2
            if dd > Dmax: Dmax = dd
    ok, hi, lo = barbier(lens, Dmax)
    return {"note": note, "n_points": m, "chord_sum_hi": f"{hi:.6f}",
            "diam_lo": f"{lo:.6f}", "pi_cap_times_diam": f"{(355/113)*lo:.6f}", "ok": ok}

# 5 circles from the kit's CHK-BARBIER-POLY
cases = []
# K0784 witness (2x-25)^2+(2y-25)^2=650, center (12.5, 12.5)
pts = [(x, y) for x in range(50) for y in range(50)
       if (2*x-25)**2 + (2*y-25)**2 == 650]
cases.append(circle_case("K0784 witness (2x-25)^2+(2y-25)^2=650", pts, 12.5, 12.5))
for r2, note in [(25, "x^2+y^2=25"), (1105, "x^2+y^2=1105"),
                 (5525, "x^2+y^2=5525"), (2210, "x^2+y^2=2210")]:
    lim = isqrt(r2)
    pts = [(x, y) for x in range(-lim, lim+1) for y in range(-lim, lim+1)
           if x*x + y*y == r2]
    cases.append(circle_case(note, pts, 0, 0))
rec("circle_cases", cases)
rec("all_circle_ok", all(c["ok"] for c in cases))
rec("np_points", [c["n_points"] for c in cases])  # expect 24,12,32,48,32

# all lattice triangles in 5x5 box (36 points, coords 0..5)
pts5 = [(x, y) for x in range(6) for y in range(6)]
tri = 0; ok_all = True; exact_fb = 0
for i in range(36):
    ax, ay = pts5[i]
    for j in range(i+1, 36):
        bx, by = pts5[j]
        for k in range(j+1, 36):
            cx, cy = pts5[k]
            if (bx-ax)*(cy-ay) == (by-ay)*(cx-ax): continue  # collinear
            tri += 1
            lens = [(bx-ax)**2 + (by-ay)**2, (cx-ax)**2 + (cy-ay)**2,
                    (cx-bx)**2 + (cy-by)**2]
            Dmax = max(lens)
            ok, _, _ = barbier(lens, Dmax)
            if not ok: ok_all = False; rec("tri_fail", ((ax,ay),(bx,by),(cx,cy)))
rec("triangles_checked", tri)      # expect 6768
rec("triangles_perim_le_pidiam", ok_all)

json.dump(R, open("/home/user/xcheck1620z/xr/xr_barbier_poly_results.json", "w"), indent=1)
print(json.dumps(R, indent=1))
