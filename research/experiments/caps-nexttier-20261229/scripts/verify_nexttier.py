#!/usr/bin/env python3
"""CAPS non-ladder d=2 champion theorem + d=2 sub-Phi(3) champion theorem
+ U_{m+3} conjecture support (fast lane, kit caps-nexttier-20261229, K8060 cand).

THEOREM A (non-ladder d=2 champion, universal): every d=2 class that is not
the ladder family and not (1,1) has B <= B(2,2), and B(2,2) is attained.
Chain: B(4,2) < B(3,2) < B(2,2) via
  NEW manifest identity: S(2,2) - S(4,2) = 6C(N-4,t-1) + (2t+2)C(N-4,t-2)
                              + t*C(N-4,t-3) + 2  >= 2
  (from K8058 CF1 and K8060's S42 identity by difference), and
  K8058 CF3: S(2,2) - S(3,2) = 3C(N-3,t-1) + (t-1)C(N-3,t-2) + 1 >= 4.
  Domination onto the anchors: K8052 Thm E (machine gate G5).

THEOREM B (d=2 sub-Phi(3) champion, universal): with a_min = min{a :
crit2(a) > 0} (exists, K8060), every d=2 class other than (1,1) and the
ladder forms a >= a_min has B <= max{B(a_min-1, q-2), B(2,2)}; the bound is
attained (by B(2,2)). Proof: non-ladder <= B22 (Thm A); ladder a < a_min
<= B(a_min-1) by K8053 strict monotonicity.

CONJECTURE C (U_{m+3}, labeled conjecture, NOT a theorem): the tier of all
d>=2 classes immediately below Phi(3) is max{B(a_min-1, q-2), B(2,2)},
i.e. d>=3 non-champion classes and Phi(4)+ never exceed it. Verified by
full enumeration on the gate races; risk factor: d3ru(1,1,2)/B22 -> 1 as
w grows (0.9868 at (30,14)), crossing unresolved.

OBSERVATION D (finite scan): winner switches: w=3, q<=9 ladder side
(B(3,1)); w=3, q>=10 B(2,2); w>=4 (q<=14) ladder side again. The
B22-crossing threshold a_22 = min{a : B(a,q-2) >= B(2,2)} interleaves
with a_min: second threshold sequence on the ladder.

Gates (fail-closed):
  G1  S22-S42 manifest identity == engine, grid q=5..16 x w=3..40;
      CF3 regression; B42<B22<B... chain strictness.
  G2  Theorem A by full enumeration: max non-ladder d=2 == B22, and
      B42 < B32 < B22, on races w=3..8 x q=4..12 + w=3 q<=40 + large-w.
  G3  Theorem B by full enumeration on the same races: every d=2 class
      except (1,1) and ladder a>=a_min has B <= max{lad(a_min-1), B22}.
  G4  Conjecture C support (labeled): full enumeration U_{m+3} ==
      max{lad(a_min-1), B22} on gate races; candidate scan (d3ru, Phi4,
      B32, B42) below the max on w<=30, q<=14 grid.
  G5  Observation D scan: winner table recorded.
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
    return ok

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

def F_(N, t, c, r):
    return 2*comb(N-c, t) + r*comb(N-c, t-1) + r

def S2_(N, t, w, i, j):
    return F_(N,t,j,t-i) + F_(N,t,i,t-j) - 4*(w-2)

def Phi_(N, t, w, d):
    n = N - d + 1
    return 2*comb(n, t) + (t-1)*comb(n, t-1) - 2*(w-d) + (t-1)

def S22_minus_S42(q, w):
    t = q-1; N = t*(w-1)
    def C(n, k): return comb(n, k) if 0 <= k <= n else 0
    return 6*C(N-4,t-1) + (2*t+2)*C(N-4,t-2) + t*C(N-4,t-3) + 2

report = {"gates": {}}

# ---------- G1: identities ----------
g1 = {"checked": 0, "bad": 0}
for q in range(5, 17):
    t = q - 1
    for w in range(3, 41):
        N = t*(w-1)
        S22 = S2_(N,t,w,2,2); S32 = S2_(N,t,w,3,2); S42 = S2_(N,t,w,4,2)
        ok = (S22 - S42 == S22_minus_S42(q, w))
        ok &= (S22 - S32 == 3*comb(N-3,t-1) + (t-1)*comb(N-3,t-2) + 1)
        # engine cross-checks
        p22 = tuple(sorted([t-2, t-2] + [t]*(w-2)))
        p32 = tuple(sorted([t-3, t-2] + [t]*(w-2)))
        p42 = tuple(sorted([t-4, t-2] + [t]*(w-2)))
        ok &= (raw_S(p22, q) == S22 and raw_S(p32, q) == S32 and raw_S(p42, q) == S42)
        # strict chain
        ok &= (S42 < S32 < S22)
        g1["checked"] += 1
        if not ok:
            g1["bad"] += 1
            print("G1 mismatch", q, w)
gate("G1 identities", g1["bad"] == 0, f"{g1['checked']} pts, {g1['bad']} bad")
report["gates"]["G1"] = g1

# ---------- races for G2/G3/G4 ----------
races = [(w, q) for w in range(3, 9) for q in range(4, 13)]
races += [(3, q) for q in range(13, 41)]
races += [(10, 5), (15, 5), (20, 5), (10, 6), (12, 6), (8, 7), (10, 7), (8, 8)]

g2 = {"races": 0, "bad": 0}
g3 = {"races": 0, "bad": 0}
g4 = {"races": 0, "bad": 0, "winner_table": []}
for (w, q) in races:
    t = q - 1; N = t*(w-1)
    P3 = Phi_(N, t, w, 3)
    B22 = b_value(tuple(sorted([t-2, t-2] + [t]*(w-2))), q)
    lad = {a: b_value(tuple(sorted([a, q-2] + [q-1]*(w-2))), q) for a in range(0, q-2)}
    above = [a for a, b in lad.items() if b > P3]
    amin = min(above)
    ladbelow = lad[amin-1] if amin >= 1 else None
    M = max(B22, ladbelow) if ladbelow is not None else B22
    # enumerate d=2 classes
    okA = True; okB = True
    maxnonladder = None
    for p in profiles(w, q):
        if ndefic(p, q) != 2:
            continue
        entries = sorted([r for r in p if r <= t-1])
        b = b_value(p, q)
        is_ladder = (entries[1] == t-1)
        is_11 = (entries[0] == t-1 and entries[1] == t-1)
        if not is_ladder and not is_11:
            if maxnonladder is None or b > maxnonladder:
                maxnonladder = b
            if b > B22:
                okA = False
                print(f"G2 fail w={w} q={q} nonladder {p} B={b} > B22={B22}")
        # Theorem B: all d=2 except (1,1) and ladder a >= amin
        if is_11:
            continue
        if is_ladder:
            a = entries[0]
            if a >= amin:
                continue
        if b > M:
            okB = False
            print(f"G3 fail w={w} q={q} {p} B={b} > M={M}")
    okA &= (maxnonladder == B22)
    g2["races"] += 1; g3["races"] += 1
    if not okA: g2["bad"] += 1
    if not okB: g3["bad"] += 1
    # Conjecture C: full enumeration, tier immediately below P3 over ALL d>=2
    below = None
    for p in profiles(w, q):
        if ndefic(p, q) < 2:
            continue
        b = b_value(p, q)
        if b < P3 and (below is None or b > below):
            below = b
    okC = (below == M)
    g4["races"] += 1
    winner = "lad" if (ladbelow is not None and ladbelow > B22) else ("B22" if B22 >= (ladbelow or 0) else "lad")
    g4["winner_table"].append({"w": w, "q": q, "winner": winner,
                               "B22": B22, "ladbelow": ladbelow, "below": below})
    if not okC:
        g4["bad"] += 1
        print(f"G4 fail w={w} q={q}: below={below} M={M}")
gate("G2 Thm A (non-ladder champ = B22)", g2["bad"] == 0,
     f"{g2['races']} races, {g2['bad']} bad")
gate("G3 Thm B (sub-Phi3 d=2 max)", g3["bad"] == 0,
     f"{g3['races']} races, {g3['bad']} bad")
gate("G4 Conj C support (U_m+3 by enumeration)", g4["bad"] == 0,
     f"{g4['races']} races, {g4['bad']} bad")
report["gates"]["G2"] = {k: v for k, v in g2.items()}
report["gates"]["G3"] = {k: v for k, v in g3.items()}
report["gates"]["G4"] = {"races": g4["races"], "bad": g4["bad"],
                         "winner_table": g4["winner_table"]}

# ---------- G5: candidate scan at larger w (d3ru, Phi4 below the max) ----------
g5 = {"checked": 0, "bad": 0, "min_ratio_d3ru_B22": 1.0, "max_ratio_d3ru_B22": 0.0}
for q in [5, 6, 8, 10, 12, 14]:
    t = q - 1
    for w in [7, 10, 15, 20, 30]:
        N = t*(w-1)
        P3 = Phi_(N, t, w, 3)
        B22 = b_value(tuple(sorted([t-2, t-2] + [t]*(w-2))), q)
        lad = {a: b_value(tuple(sorted([a, q-2] + [q-1]*(w-2))), q) for a in range(0, q-2)}
        above = [a for a, b in lad.items() if b > P3]
        amin = min(above)
        ladbelow = lad[amin-1] if amin >= 1 else None
        M = max(B22, ladbelow) if ladbelow is not None else B22
        d3ru = b_value(tuple(sorted([t-1, t-1, t-2] + [t]*(w-3))), q)
        P4 = Phi_(N, t, w, 4)
        ok = (d3ru < M) and (P4 < M)
        g5["checked"] += 1
        r = d3ru / B22
        g5["min_ratio_d3ru_B22"] = min(g5["min_ratio_d3ru_B22"], r)
        g5["max_ratio_d3ru_B22"] = max(g5["max_ratio_d3ru_B22"], r)
        if not ok:
            g5["bad"] += 1
            print(f"G5 fail w={w} q={q}: d3ru={d3ru} P4={P4} M={M}")
gate("G5 candidate scan (d3ru, Phi4 < M)", g5["bad"] == 0,
     f"{g5['checked']} pts, {g5['bad']} bad, d3ru/B22 in "
     f"[{g5['min_ratio_d3ru_B22']:.4f}, {g5['max_ratio_d3ru_B22']:.4f}]")
report["gates"]["G5"] = g5


# ---------- G6: w=3 crossing family and alternating windows ----------
# In block m=k (q in [intruder_k, intruder_{k+1})), ladbelow = B(k+2,1).
# cross(j) := min{q in block : B(j,1) >= B(2,2)}; winner = B22 exactly on
# [intruder_k, cross(k+2)). Expected (w=3): cross(3)=4, cross(4)=20
# (= K8058 Z-threshold), cross(5)=57, cross(6)=147; each cross < next intruder.
g6 = {"switches": [], "bad": 0}
prev_win = None
for q in range(4, 179):
    t = q - 1; N = t*2
    P3 = Phi_(N, t, 3, 3)
    B22 = b_value(tuple(sorted([t-2, t-2] + [t])), q)
    lad = {a: b_value(tuple(sorted([a, q-2] + [q-1])), q) for a in range(0, q-2)}
    above = [a for a, b in lad.items() if b > P3]
    m = len(above); amin = min(above)
    ladbelow = lad[amin-1]
    win = "B22" if B22 >= ladbelow else "lad"
    if prev_win is not None and win != prev_win:
        g6["switches"].append(q)
    prev_win = win
expected_switches = [5, 10, 20, 28, 57, 73, 147]  # 5 = q=4 tie resolution (B(3,1)=B22 at q=4)
ok6 = g6["switches"] == expected_switches
if not ok6:
    g6["bad"] += 1
    print(f"G6 fail: switches {g6['switches']} != {expected_switches}")
gate("G6 crossing family (w=3)", ok6,
     f"switches={g6['switches']} (tie-res 5, intruders 10/28/73, crossings 20/57/147)")
report["gates"]["G6"] = g6

report["fails"] = fails
ok_all = len(fails) == 0
report["all_pass"] = ok_all
os.makedirs(OUT_DIR, exist_ok=True)
out_path = os.path.join(OUT_DIR, "nexttier_verification.json")
with open(out_path, "w") as f:
    json.dump(report, f, indent=1)
print("ALL GATES PASS --" if ok_all else "GATES FAILED --", "output:", out_path)
print("G6 switches:", g6["switches"])
sys.exit(0 if ok_all else 1)
