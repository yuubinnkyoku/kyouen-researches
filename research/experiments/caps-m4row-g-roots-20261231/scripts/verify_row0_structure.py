#!/usr/bin/env python3
"""CAPS m=4 row - g = Num/t^{(M+1)} structure verifier (2300z fast lane, K8364).

Exact gates (fail-closed, stdlib only, Fractions/integers, no floats,
deterministic; grid v in [2,10] x a in [6,60], all M including M <= 3):

  S1  exact polynomial division t^{(M+1)} | NumL_a(t,v) (independent
      re-derivation of the divisibility content of EXT-ZROW, K8358) +
      quotient re-evaluation q * t^{(M+1)} == Num at 3 sample points.
  S2  row-0 sign sequence (k = M+1..a+1): exactly 0 or 1 variations, and
      var == 1 iff A_a(v) < 0, var == 0 iff A_a(v) > 0, A != 0 on the grid
      (tail-sign identity d_{a+1}(0) = (a+1)! * A_a(v), K8310).
  S3  integer signs of g on [M+1, a+2]: first sign + (BFP-ALL, K8362),
      at most one sign change, and any change is + -> -.
  S4  tail identity d_{a+1}(0,v) == (a+1)! * A_a(v) (independent path).

The root-system observations (real-rootedness failure from (16,2), complex
pair nucleation chains, skeleton tracking, exit root growth) are NOT
verified here: they are observational grade (mpmath), see analyze_roots.py
and output/root_census.json.
"""
import json, sys, time
from fractions import Fraction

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

def A_of(a, v):
    return 2 * v**3 * (v + 1)**(a - 4) - (v + 1)**(a - 1) - v**(a - 1)

def sgn(x): return (x > 0) - (x < 0)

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

def Num_coeffs(a, v):
    deg = a + 1
    vals = [NumL(a, t, v) for t in range(0, deg + 1)]
    dd = [Fraction(x) for x in vals]
    for k in range(1, deg + 1):
        for i in range(deg, k - 1, -1):
            dd[i] = (dd[i] - dd[i - 1]) / Fraction(k)
    poly = [Fraction(0)] * (deg + 1)
    for k in range(0, deg + 1):
        if dd[k] != 0:
            cur = [Fraction(1)]
            for j in range(k):
                new = [Fraction(0)] * (len(cur) + 1)
                for idx, c in enumerate(cur):
                    new[idx] += c * (-j)
                    new[idx + 1] += c
                cur = new
            for idx, c in enumerate(cur):
                poly[idx] += dd[k] * c
    return poly[::-1]

def poly_div_exact(num_coeffs, div_coeffs):
    num = list(map(Fraction, num_coeffs))
    dv = list(map(Fraction, div_coeffs))
    q = [Fraction(0)] * (len(num) - len(dv) + 1)
    for i in range(len(q)):
        coef = num[i]
        if coef != 0:
            q[i] = coef
            for j in range(1, len(dv)):
                num[i + j] -= coef * dv[j]
    bad = [x for x in num[len(q):] if x != 0]
    return q, bad

def falling_desc(m):
    cur = [1]
    for j in range(m):
        new = [0] * (len(cur) + 1)
        for idx, c in enumerate(cur):
            new[idx] += c * (-j)
            new[idx + 1] += c
        cur = new
    return cur[::-1]

def eval_desc(coeffs, x):
    r = 0
    for c in coeffs:
        r = r * x + c
    return r

def ffall(t, m):
    r = 1
    for i in range(m):
        r *= (t - i)
    return r

# ---------------- S1: exact division + quotient re-evaluation ----------------
@gate("S1_exact_division")
def s1(res):
    n = 0
    for v in range(2, 11):
        for a in range(6, 61):
            M = M_of(a, v)
            q, bad = poly_div_exact(Num_coeffs(a, v), falling_desc(M + 1))
            check("S1_exact_division", not bad, "remainder zero a=%d v=%d" % (a, v)); n += 1
            for t in (M + 2, a, a + 2):
                lhs = eval_desc(q, t) * ffall(t, M + 1)
                check("S1_exact_division", lhs == NumL(a, t, v),
                      "re-eval a=%d v=%d t=%d" % (a, v, t)); n += 1
    return n

# ---------------- S2: row-0 variations vs sign(A) ----------------
@gate("S2_row0_var_vs_A")
def s2(res):
    n = 0
    for v in range(2, 11):
        for a in range(6, 61):
            M = M_of(a, v)
            vals = [NumL(a, t, v) for t in range(0, a + 3)]
            D = [vals]
            for k in range(1, a + 2):
                prev = D[-1]
                D.append([prev[i + 1] - prev[i] for i in range(len(prev) - 1)])
            signs = [sgn(D[k][0]) for k in range(M + 1, a + 2)]
            check("S2_row0_var_vs_A", all(s != 0 for s in signs), "nonzero a=%d v=%d" % (a, v)); n += 1
            var = sum(1 for i in range(len(signs) - 1) if signs[i] != signs[i + 1])
            A = A_of(a, v)
            check("S2_row0_var_vs_A", A != 0, "A nonzero a=%d v=%d" % (a, v)); n += 1
            check("S2_row0_var_vs_A", var in (0, 1), "var<=1 a=%d v=%d var=%d" % (a, v, var)); n += 1
            expect = 1 if A < 0 else 0
            check("S2_row0_var_vs_A", var == expect,
                  "var==[A<0] a=%d v=%d var=%d A sign=%d" % (a, v, var, sgn(A))); n += 1
    return n

# ---------------- S3: integer signs of g on the table range ----------------
@gate("S3_g_integer_signs")
def s3(res):
    n = 0
    for v in range(2, 11):
        for a in range(6, 61):
            M = M_of(a, v)
            gs = [sgn(Fraction(NumL(a, t, v), ffall(t, M + 1)))
                  for t in range(M + 1, a + 3)]
            check("S3_g_integer_signs", gs[0] == 1, "front+ a=%d v=%d" % (a, v)); n += 1
            changes = [i for i in range(len(gs) - 1) if gs[i] != gs[i + 1]]
            check("S3_g_integer_signs", len(changes) <= 1,
                  "<=1 change a=%d v=%d changes=%s" % (a, v, changes)); n += 1
            if changes:
                i = changes[0]
                check("S3_g_integer_signs", gs[i] == 1 and gs[i + 1] == -1,
                      "+ to - a=%d v=%d" % (a, v)); n += 1
    return n

# ---------------- S4: tail identity ----------------
@gate("S4_tail_identity")
def s4(res):
    n = 0
    import math
    for v in range(2, 11):
        for a in range(6, 61):
            vals = [NumL(a, t, v) for t in range(0, a + 2)]
            D = vals
            for k in range(1, a + 2):
                D = [D[i + 1] - D[i] for i in range(len(D) - 1)]
            check("S4_tail_identity", D[0] == math.factorial(a + 1) * A_of(a, v),
                  "d_{a+1}(0) a=%d v=%d" % (a, v)); n += 1
    return n

def main():
    res = {"structure": "g = Num/t^{(M+1)}: exact division, row-0 var vs sign(A), integer signs, tail identity",
           "grid": "v in [2,10] x a in [6,60] (495 cases, all M)",
           "gates": {}}
    t0 = time.time()
    s1(res); s2(res); s3(res); s4(res)
    res["total_checks"] = CHECKS[0]
    res["total_failures"] = len(FAILS)
    res["seconds"] = round(time.time() - t0, 1)
    res["all_pass"] = len(FAILS) == 0
    if FAILS:
        res["failures"] = [{"gate": g, "label": l} for g, l in FAILS[:50]]
    print(json.dumps({"summary": {k: res[k] for k in
                                  ("total_checks", "total_failures", "seconds", "all_pass")},
                      "gates": res["gates"]}, indent=1))
    with open("output/row0_structure_verification.json", "w") as f:
        json.dump(res, f, indent=1)
    return 0 if not FAILS else 1

if __name__ == "__main__":
    sys.exit(main())
