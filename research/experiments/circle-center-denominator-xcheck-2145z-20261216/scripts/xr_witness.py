#!/usr/bin/env python3
"""xr_witness.py — independent verification of the K2543 witness circles
and of the EX / EX' existence constructions (2145z session).

XR-W  every row of witness-circles.json ([n, cu, cv, cd, base, m, nc, M]):
      gcd(cu,cv,cd)=1 (reduced center), M = cd*base + cu^2+cv^2 (RC identity),
      direct board scan of cd(x^2+y^2) - 2(cu x + cv y) = base on [0,n)^2
      gives exactly m points and nc corners, m >= 5 (n9_nonhalf additionally:
      center non-half-integer), section sizes match the "all<k>" names.
XR-FA first-appearance rows: M equals the published minq value for cd, and
      the published per-n denominator histograms (census n<=19, probe n<=22)
      contain no m>=5 circle with that denominator on any smaller board.
XR-EX EX construction (published): g=(1+q0)+q0 i, z_j = g^j * conj(g)^(4-j),
      j=0..4 — for q0=1..64: 5 distinct z, |z_j|^2 = (2q0^2+2q0+1)^4,
      z_j = (1,0) mod q0, class primitive, center ((q0-1)/q0,0) reduced,
      lifted points lattice, m >= 5 by direct count in the class.
XR-EX' improved construction: g = 1 + q0 i, same checks for q0=2..64 with
      M = (1+q0^2)^4 < (2q0^2+2q0+1)^4, giving minq(q0) <= (1+q0^2)^4
      (q0 >= 2; for q0 = 1 the ratio g/conj(g) has order 4 and the five
      z_j collide — hence the restriction).  Also checks the bound against
      every known minq value (published + 1e7 extension).

stdlib only, deterministic.
"""
import json
import sys
from math import gcd, isqrt
from collections import Counter

BASE = ""  # cwd-relative
W = json.load(open(sys.argv[1] if len(sys.argv) > 1
                   else "published/witness-circles.json"))
MINQ = json.load(open(sys.argv[2] if len(sys.argv) > 2
                      else "published/minq-table.json"))["results"]
EXT = json.load(open(sys.argv[3] if len(sys.argv) > 3
                     else "xr/xr-minq-ext-1e8.json"))["results"]

fails = []
def chk(name, cond, data):
    if not cond:
        fails.append((name, data))
        print(f" FAIL {name} {data}")

# ---------- XR-W: per-row verification ----------
sec_sizes = {"n13_denom14_all4": 4, "n19_rcscan_excluded_R2gt144_all8": 8,
             "n22_denom22_all124": 124, "n22_denom5_all52": 52,
             "n9_nonhalf_all36": 36}
nrows = 0
for sec in ["first_appearance_minM_witnesses"] + list(sec_sizes):
    rows = W[sec]
    if sec in sec_sizes:
        chk(f"XR-W-size-{sec}", len(rows) == sec_sizes[sec],
            {"rows": len(rows), "expected": sec_sizes[sec]})
    for r in rows:
        n, cu, cv, cd, base, m, nc, M = r
        nrows += 1
        chk(f"XR-W-gcd-{r[:4]}", gcd(gcd(cu, cv), cd) == 1, {})
        chk(f"XR-W-M-{r[:4]}", M == cd * base + cu * cu + cv * cv,
            {"M": M, "rhs": cd * base + cu * cu + cv * cv})
        pts = []
        corners = 0
        cl = {(0, 0), (n - 1, 0), (0, n - 1), (n - 1, n - 1)}
        for x in range(n):
            for y in range(n):
                if cd * (x * x + y * y) - 2 * (cu * x + cv * y) == base:
                    pts.append((x, y))
                    if (x, y) in cl:
                        corners += 1
        chk(f"XR-W-m-{r[:4]}", len(pts) == m, {"found": len(pts), "m": m})
        chk(f"XR-W-nc-{r[:4]}", corners == nc, {"found": corners, "nc": nc})
        chk(f"XR-W-m5-{r[:4]}", m >= 5, {"m": m})
        if sec == "n9_nonhalf_all36":
            nh = (2 * cu) % cd != 0 or (2 * cv) % cd != 0
            chk(f"XR-W-nonhalf-{r[:4]}", nh, {"cu": cu, "cv": cv, "cd": cd})
        if sec == "n19_rcscan_excluded_R2gt144_all8":
            # R^2 = M / cd^2 > 144 claim
            chk(f"XR-W-R2-{r[:4]}", M > 144 * cd * cd, {"M": M, "cd": cd})

# ---------- XR-FA: first appearance cross-checks ----------
pern = {}
for n in range(3, 20):
    d = json.load(open(f"output/census-n{n}.json"))
    pern[n] = {int(k): v for k, v in d["denom_hist"].items()}
for n in range(19, 23):
    d = json.load(open(f"output/probe-n{n}.json"))
    pern[n] = {int(k): v for k, v in d["denom_hist"].items()}
for r in W["first_appearance_minM_witnesses"]:
    n, cu, cv, cd, base, m, nc, M = r
    pv = MINQ.get(str(cd))
    chk(f"XR-FA-minq-{cd}", pv is not None and pv["minM"] == M,
        {"cd": cd, "M": M, "pub": pv and pv["minM"]})
    for nn in range(3, n):
        if nn in pern and cd in pern[nn]:
            chk(f"XR-FA-earlier-{cd}-n{nn}", False,
                {"cd": cd, "n_first": n, "found_at": nn})
    chk(f"XR-FA-at-{cd}-n{n}", n in pern and pern[n].get(cd, 0) >= 1,
        {"cd": cd, "n": n, "hist": pern.get(n)})

# ---------- Gaussian integer helpers ----------
def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])
def gconj(z):
    return (z[0], -z[1])
def gpow(z, k):
    r = (1, 0)
    while k:
        if k & 1:
            r = gmul(r, z)
        z = gmul(z, z)
        k >>= 1
    return r

def factor(m):
    f = Counter()
    p = 2
    while p * p <= m:
        while m % p == 0:
            f[p] += 1
            m //= p
        p += 1
    if m > 1:
        f[m] += 1
    return f

def all_reps(M):
    """all (x,y) with x^2+y^2 = M, signs+swap included."""
    f = factor(M)
    for p, e in f.items():
        if p % 4 == 3:
            assert e % 2 == 0
    # generate via Gaussian factorisation
    combos = [(1, 0)]
    for p, e in f.items():
        if p == 2:
            gg = (1, 1)
            pw = [gpow(gg, j) for j in range(e + 1)]
        elif p % 4 == 1:
            b = 0
            while 2 * b * b <= p:
                a = isqrt(p - b * b)
                if a * a == p - b * b and a >= b:
                    break
                b += 1
            gg = (a, b)
            pw = [gmul(gpow(gg, j), gpow(gconj(gg), e - j))
                  for j in range(e + 1)]
        else:  # p % 4 == 3, e even
            pw = [gpow((p, 0), e // 2)]
        combos = [gmul(c, w) for c in combos for w in pw]
    out = set()
    for c in combos:
        for u in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            out.add(gmul(c, u))
    return list(out)

def verify_construction(q0, g, label):
    N = g[0] * g[0] + g[1] * g[1]
    M = N ** 4
    zs = [gmul(gpow(g, j), gpow(gconj(g), 4 - j)) for j in range(5)]
    chk(f"{label}-distinct-{q0}", len(set(zs)) == 5, {"zs": zs})
    chk(f"{label}-norm-{q0}", all(z[0] * z[0] + z[1] * z[1] == M for z in zs),
        {})
    chk(f"{label}-cong-{q0}",
        all(z[0] % q0 == 1 % q0 and z[1] % q0 == 0 for z in zs), {})
    # class (1,0) primitive, center ((q0-1)/q0, 0)
    chk(f"{label}-prim-{q0}", gcd(gcd(1, 0), q0) == 1, {})
    w0 = (q0 - 1, 0)
    chk(f"{label}-w0-{q0}", gcd(gcd(w0[0], w0[1]), q0) == 1, {})
    # lifted points are lattice
    pts = [((z[0] + w0[0]) // q0, (z[1] + w0[1]) // q0) for z in zs]
    chk(f"{label}-lattice-{q0}",
        all(p[0] * q0 == z[0] + w0[0] and p[1] * q0 == z[1] + w0[1]
            for p, z in zip(pts, zs)), {})
    # direct count of reps in class (1,0) mod q0
    reps = all_reps(M)
    cnt = sum(1 for z in reps
              if z[0] % q0 == 1 % q0 and z[1] % q0 == 0)
    chk(f"{label}-count-{q0}", cnt >= 5, {"cnt": cnt})
    return M

# ---------- XR-EX: published construction ----------
exM = {}
for q0 in range(1, 65):
    exM[q0] = verify_construction(q0, (1 + q0, q0), "XR-EX")

# ---------- XR-EX': improved construction ----------
expM = {}
for q0 in range(2, 65):
    expM[q0] = verify_construction(q0, (1, q0), "XR-EX'")
    chk(f"XR-EX'-lt-EX-{q0}", expM[q0] < exM[q0],
        {"exp": expM[q0], "ex": exM[q0]})

# ---------- bound vs known minq ----------
known = {}
for q, r in MINQ.items():
    if r:
        known[int(q)] = r["minM"]
for q, r in EXT.items():
    if r:
        known[int(q)] = r["minM"]
for q0, M in expM.items():
    if q0 in known:
        chk(f"XR-EX'-bound-{q0}", known[q0] <= M,
            {"minq": known[q0], "bound": M})

log = {"meta": {"script": "xr_witness.py",
                "witness_rows": nrows,
                "sections": {k: len(W[k]) for k in W if k != "meta"}},
       "allPass": not fails,
       "fails": fails[:20],
       "ex_M": exM, "exp_M": expM}
with open(sys.argv[4] if len(sys.argv) > 4 else "xr/xr-witness.json", "w") as f:
    json.dump(log, f, sort_keys=True, indent=1)
    f.write("\n")
print(f"allPass={not fails} witness_rows={nrows} fails={len(fails)}")
print(f"EX  q0=64: M={exM[64]}  EX' q0=64: M={expM[64]}")
sys.exit(0 if not fails else 1)
