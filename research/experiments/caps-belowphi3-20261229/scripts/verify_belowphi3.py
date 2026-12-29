#!/usr/bin/env python3
"""CAPS below-Phi(3) tier universal theorem (fast lane, kit caps-belowphi3-20261229).

THEOREM RU3 (d=3 runner-up, universal): every deficiency-3 class other than the
d=3 champion (q-2,q-2,q-2,(q-1)^{w-3}) satisfies B <= B(1,1,2) (entries
(q-2,q-2,q-3,(q-1)^{w-3})), attained. Proof: every non-champion d=3 profile is
coordinatewise <= (t-1,t-1,t-2); K8058's d=3 weak coordinate monotonicity
(Delta S >= 1 per single-entry increment, within deficiency 3) plus floor
monotonicity makes B non-decreasing along the chain.

IDENTITY I1 (manifest): 3*B(2,2) - S3(1,1,2) = 2C(N-3,t-1) + 2(t-2)C(N-3,t-2)
- 8 >= 4 for all q >= 4, w >= 3. Hence B(1,1,2) <= B(2,2) - 2 universally:
K8061's recorded crossing risk (ratio -> 1 as w grows) never crosses.

THEOREM BT (below-Phi(3) tier, universal): max{B(C) : d>=2 class C,
B(C) < Phi(3)} = max{L, B(2,2)} where L := max{B(a,q-2) : B(a,q-2) < Phi(3)}
(L = -inf if the ladder has no value below Phi(3)). Attained. Assembly:
d=2: K8061 Thm A (non-ladder <= B22) + K8053 ladder monotonicity (below-ladder
<= L); d=3: RU3 + I1 (<= B22 - 2); d>=4: K8052 per-d champion + K8058 strict
Phi decrease + K8058 identity S22 - 2*Phi(4) >= 2 (so Phi(4) < B22).

LEMMA NT (no-tie; wide finite verification, labeled): B(a,q-2) != Phi(3) for
all a (0 ties on q=4..80 x w=3..60), and the stronger gap D(a) := 2Phi(3) -
S(a,1) never lands in [-4, 17] (positive D >= 18, negative D <= -5), i.e.
the ladder values skip the window [Phi(3)-9, Phi(3)]. Under NT,
L = B(a_min - 1, q-2) and BT becomes exactly K8061's Conjecture C with
M = max{B(a_min-1,q-2), B(2,2)}.

Gates (fail-closed):
  G1  Identity I1 == engine, grid q=4..16 x w=3..40; rhs >= 4; engine
      cross-checks of S3(1,1,2), S(2,2), B22.
  G2  Corollary B(1,1,2) <= B(2,2) - 2 on q=4..24 x w=3..80 (min gap 2).
  G3  d=3 weak B-monotonicity by single-entry increments (q=4..14 x w=3..11)
      + K8058 DeltaS identity regression vs engine.
  G4  RU3 by full enumeration on 71 races.
  G5  d>=4 chain: S22-2*Phi(4) identity regression (>= 2), Phi decrease
      regression, and all d>=4 classes <= Phi(4) < B22 by enumeration.
  G6  Theorem BT by full enumeration on 94 races.
  G7  Lemma NT scan (closed form D(a), engine-verified): 0 ties, gap
      [-4,17] empty, a_min >= 1 (D(0) >= 18) on q=4..80 x w=3..60.
  G8  BT == M (K8061 Conjecture C) on the G6 races (NT holds there).
"""
import json
import os
import sys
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

# ---------------- engine (conventions identical to caps-nexttier-20261229) ----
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

def S3_112(N, t, w):
    """raw_S of the d=3 profile (t-1, t-1, t-2, t^{w-3}) = (1,1,2)."""
    return (4*comb(N-3, t) + 2*(t-1)*comb(N-3, t-1)
            + 2*comb(N-2, t) + (t-2)*comb(N-2, t-1)
            + 3*t - 4 - 6*(w-3))

def S_22(N, t, w):
    """raw_S of the d=2 profile (t-2, t-2, t^{w-2}) = (2,2); always even."""
    return 4*comb(N-2, t) + 2*(t-2)*comb(N-2, t-1) + 2*(t-2) - 4*(w-2)

report = {"gates": {}}

# ---------------- G1: Identity I1 ----------------
g1 = {"checked": 0, "bad": 0, "min_rhs": None}
for q in range(4, 17):
    t = q - 1
    for w in range(3, 41):
        N = t*(w-1)
        B22 = S_22(N, t, w)//2
        S3 = S3_112(N, t, w)
        rhs = 2*comb(N-3, t-1) + 2*(t-2)*comb(N-3, t-2) - 8
        p22 = tuple(sorted([t-2, t-2] + [t]*(w-2)))
        p112 = tuple(sorted([t-1, t-1, t-2] + [t]*(w-3)))
        ok = (3*B22 - S3 == rhs)
        ok &= (raw_S(p22, q) == S_22(N, t, w))
        ok &= (raw_S(p112, q) == S3_112(N, t, w))
        ok &= (b_value(p22, q) == B22)
        ok &= (rhs >= 4)
        g1["checked"] += 1
        g1["min_rhs"] = rhs if g1["min_rhs"] is None else min(g1["min_rhs"], rhs)
        if not ok:
            g1["bad"] += 1
            print("G1 mismatch", q, w)
gate("G1 identity I1 (3B22 - S3(1,1,2) manifest)", g1["bad"] == 0,
     f"{g1['checked']} pts, {g1['bad']} bad, min rhs = {g1['min_rhs']}")
report["gates"]["G1"] = g1

# ---------------- G2: corollary B(1,1,2) <= B(2,2) - 2 ----------------
g2 = {"checked": 0, "bad": 0, "min_gap": None}
for q in range(4, 25):
    t = q - 1
    for w in range(3, 81):
        N = t*(w-1)
        B22 = S_22(N, t, w)//2
        B112 = S3_112(N, t, w)//3
        gap = B22 - B112
        g2["checked"] += 1
        g2["min_gap"] = gap if g2["min_gap"] is None else min(g2["min_gap"], gap)
        if gap < 2:
            g2["bad"] += 1
            print("G2 fail", q, w, gap)
gate("G2 B(1,1,2) <= B(2,2)-2", g2["bad"] == 0,
     f"{g2['checked']} pts, {g2['bad']} bad, min gap = {g2['min_gap']}")
report["gates"]["G2"] = g2

# ---------------- G3: d=3 weak monotonicity + DeltaS identity ----------------
g3 = {"increments": 0, "bad_mono": 0, "delta_checked": 0, "bad_delta": 0}
for q in range(4, 15):
    t = q - 1
    for w in range(3, 12):
        M = t*(w-3)
        for x in range(0, t):
            for y in range(0, x+1):
                for z in range(0, y+1):
                    p = tuple(sorted([x, y, z] + [t]*(w-3)))
                    b0 = b_value(p, q)
                    for (i, j, k) in ((x, y, z), (y, x, z), (z, x, y)):
                        pass  # increments handled below on sorted triples
                    if x+1 <= t-1:
                        g3["increments"] += 1
                        if b_value(tuple(sorted([x+1, y, z] + [t]*(w-3))), q) < b0:
                            g3["bad_mono"] += 1; print("mono fail x", q, w, x, y, z)
                    if y+1 <= t-1 and y < x:
                        g3["increments"] += 1
                        if b_value(tuple(sorted([x, y+1, z] + [t]*(w-3))), q) < b0:
                            g3["bad_mono"] += 1; print("mono fail y", q, w, x, y, z)
                    if z+1 <= t-1 and z < y:
                        g3["increments"] += 1
                        if b_value(tuple(sorted([x, y, z+1] + [t]*(w-3))), q) < b0:
                            g3["bad_mono"] += 1; print("mono fail z", q, w, x, y, z)
                    # DeltaS identity (K8058 d=3 weak monotonicity), x -> x+1
                    if x+1 <= t-1:
                        d_engine = (raw_S(tuple(sorted([x+1, y, z] + [t]*(w-3))), q)
                                    - raw_S(p, q))
                        d_id = (1 + comb(y+z+M, t-1) + 2*comb(x+z+M, t-1)
                                + y*comb(x+z+M, t-2) + 2*comb(x+y+M, t-1)
                                + z*comb(x+y+M, t-2))
                        g3["delta_checked"] += 1
                        if d_engine != d_id or d_id < 1:
                            g3["bad_delta"] += 1
                            print("delta fail", q, w, x, y, z, d_engine, d_id)
ok3 = (g3["bad_mono"] == 0 and g3["bad_delta"] == 0)
gate("G3 d=3 weak monotonicity + DeltaS identity", ok3,
     f"{g3['increments']} increments ({g3['bad_mono']} bad), "
     f"DeltaS {g3['delta_checked']} pts ({g3['bad_delta']} bad)")
report["gates"]["G3"] = g3

# ---------------- races for G4/G5/G6/G8 ----------------
races = [(w, q) for w in range(3, 9) for q in range(4, 13)]
races += [(3, q) for q in range(13, 41)]
races += [(10, 5), (15, 5), (20, 5), (10, 6), (12, 6), (8, 7), (10, 7), (8, 8),
          (10, 10), (12, 12)]

# ---------------- G4: RU3 by full enumeration ----------------
g4 = {"races": 0, "bad": 0, "argmax_sets": []}
for (w, q) in races:
    t = q - 1
    champ = tuple(sorted([t-1, t-1, t-1] + [t]*(w-3)))
    best = None
    for p in profiles(w, q):
        if ndefic(p, q) != 3 or p == champ:
            continue
        b = b_value(p, q)
        if best is None or b > best:
            best = b
    p112 = tuple(sorted([t-1, t-1, t-2] + [t]*(w-3)))
    B112 = b_value(p112, q)
    g4["races"] += 1
    if best != B112:
        g4["bad"] += 1
        print(f"G4 fail w={w} q={q}: max={best} vs B112={B112}")
gate("G4 RU3 by enumeration", g4["bad"] == 0,
     f"{g4['races']} races, {g4['bad']} bad")
report["gates"]["G4"] = {k: v for k, v in g4.items() if k != "argmax_sets"}

# ---------------- G5: d>=4 chain ----------------
g5 = {"id_checked": 0, "bad_id": 0, "races": 0, "bad": 0}
for q in range(4, 17):
    t = q - 1
    for w in range(4, 41):
        N = t*(w-1)
        rhs = 2*comb(N-3, t-1) + 2*(t-2)*comb(N-3, t-2) - 10
        ok = (S_22(N, t, w) - 2*Phi_(N, t, w, 4) == rhs) and rhs >= 2
        for d in range(4, min(w, 12)):
            ok &= (Phi_(N, t, w, d) - Phi_(N, t, w, d+1) >= 4)
        g5["id_checked"] += 1
        if not ok:
            g5["bad_id"] += 1; print("G5 identity fail", q, w)
for (w, q) in races:
    if w < 4:
        continue
    t = q - 1; N = t*(w-1)
    P4 = Phi_(N, t, w, 4)
    B22 = b_value(tuple(sorted([t-2, t-2] + [t]*(w-2))), q)
    ok = P4 < B22
    for p in profiles(w, q):
        d = ndefic(p, q)
        if d < 4:
            continue
        if b_value(p, q) > P4:
            ok = False; print(f"G5 fail w={w} q={q} {p}")
    g5["races"] += 1
    if not ok:
        g5["bad"] += 1
gate("G5 d>=4 chain (Phi4 < B22, all d>=4 <= Phi4)", g5["bad"] == 0 and g5["bad_id"] == 0,
     f"{g5['id_checked']} id pts ({g5['bad_id']} bad), {g5['races']} races ({g5['bad']} bad)")
report["gates"]["G5"] = g5

# ---------------- G6 + G8: Theorem BT by full enumeration; BT == M ------------
g6 = {"races": 0, "bad": 0}
g8 = {"races": 0, "bad": 0, "winner": []}
for (w, q) in races:
    t = q - 1; N = t*(w-1)
    P3 = Phi_(N, t, w, 3)
    B22 = b_value(tuple(sorted([t-2, t-2] + [t]*(w-2))), q)
    lad = {a: b_value(tuple(sorted([a, q-2] + [q-1]*(w-2))), q) for a in range(0, q-2)}
    above = [a for a, b in lad.items() if b > P3]
    amin = min(above)
    below_lad = [b for b in lad.values() if b < P3]
    L = max(below_lad) if below_lad else None
    target = max(x for x in [L, B22] if x is not None)
    below = None
    for p in profiles(w, q):
        if ndefic(p, q) < 2:
            continue
        b = b_value(p, q)
        if b < P3 and (below is None or b > below):
            below = b
    g6["races"] += 1
    if below != target:
        g6["bad"] += 1
        print(f"G6 fail w={w} q={q}: below={below} target={target}")
    # G8: under NT (holds on these races), L == B(amin-1) and target == M
    ladbelow = lad[amin-1] if amin >= 1 else None
    M = max(B22, ladbelow) if ladbelow is not None else B22
    ok8 = (below == M) and (L is None or (amin >= 1 and ladbelow is not None and L == ladbelow and ladbelow < P3))
    g8["races"] += 1
    win = "B22" if B22 >= (ladbelow or 0) else "lad"
    g8["winner"].append({"w": w, "q": q, "winner": win, "below": below, "M": M})
    if not ok8:
        g8["bad"] += 1
        print(f"G8 fail w={w} q={q}: below={below} M={M} L={L} amin={amin}")
gate("G6 Theorem BT (below-tier == max{L, B22})", g6["bad"] == 0,
     f"{g6['races']} races, {g6['bad']} bad")
gate("G8 BT == M (K8061 Conj C) on races", g8["bad"] == 0,
     f"{g8['races']} races, {g8['bad']} bad")
report["gates"]["G6"] = g6
report["gates"]["G8"] = {"races": g8["races"], "bad": g8["bad"],
                         "winner": g8["winner"]}

# ---------------- G7: Lemma NT scan (closed form) ----------------
g7 = {"races": 0, "ties": 0, "gap_viol": 0, "min_pos_D": None, "max_neg_D": None,
      "min_D0": None, "spot_bad": 0}
for q in range(4, 81):
    t = q - 1
    for w in range(3, 61):
        N = t*(w-1)
        P3 = Phi_(N, t, w, 3)
        for a in range(0, q-2):
            D = 2*P3 - S_lad(N, t, w, a)
            g7["races"] += 1
            if D in (0, -1):
                g7["ties"] += 1; print(f"G7 TIE q={q} w={w} a={a}")
            if 0 < D < 18 or -5 < D < 0:
                g7["gap_viol"] += 1; print(f"G7 gap q={q} w={w} a={a} D={D}")
            if D > 0:
                g7["min_pos_D"] = D if g7["min_pos_D"] is None else min(g7["min_pos_D"], D)
            if D < 0:
                g7["max_neg_D"] = D if g7["max_neg_D"] is None else max(g7["max_neg_D"], D)
        D0 = 2*P3 - S_lad(N, t, w, 0)
        g7["min_D0"] = D0 if g7["min_D0"] is None else min(g7["min_D0"], D0)
        # engine spot-check of the closed form (1 per race, a = a_min-1)
        lad = {a: b_value(tuple(sorted([a, q-2] + [q-1]*(w-2))), q) for a in range(0, q-2)}
        above = [a for a, b in lad.items() if b > P3]
        amin = min(above)
        if S_lad(N, t, w, amin) != raw_S(tuple(sorted([amin, q-2] + [q-1]*(w-2))), q):
            g7["spot_bad"] += 1; print("G7 spot fail", q, w)
ok7 = (g7["ties"] == 0 and g7["gap_viol"] == 0 and g7["spot_bad"] == 0
       and g7["min_D0"] is not None and g7["min_D0"] >= 18)
gate("G7 Lemma NT scan (no ties, gap, a_min >= 1)", ok7,
     f"{g7['races']} (q,w,a) pts, ties={g7['ties']}, gap_viol={g7['gap_viol']}, "
     f"min_pos_D={g7['min_pos_D']}, max_neg_D={g7['max_neg_D']}, min_D0={g7['min_D0']}, "
     f"spot_bad={g7['spot_bad']}")
report["gates"]["G7"] = g7

report["fails"] = fails
ok_all = len(fails) == 0
report["all_pass"] = ok_all
os.makedirs(OUT_DIR, exist_ok=True)
out_path = os.path.join(OUT_DIR, "belowphi3_verification.json")
with open(out_path, "w") as f:
    json.dump(report, f, indent=1)
print("ALL GATES PASS --" if ok_all else "GATES FAILED --", "output:", out_path)
sys.exit(0 if ok_all else 1)
