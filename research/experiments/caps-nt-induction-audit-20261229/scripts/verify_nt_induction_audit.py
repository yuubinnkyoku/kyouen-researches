#!/usr/bin/env python3
"""caps-nt-induction-audit-20261229 verifier (fast lane, K8069 correction kit).

Fail-closed machine audit of K8069 (caps-nt-universal-20261229, Theorem NT):
  A1  gap demonstration: the published induction step implication
      "D(a) >= 18  ==>  D(a+1) <= -5" is FALSE (counterexample (q,w,a)=(5,3,0):
      D(0)=103 >= 18 but D(1)=41 > -5); census of D(a) > 18 points.
  A2  statement re-verification (labeled finite, NOT a proof):
      D(a) = 2*Phi(3) - S(a,1) not in [-4,17] on q=4..79 x w=3..59, all a;
      crossing landings all <= -5; min positive D = 18; max negative D = -5.
      Closed forms engine-anchored on a subgrid.
  A3  salvage assembly (w >= 4, NT-free), each piece engine-regressed:
      K8066 (rungs a <= q-5: num <= -8), K8070 (rung (3,1): num1 not in [-6,1]),
      R21 (rung (2,1): D(q-3) <= -5), Lemma B (D(0) >= 18);
      conclusion: no tie B(a,q-2) != Phi(3) on q=4..60 x w=4..20 (all a);
      a_min case map + L determination regression.
  A4  w=3 status: finite no-tie scan q=4..300 (labeled finite; universal
      coverage of rungs j <= 12 is K8062/K8073/K8074/K8075, cited not rerun).

Engine conventions identical to caps-nt-universal-20261229 / K8069.
"""
import json, sys
from math import comb

def raw_S(p, q):
    t = q - 1
    k = sum(p)
    D = [r for r in p if r <= t - 1]
    h = sum(1 for r in p if r == t)
    caps = sum(2*comb(k-ri, t) + ri*comb(k-ri, t-1) - 2*h for ri in D)
    return caps + sum(D)

def b_value(p, q):
    D = [r for r in p if r <= q - 2]
    return raw_S(p, q) // len(D)

def Phi_(N, t, w, d):
    n = N - d + 1
    return 2*comb(n, t) + (t-1)*comb(n, t-1) - 2*(w-d) + (t-1)

def lad_profile(a, q, w):
    t = q - 1
    return tuple(sorted([a, t-1] + [t]*(w-2), reverse=True))

# K8069's own closed forms (regression anchors):
def S_lad(N, t, w, a):
    return (2*comb(N-1, t) + a*comb(N-1, t-1) + a
            + 2*comb(N-t+a, t) + (t-1)*comb(N-t+a, t-1) + (t-1) - 4*(w-2))
def D0_cf(N, t, w):
    return (2*comb(N-2, t) + 2*(t-2)*comb(N-2, t-1)
            - 2*comb(N-t, t) - (t-1)*comb(N-t, t-1) + t + 3)
def T1(w):
    return 9 if w == 3 else (17 if w == 4 else 2*w*w - 6*w + 10)

RESULTS = {}
FAILED = []
def gate(name, ok, detail):
    RESULTS[name] = {"pass": bool(ok), "detail": detail}
    print(("PASS" if ok else "FAIL"), name, "--", detail)
    if not ok:
        FAILED.append(name)

def D_of(q, w, a):
    t = q - 1; N = t*(w-1)
    return 2*Phi_(N,t,w,3) - S_lad(N,t,w,a)

# ================= A1: gap demonstration =================
d0_53 = D_of(5, 3, 0); d1_53 = D_of(5, 3, 1)
# engine anchor at the counterexample point
eng0 = raw_S(lad_profile(0, 5, 3), 5); eng1 = raw_S(lad_profile(1, 5, 3), 5)
p3_53 = Phi_(8, 4, 3, 3)
ok_ce = (d0_53 == 103 and d1_53 == 41 and d0_53 == 2*p3_53 - eng0 and d1_53 == 2*p3_53 - eng1
         and d0_53 >= 18 and d1_53 > -5)
# census of D(a) > 18 (the induction's unhandled region)
n_pts = 0; n_big = 0
for q in range(4, 41):
    for w in range(3, 26):
        for a in range(0, q-2):
            n_pts += 1
            if D_of(q, w, a) > 18: n_big += 1
# engine anchor of the closed form on a subgrid
bad = 0
for q in range(4, 20):
    for w in range(3, 13):
        N = (q-1)*(w-1)
        for a in range(0, q-2):
            if raw_S(lad_profile(a, q, w), q) != S_lad(N, q-1, w, a): bad += 1
gate("A1 induction-step implication FALSE: (5,3,0) has D(0)=103 >= 18 but D(1)=41 > -5; closed form engine-anchored; D>18 census",
     ok_ce and bad == 0, f"counterexample ok={ok_ce}, anchor bad={bad}, D(a)>18 points: {n_big} of {n_pts} (q<=40, w<=25)")
RESULTS["A1_gap_census"] = {"D_gt_18_points": n_big, "total_points": n_pts,
    "counterexample": {"q": 5, "w": 3, "a": 0, "D0": d0_53, "D1": d1_53}}

# ================= A2: statement re-verification (finite, labeled) =================
n_pts = 0; viol = 0; crossings = 0; max_land = None; min_pos = None; max_neg = None
for q in range(4, 80):
    for w in range(3, 60):
        prev = None
        for a in range(0, q-2):
            d = D_of(q, w, a)
            n_pts += 1
            if -4 <= d <= 17: viol += 1
            if d > 0 and (min_pos is None or d < min_pos): min_pos = d
            if d < 0 and (max_neg is None or d > max_neg): max_neg = d
            if prev is not None and prev > 0 and d < 0:
                crossings += 1
                max_land = d if max_land is None else max(max_land, d)
            prev = d
gate("A2 statement re-verification (labeled finite): D(a) not in [-4,17] on q=4..79 x w=3..59",
     viol == 0, f"{n_pts} pts, window violations={viol}, crossings={crossings}, max landing={max_land}, min positive D={min_pos}, max negative D={max_neg}")
RESULTS["A2_statement_scan"] = {"points": n_pts, "violations": viol, "crossings": crossings,
    "max_landing": max_land, "min_positive_D": min_pos, "max_negative_D": max_neg}

# ================= A3: salvage assembly (w >= 4) =================
# (i) K8066 regression: rungs a <= q-5: num = S - 2*Phi(3) <= -8
bad = 0; n1 = 0
for q in range(5, 31):
    t = q - 1
    for w in range(4, 13):
        N = t*(w-1)
        for a in range(0, q-4):
            num = raw_S(lad_profile(a, q, w), q) - 2*Phi_(N,t,w,3)
            n1 += 1
            if num > -8: bad += 1
gate("A3i K8066 regression (w>=4, a <= q-5): num <= -8 (strictly below, no tie)",
     bad == 0, f"{n1} pts, {bad} bad")
# (ii) K8070 regression: rung (3,1) (a = q-4): num1 not in [-6,1]
bad = 0; n2 = 0
for q in range(5, 41):
    t = q - 1
    for w in range(3, 16):
        N = t*(w-1)
        num1 = raw_S(lad_profile(q-4, q, w), q) - 2*Phi_(N,t,w,3)
        n2 += 1
        if -6 <= num1 <= 1: bad += 1
gate("A3ii K8070 regression (rung (3,1), q>=5): num1 not in [-6,1] (no tie)",
     bad == 0, f"{n2} pts, {bad} bad")
# (iii) R21 regression: rung (2,1) (a = q-3): D(q-3) <= -5
bad = 0; n3 = 0
for q in range(4, 41):
    t = q - 1
    for w in range(3, 16):
        N = t*(w-1)
        d = 2*Phi_(N,t,w,3) - raw_S(lad_profile(q-3, q, w), q)
        n3 += 1
        if d > -5: bad += 1
gate("A3iii R21 regression (rung (2,1)): D(q-3) <= -5 (always above Phi(3))",
     bad == 0, f"{n3} pts, {bad} bad")
# (iv) Lemma B regression: D(0) >= 18 (incl. q=4 where rung 0 = rung (3,1))
bad = 0; n4 = 0
for q in range(4, 41):
    t = q - 1
    for w in range(3, 16):
        N = t*(w-1)
        d0 = 2*Phi_(N,t,w,3) - raw_S(lad_profile(0, q, w), q)
        n4 += 1
        if d0 != D0_cf(N,t,w) or d0 < 18: bad += 1
gate("A3iv Lemma B regression: D(0) >= 18 with closed form (covers q=4 rung (3,1) = rung 0)",
     bad == 0, f"{n4} pts, {bad} bad")
# (v) conclusion: no tie at w >= 4 (engine, all rungs)
bad = 0; n5 = 0
for q in range(4, 61):
    t = q - 1
    for w in range(4, 21):
        N = t*(w-1)
        P3 = Phi_(N,t,w,3)
        for a in range(0, q-2):
            B = b_value(lad_profile(a, q, w), q)
            n5 += 1
            if B == P3: bad += 1
gate("A3v conclusion (w>=4): B(a,q-2) != Phi(3) for all a (engine, q=4..60 x w=4..20)",
     bad == 0, f"{n5} rungs, {bad} ties")
# (vi) a_min case map + L regression
bad = 0; n6 = 0
for q in range(5, 41):
    t = q - 1
    for w in range(4, 13):
        N = t*(w-1)
        P3 = Phi_(N,t,w,3)
        Bs = [b_value(lad_profile(a, q, w), q) for a in range(0, q-2)]
        amin = next((a for a in range(0, q-2) if Bs[a] > P3), None)
        exp_amin = q-3 if t < T1(w) else q-4
        ok = (amin == exp_amin) and (amin is not None) and (Bs[amin-1] < P3)
        n6 += 1
        if not ok: bad += 1
gate("A3vi a_min case map regression (w>=4): a_min = q-3 if t < T1(w) else q-4; L = B(a_min-1, q-2) < Phi(3)",
     bad == 0, f"{n6} races, {bad} bad")

# ================= A4: w=3 finite no-tie scan =================
bad = 0; n7 = 0
for q in range(4, 301):
    t = q - 1
    w = 3
    N = t*(w-1)
    P3 = Phi_(N,t,w,3)
    for a in range(0, q-2):
        B = b_value(lad_profile(a, q, w), q)
        n7 += 1
        if B == P3: bad += 1
gate("A4 w=3 finite no-tie scan (labeled finite): B(a,q-2) != Phi(3), q=4..300, all a",
     bad == 0, f"{n7} rungs, {bad} ties; universal rungs j<=12 covered by K8062/K8073/K8074/K8075 (cited)")
RESULTS["A4_w3_scan"] = {"rungs": n7, "ties": bad,
    "note": "j <= 12 universal per-rung dichotomy: K8062 (j<=10), K8073 (j=5..12 dichotomy), K8074 (j=11), K8075 (j=12). j >= 13 open (was claimed by K8069 NT)."}

out = {"kit": "caps-nt-induction-audit-20261229",
       "all_pass": len(FAILED) == 0,
       "failed_gates": FAILED,
       "gates": RESULTS}
with open(__file__.replace("scripts/verify_nt_induction_audit.py", "output/nt_induction_audit_verification.json"), "w") as f:
    json.dump(out, f, indent=1, default=str)
print()
print("ALL GATES PASS" if not FAILED else f"FAILED: {FAILED}")
sys.exit(0 if not FAILED else 1)
