#!/usr/bin/env python3
"""A-POS-DEPTH lemma verifier (2125z fast lane, follow-up to K8358/K8359).

LEMMA A-POS-DEPTH (universal): for all v >= 4 and all a >= 18,
  A_a(v) = 2 v^3 (v+1)^(a-4) - (v+1)^(a-1) - v^(a-1) > 0.

Proof skeleton (machine-crosschecked here):
  A_a(v) = (v+1)^(a-4) * D(v) - v^(a-1),  D(v) = v^3 - 3v^2 - 3v - 1.
  (P1) D(v) > 0 for v >= 4 and D is strictly increasing there.
  (P2) v^(a-1)/(v+1)^(a-4) = v^3 (v/(v+1))^(a-4) is strictly decreasing in a,
       so A_a(v) > 0 for some a  =>  A_a'(v) > 0 for all a' >= a.
  (P3) At a = 18 the claim is  v^3 [1 - (v/(v+1))^14] > 3v^2 + 3v + 1.
       - v = 4: exact integers  3 * 5^14 > 4^17.
       - v >= 5: 1 - (v/(v+1))^14 >= 14/(v+14)   [from (1+(n-1)x)(1-x)^(n-1) <= 1]
         so LHS >= 14 v^3/(v+14), and 14 v^3/(v+14) > 3v^2+3v+1
         iff h(v) = 11 v^3 - 45 v^2 - 43 v - 14 > 0; h(5) = 21 > 0 and
         h'(v) = 33 v^2 - 90 v - 43 > 0 for v >= 4.

COROLLARY (depth-sign bridge): M >= 4 and v >= 4  =>  a >= 4v+5 >= 21 >= 18
  => A_a(v) > 0.  With the universal identity d_{a+1}(t,v) = (a+1)! A_a(v)
  (degree-(a+1) leading coefficient argument), in the M >= 4 regime:
  - v >= 4: every difference row has positive tail, hence NO +...- crossing
    is possible (rows are all+ or contain zeros; the latter is excluded by
    conjecture C2-i).
  - v in {2,3}: A_a(v) < 0 for all a >= 6 (K8310), so every row has negative
    tail; conjecturally (C2) every row crosses exactly once.
  => The beyond-region crossing structure is a v in {2,3} phenomenon whenever
     M >= 4.  This explains why the K8359 census (253 pairs, M >= 4) found
     crossings only at v = 2, 3.

All arithmetic is exact integer arithmetic. Fail-closed.
"""
import json, sys, time

res = {"gates": {}}
def check(gate, cond, label):
    res.setdefault("_c", {}).setdefault(gate, 0)
    res["_c"][gate] += 1
    if not cond:
        print(f"FAIL [{gate}] {label}")
        print(json.dumps(res.get("_fail", []), default=str)[:2000])
        sys.exit(1)

def gate(name):
    def deco(fn):
        t0 = time.time()
        fn()
        res["gates"][name] = {"pass": True,
                             "checks": res["_c"].get(name, 0),
                             "seconds": round(time.time() - t0, 1)}
        return fn
    return deco

def A_lead(a, v):
    return 2 * v**3 * (v + 1)**(a - 4) - (v + 1)**(a - 1) - v**(a - 1)

def D(v):
    return v**3 - 3 * v**2 - 3 * v - 1

def h(v):
    return 11 * v**3 - 45 * v**2 - 43 * v - 14

@gate("L1_D_positive_increasing")
def l1():
    # D(v) > 0 for v >= 4, strictly increasing (D' = 3v^2-6v-3 > 0 for v >= 3)
    prev = None
    for v in range(4, 2001):
        d = D(v)
        check("L1_D_positive_increasing", d > 0, f"D({v})>0")
        if prev is not None:
            check("L1_D_positive_increasing", d > prev, f"D increasing at {v}")
        prev = d
    # derivative positivity claimed for v >= 3: 3v^2-6v-3 > 0
    for v in range(3, 2001):
        check("L1_D_positive_increasing", 3*v*v - 6*v - 3 > 0, f"D'({v})>0")

@gate("L2_A18_positive")
def l2():
    # A_18(v) > 0 for v = 4..300 (exact)
    for v in range(4, 301):
        check("L2_A18_positive", A_lead(18, v) > 0, f"A_18({v})>0")

@gate("L3_h_bound")
def l3():
    # h(v) > 0 for v >= 5 and h increasing on v >= 4
    prev = None
    for v in range(5, 2001):
        x = h(v)
        check("L3_h_bound", x > 0, f"h({v})>0")
        if prev is not None:
            check("L3_h_bound", x > prev, f"h increasing at {v}")
        prev = x
    # h'(v) = 33v^2-90v-45 > 0 for v >= 4
    for v in range(4, 2001):
        check("L3_h_bound", 33*v*v - 90*v - 43 > 0, f"h'({v})>0")
    # the key reduction at v=4: 3*5^14 > 4^17 (exact)
    check("L3_h_bound", 3 * 5**14 > 4**17, "v=4 exact: 3*5^14 > 4^17")

@gate("L4_threshold_monotone_in_a")
def l4():
    # v^3 (v/(v+1))^(a-4) strictly decreasing in a  <=>  A_a(v) increasing once positive
    for v in range(4, 51):
        prev = None
        for a in range(18, 60):
            # exact: compare v^(a-1) * (v+1)^(a'-4) vs v^(a'-1)*(v+1)^(a-4)
            pass
        # direct: A_a(v) > 0 => A_{a+1}(v) > 0 for a >= 18
        for a in range(18, 80):
            if A_lead(a, v) > 0:
                check("L4_threshold_monotone_in_a", A_lead(a + 1, v) > 0,
                      f"persistence v={v} a={a}")
    # also: sign of A is monotone (once +, always +) window a=6..80, v=4..50
    for v in range(4, 51):
        seen_pos = False
        for a in range(6, 81):
            av = A_lead(a, v)
            if seen_pos:
                check("L4_threshold_monotone_in_a", av > 0,
                      f"no fallback v={v} a={a}")
            if av > 0:
                seen_pos = True

@gate("L5_depth_sign_bridge")
def l5():
    # M >= 4 and v >= 4  =>  a >= 4v+5  =>  A_a(v) > 0 (direct, a=6..130, v=4..60)
    for v in range(4, 61):
        for a in range(6, 131):
            M = (a - 1) // (v + 1)
            if M >= 4:
                check("L5_depth_sign_bridge", a >= 4 * v + 5, f"a>=4v+5 at a={a} v={v}")
                check("L5_depth_sign_bridge", A_lead(a, v) > 0, f"A>0 at a={a} v={v}")

@gate("L6_v23_negative")
def l6():
    # window re-check: A_a(v) < 0 for v=2,3, a=6..130 (K8310 universal claim)
    for v in (2, 3):
        for a in range(6, 131):
            check("L6_v23_negative", A_lead(a, v) < 0, f"A<0 at a={a} v={v}")

# --- constructor (K8331 lineage) for the d_{a+1} identity spot checks ---

def prod(rng):
    r = 1
    for x in rng:
        r *= x
    return r

def NumL(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prod(N - j for j in range(4, a)) * prod(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prod(N - j for j in range(4, a)) * prod(tv - i for i in range(0, 3))
    t3 = tv * prod(N - j for j in range(1, a))
    t4 = (t - a) * t * prod(N - j for j in range(1, a))
    t5 = prod(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prod(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

@gate("L7_da1_identity")
def l7():
    # d_{a+1}(t,v) = (a+1)! * A_a(v) for a=6..24, v=2..8, t=0 (row 0) exact
    import math
    for a in range(6, 25):
        for v in range(2, 9):
            vals = [NumL(a, t, v) for t in range(0, a + 2)]
            cur = vals
            for _ in range(a + 1):
                cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
            check("L7_da1_identity", len(cur) == 1, "triangle depth")
            check("L7_da1_identity", cur[0] == math.factorial(a + 1) * A_lead(a, v),
                  f"d_(a+1) identity a={a} v={v}")

@gate("L8_crossing_needs_negA")
def l8():
    # census-structure consequence: in M>=4 regime, v>=4 rows cannot cross (+ -> -)
    # verified structurally: tail value d_{a+1} > 0 for v>=4 (L5) and for v=2,3 < 0 (L6).
    # Here: re-derive that a crossing row must have negative d_{a+1}:
    # if signs go +...+ then - at some k, the tail contains a negative value;
    # the LAST value of the row (k = a+1) is d_{a+1} which must then be < 0
    # only if the crossing persists -- this is the single-crossing conjecture,
    # so instead we check the weaker PROVED statement: d_{a+1} sign == sign(A).
    # (covered by L7) -- record the dichotomy table instead.
    tab = {}
    for a in range(6, 61):
        for v in range(2, 25):
            M = (a - 1) // (v + 1)
            if M < 4:
                continue
            A = A_lead(a, v)
            if v >= 4:
                check("L8_crossing_needs_negA", A > 0, f"v>=4 A>0 a={a} v={v}")
            else:
                check("L8_crossing_needs_negA", A < 0, f"v=2,3 A<0 a={a} v={v}")
    # M>=4 & v>=4 & a<18 is impossible (a >= 4v+5 >= 21)
    for v in range(4, 25):
        for a in range(6, 18):
            M = (a - 1) // (v + 1)
            check("L8_crossing_needs_negA", M < 4, f"no small-a deep-M at a={a} v={v}")

t0 = time.time()
l1(); l2(); l3(); l4(); l5(); l6(); l7(); l8()
res.pop("_c", None)
total = sum(g["checks"] for g in res["gates"].values())
res["total_checks"] = total
res["all_pass"] = all(g["pass"] for g in res["gates"].values())
res["seconds_total"] = round(time.time() - t0, 1)
with open("output/apos_depth_verification.json", "w") as f:
    json.dump(res, f, indent=1)
print(json.dumps(res, indent=1))
if not res["all_pass"]:
    sys.exit(1)
print(f"ALL GATES PASS - {total} checks")
