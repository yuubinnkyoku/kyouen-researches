#!/usr/bin/env python3
"""verify_perd_tightness.py -- K8052 fail-closed verifier.

Theorem claims verified here (fast lane, 2026-12-29, extends K8050/K8051):
  H1 (per-d champion identity, wide grid): B_q((q-2)^d,(q-1)^{w-d}) == Phi_q(d)
      exactly, for all q in 4..12, w in 3..40, d in 1..w (all in Phi range at w>=3).
  H2 (per-d tightness + uniqueness, 42-race exhaustive): for w=3..8, q=4..10,
      full profile enumeration grouped by deficiency d: max over deficiency-exactly-d
      classes == Phi_q(d) and the argmax is UNIQUE == (q-2)^d,(q-1)^{w-d}.
      (d=1 recovers K8050's B*, d=2 recovers K8051 Theorem A.)
  H3 (d=2 coordinate monotonicity): B(r1,r2,(q-1)^{w-2}) strictly increasing in
      each coordinate (wide grid q=4..12, w=3..40).
  H4 (d>=2 runner-up theorem): 2nd-best over all d>=2 classes is uniquely
      (q-3,q-2,(q-1)^{w-2}) with closed form
      B = Phi_q(3) + floor( (C(N-2,t-1)+(q-3)C(N-2,t-2)-5) / 2 )  > Phi_q(3),
      verified: 42 races (enumeration) + wide grid (closed forms).
  H5 (3rd-best d>=2 criterion): 3rd-best over d>=2 is (q-4,q-2,(q-1)^{w-2}) if
      B(q-4,q-2) > Phi_q(3), else the d=3 champion. REFUTES the conjecture
      "3rd = d=3 champion always" (counterexample w=3,q=10: B(6,8,9)=127990 >
      Phi(3)=125848). Verified 42 races + wide grid.
  H6 (q=4 top-6): (2,3^{w-1}) > (1,3^{w-1}) > (2,2,3^{w-2}) > (0,3^{w-1}) >
      (1,2,3^{w-2}) > (2,2,2,3^{w-3}) for w=3..8 (finite enumeration);
      key inequalities on closed forms w=3..40:
        B_1(0) - Phi(3) == 2C(N-2,2) + 2(N-2) - 6 > 0   (manifestly positive)
        B(1,2) - Phi(3) == floor((C(N-2,2)+(N-2)-5)/2) > 0 (bracket >= 10)
        Phi(3) > B(0,2) and Phi(3) > B(1,1)   (machine-verified w=3..40)
  H7 (floor convention): B_q(r) = floor((CAPS + sum_D r_i)/d); the pre-floor
      value is NOT always an integer (example q=4,w=3,(1,2,3): 49/2 -> 24).
      All K8051 champion/ladder identities are unaffected (sums even there).

All gates fail-closed: any mismatch -> exit 1.
"""
import json, sys
from itertools import combinations_with_replacement
from math import comb

FAILS = []
def gate(name, ok, detail=""):
    if not ok:
        FAILS.append(name)
        print(f"GATE {name}: FAIL {detail}")
    else:
        print(f"GATE {name}: PASS {detail}")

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

def profiles(w, q):
    t = q - 1
    return [p for p in combinations_with_replacement(range(t+1), w) if p != (t,)*w]

def champ(w, q, d): return tuple(sorted([q-2]*d + [q-1]*(w-d)))
def Phi(w, q, d):
    t = q - 1; N = (q-1)*(w-1)
    return 2*C(N-d+1, t) + (q-2)*C(N-d+1, t-1) - 2*(w-d) + (q-2)
def B1(a, w, q):
    t = q - 1; N = (q-1)*(w-1)
    return 2*C(N, t) + a*C(N, t-1) - 2*(w-1) + a
def b_def2(r1, r2, w, q):
    t = q - 1
    A = (q-1)*(w-2)
    k = A + r1 + r2
    g1 = 2*C(k-r1, t) + r1*C(k-r1, t-1) - 2*(w-2) + r1
    g2 = 2*C(k-r2, t) + r2*C(k-r2, t-1) - 2*(w-2) + r2
    return (g1 + g2) // 2

results = {}

# H1
bad = []
for q in range(4, 13):
    for w in range(3, 41):
        for d in range(1, w+1):
            if b_value(champ(w, q, d), q) != Phi(w, q, d):
                bad.append((w, q, d))
gate("H1_perd_champion_identity", not bad, f"q=4..12,w=3..40,d=1..w, mismatches={bad[:5]}")

# H2
bad = []
for q in range(4, 11):
    for w in range(3, 9):
        byd = {}
        for p in profiles(w, q):
            byd.setdefault(sum(1 for r in p if r <= q-2), []).append(p)
        for d, ps in byd.items():
            vals = {p: b_value(p, q) for p in ps}
            mx = max(vals.values())
            arg = [p for p in ps if vals[p] == mx]
            if mx != Phi(w, q, d) or arg != [champ(w, q, d)]:
                bad.append((w, q, d, mx, arg[:2]))
gate("H2_perd_tightness_unique", not bad, f"42 races (w=3..8, q=4..10) x all d: max==Phi(d), argmax unique==(q-2)^d; bad={bad[:3]}")

# H3
bad = []
for q in range(4, 13):
    for w in range(3, 41):
        for r2 in range(0, q-1):
            for r1 in range(0, r2+1):
                b = b_def2(r1, r2, w, q)
                if r1+1 <= r2 and b_def2(r1+1, r2, w, q) <= b: bad.append(("r1", w, q, r1, r2))
                if r2+1 <= q-2 and b_def2(r1, r2+1, w, q) <= b: bad.append(("r2", w, q, r1, r2))
gate("H3_d2_monotone", not bad, f"strict in both coords, q=4..12,w=3..40; bad={bad[:3]}")

# H4
bad = []
for q in range(4, 11):
    for w in range(3, 9):
        d2p = sorted(((b_value(p, q), p) for p in profiles(w, q)
                      if sum(1 for r in p if r <= q-2) >= 2), reverse=True)
        second = d2p[1][1]
        exp = tuple(sorted([q-3, q-2] + [q-1]*(w-2)))
        if second != exp:
            bad.append((w, q, second, exp))
gate("H4_runnerup_enum", not bad, f"42 races: 2nd d>=2 == (q-3,q-2,(q-1)^{{w-2}}); bad={bad[:3]}")
bad = []
for q in range(4, 13):
    for w in range(3, 41):
        t = q-1; N = (q-1)*(w-1)
        cf = Phi(w, q, 3) + (C(N-2, t-1) + (q-3)*C(N-2, t-2) - 5)//2
        if b_def2(q-3, q-2, w, q) != cf or cf <= Phi(w, q, 3):
            bad.append((w, q))
gate("H4_runnerup_closed_form", not bad, f"B(q-3,q-2)==Phi(3)+floor((C(N-2,t-1)+(q-3)C(N-2,t-2)-5)/2)>Phi(3), q=4..12,w=3..40; bad={bad[:5]}")

# H5
bad = []
thirds = {}
for q in range(4, 11):
    for w in range(3, 9):
        d2p = sorted(((b_value(p, q), p) for p in profiles(w, q)
                      if sum(1 for r in p if r <= q-2) >= 2), reverse=True)
        third = d2p[2][1]
        b_q4q2 = b_def2(q-4, q-2, w, q) if q >= 4 else None
        cand_a = tuple(sorted([q-4, q-2] + [q-1]*(w-2)))
        cand_b = champ(w, q, 3)
        expected = cand_a if (q >= 4 and b_q4q2 > Phi(w, q, 3)) else cand_b
        if third != expected:
            bad.append((w, q, third, expected))
        thirds[f"w{w}_q{q}"] = "q-4,q-2" if third == cand_a else "d3champ"
gate("H5_third_criterion", not bad, f"42 races: 3rd == (q-4,q-2) iff B(q-4,q-2)>Phi(3) else d3champ; bad={bad[:3]}")
results["third_place"] = thirds

# H6
bad = []
for w in range(3, 9):
    ranked = sorted(((b_value(p, 4), p) for p in profiles(w, 4)), reverse=True)
    exp = [tuple(sorted([2]+[3]*(w-1))), tuple(sorted([1]+[3]*(w-1))),
           tuple(sorted([2,2]+[3]*(w-2))), tuple(sorted([0]+[3]*(w-1))),
           tuple(sorted([1,2]+[3]*(w-2))), tuple(sorted([2,2,2]+[3]*(w-3)))]
    got = [x[1] for x in ranked[:6]]
    if got != exp: bad.append((w, got, exp))
gate("H6_q4_top6_enum", not bad, "w=3..8 finite enumeration")
bad = []
for w in range(3, 41):
    N = 3*(w-1)
    if B1(0, w, 4) - Phi(w, 4, 3) != 2*C(N-2,2) + 2*(N-2) - 6: bad.append(("identity", w))
    if 2*C(N-2,2) + 2*(N-2) - 6 <= 0: bad.append(("positivity", w))
    if (C(N-2,2) + (N-2) - 5)//2 <= 0: bad.append(("bracket", w))
    if b_def2(1, 2, w, 4) <= Phi(w, 4, 3): bad.append(("B12", w))
    if b_def2(0, 2, w, 4) >= Phi(w, 4, 3): bad.append(("B02", w))
    if b_def2(1, 1, w, 4) >= Phi(w, 4, 3): bad.append(("B11", w))
gate("H6_q4_inequalities", not bad, f"w=3..40 closed forms: B_1(0)-Phi(3)==2C(N-2,2)+2(N-2)-6>0, B(1,2)>Phi(3), Phi(3)>B(0,2),B(1,1); bad={bad[:5]}")

# H7
p = (1, 2, 3)
pre = caps_closed(p, 4) + 3
ok = (pre == 49) and (pre % 2 == 1) and (b_value(p, 4) == 24)
gate("H7_floor_convention", ok, "q=4,w=3,(1,2,3): (CAPS+3)=49 odd -> B=24 (floor); B NOT always integral pre-floor; K8051/K8050 identities unaffected (champion/ladder sums even)")

results["gates"] = {n: ("PASS" if n not in FAILS else "FAIL") for n in
  ["H1_perd_champion_identity","H2_perd_tightness_unique","H3_d2_monotone","H4_runnerup_enum",
   "H4_runnerup_closed_form","H5_third_criterion","H6_q4_top6_enum","H6_q4_inequalities","H7_floor_convention"]}
results["all_pass"] = len(FAILS) == 0
with open(sys.argv[1] if len(sys.argv) > 1 else "output/perd_tightness_verification.json", "w") as f:
    json.dump(results, f, indent=1, ensure_ascii=False)
print()
print("ALL GATES PASS" if not FAILS else f"FAILURES: {FAILS}")
sys.exit(0 if not FAILS else 1)
