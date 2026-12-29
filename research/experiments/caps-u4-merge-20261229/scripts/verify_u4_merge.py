#!/usr/bin/env python3
"""CAPS fourth-tier (U4) determination + dominance -- machine verification
(fast lane 2026-12-29, kit caps-u4-merge-20261229). Extends K8053 (K8058).

THEOREM-U4 (fourth tier of the d>=2 ranking):
  For q>=4, w>=3 let X = S(3,1)-2*Phi(3)+... (K8053 crossover) and
  W = S(4,1) - 2*Phi(3).  With floors B=floor(S/d):
    case 1 (X <= -1):  U4 = B(3,1), attained by (3,1) [and (2,2) iff q=4]
    case 2 (X >= 2, W <= 1): U4 = Phi(3), attained by (1,1,1) [and (4,1) iff W in {0,1}]
    case 3 (X >= 2, W >= 2): U4 = B(4,1), attained uniquely by (4,1)
    edge (X in {0,1}): U3 tied; U4 = max{B(2,2), B(4,1)} (no examples q<=60,w<=30)
  W >= 2 region: w=3 only, q >= 28 (w>=4: none for q<=600).

LEMMA-DOM (dominance): every d>=2 class outside
  {(1,1),(2,1),(3,1),(2,2),(4,1),(1,1,1)} has B < max{B(2,2), B(4,1)}.
  Proof pieces (all closed forms, this kit):
    CF1  2*Phi(3) - S(2,2) = 2C(N-2,t-1) + 6            (>0 always)
    CF3  S(2,2) - S(3,2) = 3C(N-3,t-1) + (t-1)C(N-3,t-2) + 1   (>=4)
    D    S(3,1) - S(2,2) = (q-4)C(N-3,t-3)               (K8053 Lemma D)
    E41  S(3,1) - S(4,1) = C(N-1,t-1) + 2C(N-4,t-1) + (t-1)C(N-4,t-2) + 1 (>=7)
    CF2  3*S(2,2) - 2*S3(2,1,1) = 4C(N-3,t-1) + 4(t-2)C(N-3,t-2) - 16 (>=8)
    CF5  S(2,2) - 2*Phi(4) = 2C(N-3,t-1) + 2(t-2)C(N-3,t-2) - 10 (>=3 for w>=4)
    W    S(4,1) - 2*Phi(3) = -5C(N-4,t-1) - (t+6)C(N-4,t-2)
                             + (t-8)C(N-4,t-3) + (t-4)C(N-4,t-4) - 7
    Z    S(4,1) - S(2,2) = (t-3)C(N-3,t-3) - C(N-1,t-1)
                           - 2C(N-4,t-1) - (t-1)C(N-4,t-2) - 1
  plus: d=2 coordinate strict monotonicity (K8052 Thm E), d=3 weak coordinate
  monotonicity (delta S >= 1, this kit), per-d champion (K8052), Phi(d)
  strictly decreasing in d (this kit: Phi(d)-Phi(d+1) = 2C(N-d,t-1)
  + (t-1)C(N-d,t-2) - 2 >= 2t-2 >= 4).

COROLLARY-U5 (fifth tier):
  q=4:  U5 = B_3(2,1,1) universally (margins m1 = S3211-3*Phi(4)
        = (9w^2-33w+16)/2 >= 14 for w>=4; m2 = 2*S3211-3*S(3,2)
        = (45w^2-183w+224)/2 >= 40).
  q>=5, cases 1-2: U5 = max{B(2,2), B(4,1)} (attainers (2,2)/(4,1)).
  q>=5, case 3: NOT claimed (deep-wedge fractal; needs B(5,1),B(4,2) vs Phi(3)).

MERGE-RANK (full ranking incl. d=1 ladder):
  cnt(V) = #{a in [0,q-2]: B_1(a) > V} = q-1 - max(0, floor((V-base)/K)+1),
  base = 2C(N,t)-2(w-1), K = C(N,t-1)+1.
  rank(U4 attainer) = 4 + cnt(U4) in cases 1-2, = 5 + cnt(U4) in case 3.
  {C: B(C) > U4} = {champ Phi(2), A} u {U3 attainers} u {ladder: B_1(a) > U4}.

Gates (fail-closed): G1 identities, G2 margins, G3 races (full enumeration),
G4 region maps + tie windows, G5 q=4 U5 polynomials, G6 ranks/merge + K8053
regression, G7 d=3 increment identity.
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

# ---------- engine (conventions pinned to published kits) ----------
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

def pat(p, q):
    t = q - 1
    return tuple(sorted((t - r for r in p if r <= q - 2), reverse=True))

# ---------- closed forms ----------
def F_(N, t, c, r):
    return 2*comb(N-c, t) + r*comb(N-c, t-1) + r

def S2_(N, t, w, i, j):
    return F_(N,t,j,t-i) + F_(N,t,i,t-j) - 4*(w-2)

def S3_(N, t, w, i, j, k):
    return F_(N,t,j+k,t-i) + F_(N,t,i+k,t-j) + F_(N,t,i+j,t-k) - 6*(w-3)

def Phi_(N, t, w, d):
    n = N - d + 1
    return 2*comb(n, t) + (t-1)*comb(n, t-1) - 2*(w-d) + (t-1)

def B_ladder_(N, t, w, a):
    return 2*comb(N, t) + a*comb(N, t-1) - 2*(w-1) + a

def X31_(q, w):
    t = q-1; N = t*(w-1)
    return (q-4)*comb(N-3,t-3) - 2*comb(N-3,t-1) - 2*comb(N-3,t-2) - 6

def W41_(q, w):
    t = q-1; N = t*(w-1)
    return (-5*comb(N-4,t-1) - (t+6)*comb(N-4,t-2)
            + (t-8)*comb(N-4,t-3) + (t-4)*comb(N-4,t-4) - 7)

def Z41_(q, w):
    t = q-1; N = t*(w-1)
    return ((t-3)*comb(N-3,t-3) - comb(N-1,t-1)
            - 2*comb(N-4,t-1) - (t-1)*comb(N-4,t-2) - 1)

def cnt_ladder(q, w, V):
    """#{a in [0,q-2]: B_1(a) > V}, closed form."""
    t = q-1; N = t*(w-1)
    base = 2*comb(N, t) - 2*(w-1)
    K = comb(N, t-1) + 1
    r = V - base
    amin = max(0, r // K + 1) if r >= 0 else 0
    if r < 0:
        amin = 0
    return (q - 1) - amin

def predict_u4(q, w):
    """returns (case, U4 value, attainer pattern set) via closed forms"""
    t = q-1; N = t*(w-1)
    X = X31_(q, w)
    P3 = Phi_(N,t,w,3)
    S22 = S2_(N,t,w,2,2); B22 = S22 // 2
    S31 = S2_(N,t,w,3,1); B31 = S31 // 2
    if q >= 5:
        S41 = S2_(N,t,w,4,1); B41 = S41 // 2
    else:
        S41 = None; B41 = None
    if X in (0, 1):
        # tied U3 edge: U4 = max{B22, B41}
        if B41 is None:
            return ("edge", B22, {(2,2)})
        vals = {B22: [(2,2)], B41: [(4,1)]}
        u4 = max(B22, B41)
        return ("edge", u4, set(vals[u4]))
    if X <= -1:
        att = {(3,1)}
        if q == 4:
            att.add((2,2))
        return ("case1", B31, att)
    # X >= 2: U3 = B31
    if q < 5:
        return ("case2", P3, {(1,1,1)})  # q=4 never reaches here (X<0)
    W = W41_(q, w)
    if W <= 1:
        att = {(1,1,1)}
        if W in (0,1):
            att.add((4,1))
        return ("case2", P3, att)
    return ("case3", B41, {(4,1)})

def predict_u5(q, w):
    t = q-1; N = t*(w-1)
    X = X31_(q, w)
    S22 = S2_(N,t,w,2,2); B22 = S22 // 2
    if q == 4:
        return B_ladder_ and S3_(N,t,w,2,1,1) // 3, {(2,1,1)}
    if X in (0,1):
        S41 = S2_(N,t,w,4,1); B41 = S41 // 2
        u5 = max(B22, B41)
        att = set()
        if B22 == u5: att.add((2,2))
        if B41 == u5: att.add((4,1))
        return u5, att
    case, u4, att4 = predict_u4(q, w)
    if case == "case3":
        return None, None  # not claimed
    S41 = S2_(N,t,w,4,1); B41 = S41 // 2
    u5 = max(B22, B41)
    att = set()
    if B22 == u5: att.add((2,2))
    if B41 == u5: att.add((4,1))
    return u5, att

report = {"gates": {}, "fails": []}

# ---------- G1: identities vs engine ----------
g1 = {"checked": 0, "bad": 0}
for q in range(4, 17):
    t = q - 1
    for w in range(3, 41):
        N = t*(w-1)
        S22 = S2_(N,t,w,2,2); S31 = S2_(N,t,w,3,1); S32 = S2_(N,t,w,3,2)
        S3211 = S3_(N,t,w,2,1,1)
        P3 = Phi_(N,t,w,3)
        p22 = (t-2,t-2)+(t,)*(w-2); p31 = (t-3,t-1)+(t,)*(w-2)
        p32 = (t-3,t-2)+(t,)*(w-2); p3211 = (t-2,t-1,t-1)+(t,)*(w-3)
        p111 = (t-1,t-1,t-1)+(t,)*(w-3)
        ok = (raw_S(p22,q) == S22 and raw_S(p31,q) == S31
              and raw_S(p32,q) == S32 and raw_S(p3211,q) == S3211
              and b_value(p111,q) == P3)
        # closed forms
        ok &= (2*P3 - S22 == 2*comb(N-2,t-1) + 6)
        ok &= (S22 - S32 == 3*comb(N-3,t-1) + (t-1)*comb(N-3,t-2) + 1)
        ok &= (S31 - S22 == (q-4)*comb(N-3,t-3))
        ok &= (3*S22 - 2*S3211 == 4*comb(N-3,t-1) + 4*(t-2)*comb(N-3,t-2) - 16)
        if w >= 4:
            P4 = Phi_(N,t,w,4)
            p4c = (t-1,t-1,t-1,t-1)+(t,)*(w-4)
            ok &= (b_value(p4c,q) == P4)
            ok &= (S22 - 2*P4 == 2*comb(N-3,t-1) + 2*(t-2)*comb(N-3,t-2) - 10)
        if q >= 5:
            S41 = S2_(N,t,w,4,1)
            p41 = (t-4,t-1)+(t,)*(w-2)
            ok &= (raw_S(p41,q) == S41)
            ok &= (S31 - S41 == comb(N-1,t-1) + 2*comb(N-4,t-1) + (t-1)*comb(N-4,t-2) + 1)
            ok &= (S41 - 2*P3 == W41_(q,w))
            ok &= (S41 - S22 == Z41_(q,w))
        g1["checked"] += 1
        if not ok:
            g1["bad"] += 1
            print("G1 mismatch", q, w)
gate("G1 identities", g1["bad"] == 0, f"{g1['checked']} pts, {g1['bad']} bad")
report["gates"]["G1"] = g1

# ---------- G2: margins via closed forms ----------
g2 = {"checked": 0, "bad": 0}
for q in range(4, 41):
    t = q - 1
    for w in range(3, 61):
        N = t*(w-1)
        S22 = S2_(N,t,w,2,2); S31 = S2_(N,t,w,3,1); S32 = S2_(N,t,w,3,2)
        S3211 = S3_(N,t,w,2,1,1)
        cf1 = 2*comb(N-2,t-1) + 6
        cf3 = 3*comb(N-3,t-1) + (t-1)*comb(N-3,t-2) + 1
        cf2 = 4*comb(N-3,t-1) + 4*(t-2)*comb(N-3,t-2) - 16
        d_lem = (q-4)*comb(N-3,t-3)
        ok = cf1 >= 8 and cf3 >= 4 and cf2 >= 8
        ok &= (d_lem == 0) if q == 4 else (d_lem >= 4)
        if q >= 5:
            e41 = comb(N-1,t-1) + 2*comb(N-4,t-1) + (t-1)*comb(N-4,t-2) + 1
            ok &= e41 >= 7
        if w >= 4:
            cf5 = 2*comb(N-3,t-1) + 2*(t-2)*comb(N-3,t-2) - 10
            ok &= cf5 >= 3
        # Phi decreasing: Phi(d) - Phi(d+1) = 2C(N-d,t-1)+(t-1)C(N-d,t-2)-2 >= 4
        for d in range(2, min(w, 8)):
            diff = Phi_(N,t,w,d) - Phi_(N,t,w,d+1)
            ident = 2*comb(N-d,t-1) + (t-1)*comb(N-d,t-2) - 2
            ok &= (diff == ident and ident >= 4)
        g2["checked"] += 1
        if not ok:
            g2["bad"] += 1
            print("G2 margin fail", q, w)
gate("G2 margins", g2["bad"] == 0, f"{g2['checked']} pts, {g2['bad']} bad")
report["gates"]["G2"] = g2

# ---------- G3: races, full enumeration ----------
g3 = {"races": 0, "bad": 0, "cases": {}}
races = [(w, q) for w in range(3, 9) for q in range(4, 11)]
races += [(3, q) for q in range(11, 41)]
race_rows = []
for (w, q) in races:
    t = q - 1; N = t*(w-1)
    vals = {}
    for p in profiles(w, q):
        nd = ndefic(p, q)
        if nd < 2:
            continue
        b = b_value(p, q)
        vals.setdefault(b, set()).add(pat(p, q))
    tiers = sorted(vals.keys(), reverse=True)
    if len(tiers) < 4:
        continue
    u4_engine = tiers[3]
    att_engine = vals[u4_engine]
    case, u4_pred, att_pred = predict_u4(q, w)
    ok = (u4_pred == u4_engine) and (att_pred == att_engine)
    # U5
    u5_pred, att5_pred = predict_u5(q, w)
    if u5_pred is not None:
        u5_engine = tiers[4]
        ok &= (u5_pred == u5_engine) and (att5_pred == vals[u5_engine])
    g3["races"] += 1
    g3["cases"][case] = g3["cases"].get(case, 0) + 1
    race_rows.append({"w": w, "q": q, "case": case, "u4": u4_engine,
                      "att": sorted(att_engine)})
    if not ok:
        g3["bad"] += 1
        print(f"G3 race fail w={w} q={q}: pred case={case} u4={u4_pred} "
              f"att={sorted(att_pred)} vs engine u4={u4_engine} att={sorted(att_engine)}")
gate("G3 races", g3["bad"] == 0, f"{g3['races']} races, {g3['bad']} bad, cases={g3['cases']}")
report["gates"]["G3"] = g3
report["races"] = race_rows

# ---------- G4: region maps + tie windows ----------
g4 = {}
w2_first = None
for q in range(10, 200):
    if X31_(q, 3) >= 2:
        w2_first = q; break
exp_w2 = {3: 10, 4: 18, 5: 31, 6: 47}
ok = True
for w, fq in exp_w2.items():
    ok &= (X31_(fq, w) >= 2) and (X31_(fq-1, w) < 2)
for q in range(4, 61):
    for w in range(3, 31):
        if w not in exp_w2 or q < exp_w2[w]:
            ok &= X31_(q, w) < 2
        else:
            ok &= X31_(q, w) >= 2
gate("G4a X-region (K8053 regression)", ok, f"first w=3 q={w2_first}")
g4["X_first_w3"] = w2_first

# W region
wreg = {}
for w in range(3, 13):
    first = None
    for q in range(5, 601):
        if W41_(q, w) >= 2:
            first = q; break
    wreg[w] = first
ok = (wreg[3] == 28) and all(wreg[w] is None for w in range(4, 13))
# W stays >= 2 for w=3, q>=28
for q in range(28, 601):
    ok &= W41_(q, 3) >= 2
# W >= 2 implies X >= 2 (consistency)
for q in range(5, 601):
    for w in range(3, 13):
        if W41_(q, w) >= 2:
            ok &= X31_(q, w) >= 2
gate("G4b W-region", ok, f"W first per w: {wreg}")
g4["W_first_per_w"] = {str(k): v for k, v in wreg.items()}

# Z region (B41 > B22 iff Z >= 3)
zreg = {}
for w in range(3, 13):
    first = None
    for q in range(5, 401):
        if Z41_(q, w) >= 3:
            first = q; break
    zreg[w] = first
g4["Z_first_per_w"] = {str(k): v for k, v in zreg.items()}

# tie windows empty
ties = 0
for q in range(4, 201):
    for w in range(3, 21):
        if X31_(q, w) in (0, 1): ties += 1
        if q >= 5 and W41_(q, w) in (0, 1): ties += 1
        if q >= 5 and Z41_(q, w) in (1, 2): ties += 1
g4["tie_window_cases_q200_w20"] = ties
gate("G4c tie windows empty", ties == 0, f"{ties} cases")
report["gates"]["G4"] = g4

# ---------- G5: q=4 U5 polynomials ----------
g5 = {"bad": 0}
t = 3
for w in range(3, 301):
    N = t*(w-1)
    S3211 = S3_(N,t,w,2,1,1); S32 = S2_(N,t,w,3,2)
    m1 = S3211 - 3*Phi_(N,t,w,4) if w >= 4 else None
    m2 = 2*S3211 - 3*S32
    if m1 is not None:
        ok = (m1 == (9*w*w - 33*w + 16)//2) and m1 >= 3
        # exactness of the quadratic: check both parities
        ok &= (2*m1 == 9*w*w - 33*w + 16)
        if not ok: g5["bad"] += 1
    ok2 = (2*m2 == 45*w*w - 183*w + 224) and m2 >= 5
    if not ok2: g5["bad"] += 1
gate("G5 q=4 U5 margins", g5["bad"] == 0, f"bad={g5['bad']}")
report["gates"]["G5"] = g5

# ---------- G6: ranks + merge sets ----------
g6 = {"races": 0, "bad": 0}
for (w, q) in races:
    t = q - 1; N = t*(w-1)
    allb = {}
    for p in profiles(w, q):
        allb[p] = b_value(p, q)
    # d>=2 universe
    d2 = {p: b for p, b in allb.items() if ndefic(p, q) >= 2}
    tiers = sorted(set(d2.values()), reverse=True)
    if len(tiers) < 4: continue
    u4 = tiers[3]
    case, u4_pred, att_pred = predict_u4(q, w)
    # merge set: classes with B > u4
    above = {p for p, b in d2.items() if b > u4}
    # predicted: champ, A, U3 attainers, ladder > u4
    pred = set()
    pred.add((t-1, t-1) + (t,)*(w-2))          # champ (1,1)
    pred.add((t-2, t-1) + (t,)*(w-2))          # A (2,1)
    # U3 attainers
    X = X31_(q, w)
    P3 = Phi_(N,t,w,3)
    if X >= 2:
        pred.add((t-3, t-1) + (t,)*(w-2))       # (3,1) is U3
        if X in (0,1):
            pred.add((t-1,t-1,t-1)+(t,)*(w-3))
    else:
        pred.add((t-1,t-1,t-1)+(t,)*(w-3))     # d=3 champ is U3
    # ladder entries (d=1) above u4 -- but 'above' is d>=2 only; ladder separate
    lad_above = {a for a in range(q-1) if B_ladder_(N,t,w,a) > u4}
    ok = (above == pred)
    # rank formula for each U4 attainer
    for p in d2:
        if d2[p] == u4 and pat(p, q) in att_pred:
            # engine rank over ALL classes (d>=1)
            rank_engine = 1 + sum(1 for b in allb.values() if b > u4)
            # predicted: 1 + (#d>=2 above) + ladder above
            n_d2_above = len(above)
            rank_pred = 1 + n_d2_above + len(lad_above)
            ok &= (rank_engine == rank_pred)
            # closed-form ladder count
            ok &= (len(lad_above) == cnt_ladder(q, w, u4))
    g6["races"] += 1
    if not ok:
        g6["bad"] += 1
        print(f"G6 fail w={w} q={q}")
gate("G6 ranks+merge", g6["bad"] == 0, f"{g6['races']} races, {g6['bad']} bad")
report["gates"]["G6"] = g6

# ---------- G7: d=3 coordinate increment identity ----------
# Increasing one entry x->x+1 of a def-3 profile (x,y,z,t^{w-3}):
#   dS = 1 + C(y+z+M,t-1) + 2C(x+z+M,t-1) + yC(x+z+M,t-2)
#        + 2C(x+y+M,t-1) + zC(x+y+M,t-2)
# (the x-term keeps k-x fixed; its coefficient x and trailing +x each move;
#  the y- and z-terms gain Pascal increments; M = t(w-3)).
# dS >= 1 always (weak monotonicity); dS >= 3 when w >= 4 (M >= t).
g7 = {"checked": 0, "bad": 0}
for q in range(4, 13):
    t = q - 1
    for w in range(3, 10):
        M = t * (w - 3)
        for x in range(0, t - 1):
            for y in range(x, t):
                for z in range(y, t):
                    if z > t - 1 or (x, y, z) == (t - 1, t - 1, t - 1):
                        continue
                    p1 = tuple(sorted((x, y, z), reverse=True)) + (t,) * (w - 3)
                    if x + 1 <= t - 1:
                        p2 = tuple(sorted((x + 1, y, z), reverse=True)) + (t,) * (w - 3)
                        ds = raw_S(p2, q) - raw_S(p1, q)
                        ident = (1 + comb(y + z + M, t - 1)
                                 + 2 * comb(x + z + M, t - 1) + y * comb(x + z + M, t - 2)
                                 + 2 * comb(x + y + M, t - 1) + z * comb(x + y + M, t - 2))
                        ok = ds == ident and ds >= 1
                        if w >= 4:
                            ok &= ds >= 3
                        g7["checked"] += 1
                        if not ok:
                            g7["bad"] += 1
                            print("G7 fail", q, w, x, y, z, ds, ident)
gate("G7 d=3 increments", g7["bad"] == 0, f"{g7['checked']} pts, {g7['bad']} bad")
report["gates"]["G7"] = g7

# ---------- summary ----------
report["fails"] = fails
ok_all = len(fails) == 0
report["all_pass"] = ok_all
os.makedirs(OUT_DIR, exist_ok=True)
out_path = os.path.join(OUT_DIR, "u4_merge_verification.json")
with open(out_path, "w") as f:
    json.dump(report, f, indent=1, default=lambda o: sorted(o) if isinstance(o, set) else str(o))
print("ALL GATES PASS --" if ok_all else "GATES FAILED --", "output:", out_path)
print(f"G3 races: {g3['races']}; cases: {g3['cases']}; "
      f"W region: w=3 q>={wreg[3]}, w>=4 none(q<=600); Z first w=3: {zreg[3]}")
sys.exit(0 if ok_all else 1)
