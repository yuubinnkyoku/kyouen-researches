#!/usr/bin/env python3
"""CAPS m=4 row - flip/stall census verifier (2300z fast lane, provisional K8363).

Census claims under verification (all recomputed from scratch here, exact
integers, no floats, fail-closed, deterministic, stdlib only):

  B1  Lemma ROW0-NEWTON (hand-proved): with M = floor((a-1)/(v+1)) and
      g(t) = NumL_a(t, v) / t^{(M+1)} (polynomial, EXT-ZROW), the row-0
      differences satisfy d_k(0,v) = k! * Delta^{k-M-1} g(M+1) / (k-M-1)!
      for k in [M+1, a+1], and d_k(0,v) = 0 for k <= M (zero triangle).
      Exact Fraction check over v in [2,10] x a in [6,60].
  B2  Single-crossing (C2-ii) + zero triangle for rows 0..4:
      v=2, a in [6,400] and v=3, a in [6,430], full recomputation,
      0 violations.
  B3  v=2 row 0 stall table: 50 stalls, exact list, gap multiset {8:36, 7:13}.
  B4  v=3 row 0 stall table: 23 stalls, exact list; quasi-law
      s_i = (35i+30)//2 holds for i in [1,22], first deviation at i=23
      (actual 418, predicted 417).
  B5  L3 stall law REFUTED: m(2)(a) = k*(4)(a) - 1; the published law
      m(2)(a) = a - 5 - floor((a-22)/8) is exact on [22,84], fails first
      at a=85 (m(2)(85)=72, law predicts 73), 221 failures in [85,400].
      Published m(2) values (11 points) reproduced.
  B6  v=2 row 0 formula k*(0) = a - floor((a-3)/8) (2125z) is exact only on
      [13,49], fails from a=50, 259 failures in [13,400].
  B7  Sturmionic gap bounds: v=2 rows 0..4 gaps subset {7,8,9} with mean in
      [7.7, 7.8]; v=3 rows 0..4 gaps subset {17,18,19,20} with mean in
      [17.5, 17.7].
"""
import json, math, sys, time
from fractions import Fraction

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
def sgn(x): return (x > 0) - (x < 0)
def ff(t, m):
    r = 1
    for i in range(m):
        r *= (t - i)
    return r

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

ROWMAX = 4

def row_flips(a, v):
    """Difference-table extraction of k*(t0) for rows 0..min(M+1,ROWMAX).
    Returns (M, {t0: kstar or None}, single_crossing_ok)."""
    M = M_of(a, v)
    tmax = min(M + 1, ROWMAX)
    n = tmax + a + 2
    vals = [NumL(a, t, v) for t in range(0, n + 1)]
    D = [vals]
    for k in range(1, a + 2):
        prev = D[-1]
        D.append([prev[i + 1] - prev[i] for i in range(len(prev) - 1)])
    out = {}
    ok = True
    for t0 in range(0, tmax + 1):
        kb = M + 2 - t0
        if kb < 0:
            kb = 0
        seq = []
        for k in range(kb, a + 2):
            val = D[k][t0]
            if val == 0:
                ok = False
                break
            seq.append(sgn(val))
        if not ok:
            out[t0] = None
            continue
        flips = sum(1 for i in range(len(seq) - 1) if seq[i] != seq[i + 1])
        if flips > 1:
            ok = False
            out[t0] = None
            continue
        neg = [i for i, s in enumerate(seq) if s < 0]
        out[t0] = (kb + neg[0]) if neg else None
    return M, out, ok

def kstar_table(v, amax):
    """{a: {t0: kstar}} for a in [6, amax]; also returns single-crossing flag."""
    tab = {}
    ok_all = True
    for a in range(6, amax + 1):
        M, ks, ok = row_flips(a, v)
        tab[a] = ks
        ok_all = ok_all and ok
    return tab, ok_all

def stalls_of(tab, t0):
    k = {a: ks.get(t0) for a, ks in tab.items()}
    k = {a: x for a, x in k.items() if x is not None}
    return [a for a in sorted(k) if a - 1 in k and k[a] == k[a - 1]]

# ---------------- B1: Lemma ROW0-NEWTON ----------------
@gate("B1_row0_newton")
def b1(res):
    n = 0
    for v in range(2, 11):
        for a in range(6, 61):
            M = M_of(a, v)
            # g values at t = M+1 .. a+1  (g = Num / t^{(M+1)})
            gv = [Fraction(NumL(a, t, v), ff(t, M + 1)) for t in range(M + 1, a + 2)]
            # forward differences of g at c = M+1
            diff = [list(gv)]
            for j in range(1, len(gv)):
                prev = diff[-1]
                diff.append([prev[i + 1] - prev[i] for i in range(len(prev) - 1)])
            # full difference table of Num for row 0
            vals = [NumL(a, t, v) for t in range(0, a + 3)]
            D = [vals]
            for k in range(1, a + 2):
                prev = D[-1]
                D.append([prev[i + 1] - prev[i] for i in range(len(prev) - 1)])
            for k in range(0, M + 1):
                check("B1_row0_newton", D[k][0] == 0, "zero-tri a=%d v=%d k=%d" % (a, v, k)); n += 1
            for k in range(M + 1, a + 2):
                j = k - M - 1
                lhs = Fraction(D[k][0])
                rhs = Fraction(math.factorial(k)) * Fraction(diff[j][0], math.factorial(j))
                check("B1_row0_newton", lhs == rhs, "ident a=%d v=%d k=%d" % (a, v, k)); n += 1
    return n

# ---------------- B2: single crossing, rows 0..4, full census range ----------------
@gate("B2_single_crossing")
def b2(res):
    n = 0
    for v, amax in ((2, 400), (3, 430)):
        tab, ok_all = kstar_table(v, amax)
        res["kstar_v%d" % v] = {str(a): {str(t): ks.get(t) for t in sorted(ks)} for a, ks in tab.items()}
        check("B2_single_crossing", ok_all, "v=%d all a in [6,%d]" % (v, amax)); n += 1
        for a, ks in tab.items():
            for t0, kstar in ks.items():
                check("B2_single_crossing", kstar is not None, "v=%d a=%d t0=%d" % (v, a, t0)); n += 1
    return n

V2_ROW0_STALLS = [19, 27, 35, 43, 50, 58, 66, 73, 81, 89, 97, 104, 112, 120, 128,
                  135, 143, 151, 158, 166, 174, 182, 189, 197, 205, 212, 220, 228,
                  236, 243, 251, 259, 266, 274, 282, 290, 297, 305, 313, 320, 328,
                  336, 344, 351, 359, 367, 374, 382, 390, 398]
V3_ROW0_STALLS = [32, 50, 67, 85, 102, 120, 137, 155, 172, 190, 207, 225, 242,
                  260, 277, 295, 312, 330, 347, 365, 382, 400, 418]
V2_ROW4_STALLS_16 = [22, 30, 38, 46, 54, 62, 70, 78, 85, 93, 101, 109, 116, 124, 132, 139]

# ---------------- B3: v=2 row 0 stall table ----------------
@gate("B3_stalls_v2r0")
def b3(res):
    n = 0
    tab = {int(a): {int(t): k for t, k in ks.items()} for a, ks in res["kstar_v2"].items()}
    stalls = stalls_of(tab, 0)
    check("B3_stalls_v2r0", stalls == V2_ROW0_STALLS, "stall list equality"); n += 1
    gaps = [b - a for a, b in zip(stalls, stalls[1:])]
    from collections import Counter
    cnt = dict(Counter(gaps))
    check("B3_stalls_v2r0", cnt == {8: 36, 7: 13}, "gap multiset %s" % cnt); n += 1
    check("B3_stalls_v2r0", len(stalls) == 50 and stalls[0] == 19 and stalls[-1] == 398,
          "count/endpoints"); n += 1
    return n

# ---------------- B4: v=3 row 0 stall table + quasi-law ----------------
@gate("B4_stalls_v3r0")
def b4(res):
    n = 0
    tab = {int(a): {int(t): k for t, k in res["kstar_v3"][str(a)].items()}
           for a in map(int, res["kstar_v3"].keys())}
    stalls = stalls_of(tab, 0)
    check("B4_stalls_v3r0", stalls == V3_ROW0_STALLS, "stall list equality"); n += 1
    check("B4_stalls_v3r0", len(stalls) == 23 and stalls[0] == 32 and stalls[-1] == 418,
          "count/endpoints"); n += 1
    pred = [(35 * i + 30) // 2 for i in range(1, len(stalls) + 1)]
    mism = [i for i, (s, p) in enumerate(zip(stalls, pred), 1) if s != p]
    check("B4_stalls_v3r0", mism == [23], "quasi-law match i<=22, mismatch i=23: %s" % mism); n += 1
    check("B4_stalls_v3r0", stalls[22] == 418 and pred[22] == 417, "deviation values 418 vs 417"); n += 1
    return n

# ---------------- B5: L3 stall law refuted ----------------
PUBLISHED_M2 = {22: 17, 23: 18, 24: 19, 25: 20, 26: 21, 27: 22, 28: 23, 29: 24,
                 30: 24, 60: 51, 85: 72}

@gate("B5_l3_refuted")
def b5(res):
    n = 0
    tab = {int(a): {int(t): k for t, k in res["kstar_v2"][str(a)].items()}
           for a in map(int, res["kstar_v2"].keys())}
    k4 = {a: ks.get(4) for a, ks in tab.items()}
    k4 = {a: x for a, x in k4.items() if x is not None}
    m2 = {a: k - 1 for a, k in k4.items()}
    for a, m in PUBLISHED_M2.items():
        check("B5_l3_refuted", m2.get(a) == m, "published m(2)(%d)=%d got %s" % (a, m, m2.get(a))); n += 1
    law = lambda a: a - 5 - (a - 22) // 8
    ok_range = all(m2[a] == law(a) for a in range(22, 85) if a in m2)
    check("B5_l3_refuted", ok_range, "law exact on [22,84]"); n += 1
    check("B5_l3_refuted", m2.get(85) == 72 and law(85) == 73,
          "first failure at a=85: m=72 law=73"); n += 1
    fails = [a for a in range(85, 401) if a in m2 and m2[a] != law(a)]
    check("B5_l3_refuted", len(fails) == 221 and fails[0] == 85,
          "failure count [85,400] = %d" % len(fails)); n += 1
    stalls4 = [a for a in sorted(m2) if a - 1 in m2 and k4[a] == k4[a - 1]]
    check("B5_l3_refuted", stalls4[:16] == V2_ROW4_STALLS_16,
          "row4 stall head: %s" % stalls4[:16]); n += 1
    gaps4 = [b - a for a, b in zip(stalls4, stalls4[1:])]
    check("B5_l3_refuted", gaps4[:7] == [8, 8, 8, 8, 8, 8, 8] and gaps4[7] == 7,
          "row4 first 7-gap at 78->85: %s" % gaps4[:8]); n += 1
    return n

# ---------------- B6: v=2 row 0 2125z formula validity range ----------------
@gate("B6_v2_formula_range")
def b6(res):
    n = 0
    tab = {int(a): {int(t): k for t, k in res["kstar_v2"][str(a)].items()}
           for a in map(int, res["kstar_v2"].keys())}
    k0 = {a: ks.get(0) for a, ks in tab.items()}
    law = lambda a: a - (a - 3) // 8
    ok_range = all(k0[a] == law(a) for a in range(13, 50) if a in k0)
    check("B6_v2_formula_range", ok_range, "formula exact on [13,49]"); n += 1
    check("B6_v2_formula_range", k0.get(50) is not None and k0[50] != law(50),
          "first failure at a=50: k*=%s law=%d" % (k0.get(50), law(50))); n += 1
    fails = [a for a in range(50, 401) if a in k0 and k0[a] != law(a)]
    check("B6_v2_formula_range", len(fails) == 259 and fails[0] == 50,
          "failure count [50,400] = %d" % len(fails)); n += 1
    return n

# ---------------- B7: sturmionic gap bounds, rows 0..4 ----------------
@gate("B7_gap_bounds")
def b7(res):
    n = 0
    for v, allowed, lo, hi in ((2, {7, 8, 9}, 7.7, 7.8), (3, {17, 18, 19, 20}, 17.5, 17.7)):
        tab = {int(a): {int(t): k for t, k in res["kstar_v%d" % v][str(a)].items()}
               for a in map(int, res["kstar_v%d" % v].keys())}
        for t0 in range(0, ROWMAX + 1):
            stalls = stalls_of(tab, t0)
            gaps = [b - a for a, b in zip(stalls, stalls[1:])]
            check("B7_gap_bounds", set(gaps) <= allowed,
                  "v=%d t0=%d gaps %s" % (v, t0, sorted(set(gaps)))); n += 1
            if len(stalls) >= 2:
                alpha = (stalls[-1] - stalls[0]) / (len(stalls) - 1)
                check("B7_gap_bounds", lo <= alpha <= hi,
                      "v=%d t0=%d alpha %.4f" % (v, t0, alpha)); n += 1
    return n

def main():
    res = {"census": "row flip/stall census v2 a<=400, v3 a<=430, rows 0..4 (recomputed)",
           "gates": {}}
    t0 = time.time()
    b1(res); b2(res); b3(res); b4(res); b5(res); b6(res); b7(res)
    res.pop("kstar_v2", None); res.pop("kstar_v3", None)
    res["total_checks"] = CHECKS[0]
    res["total_failures"] = len(FAILS)
    res["seconds"] = round(time.time() - t0, 1)
    res["all_pass"] = len(FAILS) == 0
    if FAILS:
        res["failures"] = [{"gate": g, "label": l} for g, l in FAILS[:50]]
    print(json.dumps({"summary": {k: res[k] for k in
                                  ("total_checks", "total_failures", "seconds", "all_pass")},
                      "gates": res["gates"]}, indent=1))
    with open("output/row_flip_verification.json", "w") as f:
        json.dump(res, f, indent=1)
    return 0 if not FAILS else 1

if __name__ == "__main__":
    sys.exit(main())
