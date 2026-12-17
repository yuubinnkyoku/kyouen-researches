#!/usr/bin/env python3
"""xr_census_indep.py — independent re-census of board circles n=3..19
(2145z session, XR-C).

Independence from the published census_denom.py:
  - m recovery by DIRECT MEMBERSHIP SCAN of the board against the circle
    equation (the kit recovers m by inverting the triple visit count
    C(m,3); here the inversion is only cross-checked, never used);
  - circle keying by a differently-laid-out packed integer (offsets/widths
    chosen here, with in-loop bound asserts) instead of the kit layout;
  - unique count by sort + run-length encoding of the key list instead of
    a dict/Counter.

For each n in 3..19 the script enumerates ALL non-collinear triples of
board points (no center assumption), maps each to its circumcircle
(cu, cv, cd, base) with cd > 0 and gcd(cu, cv, cd) = 1 (canonical), and
then compares against the published census-n{n}.json:
  unique, m5, nonhalf, denom_hist, corner_hist, m5_by_m, and the exact
  m>=5 circle list (cu, cv, cd, base, m, nc, M) element-wise.

Also verifies visits == C(m, 3) for every m>=5 circle (validates the
kit's inverse-binomial m recovery on this data).

Usage: xr_census_indep.py NMIN NMAX OUTJSON
stdlib only, deterministic.
"""
import sys
import json
from math import gcd
from collections import Counter

NMIN = int(sys.argv[1]) if len(sys.argv) > 1 else 3
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 19
OUT = sys.argv[3] if len(sys.argv) > 3 else "xr/xr-census-indep.json"

# inverse C(m,3)
INV = {}
for m in range(3, 500):
    INV[m * (m - 1) * (m - 2) // 6] = m

results = {}
for n in range(NMIN, NMAX + 1):
    pts = [(x, y) for y in range(n) for x in range(n)]
    N = len(pts)
    S = [x * x + y * y for (x, y) in pts]
    # packing bounds (generous, asserted in-loop): |cu|,|cv| <= 4n^3+1,
    # cd <= 8n^2+1, |base| <= 32n^4+1
    OFFC = 4 * n ** 3 + 2
    OFFD = 8 * n ** 2 + 2
    OFFB = 32 * n ** 4 + 2
    WCV = 2 * OFFC + 1
    WCD = 2 * OFFD + 1
    WB = 2 * OFFB + 1
    keys = []
    ap = keys.append
    for i1 in range(N):
        x1, y1 = pts[i1]
        s1 = S[i1]
        for i2 in range(i1 + 1, N):
            x2, y2 = pts[i2]
            s2 = S[i2]
            A0 = 2 * (x1 * y2 - x2 * y1)
            A1 = 2 * (y1 - y2)
            A2 = 2 * (x2 - x1)
            B0 = s1 * y2 - s2 * y1
            B1 = s2 - s1
            B2 = y1 - y2
            C0 = s2 * x1 - s1 * x2
            C1 = s1 - s2
            C2 = x2 - x1
            for i3 in range(i2 + 1, N):
                x3, y3 = pts[i3]
                s3 = S[i3]
                D = A0 + A1 * x3 + A2 * y3
                if D == 0:
                    continue
                ux = B0 + B1 * y3 + B2 * s3
                uy = C0 + C1 * x3 + C2 * s3
                g = gcd(gcd(ux, uy), D)
                cu = ux // g
                cv = uy // g
                cd = D // g
                if cd < 0:
                    cu = -cu
                    cv = -cv
                    cd = -cd
                base = cd * s1 - 2 * (cu * x1 + cv * y1)
                assert -OFFC < cu < OFFC and -OFFC < cv < OFFC, (n, cu, cv)
                assert 0 < cd < OFFD, (n, cd)
                assert -OFFB < base < OFFB, (n, base)
                ap((((cu + OFFC) * WCV + (cv + OFFC)) * WCD + cd) * WB
                   + (base + OFFB))
    keys.sort()
    # run-length encode
    unique = 0
    cand = []  # (key, visits) with visits >= 10
    i = 0
    L = len(keys)
    while i < L:
        k = keys[i]
        j = i + 1
        while j < L and keys[j] == k:
            j += 1
        unique += 1
        v = j - i
        if v >= 10:
            cand.append((k, v))
        i = j
    del keys
    # membership scan for candidates
    corners = {(0, 0), (n - 1, 0), (0, n - 1), (n - 1, n - 1)}
    m5_circles = []
    c2m_bad = []
    denom_hist = Counter()
    corner_hist = Counter()
    m5_by_m = Counter()
    nonhalf = 0
    m5 = 0
    for (k, v) in cand:
        base = k % WB - OFFB
        t = k // WB
        cd = t % WCD
        t //= WCD
        cv = t % WCV - OFFC
        cu = t // WCV - OFFC
        pts_on = []
        nc = 0
        for (x, y) in pts:
            if cd * (x * x + y * y) - 2 * (cu * x + cv * y) == base:
                pts_on.append((x, y))
                if (x, y) in corners:
                    nc += 1
        m = len(pts_on)
        if m < 5:
            c2m_bad.append((cu, cv, cd, base, v, m))
            continue
        if INV.get(v) != m:
            c2m_bad.append((cu, cv, cd, base, v, m))
        m5 += 1
        M = cd * base + cu * cu + cv * cv
        m5_circles.append([cu, cv, cd, base, m, nc, M])
        denom_hist[cd] += 1
        corner_hist[nc] += 1
        m5_by_m[m] += 1
        if (2 * cu) % cd != 0 or (2 * cv) % cd != 0:
            nonhalf += 1
    m5_circles.sort()
    # compare with published
    pub = json.load(open(f"output/census-n{n}.json"))
    pubc = sorted(pub["m5_circles"])
    comp = {
        "unique": [pub["unique"], unique, pub["unique"] == unique],
        "m5": [pub["m5"], m5, pub["m5"] == m5],
        "nonhalf": [pub["nonhalf"], nonhalf, pub["nonhalf"] == nonhalf],
        "denom_hist": [pub["denom_hist"], {str(k): v for k, v in sorted(denom_hist.items())},
                       {int(k): v for k, v in pub["denom_hist"].items()} == dict(denom_hist)],
        "corner_hist": [pub["corner_hist"], {str(k): v for k, v in sorted(corner_hist.items())},
                        {int(k): v for k, v in pub["corner_hist"].items()} == dict(corner_hist)],
        "m5_by_m": [pub["m5_by_m"], {str(k): v for k, v in sorted(m5_by_m.items())},
                    {int(k): v for k, v in pub["m5_by_m"].items()} == dict(m5_by_m)],
        "circles": [len(pubc), len(m5_circles), pubc == m5_circles],
    }
    ok = all(v[2] for v in comp.values()) and not c2m_bad
    results[str(n)] = {"allPass": ok, "compare": comp,
                       "c2m_mismatch": c2m_bad[:5]}
    print(f"n={n} unique={unique} m5={m5} nonhalf={nonhalf} "
          f"circles_match={comp['circles'][2]} allPass={ok}")

allpass = all(r["allPass"] for r in results.values())
with open(OUT, "w") as f:
    json.dump({"meta": {"script": "xr_census_indep.py",
                        "nmin": NMIN, "nmax": NMAX},
               "allPass": allpass, "results": results}, f,
              sort_keys=True, indent=1)
    f.write("\n")
print(f"ALLPASS={allpass}")
sys.exit(0 if allpass else 1)
