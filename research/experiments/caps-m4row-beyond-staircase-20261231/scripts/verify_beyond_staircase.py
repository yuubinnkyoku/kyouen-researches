#!/usr/bin/env python3
"""CAPS m=4 row - beyond-staircase structure verifier (2125z fast lane, provisional K8358).

Gates (fail-closed, exact integers, stdlib only):
  G1  engine regression (SEED-T identity + Z-ROW [4,M] + K8327 published value)
  G2  EXT-ZROW: Num(t,v)=0 for all integers t in [0,M]  (universal lemma, machine check)
  G3  STAIRCASE-EXT: zero triangle {t in [0,M], t+k<=M} + constant anti-diagonal
      t+k=M+1 for t in [0,M+1] (finite differences, direct)
  G4  t-line census: zero set on [0,cap] is exactly [0,M]; sign structure
      (+ on [M+1,e]; single crossing to - when A_a(v)<0; never-exit when A_a(v)>0)
  G5  beyond-region census: non-vanishing + per-row single crossing (rows t in [0,M+1]),
      d_{a+1} == (a+1)! * A_a(v)
  G6  m-column unification: m(v)(a) = max{k: d_k(4,v)>0} reproduces published tables
  G7  published e-value retrodictions (K8303/K8305/K8306/K8307/K8325/K8327/exitL38-40)
"""
import json, math, sys, time

def prod(rng):
    r = 1
    for x in rng:
        r *= x
    return r

def NumL(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prod(N - j for j in range(4, a)) * prod(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prod(N - j for j in range(4, a)) * prod(tv - i for i in range(0, 3))
    t3 = tv * prod(N - j for j in range(1, a))
    t4 = (t - a) * t * prod(N - j for j in range(1, a))
    t5 = prod(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prod(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def M_of(a, v): return (a - 1) // (v + 1)
def A_lead(a, v): return 2 * v**3 * (v + 1)**(a - 4) - (v + 1)**(a - 1) - v**(a - 1)
def sgn(x): return (x > 0) - (x < 0)

def F_seed(a, v):
    return (768*(a-5)*v**3 - 192*(a*a-10*a+27)*v**2 + 32*(a**3-12*a*a+50*a-72)*v
            - 2*(a**4-16*a**3+89*a*a-218*a+216))

def vals_line(a, v, tmin, tmax):
    return [NumL(a, t, v) for t in range(tmin, tmax + 1)]

def diff_triangle(vals):
    """D[k][i] = Delta^k Num(tmin+i); returns list of rows (k-th row has len-k entries)."""
    rows = [vals[:]]
    cur = vals[:]
    while len(cur) > 1:
        cur = [cur[i+1] - cur[i] for i in range(len(cur) - 1)]
        rows.append(cur)
    return rows

CHECKS = [0]
FAILS = []
def check(gate, cond, label):
    CHECKS[0] += 1
    if not cond:
        FAILS.append((gate, label))
    return cond

def gate(name):
    def deco(fn):
        def wrapped(res):
            t0 = time.time()
            out = fn(res)
            res["gates"][name] = {"pass": not any(f[0] == name for f in FAILS),
                                  "checks": out, "seconds": round(time.time() - t0, 1)}
            return res
        return wrapped
    return deco

# ---------------- G1 ----------------
@gate("G1_engine_regression")
def g1(res):
    n = 0
    for a in range(6, 41):
        for v in range(2, 21):
            P4 = prod(4*v+4-j for j in range(4, a))
            check("G1", NumL(a, 4, v) == P4 * F_seed(a, v), "seed-identity %d,%d" % (a, v)); n += 1
    for a in range(6, 61):
        for v in range(2, 26):
            M = M_of(a, v)
            for m in range(4, M + 1):
                check("G1", NumL(a, m, v) == 0, "zrow %d,%d,%d" % (a, v, m)); n += 1
    check("G1", NumL(29, 4, 7) == 184150121038718278032024403968000000, "K8327 d0(4,7)@29"); n += 1
    return n

# ---------------- G2 ----------------
@gate("G2_ext_zrow")
def g2(res):
    n = 0
    for a in range(6, 81):
        for v in range(2, 31):
            M = M_of(a, v)
            if M < 0: continue
            for t in range(0, M + 1):
                check("G2", NumL(a, t, v) == 0, "extzrow %d,%d,%d" % (a, v, t)); n += 1
            # proof-step inequalities for t in [2,3] within window
            for t in (2, 3):
                if t <= M:
                    check("G2", 4 <= t*(v+1) <= a-1, "jfactor %d,%d,%d" % (a, v, t))
                    check("G2", 0 <= t*v <= a-1-t, "tvfactor %d,%d,%d" % (a, v, t)); n += 2
            if M >= 1:
                check("G2", v <= a-2, "t=1 jfactor cond %d,%d" % (a, v)); n += 1
    return n

# ---------------- G3 ----------------
@gate("G3_staircase_ext")
def g3(res):
    n = 0
    for a in range(6, 51):
        for v in range(2, 21):
            M = M_of(a, v)
            if M < 4: continue
            tmin, tmax = 0, M + 1 + a + 1
            vals = vals_line(a, v, tmin, tmax)
            D = diff_triangle(vals)
            # (i) zero triangle: t in [0,M], k >= 0, t+k <= M
            for t0 in range(0, M + 1):
                for k in range(0, M - t0 + 1):
                    check("G3", D[k][t0 - tmin] == 0, "tri %d,%d,%d,%d" % (a, v, t0, k)); n += 1
            # (ii) constant anti-diagonal t+k = M+1, t in [0, M+1]
            bnd = NumL(a, M + 1, v)
            check("G3", bnd > 0, "bnd>0 %d,%d" % (a, v)); n += 1
            for t0 in range(0, M + 2):
                k = M + 1 - t0
                check("G3", D[k][t0 - tmin] == bnd, "diag %d,%d,%d" % (a, v, t0)); n += 1
    return n

# ---------------- G4 ----------------
def tline_scan(a, v, cap):
    """Scan t in [0,cap]. Return (zeros, e, pattern_ok, detail).
    pattern: zeros exactly [0,M]; then +; then (if A<0) single flip to -;
    if A>0: + to cap. e = last positive t (None if never positive... M+1 always positive)."""
    M = M_of(a, v)
    vals = vals_line(a, v, 0, cap)
    sA = sgn(A_lead(a, v))
    zeros = [t for t in range(0, cap + 1) if vals[t] == 0]
    ok = (zeros == list(range(0, M + 1)))
    e = None; cross = None
    signs = [sgn(x) for x in vals]
    # after M: expect all + until e, then all - (if sA<0)
    pos = [t for t in range(M + 1, cap + 1) if signs[t] > 0]
    neg = [t for t in range(M + 1, cap + 1) if signs[t] < 0]
    if sA < 0:
        if neg:
            cross = min(neg)
            e = cross - 1
            ok = ok and all(s > 0 for s in signs[M+1:cross]) and all(s < 0 for s in signs[cross:cap+1])
            status = "exited"
        else:
            ok = ok and all(s > 0 for s in signs[M+1:cap+1])
            status = "e>cap"
    else:
        ok = ok and all(s > 0 for s in signs[M+1:cap+1])
        status = "never-exit"
    return {"a": a, "v": v, "M": M, "signA": sA, "zeros_ok": ok, "e": e,
            "status": status, "cap": cap}

@gate("G4_tline_census")
def g4(res):
    n = 0; census = []
    # Domain A: v=2,3 a=6..60 (deep cap)
    for v in (2, 3):
        for a in range(6, 61):
            cap = 8 * a + 100
            r = tline_scan(a, v, cap)
            check("G4", r["zeros_ok"], "tlineA %d,%d" % (a, v))
            check("G4", r["status"] == "exited", "domainA must exit %d,%d (%s)" % (a, v, r["status"]))
            check("G4", r["e"] is not None and r["e"] < cap, "exitA %d,%d" % (a, v))
            check("G4", r["signA"] < 0, "domainA signA %d,%d" % (a, v))
            census.append(r); n += 4
    # Domain B: v=4..16, a=6..60
    for v in range(4, 17):
        for a in range(6, 61):
            cap = 3 * a + 60
            r = tline_scan(a, v, cap)
            check("G4", r["zeros_ok"], "tlineB %d,%d" % (a, v))
            # consistency: exited/e>cap => A<0, never-exit => A>0
            if r["status"] == "never-exit":
                check("G4", r["signA"] > 0, "never-exit needs A>0 %d,%d" % (a, v))
            else:
                check("G4", r["signA"] < 0, "exit needs A<0 %d,%d" % (a, v))
            census.append(r); n += 2
    # negative-t spot: no zeros at t=-1,-2 (zero set on the integer line is [0,M]-side)
    for a in range(6, 41):
        for v in range(2, 16):
            check("G4", NumL(a, -1, v) != 0, "neg t=-1 %d,%d" % (a, v))
            check("G4", NumL(a, -2, v) != 0, "neg t=-2 %d,%d" % (a, v)); n += 2
    res["tline_census"] = census
    return n

# ---------------- G5 ----------------
@gate("G5_beyond_region")
def g5(res):
    n = 0; census = []
    for a in range(6, 56):
        for v in range(2, 17):
            M = M_of(a, v)
            if M < 4: continue
            tmin, tmax = 0, M + 1 + a + 1
            vals = vals_line(a, v, tmin, tmax)
            D = diff_triangle(vals)
            sA = sgn(A_lead(a, v))
            fact = math.factorial(a + 1) * A_lead(a, v)
            rowinfo = {}
            ok_all = True
            for t0 in range(0, M + 2):
                # beyond region: k >= max(0, M+2-t0), k <= a+1
                kb = max(0, M + 2 - t0)
                seq = []
                for k in range(kb, a + 2):
                    val = D[k][t0 - tmin]
                    check("G5", val != 0, "nonvan %d,%d,%d,%d" % (a, v, t0, k)); n += 1
                    seq.append(sgn(val))
                # single crossing: at most one sign change in seq
                flips = sum(1 for i in range(len(seq) - 1) if seq[i] != seq[i+1])
                check("G5", flips <= 1, "single-cross %d,%d,%d" % (a, v, t0)); n += 1
                # tail sign must equal sign(A)
                check("G5", seq[-1] == sA, "tailsign %d,%d,%d" % (a, v, t0)); n += 1
                # d_{a+1} identity
                check("G5", D[a+1][t0 - tmin] == fact, "dA identity %d,%d,%d" % (a, v, t0)); n += 1
                if sA < 0:
                    neg = [i for i, s in enumerate(seq) if s < 0]
                    kstar = kb + neg[0] if neg else None
                else:
                    kstar = None
                rowinfo[t0] = kstar
                ok_all = ok_all and flips <= 1
            census.append({"a": a, "v": v, "M": M, "signA": sA, "kstar": rowinfo})
    res["beyond_census"] = census
    return n

# ---------------- G6 ----------------
PUBLISHED_M = {
    2: {22: 17, 23: 18, 24: 19, 25: 20, 26: 21, 27: 22, 28: 23, 29: 24, 30: 24, 60: 51, 85: 72},
    3: {29: 27, 38: 35, 40: 37},
    4: {6: 3, 7: 5, 8: 7, 11: 11, 12: 12, 13: 13, 14: 14, 15: 15, 16: 16, 17: 17, 18: 19, 19: 20, 20: 21},
    5: {6: 3, 7: 5, 8: 7, 9: 9, 10: 10, 11: 11, 12: 13, 13: 14, 14: 15},
    6: {6: 4, 7: 6, 8: 8, 9: 9, 10: 11},
    7: {6: 4, 7: 6, 8: 8, 9: 9, 10: 11},
    8: {6: 4, 7: 6, 8: 8, 9: 10, 10: 11},
}

def m_of(a, v):
    d = [NumL(a, 4 + j, v) for j in range(0, a + 2)]
    D = diff_triangle(d)
    best = None
    for k in range(0, a + 2):
        if D[k][0] > 0: best = k
    return best

@gate("G6_m_column_unification")
def g6(res):
    n = 0
    for v, table in PUBLISHED_M.items():
        for a, mp in table.items():
            check("G6", m_of(a, v) == mp, "m %d,%d: got %s want %s" % (v, a, m_of(a, v), mp)); n += 1
    return n

# ---------------- G7 ----------------
PUBLISHED_E = [
    (8, [12, 20, 32, 51, 79, 123, 198, 336, 659, 2109], 2),          # K8303 v=2..11
    (9, [15, 27, 51, 102, 249, 2180], 2),                             # K8305 v=2..7
    (10, [18, 35, 78, 249], 2),                                       # K8306 v=2..5
    (11, [21, 44, 118, 2537], 2),                                     # K8307 v=2..5
]
PUBLISHED_E23 = {  # (v, a) -> e
    (2, 8): 12, (2, 9): 15, (2, 10): 18, (2, 11): 21, (2, 12): 23, (2, 13): 26,
    (2, 14): 29, (2, 15): 31, (2, 16): 34, (2, 17): 36, (2, 18): 39, (2, 19): 41,
    (2, 20): 44, (2, 21): 46, (2, 22): 49, (2, 23): 51, (2, 24): 54,
    (2, 28): 63, (2, 29): 66, (2, 30): 68, (2, 31): 71,
    (2, 38): 88, (2, 39): 90, (2, 40): 93,
    (3, 8): 20, (3, 9): 27, (3, 10): 35, (3, 11): 44, (3, 29): 176, (3, 40): 247,
    (2, 12): 23, (2, 13): 26, (2, 14): 29, (2, 15): 31, (2, 16): 34, (2, 17): 36,
    (3, 12): 52, (3, 13): 61, (3, 14): 69, (3, 15): 78, (3, 16): 86, (3, 17): 93,
    (2, 24): 54, (2, 25): 56, (2, 26): 58, (2, 27): 61,
    (3, 24): 143, (3, 25): 150, (3, 26): 156, (3, 27): 163,
}

# deep e(4) retrodictions (K8308..K8314 published L(12)..L(17) exits, v=4)
PUBLISHED_E4_DEEP = [(12, 178), (13, 272), (14, 429), (15, 720), (16, 1382), (17, 3980)]

@gate("G7_published_e_retrodict")
def g7(res):
    n = 0
    for a, elist, v0 in PUBLISHED_E:
        for i, e in enumerate(elist):
            v = v0 + i
            cap = max(e + 60, 8 * a + 100)
            r = tline_scan(a, v, cap)
            check("G7", r["status"] == "exited" and r["e"] == e,
                  "e-retro a=%d v=%d got %s want %d (%s)" % (a, v, r["e"], e, r["status"])); n += 1
    for (v, a), e in PUBLISHED_E23.items():
        cap = 8 * a + 100
        r = tline_scan(a, v, cap)
        check("G7", r["status"] == "exited" and r["e"] == e,
              "e23-retro a=%d v=%d got %s want %d" % (a, v, r["e"], e)); n += 1
    for a, e in PUBLISHED_E4_DEEP:
        cap = e + 120
        r = tline_scan(a, 4, cap)
        check("G7", r["status"] == "exited" and r["e"] == e,
              "e4-deep a=%d got %s want %d (%s)" % (a, r["e"], e, r["status"])); n += 1
    return n

def main():
    res = {"gates": {}, "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    for g in (g1, g2, g3, g4, g5, g6, g7):
        res = g(res)
    res["total_checks"] = CHECKS[0]
    res["all_pass"] = not FAILS
    res["finished"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    if FAILS:
        res["failures"] = FAILS[:50]
        print("FAILURES (%d):" % len(FAILS))
        for f in FAILS[:20]: print("  ", f)
    # strip heavy census detail from gate json but keep summary
    print(json.dumps({"gates": res["gates"], "total_checks": res["total_checks"],
                      "all_pass": res["all_pass"]}, indent=1))
    with open("output/beyond_verification.json", "w") as f:
        json.dump(res, f, indent=1)
    with open("output/beyond_census.json", "w") as f:
        json.dump({"tline": res.pop("tline_census"), "beyond": res.pop("beyond_census")}, f, indent=1)
    with open("output/beyond_verification.json", "w") as f:
        json.dump(res, f, indent=1)
    print("ALL GATES PASS" if res["all_pass"] else "GATE FAILURE", "-", res["total_checks"], "checks")

if __name__ == "__main__":
    import os
    os.makedirs("output", exist_ok=True)
    main()
