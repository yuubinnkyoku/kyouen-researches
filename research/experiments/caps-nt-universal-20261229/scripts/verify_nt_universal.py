#!/usr/bin/env python3
"""CAPS no-tie theorem, universal (fast lane, kit caps-nt-universal-20261229).

THEOREM NT (universal, upgrades K8067's Lemma NT from wide finite
verification to a theorem; closes K8061 Conjecture C's last caveat):
for all q >= 4 (t = q-1), w >= 3, 0 <= a <= q-3:

    D(a) := 2*Phi(3) - S(a,1)  is never in [-4, 17]
    (positive D >= 18, negative D <= -5),

where S(a,1) = raw_S of the d=2 ladder profile (a, q-2, (q-1)^{w-2}).
Consequences (all universal): (i) no tie B(a,q-2) = Phi(3) ever
(B = Phi(3) iff S in {2Phi(3), 2Phi(3)+1} iff D in {0,-1}, excluded);
(ii) a_min >= 1 whenever a_min exists; (iii) L = B(a_min-1, q-2);
(iv) K8067 Theorem BT equals K8061's M unconditionally:
    below-Phi(3) tier = max{B(a_min-1,q-2), B(2,2)}.

Proof assembly (two universal lemmas + induction):
  LEMMA A (step): DeltaS(a) := S(a+1,1) - S(a,1)
      = C(N-1,t-1) + 2C(N-t+a,t-1) + (t-1)C(N-t+a,t-2) + 1 >= 23,
    equality iff (t,w,a) = (3,3,0). Termwise: C(N-1,t-1) >= C(2t-1,t-1)
    >= C(5,2) = 10; 2C(N-t+a,t-1) >= 2C(t+a,t-1) >= 2C(3,2) = 6;
    (t-1)C(N-t+a,t-2) >= (t-1)C(t+a,t-2) >= 2*C(3,1) = 6; +1.
  LEMMA B (base): D(0) = 2C(N-2,t) + 2(t-2)C(N-2,t-1) - 2C(N-t,t)
    - (t-1)C(N-t,t-1) + t + 3 >= 18, equality iff (t,w) = (3,3).
    w >= 4: group as [2C(N-2,t) - 2C(N-t,t)] + [2(t-2)C(N-2,t-1)
    - (t-1)C(N-t,t-1)] + t + 3; Pascal C(N-2,t) = C(N-3,t) + C(N-3,t-1)
    and N-t <= N-3 give first bracket >= 2C(N-3,t-1); C(N-t,t-1) <=
    C(N-2,t-1) gives second >= (t-3)C(N-2,t-1) >= 0; and
    C(N-3,t-1) >= C(3t-3,t-1) >= C(6,2) = 15, so D(0) >= 30 + 6 = 36.
    w = 3: D(0) = f(t) := 2C(2t-2,t) + 2(t-2)C(2t-2,t-1) - t^2 + 2t + 1;
    f(3) = 18 and f(t+1) - f(t) = (2B(t)/t)(3t^2 - t - 3 + 6/(t+1))
    - 2t + 1 with B(t) = C(2t-2,t-1) >= 6 and bracket >= 2t^2, so the
    step is >= 4t*6... >= 22t + 1 > 0; f strictly increasing.
  INDUCTION: D(0) >= 18 (Lemma B). If D(a) >= 18 then D(a+1) =
  D(a) - DeltaS(a) <= 18 - 23 = -5 (Lemma A). If D(a) <= -5 then
  D(a+1) = D(a) - DeltaS(a) < -5. So D(a) in (-inf,-5] u [18,inf).

Gates (fail-closed):
  N1  DeltaS identity vs engine + >= 23 (grid), equality only at (4,3,0).
  N2  Termwise corner bounds on a wide grid.
  N3  D(0) closed form vs engine (grid).
  N4  w>=4 Pascal bound chain (grid) + bound value >= 36.
  N5  w=3: f identity vs engine, f(3)=18, exact step identity
      (rational), bracket >= 2t^2, B >= 6, step > 0 (t = 3..300).
  N6  Conclusion regression: D(a) not in [-4,17] wide scan; engine ties
      on a moderate grid; min positive D = 18 at (4,3,0); max neg = -5.
  N7  Unconditional BT == M by full enumeration on races.
  N8  L == B(a_min - 1, q-2) on the same races (engine).
  N9  Corollary R21: D(q-3) = 5 - C(N-2,t-1) - (t-2)C(N-2,t-2) <= -5
      universally, so the top ladder rung (2,1) is ALWAYS above Phi(3)
      (B(q-3,q-2) >= Phi(3)+2); a_min always exists, L is never -inf.
  N10 a_min case map (synthesis): w>=4: a_min = q-3 if t < T1(w) else q-4
      (T1 from the concurrent x1-wedge kit, K8068; no intruder a <= q-5
      is K8066; both re-verified here by engine); w=3: a_min = q-3-j*(q)
      with j* from K8062 thresholds (regression, q=4..299).
      CORRECTION (2026-12-29, same day): the first published version of
      this kit's README wrongly said "at w>=4 no rung exceeds Phi(3), so
      L = B(q-3,q-2)". Wrong twice: rung (3,1) exceeds for t >= T1(w)
      (x1-wedge), and rung (2,1) ALWAYS exceeds (N9). Correct map below.
"""
import json
import os
import sys
from fractions import Fraction
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
OUT_DIR = os.path.join(KIT, "output")

fails = []
def gate(name, ok, detail=""):
    if not ok:
        fails.append(f"{name}: {detail}")
        print(f"FAIL {name}: {detail}")
    else:
        print(f"pass {name}: {detail}")
    return ok

# ---------------- engine (conventions identical to caps-belowphi3-20261229) ----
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

def ndefic(p, q):
    return sum(1 for r in p if r <= q - 2)

def profiles(w, q):
    t = q - 1
    out = []
    def rec(prefix, maxv, left):
        if left == 0:
            p = tuple(reversed(prefix))
            if p != (t,)*w:
                out.append(p)
            return
        for v in range(min(maxv, t) + 1):
            rec(prefix + [v], v, left - 1)
    rec([], t, w)
    return out

def Phi_(N, t, w, d):
    n = N - d + 1
    return 2*comb(n, t) + (t-1)*comb(n, t-1) - 2*(w-d) + (t-1)

def S_lad(N, t, w, a):
    """raw_S of the d=2 ladder profile (a, q-2, (q-1)^{w-2}); (i,j)=(t-a,1)."""
    return (2*comb(N-1, t) + a*comb(N-1, t-1) + a
            + 2*comb(N-t+a, t) + (t-1)*comb(N-t+a, t-1) + (t-1) - 4*(w-2))

def lad_profile(a, q, w):
    return tuple(sorted([a, q-2] + [q-1]*(w-2)))

def dS_id(N, t, w, a):
    return (comb(N-1, t-1) + 2*comb(N-t+a, t-1)
            + (t-1)*comb(N-t+a, t-2) + 1)

def D0_cf(N, t, w):
    return (2*comb(N-2, t) + 2*(t-2)*comb(N-2, t-1)
            - 2*comb(N-t, t) - (t-1)*comb(N-t, t-1) + t + 3)

report = {"gates": {}}

# ---------------- N1: DeltaS identity vs engine + >= 23 ----------------
n1 = {"checked": 0, "bad": 0, "min_dS": None, "eq_pts": []}
for q in range(4, 31):
    t = q - 1
    for w in range(3, 16):
        N = t*(w-1)
        for a in range(0, q-3):
            ds_engine = (raw_S(lad_profile(a+1, q, w), q)
                         - raw_S(lad_profile(a, q, w), q))
            ds = S_lad(N, t, w, a+1) - S_lad(N, t, w, a)
            ok = (ds == ds_engine == dS_id(N, t, w, a)) and ds >= 23
            n1["checked"] += 1
            n1["min_dS"] = ds if n1["min_dS"] is None else min(n1["min_dS"], ds)
            if ds == 23:
                n1["eq_pts"].append((q, w, a))
            if not ok:
                n1["bad"] += 1
                print("N1 fail", q, w, a, ds, ds_engine, dS_id(N, t, w, a))
ok1 = n1["bad"] == 0 and n1["eq_pts"] == [(4, 3, 0)]
gate("N1 DeltaS identity vs engine, >= 23, equality only at (4,3,0)", ok1,
     f"{n1['checked']} pts, {n1['bad']} bad, min dS={n1['min_dS']}, eq at {n1['eq_pts']}")
report["gates"]["N1"] = {k: v for k, v in n1.items()}

# ---------------- N2: termwise corner bounds ----------------
n2 = {"checked": 0, "bad": 0}
for q in range(4, 81):
    t = q - 1
    for w in range(3, 61):
        N = t*(w-1)
        for a in range(0, q-2):
            b1 = comb(N-1, t-1)
            b2 = 2*comb(N-t+a, t-1)
            b3 = (t-1)*comb(N-t+a, t-2)
            n2["checked"] += 1
            if not (b1 >= 10 and b2 >= 6 and b3 >= 6):
                n2["bad"] += 1
                print("N2 fail", q, w, a, b1, b2, b3)
gate("N2 termwise corner bounds (>=10, >=6, >=6)", n2["bad"] == 0,
     f"{n2['checked']} pts, {n2['bad']} bad")
report["gates"]["N2"] = n2

# ---------------- N3: D(0) closed form vs engine ----------------
n3 = {"checked": 0, "bad": 0}
for q in range(4, 60):
    t = q - 1
    for w in range(3, 40):
        N = t*(w-1)
        P3 = Phi_(N, t, w, 3)
        d0_engine = 2*P3 - raw_S(lad_profile(0, q, w), q)
        ok = (d0_engine == 2*P3 - S_lad(N, t, w, 0) == D0_cf(N, t, w))
        n3["checked"] += 1
        if not ok:
            n3["bad"] += 1
            print("N3 fail", q, w, d0_engine, D0_cf(N, t, w))
gate("N3 D(0) closed form vs engine", n3["bad"] == 0,
     f"{n3['checked']} pts, {n3['bad']} bad")
report["gates"]["N3"] = n3

# ---------------- N4: w>=4 Pascal bound chain ----------------
n4 = {"checked": 0, "bad": 0, "min_bound": None}
for q in range(4, 60):
    t = q - 1
    for w in range(4, 40):
        N = t*(w-1)
        lb = 2*comb(N-3, t-1) + t + 3
        ok = (D0_cf(N, t, w) >= lb) and (lb >= 36) and (comb(N-3, t-1) >= 15)
        n4["checked"] += 1
        n4["min_bound"] = lb if n4["min_bound"] is None else min(n4["min_bound"], lb)
        if not ok:
            n4["bad"] += 1
            print("N4 fail", q, w, D0_cf(N, t, w), lb)
gate("N4 w>=4 Pascal bound (D0 >= 2C(N-3,t-1)+t+3 >= 36)", n4["bad"] == 0,
     f"{n4['checked']} pts, {n4['bad']} bad, min bound={n4['min_bound']}")
report["gates"]["N4"] = n4

# ---------------- N5: w=3, f identity + exact step identity ----------------
n5 = {"f_checked": 0, "bad_f": 0, "step_checked": 0, "bad_step": 0,
      "min_step": None}

def f_of(t):
    # exact integer form (no division of a non-divisible product)
    return (2*comb(2*t-2, t) + 2*(t-2)*comb(2*t-2, t-1) - t*t + 2*t + 1)

for t in range(3, 200):
    N = 2*t
    d0_engine = 2*Phi_(N, t, 3, 3) - raw_S(lad_profile(0, t+1, 3), t+1)
    ok = (f_of(t) == D0_cf(N, t, 3) == d0_engine)
    n5["f_checked"] += 1
    if not ok:
        n5["bad_f"] += 1
        print("N5 f fail", t, f_of(t), D0_cf(N, t, 3), d0_engine)

for t in range(3, 301):
    B = comb(2*t-2, t-1)
    lhs = f_of(t+1) - f_of(t)
    bracket = 3*t*t - t - 3 + Fraction(6, t+1)
    rhs = Fraction(2*B, t) * bracket - 2*t + 1
    step_lb = Fraction(2*B, t) * (2*t*t) - 2*t + 1  # bracket >= 2t^2, B >= 6
    ok = (lhs == rhs) and (bracket >= 2*t*t) and (B >= 6) \
         and (step_lb >= 22*t + 1) and (lhs > 0)
    n5["step_checked"] += 1
    n5["min_step"] = lhs if n5["min_step"] is None else min(n5["min_step"], lhs)
    if not ok:
        n5["bad_step"] += 1
        print("N5 step fail", t, lhs, rhs, bracket, B)
ok5 = (n5["bad_f"] == 0 and n5["bad_step"] == 0 and f_of(3) == 18)
gate("N5 w=3 f identity, f(3)=18, exact step identity, step > 0", ok5,
     f"f {n5['f_checked']} pts ({n5['bad_f']} bad), step {n5['step_checked']} pts "
     f"({n5['bad_step']} bad), min step={n5['min_step']}")
report["gates"]["N5"] = n5

# ---------------- N6: conclusion regression ----------------
n6 = {"scanned": 0, "gap_viol": 0, "ties": 0, "min_pos_D": None,
      "max_neg_D": None, "min_D0": None}
for q in range(4, 81):
    t = q - 1
    for w in range(3, 61):
        N = t*(w-1)
        P3 = Phi_(N, t, w, 3)
        for a in range(0, q-2):
            D = 2*P3 - S_lad(N, t, w, a)
            n6["scanned"] += 1
            if -4 <= D <= 17:
                n6["gap_viol"] += 1
                print(f"N6 gap q={q} w={w} a={a} D={D}")
            if D > 0:
                n6["min_pos_D"] = D if n6["min_pos_D"] is None else min(n6["min_pos_D"], D)
            if D < 0:
                n6["max_neg_D"] = D if n6["max_neg_D"] is None else max(n6["max_neg_D"], D)
        D0 = 2*P3 - S_lad(N, t, w, 0)
        n6["min_D0"] = D0 if n6["min_D0"] is None else min(n6["min_D0"], D0)
# engine ties on a moderate grid
for q in range(4, 41):
    t = q - 1
    for w in range(3, 21):
        N = t*(w-1)
        P3 = Phi_(N, t, w, 3)
        for a in range(0, q-2):
            if b_value(lad_profile(a, q, w), q) == P3:
                n6["ties"] += 1
                print(f"N6 TIE q={q} w={w} a={a}")
ok6 = (n6["gap_viol"] == 0 and n6["ties"] == 0 and n6["min_D0"] >= 18
       and n6["min_pos_D"] == 18 and n6["max_neg_D"] == -5)
gate("N6 conclusion regression (gap empty, no ties, minD0>=18)", ok6,
     f"{n6['scanned']} pts scanned, gap_viol={n6['gap_viol']}, ties={n6['ties']}, "
     f"min_pos_D={n6['min_pos_D']}, max_neg_D={n6['max_neg_D']}, min_D0={n6['min_D0']}")
report["gates"]["N6"] = n6

# ---------------- N7 + N8: unconditional BT == M and L == B(amin-1) --------
races = [(w, q) for w in range(3, 9) for q in range(4, 13)]
races += [(3, q) for q in range(13, 41)]
races += [(10, 5), (15, 5), (20, 5), (10, 6), (12, 6), (8, 7), (10, 7),
          (8, 8), (10, 10), (12, 12)]

n7 = {"races": 0, "bad": 0}
n8 = {"races": 0, "bad": 0, "amin0": 0}
for (w, q) in races:
    t = q - 1; N = t*(w-1)
    P3 = Phi_(N, t, w, 3)
    B22 = b_value(tuple(sorted([t-2, t-2] + [t]*(w-2))), q)
    lad = {a: b_value(lad_profile(a, q, w), q) for a in range(0, q-2)}
    above = [a for a, b in lad.items() if b > P3]
    below = None
    for p in profiles(w, q):
        if ndefic(p, q) < 2:
            continue
        b = b_value(p, q)
        if b < P3 and (below is None or b > below):
            below = b
    if above:
        amin = min(above)
        M = max(B22, lad[amin-1])  # amin >= 1 by NT
        L_expected = lad[amin-1]
    else:
        # no rung above Phi(3): L is the largest rung = B(q-3, q-2)
        M = max(B22, lad[q-3])
        L_expected = lad[q-3]
    n7["races"] += 1
    if below != M:
        n7["bad"] += 1
        print(f"N7 fail w={w} q={q}: below={below} M={M}")
    # N8: L (max ladder value below P3) == expected
    below_lad = [b for b in lad.values() if b < P3]
    L = max(below_lad) if below_lad else None
    n8["races"] += 1
    if above and amin == 0:
        n8["amin0"] += 1
    if L != L_expected:
        n8["bad"] += 1
        print(f"N8 fail w={w} q={q}: L={L} expected={L_expected}")
gate("N7 unconditional BT == M by enumeration", n7["bad"] == 0,
     f"{n7['races']} races, {n7['bad']} bad")
gate("N8 L == B(a_min-1) (or B(q-3) if none above)", n8["bad"] == 0 and n8["amin0"] == 0,
     f"{n8['races']} races, {n8['bad']} bad, amin==0 cases={n8['amin0']}")
report["gates"]["N7"] = n7
report["gates"]["N8"] = n8

# ---------------- N9: Corollary R21 (rung (2,1) always above Phi(3)) ---------
# D(q-3) = 5 - C(N-2,t-1) - (t-2)C(N-2,t-2) <= -5 universally, so
# S(q-3,1) >= 2Phi(3)+5 and B(q-3,q-2) >= Phi(3)+2 > Phi(3).
n9 = {"checked": 0, "bad": 0, "max_D21": None}
for q in range(4, 60):
    t = q - 1
    for w in range(3, 40):
        N = t*(w-1)
        P3 = Phi_(N, t, w, 3)
        d21_engine = 2*P3 - raw_S(lad_profile(q-3, q, w), q)
        d21_cf = 5 - comb(N-2, t-1) - (t-2)*comb(N-2, t-2)
        ok = (d21_engine == d21_cf == 2*P3 - S_lad(N, t, w, q-3)) and d21_cf <= -5
        # engine-level: B(q-3,q-2) >= P3 + 2
        ok &= (b_value(lad_profile(q-3, q, w), q) >= P3 + 2)
        n9["checked"] += 1
        n9["max_D21"] = d21_cf if n9["max_D21"] is None else max(n9["max_D21"], d21_cf)
        if not ok:
            n9["bad"] += 1
            print("N9 fail", q, w, d21_engine, d21_cf)
gate("N9 Corollary R21 (rung (2,1) always above, D(q-3) <= -5)", n9["bad"] == 0,
     f"{n9['checked']} pts, {n9['bad']} bad, max D(q-3) = {n9['max_D21']}")
report["gates"]["N9"] = n9

# ---------------- N10: a_min case map (synthesis: K8066 + K8068-x1 + R21) -----
# w>=4: amin = q-3 if t < T1(w) else q-4 (T1: x1-wedge K8068);
#        no intruder at a <= q-5 (K8066); L = B(amin-1, q-2).
# w=3:  amin = q-3-j*(q), j* from K8062 thresholds (regression).
def T1(w):
    if w == 3: return 9
    if w == 4: return 17
    return 2*w*w - 6*w + 10

n10 = {"w4_checked": 0, "w4_bad": 0, "w3_checked": 0, "w3_bad": 0}
for w in range(4, 13):
    for t in range(3, min(T1(w)+4, 260)):
        q = t+1; N = t*(w-1)
        P3 = Phi_(N, t, w, 3)
        lad = {a: b_value(lad_profile(a, q, w), q) for a in range(0, q-2)}
        above = [a for a, b in lad.items() if b > P3]
        amin = min(above)
        expect = q-3 if t < T1(w) else q-4
        ok = (amin == expect) and all(a > q-5 for a in above) and amin >= 1
        # L = B(amin-1) is the max ladder value below P3
        below_lad = [b for b in lad.values() if b < P3]
        ok &= (max(below_lad) == lad[amin-1])
        n10["w4_checked"] += 1
        if not ok:
            n10["w4_bad"] += 1
            print("N10 w>=4 fail", w, q, amin, expect)
qstar = [10, 28, 73, 179, 421, 967, 2186]
for q in range(4, 300):
    t = q-1; N = 2*t
    P3 = Phi_(N, t, 3, 3)
    lad = {a: b_value(lad_profile(a, q, 3), q) for a in range(0, q-2)}
    above = [a for a, b in lad.items() if b > P3]
    amin = min(above)
    jstar = sum(1 for qs in qstar if q >= qs)
    n10["w3_checked"] += 1
    if amin != q-3-jstar:
        n10["w3_bad"] += 1
        print("N10 w=3 fail", q, amin, q-3-jstar)
gate("N10 a_min case map (w>=4 via T1(w), w=3 via K8062 j*)",
     n10["w4_bad"] == 0 and n10["w3_bad"] == 0,
     f"w>=4: {n10['w4_checked']} pts ({n10['w4_bad']} bad), "
     f"w=3: {n10['w3_checked']} pts ({n10['w3_bad']} bad)")
report["gates"]["N10"] = n10

report["fails"] = fails
ok_all = len(fails) == 0
report["all_pass"] = ok_all
os.makedirs(OUT_DIR, exist_ok=True)
out_path = os.path.join(OUT_DIR, "nt_universal_verification.json")
with open(out_path, "w") as f:
    json.dump(report, f, indent=1)
print("ALL GATES PASS --" if ok_all else "GATES FAILED --", "output:", out_path)
sys.exit(0 if ok_all else 1)
