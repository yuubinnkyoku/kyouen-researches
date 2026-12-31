#!/usr/bin/env python3
"""extend_regime.py — track the post-(60,61)-pair e(2) regime to a=73..88 and
judge the K8325/K8337 predictions (declared in
research/log/2026-12-31-1825z-fast-lane-e2-regime-extension-claim.md):

  R1  L3 stall law predictions: stall at a=78 (m(2)=66) and a=86 (m(2)=73),
      law m(2)(a) = a-5-floor((a-22)/8) checked at every a=73..88.
  R2  L6 double +6 pairs (73,74), (78,79), (83,84) in e(3) increments.
  R3  e(2) new-regime continuation a=73..88 (open question from K8337):
      increments +2/+3 pattern, next glitch pair position.
  R4  fronts v=2..8 vs FRONT-DEPTH max(M-3, 0), M = floor((a-1)/(v+1)).

Primary engine: the 6-term product form Num_prod (polynomial identity
G1-verified in the FRONT-B kit, K8332; 30/30 point cross-checks vs the
constructor in the K8337 kit). m and fronts use the numeric forward-difference
binomial transform d_k(4,v) = sum_{j<=k} (-1)^(k-j) C(k,j) Num(4+j,v), which is
cross-checked against the published tpoly_delta-method m(2) values for
a=65..72 (K8337 output/extend_e2.json) before use. Constructor cross-checks
at a=73, 78, 88 are done by xcheck_constructor.py.

All arithmetic is exact integer (standard library only, no floats).
"""
import json
from math import comb

T_CAP = 40000
V_HI = 8
A_LO, A_HI = 73, 88


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def Num_prod(a, t, v):
    """6-term product form (FRONT-B kit G1-verified identity)."""
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = ((t - 1) * t * prodr(N - j for j in range(4, a))
          * prodr(tv - i for i in range(0, 3)))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def dk_numeric(a, v, deg):
    """Forward differences d_k(4,v), k=0..deg, via binomial transform."""
    vals = [Num_prod(a, 4 + j, v) for j in range(deg + 1)]
    return [sum((-1) ** (k - j) * comb(k, j) * vals[j] for j in range(k + 1))
            for k in range(deg + 1)]


def e_scan(a, v):
    """Sequential scan: first t>=4 with Num<0; returns e (all [4,e] checked
    non-negative by construction)."""
    for t in range(4, T_CAP):
        if Num_prod(a, t, v) < 0:
            return t - 1
    return None


fail = 0
report = {"method_check": {}, "per_a": {}, "judgments": {}}

# ---- method check: numeric binomial transform vs published tpoly_delta m(2) ----
published_m2 = {65: 55, 66: 56, 67: 57, 68: 58, 69: 59, 70: 59, 71: 60, 72: 61}
mc_ok = 0
for a, pub in published_m2.items():
    dk = dk_numeric(a, 2, a)  # deg = a-1 <= a
    m2 = max(k for k in range(len(dk)) if dk[k] > 0)
    law = a - 5 - (a - 22) // 8
    ok = (m2 == pub == law)
    if not ok:
        print(f"METHOD CHECK FAIL a={a}: numeric m2={m2} published={pub} law={law}")
        fail += 1
    else:
        mc_ok += 1
report["method_check"] = {"checked": len(published_m2), "pass": mc_ok,
                         "note": "numeric binomial transform == published tpoly_delta m(2) == L3 law, a=65..72"}
print(f"method check: {mc_ok}/{len(published_m2)} pass")

# ---- main sweep a=73..88 ----
per_a = {}
for a in range(A_LO, A_HI + 1):
    deg = a - 1  # t-degree of NumL_a
    fronts, ms = {}, {}
    for v in range(2, V_HI + 1):
        dk = dk_numeric(a, v, deg)
        f = 0
        while f < len(dk) and dk[f] == 0:
            f += 1
        fronts[v] = f
        pos = [k for k in range(len(dk)) if dk[k] > 0]
        ms[v] = max(pos) if pos else None
    e2 = e_scan(a, 2)
    e3 = e_scan(a, 3)
    if e2 is None or e3 is None:
        print(f"e-SCAN HIT T_CAP a={a}")
        fail += 1
    per_a[a] = {"fronts": {str(v): fronts[v] for v in range(2, V_HI + 1)},
                "m": {str(v): ms[v] for v in range(2, V_HI + 1)},
                "e2": e2, "e3": e3}
    print(f"a={a}: e2={e2} e3={e3} m2={ms[2]} m3={ms[3]} "
          f"front2={fronts[2]} front3={fronts[3]}")
report["per_a"] = {str(a): per_a[a] for a in per_a}

# ---- judgments ----
J = report["judgments"]

# R1: L3 stall law at a=73..88, stalls predicted at 78 and 86
r1 = {}
for a in range(A_LO, A_HI + 1):
    pred = a - 5 - (a - 22) // 8
    val = per_a[a]["m"]["2"]
    r1[str(a)] = {"m2": val, "predicted": pred, "pass": val == pred}
J["R1_L3_law_73_88"] = r1
J["R1_stall_at_78"] = {"m2_77": per_a[77]["m"]["2"], "m2_78": per_a[78]["m"]["2"],
                       "predicted_both": 66,
                       "pass": per_a[77]["m"]["2"] == per_a[78]["m"]["2"] == 66}
J["R1_stall_at_86"] = {"m2_85": per_a[85]["m"]["2"], "m2_86": per_a[86]["m"]["2"],
                       "predicted_both": 73,
                       "pass": per_a[85]["m"]["2"] == per_a[86]["m"]["2"] == 73}

# R2: L6 e(3) increments, double +6 pairs (73,74), (78,79), (83,84)
# published e(3)(72)=452 (K8337)
e3_prev = 452
inc3 = {}
for a in range(A_LO, A_HI + 1):
    inc3[str(a)] = per_a[a]["e3"] - e3_prev
    e3_prev = per_a[a]["e3"]
J["R2_L6_e3"] = {"e3_73_88": {str(a): per_a[a]["e3"] for a in per_a},
                 "increments_from_72": inc3,
                 "pair_73_74": inc3["73"] == 6 and inc3["74"] == 6,
                 "pair_78_79": inc3["78"] == 6 and inc3["79"] == 6,
                 "pair_83_84": inc3["83"] == 6 and inc3["84"] == 6}

# R3: e(2) increments from published e(2)(72)=171 (K8337)
e2_prev = 171
inc2 = {}
for a in range(A_LO, A_HI + 1):
    inc2[str(a)] = per_a[a]["e2"] - e2_prev
    e2_prev = per_a[a]["e2"]
J["R3_e2_regime"] = {"e2_73_88": {str(a): per_a[a]["e2"] for a in per_a},
                     "increments_from_72": inc2}

# R4: fronts vs FRONT-DEPTH max(M-3,0)
r4 = {}
r4_ok = 0
r4_tot = 0
for a in range(A_LO, A_HI + 1):
    for v in range(2, V_HI + 1):
        M = (a - 1) // (v + 1)
        depth = max(M - 3, 0)
        got = per_a[a]["fronts"][str(v)]
        r4_tot += 1
        if got == depth:
            r4_ok += 1
        else:
            print(f"R4 FRONT MISMATCH a={a} v={v}: front={got} depth={depth}")
            fail += 1
J["R4_front_depth"] = {"checks": r4_tot, "pass": r4_ok}
report["fail"] = fail

with open(__file__.replace("scripts/extend_regime.py",
                           "output/extend_regime.json"), "w") as f:
    json.dump(report, f, indent=1)
print(f"saved; fail={fail}")
