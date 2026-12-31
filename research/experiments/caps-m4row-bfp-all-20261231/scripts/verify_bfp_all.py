#!/usr/bin/env python3
"""CAPS m=4 row - Theorem BFP-ALL (C4) verifier (2300z fast lane, provisional K8362).

Theorem BFP-ALL: for all integers v >= 2, a >= 6, with M = floor((a-1)/(v+1)):
NumL_a(M+1, v) > 0.  This closes conjecture C4 (K8361) by extending K8331's
Theorem BFP (M >= 4) down to M in [0,3]:

  M = 3: tau = 4, covered by Theorem SEED-T (a <= 4v+4 => Num(4,v) > 0).
  M = 2: tau = 3, 5-term identity + offset-domination lemma for tau = 3
         (explicit sorted-multiset domination, all a).
  M = 1: tau = 2, closed-form reductions:
         subcase A (r = v): Num = P*(4Q3' + 4Q2') > 0.
         subcase B (r = v-1, a = 2v+1): reduces to (2v-2)^2 > v+1.
         subcase C (r <= v-2, c = v-r in [2, min(v, 2v-4)]):
             reduces to 2*(2v-2)^2 > c^2 + (2v+1)*c.
  M = 0: tau = 1 (t2 = t6 = 0), closed forms:
         subcase B (r = v, a = v+1): Num = 3*(v-3)!*v(v-1)(v-2)(v-4).
         subcase C (r in [5, v-1]):  Num = 3*(v!/(v-r-1)!)*(r-4)/(v-r).

Gates (fail-closed, exact integers, stdlib only, deterministic):
  G1  5-term identity at tau for M in [0,3] (constructor vs independent
      factorial/product forms)
  G2  M=0 closed forms (exact equality + positivity)
  G3  M=1 subcase A closed form
  G4  M=1 subcase B: exact difference factorization + quadratic positivity
      certificate + end-to-end
  G5  M=1 subcase C: exact difference factorization + worst-case quadratic
      positivity certificate + end-to-end
  G6  M in {2,3}: offset-domination multisets (explicit sorted structure,
      all a) + P*Q3' > t5 / P*Q2' > U6' in nonzero subcases + end-to-end
  G7  end-to-end NumL_a(M+1,v) > 0 for all a in [6,120], v in [2,60] (all M)
  G8  anti-diagonal constancy t+k = M+1 for M in [0,3] (extends K8358 G3)
  G9  engine regression (K8331/K8327 published values + SEED-T identity)
"""
import json, math, sys, time

def prod(rng):
    r = 1
    for x in rng:
        r *= x
    return r

def NumL(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prod(N - j for j in range(4, a)) * prod(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prod(N - j for j in range(4, a)) * prod(tv - i for i in range(0, 3))
    t3 = tv * prod(N - j for j in range(1, a))
    t4 = (t - a) * t * prod(N - j for j in range(1, a))
    t5 = prod(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prod(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def M_of(a, v): return (a - 1) // (v + 1)
def r_of(a, v): return (a - 1) % (v + 1)

def F_seed(a, v):
    return (768*(a-5)*v**3 - 192*(a*a-10*a+27)*v**2 + 32*(a**3-12*a*a+50*a-72)*v
            - 2*(a**4-16*a**3+89*a*a-218*a+216))

CHECKS = [0]
FAILS = []
def check(gate, cond, label):
    CHECKS[0] += 1
    if not cond:
        FAILS.append((gate, label))
    return cond

def gate(name):
    def deco(fn):
        def wrapped(res):
            t0 = time.time()
            out = fn(res)
            res["gates"][name] = {"pass": not any(f[0] == name for f in FAILS),
                                  "checks": out, "seconds": round(time.time() - t0, 1)}
            return res
        return wrapped
    return deco

def fact(n): return math.factorial(n)

# ---------------- G1: 5-term identity at tau, M in [0,3] ----------------
@gate("G1_5term_identity")
def g1(res):
    n = 0
    for a in range(6, 81):
        for v in range(2, 41):
            M = M_of(a, v)
            if M > 3: continue
            tau = M + 1; r = r_of(a, v)
            # independent product forms
            P = prod(tau*(v+1) - j for j in range(4, a))
            Q3 = prod(tau*v - i for i in range(0, 4))
            Q2 = prod(tau*v - i for i in range(0, 3))
            R3 = prod(tau*(v+1) - j for j in range(1, 4))
            t5 = prod(tau*v - i for i in range(0, a))
            t6 = (tau - 1) * tau * prod(tau*v - i for i in range(0, a - 1))
            rhs = P*(4*Q3 + 2*(tau-1)*tau*Q2 + tau*R3*((M-2)*v + r)) - 2*t5 - t6
            check("G1_5term_identity", NumL(a, tau, v) == rhs, "5term %d,%d" % (a, v)); n += 1
            # factorial closed forms for P (M in {0,1})
            if M == 1:
                c = v - r
                check("G1_5term_identity", P == fact(2*v-2)//fact(c), "Pfact M1 %d,%d" % (a, v)); n += 1
                if r <= v - 2:
                    check("G1_5term_identity", t5 == (c-1)*prod(tau*v - i for i in range(0, a-1)), "t5cf %d,%d" % (a, v)); n += 1
            if M == 0:
                check("G1_5term_identity", P == fact(v-3)//fact(v-r), "Pfact M0 %d,%d" % (a, v)); n += 1
    return n

# ---------------- G2: M=0 closed forms ----------------
@gate("G2_m0_closed_forms")
def g2(res):
    n = 0
    for v in range(5, 61):
        # subcase B: r = v, a = v+1
        a = v + 1
        closed = 3 * fact(v-3) * v*(v-1)*(v-2)*(v-4)
        check("G2_m0_closed_forms", NumL(a, 1, v) == closed, "m0B %d" % v)
        check("G2_m0_closed_forms", closed > 0, "m0Bpos %d" % v); n += 2
        # subcase C: r in [5, v-1]
        for r in range(5, v):
            a = r + 1
            G = fact(v) // fact(v - r - 1)
            num3 = 3 * G * (r - 4)
            check("G2_m0_closed_forms", num3 % (v - r) == 0, "m0Cdiv %d,%d" % (v, r))
            closed = num3 // (v - r)
            check("G2_m0_closed_forms", NumL(a, 1, v) == closed, "m0C %d,%d" % (v, r))
            check("G2_m0_closed_forms", closed > 0, "m0Cpos %d,%d" % (v, r)); n += 3
    return n

# ---------------- G3: M=1 subcase A ----------------
@gate("G3_m1_subcaseA")
def g3(res):
    n = 0
    for v in range(2, 61):
        a = 2*v + 2  # r = v
        M = M_of(a, v)
        check("G3_m1_subcaseA", M == 1 and r_of(a, v) == v, "domA %d" % v)
        P = fact(2*v - 2)
        Q3 = prod(2*v - i for i in range(0, 4))
        Q2 = prod(2*v - i for i in range(0, 3))
        closed = P * (4*Q3 + 4*Q2)
        check("G3_m1_subcaseA", NumL(a, 2, v) == closed, "mA %d" % v)
        check("G3_m1_subcaseA", closed > 0, "mApos %d" % v); n += 3
    return n

# ---------------- G4: M=1 subcase B ----------------
@gate("G4_m1_subcaseB")
def g4(res):
    n = 0
    for v in range(3, 201):
        a = 2*v + 1  # r = v-1
        check("G4_m1_subcaseB", M_of(a, v) == 1 and r_of(a, v) == v - 1, "domB %d" % v); n += 1
        P = fact(2*v - 2)
        Q3 = prod(2*v - i for i in range(0, 4))
        Q2 = prod(2*v - i for i in range(0, 3))
        R3 = prod(2*v + 2 - j for j in range(1, 4))
        t6 = 2 * fact(2*v)
        lhs = P * (4*Q3 + 4*Q2 - 2*R3)
        # exact difference factorization:
        # lhs - t6 = (2v-2)! * 2v(2v-1) * (4(2v-2)^2 - 2(2v+1) - 2)
        diff_fact = fact(2*v-2) * 2*v*(2*v-1) * (4*(2*v-2)**2 - 2*(2*v+1) - 2)
        check("G4_m1_subcaseB", lhs - t6 == diff_fact, "Bfact %d" % v); n += 1
        # quadratic certificate: 4v^2 - 9v + 3 > 0 (equiv. (2v-2)^2 > v+1)
        check("G4_m1_subcaseB", 4*(2*v-2)**2 - 2*(2*v+1) - 2 == 4*(4*v*v - 9*v + 3), "Bquad %d" % v); n += 1
        check("G4_m1_subcaseB", 4*v*v - 9*v + 3 > 0, "Bpos %d" % v); n += 1
        if v <= 120:
            check("G4_m1_subcaseB", NumL(a, 2, v) == lhs - t6 and NumL(a, 2, v) > 0, "Bend %d" % v); n += 1
    # monotonicity certificate: 4v^2-9v+3 increasing for v >= 2 (8v-9>0), value at 3 = 12
    check("G4_m1_subcaseB", 4*9 - 27 + 3 == 12 and 8*3 - 9 > 0, "Bmono"); n += 1
    return n

# ---------------- G5: M=1 subcase C ----------------
@gate("G5_m1_subcaseC")
def g5(res):
    n = 0
    for v in range(3, 81):
        for c in range(2, min(v, 2*v - 4) + 1):
            r = v - c; a = 2*v - c + 2
            check("G5_m1_subcaseC", M_of(a, v) == 1 and r_of(a, v) == r, "domC %d,%d" % (v, c)); n += 1
            P = fact(2*v-2) // fact(c)
            Q3 = prod(2*v - i for i in range(0, 4))
            Q2 = prod(2*v - i for i in range(0, 3))
            R3 = prod(2*v + 2 - j for j in range(1, 4))
            U6 = fact(2*v) // fact(c - 1)
            lhs = P * (4*Q3 + 4*Q2 - 2*R3*c)
            rhs = 2 * c * U6
            # exact difference factorization:
            # lhs - rhs = [2v(2v-1)(2v-2)!/c!] * 2 * (2(2v-2)^2 - c^2 - (2v+1)c)
            Delta = 2*(2*v-2)**2 - c*c - (2*v+1)*c
            base = 2*v*(2*v-1)*fact(2*v-2)
            check("G5_m1_subcaseC", base % fact(c) == 0, "Cdiv %d,%d" % (v, c)); n += 1
            diff_fact = (base // fact(c)) * 2 * Delta
            check("G5_m1_subcaseC", lhs - rhs == diff_fact, "Cfact %d,%d" % (v, c)); n += 1
            check("G5_m1_subcaseC", Delta > 0, "Cpos %d,%d" % (v, c)); n += 1
            if a <= 130:
                check("G5_m1_subcaseC", NumL(a, 2, v) == lhs - 2*(c-1)*U6 - 2*U6 and NumL(a, 2, v) > 0,
                      "Cend %d,%d" % (v, c)); n += 1
        # worst-case quadratic: for v >= 4, c <= v so
        # Delta >= 2(2v-2)^2 - v^2 - (2v+1)v = 5v^2 - 17v + 8
        if v >= 4:
            check("G5_m1_subcaseC", 2*(2*v-2)**2 - v*v - (2*v+1)*v == 5*v*v - 17*v + 8, "Cwc %d" % v); n += 1
            check("G5_m1_subcaseC", 5*v*v - 17*v + 8 > 0, "Cwcpos %d" % v); n += 1
    # monotonicity: 5v^2-17v+8 increasing for v >= 2 (10v-17>0), value at 4 = 20
    check("G5_m1_subcaseC", 5*16 - 68 + 8 == 20 and 10*4 - 17 > 0, "Cmono"); n += 1
    return n

# ---------------- G6: M in {2,3} offset domination + end-to-end ----------------
def dominates(A, B):
    """sorted-descending position-wise domination, equal sizes, at least one strict."""
    if len(A) != len(B): return False
    strict = False
    for x, y in zip(A, B):
        if x < y: return False
        if x > y: strict = True
    return strict

@gate("G6_m23_domination")
def g6(res):
    n = 0
    for tau in (3, 4):
        for a in range(6, 401):
            DP3 = sorted([tau - j for j in range(4, a)] + [0, -1, -2, -3], reverse=True)
            DU5 = sorted([-(i) for i in range(0, a)], reverse=True)
            DP2 = sorted([tau - j for j in range(4, a)] + [0, -1, -2], reverse=True)
            DU6 = sorted([-(i) for i in range(0, a - 1)], reverse=True)
            check("G6_m23_domination", dominates(DP3, DU5), "domP3 %d,%d" % (tau, a))
            check("G6_m23_domination", dominates(DP2, DU6), "domP2 %d,%d" % (tau, a)); n += 2
    # end-to-end for M in {2,3}: constructor positivity + component inequalities
    for a in range(6, 81):
        for v in range(2, 41):
            M = M_of(a, v)
            if M not in (2, 3): continue
            tau = M + 1; r = r_of(a, v)
            val = NumL(a, tau, v)
            check("G6_m23_domination", val > 0, "e23 %d,%d" % (a, v)); n += 1
            # component positivity + vanishing classification
            P = prod(tau*(v+1) - j for j in range(4, a))
            Q3 = prod(tau*v - i for i in range(0, 4))
            Q2 = prod(tau*v - i for i in range(0, 3))
            R3 = prod(tau*(v+1) - j for j in range(1, 4))
            t5 = prod(tau*v - i for i in range(0, a))
            U6p = prod(tau*v - i for i in range(0, a - 1))
            t6 = (tau - 1) * tau * U6p
            check("G6_m23_domination", P > 0 and Q3 > 0 and Q2 > 0 and R3 > 0, "comp %d,%d" % (a, v)); n += 1
            check("G6_m23_domination", (t5 == 0) == (v <= M + r), "t5cls %d,%d" % (a, v))
            check("G6_m23_domination", (t6 == 0) == (v <= M + r - 1), "t6cls %d,%d" % (a, v)); n += 2
            check("G6_m23_domination", (M - 2)*v + r >= 0, "third %d,%d" % (a, v)); n += 1
            if t5 != 0:
                check("G6_m23_domination", P * Q3 > t5, "offQ3 %d,%d" % (a, v)); n += 1
            if t6 != 0:
                check("G6_m23_domination", P * Q2 > U6p, "offQ2 %d,%d" % (a, v)); n += 1
    return n

# ---------------- G7: end-to-end all M ----------------
@gate("G7_end_to_end_all_M")
def g7(res):
    n = 0
    for a in range(6, 121):
        for v in range(2, 61):
            M = M_of(a, v)
            val = NumL(a, M + 1, v)
            check("G7_end_to_end_all_M", val > 0, "pos %d,%d" % (a, v)); n += 1
    # M=3 double coverage via SEED-T: Num(4,v)>0 iff a<=4v+4
    for v in range(2, 61):
        for a in range(3*v + 4, 4*v + 5):
            check("G7_end_to_end_all_M", NumL(a, 4, v) > 0, "seedcover %d,%d" % (a, v)); n += 1
            check("G7_end_to_end_all_M", NumL(a, 4, v) == prod(4*v+4-j for j in range(4, a)) * F_seed(a, v),
                  "seedid %d,%d" % (a, v)); n += 1
    return n

# ---------------- G8: anti-diagonal constancy for M in [0,3] ----------------
@gate("G8_antidiag_constancy")
def g8(res):
    n = 0
    for a in range(6, 51):
        for v in range(2, 26):
            M = M_of(a, v)
            if M > 3: continue
            vals = [NumL(a, t, v) for t in range(0, M + 2)]
            # difference table: D[k][t] = Delta^k Num(t)
            D = [vals[:]]
            for k in range(1, M + 2):
                D.append([D[k-1][i+1] - D[k-1][i] for i in range(len(D[k-1]) - 1)])
            bnd = NumL(a, M + 1, v)
            check("G8_antidiag_constancy", bnd > 0, "bnd %d,%d" % (a, v)); n += 1
            for t in range(0, M + 2):
                k = M + 1 - t
                check("G8_antidiag_constancy", D[k][t] == bnd, "diag %d,%d,%d" % (a, v, t)); n += 1
    return n

# ---------------- G9: engine regression ----------------
@gate("G9_engine_regression")
def g9(res):
    n = 0
    check("G9_engine_regression", NumL(29, 4, 7) == 184150121038718278032024403968000000, "K8327 d0(4,7)@29"); n += 1
    for a in range(6, 41):
        for v in range(2, 21):
            check("G9_engine_regression", NumL(a, 4, v) == prod(4*v+4-j for j in range(4, a)) * F_seed(a, v),
                  "seed %d,%d" % (a, v)); n += 1
    # K8331 BFP spot (M>=4): boundary positive
    for a in range(6, 61):
        for v in range(2, 26):
            M = M_of(a, v)
            if M >= 4:
                check("G9_engine_regression", NumL(a, M + 1, v) > 0, "bfp %d,%d" % (a, v)); n += 1
    return n

def main():
    res = {"theorem": "BFP-ALL (C4): NumL_a(M+1,v) > 0 for all v>=2, a>=6, M=floor((a-1)/(v+1))",
           "gates": {}}
    t0 = time.time()
    g1(res); g2(res); g3(res); g4(res); g5(res); g6(res); g7(res); g8(res); g9(res)
    res["total_checks"] = CHECKS[0]
    res["total_failures"] = len(FAILS)
    res["seconds"] = round(time.time() - t0, 1)
    res["all_pass"] = len(FAILS) == 0
    if FAILS:
        res["failures"] = [{"gate": g, "label": l} for g, l in FAILS[:50]]
    print(json.dumps({"summary": {k: res[k] for k in
                                   ("total_checks", "total_failures", "seconds", "all_pass")},
                      "gates": res["gates"]}, indent=1))
    with open(__file__.replace("scripts/verify_bfp_all.py", "output/bfp_all_verification.json"), "w") as f:
        json.dump(res, f, indent=1)
    return 0 if not FAILS else 1

if __name__ == "__main__":
    sys.exit(main())
