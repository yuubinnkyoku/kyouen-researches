#!/usr/bin/env python3
"""CAPS d=2 ladder-only lemma + universal d=3-champion rank theorem
(fast lane 2026-12-29, kit caps-ladderonly-rank3-20261229). K8060 (candidate; renumbered from K8059 after a parallel K-number collision).

Closes the program listed in the parallel crit2 note
(research/log/2026-12-29-1830z-fast-lane-caps-crit2.md): its d=3-champion
rank formula rank = 2 + #{a: crit2(a) > 0} was machine-verified only; the
note listed three prerequisites for a universal proof:
  (1) crit2 closed form + strict monotonicity in a
      -> monotonicity is K8053's crit2-ladder slope proposition (theorem);
         closed form machine-verified there and re-verified here (G1c).
  (2) Phi(d) strictly decreasing in d
      -> proved in K8058 with identity Phi(d)-Phi(d+1) =
         2C(N-d,t-1) + (t-1)C(N-d,t-2) - 2 >= 4 (re-verified G1b).
  (3) ladder-only lemma for d=2 (no non-ladder d=2 class beats Phi(3))
      -> proved HERE with the manifest identity (G1a):
         S(4,2) - 2*Phi(3) = -8C(N-4,t-1) - (2t+6)C(N-4,t-2)
                             - (t+2)C(N-4,t-3) - 8  <= -8.

THEOREM (d=3-champion rank, universal): for all q>=4, w>=3, within d>=2
classes, rank of the d=3 champion (q-2,q-2,q-2,(q-1)^{w-3}) is
    rank = 2 + m(w,q),
    m(w,q) = #{a in [0,q-3] : B(a, q-2, (q-1)^{w-2}) > Phi(3)} = q-2-a_min,
    a_min = min{a : crit2(a) > 0}  (exists; crit2(q-3) > 0 by K8052 Thm E).
Corollary: the intruder threshold sequence observed in the crit2 note
(w=3: m steps up at q = 10, 28, 73, 179, 421, ...) is theorem-grade.

Gates (fail-closed):
  G1  identities: (a) S42-2Phi3 manifest form; (b) Phi decreasing;
      (c) crit2 closed form (parallel note) == engine; (d) CF1/CF3 (K8058);
      (e) K8052 Thm E: B(a,q-2) strictly increasing (slope identity).
  G2  manifest negativity: S42-2Phi3 <= -8 on wide grid.
  G3  rank theorem by full enumeration on races incl. large-w races
      (beyond the parallel note's scan): rank(d3champ) == 2+m, and
      m == engine ladder count == crit2-closed-form count.
  G4  intruder sequence: m(w=3, q) step-ups at 10/28/73/179/421 (q<=600);
      m(w,q) >= 1 everywhere (crit2(q-3) > 0).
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

# ---------- engine ----------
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

# ---------- closed forms ----------
def F_(N, t, c, r):
    return 2*comb(N-c, t) + r*comb(N-c, t-1) + r

def S2_(N, t, w, i, j):
    return F_(N,t,j,t-i) + F_(N,t,i,t-j) - 4*(w-2)

def Phi_(N, t, w, d):
    n = N - d + 1
    return 2*comb(n, t) + (t-1)*comb(n, t-1) - 2*(w-d) + (t-1)

def crit2_closed(a, w, q):
    """parallel note's closed form for B(a,q-2)-Phi(3)."""
    t = q-1; N = t*(w-1); s2 = N + 1 + a - q
    def C(n, k): return comb(n, k) if 0 <= k <= n else 0
    return (((a-q+4)*C(N-2,t-1) + a*C(N-2,t-2) + a - q
             + 2*C(s2,t) + (q-2)*C(s2,t-1)
             - 2*C(N-2,t) - (q-2)*C(N-2,t-1) - 2) // 2)

def S42_minus_2Phi3(q, w):
    """manifest identity: -8C(N-4,t-1)-(2t+6)C(N-4,t-2)-(t+2)C(N-4,t-3)-8."""
    t = q-1; N = t*(w-1)
    def C(n, k): return comb(n, k) if 0 <= k <= n else 0
    return -8*C(N-4,t-1) - (2*t+6)*C(N-4,t-2) - (t+2)*C(N-4,t-3) - 8

report = {"gates": {}}

# ---------- G1: identities ----------
g1 = {"checked": 0, "bad": 0}
for q in range(4, 17):
    t = q - 1
    for w in range(3, 41):
        N = t*(w-1)
        P3 = Phi_(N,t,w,3)
        ok = True
        # (b) Phi decreasing identity (K8058 regression)
        for d in range(2, min(w, 8)):
            diff = Phi_(N,t,w,d) - Phi_(N,t,w,d+1)
            ident = 2*comb(N-d,t-1) + (t-1)*comb(N-d,t-2) - 2
            ok &= (diff == ident and ident >= 4)
        # (d) CF1/CF3 (K8058 regression)
        S22 = S2_(N,t,w,2,2); S32 = S2_(N,t,w,3,2)
        ok &= (2*P3 - S22 == 2*comb(N-2,t-1) + 6)
        ok &= (S22 - S32 == 3*comb(N-3,t-1) + (t-1)*comb(N-3,t-2) + 1)
        if q >= 5:
            # (a) S42 manifest identity
            S42 = S2_(N,t,w,4,2)
            lhs = S42 - 2*P3
            ok &= (lhs == S42_minus_2Phi3(q, w))
            # engine cross-check
            p42 = (t-4, t-2) + (t,)*(w-2)
            ok &= (raw_S(p42, q) == S42)
        # (c) crit2 closed form (parallel note regression) + (e) monotonicity
        prev = None
        for a in range(0, q-2):
            p = tuple(sorted([a, q-2] + [q-1]*(w-2)))
            c2 = b_value(p, q) - P3
            ok &= (c2 == crit2_closed(a, w, q))
            if prev is not None:
                ok &= (crit2_closed(a, w, q) > prev)
            prev = crit2_closed(a, w, q)
        # slope identity (K8053 regression): S(a+1)-S(a)
        for a in range(0, q-3):
            Sa = raw_S(tuple(sorted([a, q-2] + [q-1]*(w-2))), q)
            Sb = raw_S(tuple(sorted([a+1, q-2] + [q-1]*(w-2))), q)
            ident = (2*comb(N+a-t, t-1) + (q-2)*comb(N+a-t, t-2)
                     + comb(N-1, t-1) + 1)
            ok &= (Sb - Sa == ident)
        g1["checked"] += 1
        if not ok:
            g1["bad"] += 1
            print("G1 mismatch", q, w)
gate("G1 identities", g1["bad"] == 0, f"{g1['checked']} pts, {g1['bad']} bad")
report["gates"]["G1"] = g1

# ---------- G2: manifest negativity ----------
g2 = {"checked": 0, "bad": 0}
for q in range(5, 41):
    t = q - 1
    for w in range(3, 61):
        if S42_minus_2Phi3(q, w) > -8:
            g2["bad"] += 1
            print("G2 fail", q, w)
        g2["checked"] += 1
gate("G2 manifest negativity", g2["bad"] == 0,
     f"{g2['checked']} pts, {g2['bad']} bad")
report["gates"]["G2"] = g2

# ---------- G3: rank theorem by enumeration ----------
races = [(w, q) for w in range(3, 9) for q in range(4, 11)]
races += [(3, q) for q in range(11, 41)]
# large-w races beyond the parallel note's scan
races += [(20, 5), (25, 5), (30, 5), (15, 6), (20, 6), (12, 7), (15, 7),
          (10, 8), (12, 8), (10, 9), (10, 10), (12, 11), (12, 12)]
g3 = {"races": 0, "bad": 0, "rank_dist": {}}
for (w, q) in races:
    t = q - 1; N = t*(w-1)
    P3 = Phi_(N, t, w, 3)
    d3c = tuple(sorted([q-2]*3 + [q-1]*(w-3)))
    # engine rank within d>=2
    above = 0
    for p in profiles(w, q):
        if ndefic(p, q) < 2:
            continue
        if b_value(p, q) > P3:
            above += 1
    rank_engine = 1 + above
    # predicted: 2 + m
    m_engine = sum(1 for a in range(0, q-2)
                   if b_value(tuple(sorted([a, q-2] + [q-1]*(w-2))), q) > P3)
    m_crit2 = sum(1 for a in range(0, q-2) if crit2_closed(a, w, q) > 0)
    ok = (rank_engine == 2 + m_engine == 2 + m_crit2)
    # a_min closed count: m = q-2 - a_min
    if m_engine >= 1:
        amin = min(a for a in range(0, q-2)
                   if b_value(tuple(sorted([a, q-2] + [q-1]*(w-2))), q) > P3)
        ok &= (m_engine == q - 2 - amin)
    g3["races"] += 1
    g3["rank_dist"][rank_engine] = g3["rank_dist"].get(rank_engine, 0) + 1
    if not ok:
        g3["bad"] += 1
        print(f"G3 fail w={w} q={q}: rank={rank_engine} m={m_engine} m2={m_crit2}")
gate("G3 rank theorem", g3["bad"] == 0,
     f"{g3['races']} races, {g3['bad']} bad, rank dist={g3['rank_dist']}")
report["gates"]["G3"] = g3

# ---------- G4: intruder sequence ----------
g4 = {}
steps = []
m_prev = None
for q in range(4, 601):
    w = 3
    t = q-1; N = t*(w-1)
    P3 = Phi_(N, t, w, 3)
    m = sum(1 for a in range(0, q-2)
            if b_value(tuple(sorted([a, q-2] + [q-1]*(w-2))), q) > P3)
    if m_prev is not None and m > m_prev:
        steps.append(q)
    m_prev = m
g4["w3_stepups_q_le_600"] = steps
ok = steps[:5] == [10, 28, 73, 179, 421]
# m >= 1 everywhere (crit2(q-3) > 0)
for q in range(4, 201):
    for w in range(3, 21):
        t = q-1; N = t*(w-1)
        P3 = Phi_(N, t, w, 3)
        m = sum(1 for a in range(0, q-2) if crit2_closed(a, w, q) > 0)
        ok &= (m >= 1)
gate("G4 intruder sequence", ok, f"steps={steps[:8]}")
report["gates"]["G4"] = g4


# ---------- G5: domination anchor check (assembly input) ----------
# Every non-ladder d=2 pattern (deficiencies (i,j), 2<=j<=i, incl. zero entries) satisfies
# B(i,j) <= max{B(2,2), B(3,2), B(4,2)} (K8052 Thm E usage; machine check).
g5 = {"checked": 0, "bad": 0}
for q in range(4, 17):
    t = q - 1
    for w in range(3, 41):
        N = t*(w-1)
        anchors = []
        for (i, j) in [(2, 2), (3, 2), (4, 2)]:
            p = tuple(sorted([t-i, t-j] + [t]*(w-2)))
            anchors.append(b_value(p, q))
        mx = max(anchors)
        for i in range(1, t+1):
            for j in range(2, min(i, t)+1):
                p = tuple(sorted([t-i, t-j] + [t]*(w-2)))
                if b_value(p, q) > mx:
                    g5["bad"] += 1
                    print(f"G5 fail w={w} q={q} pattern=({i},{j})")
                g5["checked"] += 1
gate("G5 domination anchors", g5["bad"] == 0,
     f"{g5['checked']} patterns, {g5['bad']} bad")
report["gates"]["G5"] = g5

report["fails"] = fails
ok_all = len(fails) == 0
report["all_pass"] = ok_all
os.makedirs(OUT_DIR, exist_ok=True)
out_path = os.path.join(OUT_DIR, "ladderonly_rank3_verification.json")
with open(out_path, "w") as f:
    json.dump(report, f, indent=1)
print("ALL GATES PASS --" if ok_all else "GATES FAILED --", "output:", out_path)
print(f"G3: {g3['races']} races, rank dist {g3['rank_dist']}; "
      f"w=3 steps: {steps[:8]}; G5: {g5['checked']} patterns {g5['bad']} bad")
sys.exit(0 if ok_all else 1)
