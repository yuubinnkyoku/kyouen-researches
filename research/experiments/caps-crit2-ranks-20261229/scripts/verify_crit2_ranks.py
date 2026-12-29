#!/usr/bin/env python3
"""caps-crit2-ranks-20261229: K8059 verification battery (fast lane).

Positioned AFTER K8053 (caps-u3-merge) and K8058 (caps-u4-merge). The Phi
strict-decrease identity and the B(q-3,q-3) absolute ceiling were first
published by K8058-u4 (Lemma DOM step 3 and CF1); gates M1/M2 below are
independent regression re-derivations of those published theorems, not new
claims. The NEW universal claims of this kit are:

Corollary R (d>=2-restricted d3champ rank formula, universal, assembled from
published ingredients K8052 thm C/E + K8053-u3 Lemma D/Prop + K8058-u4
DOM/CF1/G7): the rank of the d=3 champion among all deficiency>=2 profiles
(rank := 1 + #{p : B(p) > Phi(3)})  ==  q - a*,  where
a* = min{a in [0,q-3] : crit2(a) > 0}  (exists, a* <= q-3).

Rung threshold sequence (w=3): the ladder rung (j+3,1) = (q-3-j, q-2) first
exceeds Phi(3) at q = 10, 28, 73, 179, 421 (j=1..5) - exact integer
computation via the crit2 closed form. j=1 (X wedge, q>=10) is K8053-u3
Theorem T; j=2 (W wedge, q>=28) was proved by K8058-u4 via cubic sign change;
j=3..5 (73/179/421) are new exact data and are the direct input to the W5
wedge (B(5,1) vs Phi(3)) that K8058-u4 lists as its next task. Consequence:
the d3champ rank within d>=2 is unbounded in q (rank 8 at q=500).

crit2 closed form (algebraic identity, engine of a*; first formulated in the
1830z log note, machine-checked here):
    crit2(a) = B(a,q-2,(q-1)^{w-2}) - Phi(3) = floor( [ (a-q+4)C(N-2,t-1)
        + aC(N-2,t-2) + a - q + 2C(s2,t) + (q-2)C(s2,t-1)
        - 2C(N-2,t) - (q-2)C(N-2,t-1) - 2 ] / 2 ),  s2 = N+1+a-q.

Gates (fail-closed):
  M1: [regression of K8058-u4 DOM step 3] Phi(d)-Phi(d+1) identity+positivity,
      q=4..12 x w=3..40 x d=1..w-1.
  M2: [regression of K8058-u4 CF1] B(q-3,q-3) = Phi(3)-C(N-2,t-1)-3, margin.
  M3: crit2 closed form == direct, + strict monotonicity in a (independent
      re-implementation of the K8053-u3 slope-identity proposition).
  M4: [NEW Corollary R] full profile enumeration, 42 races (w=3..8, q=4..10):
      rank == q - a*, distribution {3:41, 4:1}.
  M5: [regression of K8053-u3 Theorem T] 3rd-place enumeration == crit2(q-4)
      sign, 42 races.
  M6: [NEW threshold data] a* threshold boundaries (w=3): a*=q-3-j with j
      stepping at q=10,28,73,179,421 (j=1..5); w=4/5/6 first a*=q-4 at
      q=18/31/47 (matches the K8053-u3 crossover map, j=1 case).
  M7: no crit2 ties (crit2(a) != 0) on the M3 grid (rank convention safety).
"""
import json, os, sys
from math import comb
from itertools import combinations_with_replacement

def C(n, k): return comb(n, k) if 0 <= k <= n else 0

def caps_closed(p, q):
    t = q - 1
    k = sum(p)
    D = [r for r in p if r <= t - 1]
    h = sum(1 for r in p if r == t)
    return sum(2 * C(k - ri, t) + ri * C(k - ri, t - 1) - 2 * h for ri in D)

def b_value(p, q):
    D = [r for r in p if r <= q - 2]
    return (caps_closed(p, q) + sum(D)) // len(D)

def Phi(w, q, d):
    t = q - 1; N = (q - 1) * (w - 1)
    return 2 * C(N - d + 1, t) + (q - 2) * C(N - d + 1, t - 1) - 2 * (w - d) + (q - 2)

def crit2_closed(a, w, q):
    t = q - 1; N = (q - 1) * (w - 1); s2 = N + 1 + a - q
    return (((a - q + 4) * C(N - 2, t - 1) + a * C(N - 2, t - 2) + a - q
             + 2 * C(s2, t) + (q - 2) * C(s2, t - 1)
             - 2 * C(N - 2, t) - (q - 2) * C(N - 2, t - 1) - 2) // 2)

def gate(name, ok, detail=""):
    print(f"GATE {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        with open(OUTPUT, "w") as f: json.dump({"gates": {name: "FAIL"}}, f)
        sys.exit(1)
    return ok

OUTPUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output", "crit2_ranks_verification.json")
results = {"gates": {}}

# ---------- M1: Theorem M ----------
bad = []
for q in range(4, 13):
    for w in range(3, 41):
        t = q - 1; N = (q - 1) * (w - 1)
        for d in range(1, w):
            diff = Phi(w, q, d) - Phi(w, q, d + 1)
            rhs = 2 * C(N - d, t - 1) + (q - 2) * C(N - d, t - 2) - 2
            if diff != rhs or diff <= 0:
                bad.append((w, q, d, diff, rhs))
gate("M1_phi_strict_decrease", not bad, f"q=4..12,w=3..40,d=1..w-1: identity+positivity, bad={bad[:3]}")
results["gates"]["M1_phi_strict_decrease"] = "PASS"

# ---------- M2: Theorem N ----------
bad = []
for q in range(4, 13):
    for w in range(3, 41):
        t = q - 1; N = (q - 1) * (w - 1)
        p = tuple(sorted([q - 3, q - 3] + [q - 1] * (w - 2)))
        lhs = b_value(p, q)
        rhs = Phi(w, q, 3) - C(N - 2, t - 1) - 3
        if lhs != rhs or Phi(w, q, 3) - lhs <= 0:
            bad.append((w, q, lhs, rhs))
gate("M2_nonladder_ceiling", not bad, f"B(q-3,q-3)=Phi(3)-C(N-2,t-1)-3, margin>=t+3, bad={bad[:3]}")
results["gates"]["M2_nonladder_ceiling"] = "PASS"

# ---------- M3: crit2 closed form + strict monotonicity ----------
bad = []; mono = []
for q in range(4, 13):
    for w in range(3, 41):
        prev = None
        for a in range(0, q - 2):
            p = tuple(sorted([a, q - 2] + [q - 1] * (w - 2)))
            if b_value(p, q) - Phi(w, q, 3) != crit2_closed(a, w, q):
                bad.append((w, q, a))
            if prev is not None and crit2_closed(a, w, q) <= prev:
                mono.append((w, q, a))
            prev = crit2_closed(a, w, q)
gate("M3_crit2_closed_form", not bad and not mono,
     f"identity+strict-in-a, q=4..12,w=3..40, bad={bad[:3]}, mono={mono[:3]}")
results["gates"]["M3_crit2_closed_form"] = "PASS"

# ---------- M4: Corollary R, 42 races full enumeration ----------
bad = []; dist = {}
for q in range(4, 11):
    for w in range(3, 9):
        t = q - 1
        profs = [p for p in combinations_with_replacement(range(t + 1), w) if p != (t,) * w]
        d2 = [p for p in profs if sum(1 for r in p if r <= q - 2) >= 2]
        vals = {p: b_value(p, q) for p in d2}
        d3 = tuple(sorted([q - 2] * 3 + [q - 1] * (w - 3)))
        rank = 1 + sum(1 for p in d2 if vals[p] > vals[d3])
        astar = min((a for a in range(0, q - 2) if crit2_closed(a, w, q) > 0), default=None)
        if astar is None or rank != q - astar:
            bad.append((w, q, rank, astar))
        dist[rank] = dist.get(rank, 0) + 1
gate("M4_d3champ_rank_formula", not bad, f"42 races: rank == q - a*, bad={bad[:3]}, dist={dist}")
results["gates"]["M4_d3champ_rank_formula"] = "PASS"
results["rank_distribution_42races"] = dist

# ---------- M5: Corollary F', 42 races ----------
bad = []
for q in range(4, 11):
    for w in range(3, 9):
        t = q - 1
        profs = [p for p in combinations_with_replacement(range(t + 1), w) if p != (t,) * w]
        d2 = [p for p in profs if sum(1 for r in p if r <= q - 2) >= 2]
        vals = sorted(((b_value(p, q), p) for p in d2), key=lambda x: (-x[0], x[1]))
        third = vals[2][1]
        expect = (tuple(sorted([q - 4, q - 2] + [q - 1] * (w - 2)))
                  if crit2_closed(q - 4, w, q) > 0
                  else tuple(sorted([q - 2] * 3 + [q - 1] * (w - 3))))
        if third != expect:
            bad.append((w, q, third, expect))
gate("M5_third_place_criterion", not bad, f"42 races: 3rd == (q-4,q-2) iff crit2(q-4)>0 else d3champ, bad={bad[:3]}")
results["gates"]["M5_third_place_criterion"] = "PASS"

# ---------- M6: a* threshold boundaries ----------
bad = []
# w=3: a* = q-3-j, j steps at q=10,28,73,179,421
steps = [(10, 1), (28, 2), (73, 3), (179, 4), (421, 5)]
for q in list(range(4, 12)) + [27, 28, 72, 73, 178, 179, 420, 421, 500]:
    j = max((jj for s, jj in steps if q >= s), default=0)
    expect_astar = q - 3 - j
    astar = min((a for a in range(0, q - 2) if crit2_closed(a, 3, q) > 0), default=None)
    if astar != expect_astar:
        bad.append((3, q, astar, expect_astar))
# w=4,5,6: first a*=q-4 at q=18/31/47; below that a*=q-3
for (w, qthr) in [(4, 18), (5, 31), (6, 47)]:
    for q in [qthr - 1, qthr, qthr + 5]:
        if q < 5: continue
        expect = q - 4 if q >= qthr else q - 3
        astar = min((a for a in range(0, q - 2) if crit2_closed(a, w, q) > 0), default=None)
        if astar != expect:
            bad.append((w, q, astar, expect))
gate("M6_astar_thresholds", not bad, f"w=3 steps at 10/28/73/179/421; w=4/5/6 first a*=q-4 at 18/31/47, bad={bad[:5]}")
results["gates"]["M6_astar_thresholds"] = "PASS"

# ---------- M7: no crit2 ties ----------
zeros = []
for q in range(4, 13):
    for w in range(3, 41):
        for a in range(0, q - 2):
            if crit2_closed(a, w, q) == 0:
                zeros.append((w, q, a))
gate("M7_no_crit2_ties", not zeros, f"crit2(a)!=0 on q=4..12,w=3..40, zeros={zeros[:5]}")
results["gates"]["M7_no_crit2_ties"] = "PASS"

with open(OUTPUT, "w") as f:
    json.dump(results, f, indent=1, sort_keys=True)
print("ALL GATES PASS")
