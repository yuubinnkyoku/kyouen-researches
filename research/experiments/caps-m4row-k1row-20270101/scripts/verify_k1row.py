#!/usr/bin/env python3
"""K8436 kit: Theorem K1-ROW-CLOSED - complete closed form of the k=1 row
of the t=0 column of the CAPS cross-divisor problem.

d_1(0)|(a,v) = NumL(a,1,v) = 3(a-5) * prod_{i=0}^{a-2}(v-i)  for all a >= 5, v >= 0.

Hand proof: at t=1 the t2 and t6 terms vanish (t-1 factor).  Writing
F = prod_{j=1}^{a-1}(v+1-j) = prod_{i=0}^{a-2}(v-i), the remaining terms are
  t1 = 4 * prod_{j=4}^{a-1}(v+1-j) * prod_{i=0}^{3}(v-i) = 4 F (v-3)
  -2 t3 = -2 v F
  -t4 = (a-1) F
  -2 t5 = -2 F (v-a+1)
so NumL(a,1,v) = F [4(v-3) - 2v + (a-1) - 2(v-a+1)] = F [3a - 15]
             = 3 (a-5) prod_{i=0}^{a-2}(v-i).

Consequences (also verified):
  - a=5: identically zero for ALL v (K8435 A5-ZERO, second proof).
  - a >= 6: zero set is exactly v in [0, a-2]; positive for all v >= a-1.
  - The k=1 row is the first row of the t=0 column with a complete
    closed form and complete sign/zero characterization.

Claims verified:
  G1-IDENT    engine vs closed form, dense grid a in [5,40] x v in [0,60] + sparse
  G2-POLY     coefficient-list identity of the hand proof: build NumL(a,1,v)
              and 3(a-5) prod(v-i) as polynomials in v (exact int coeffs),
              compare all coefficients, a in [5,30]
  G3-ZEROSET  zero set is exactly [0, a-2] for a in [6,40]; a=5 all v
  G4-SIGN     positive for all v >= a-1, a in [6,40], v in [a-1, a+40]

stdlib only, exact integer arithmetic, deterministic, fail-closed.
Usage: verify_k1row.py            normal run
       verify_k1row.py --self-test  tamper detection (all must be caught)
"""
import json
import sys
import os
from math import comb, factorial

def prodr(seq):
    r = 1
    for x in seq:
        r *= x
    return r

def NumL_a(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def closed(a, v):
    """K1-ROW-CLOSED: NumL(a,1,v) = 3(a-5) prod_{i=0}^{a-2}(v-i)."""
    r = 3 * (a - 5)
    for i in range(a - 1):
        r *= (v - i)
    return r

# ---- polynomial helpers (coefficient lists, low-to-high) ----

def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, cp in enumerate(p):
        if cp:
            for j, cq in enumerate(q):
                r[i + j] += cp * cq
    return r

def pprod_roots(roots):
    """prod (x - r) for r in roots."""
    p = [1]
    for r in roots:
        p = pmul(p, [-r, 1])
    return p

def pscale(p, lam):
    return [lam * c for c in p]

def padd(p, q):
    n = max(len(p), len(q))
    r = [0] * n
    for i, c in enumerate(p):
        r[i] += c
    for i, c in enumerate(q):
        r[i] += c
    return r

def NumL1_poly(a):
    """NumL(a,1,v) as a polynomial in v, built exactly as the hand proof."""
    F = pprod_roots(list(range(0, a - 1)))            # prod_{i=0}^{a-2}(v-i)
    t1 = pscale(pmul(pprod_roots(list(range(3, a - 1))), pprod_roots([0, 1, 2, 3])), 4)
    t3 = pscale(pmul([0, 1], F), -2)                  # -2 * v * F
    t4 = pscale(F, a - 1)                             # -t4 = (a-1) F
    t5 = pscale(pmul(F, [-(a - 1), 1]), -2)           # -2 * F * (v-a+1)
    # t2 = t6 = 0 at t=1
    return padd(padd(t1, t3), padd(t4, t5))

def closed_poly(a):
    return pscale(pprod_roots(list(range(0, a - 1))), 3 * (a - 5))

def gate_G1():
    n = 0
    for a in range(5, 41):
        for v in range(0, 61):
            n += 1
            assert NumL_a(a, 1, v) == closed(a, v), f"G1 FAIL a={a} v={v}"
    for a, v in ((41, 100), (50, 7), (60, 200), (12, 500), (7, 1000)):
        n += 1
        assert NumL_a(a, 1, v) == closed(a, v), f"G1 sparse FAIL a={a} v={v}"
    return n

def pnorm(p):
    """Strip trailing zeros (canonical zero poly = [])."""
    while p and p[-1] == 0:
        p = p[:-1]
    return p

def gate_G2():
    n = 0
    for a in range(5, 31):
        p1 = pnorm(NumL1_poly(a))
        p2 = pnorm(closed_poly(a))
        n += 1
        assert p1 == p2, f"G2 POLY FAIL a={a}: coeff mismatch {p1} vs {p2}"
    return n

def gate_G3():
    n = 0
    for a in range(6, 41):
        for v in range(0, a + 30):
            n += 1
            z = (NumL_a(a, 1, v) == 0)
            assert z == (v <= a - 2), f"G3 zero-set FAIL a={a} v={v}"
    for v in range(0, 50):
        n += 1
        assert NumL_a(5, 1, v) == 0, f"G3 a=5 must vanish at v={v}"
    return n

def gate_G4():
    n = 0
    for a in range(6, 41):
        for v in range(a - 1, a + 40):
            n += 1
            assert NumL_a(a, 1, v) > 0, f"G4 sign FAIL a={a} v={v}"
    return n

GATES = [
    ("G1-IDENT", "gate_G1"),
    ("G2-POLY", "gate_G2"),
    ("G3-ZEROSET", "gate_G3"),
    ("G4-SIGN", "gate_G4"),
]

# ---- tampers ----

def tamper_lead():
    global closed
    orig = closed
    def broken(a, v):
        r = 3 * (a - 4)  # 3(a-5) -> 3(a-4)
        for i in range(a - 1):
            r *= (v - i)
        return r
    globals()['closed'] = broken

def tamper_roots():
    global closed
    orig = closed
    def broken(a, v):
        r = 3 * (a - 5)
        for i in range(a):  # one extra root
            r *= (v - i)
        return r
    globals()['closed'] = broken

def tamper_engine():
    orig = NumL_a
    def broken(a, t, v):
        return orig(a, t, v) + prodr(t * v - i for i in range(0, a))
    globals()['NumL_a'] = broken

def tamper_poly():
    orig = NumL1_poly
    def broken(a):
        p = orig(a)
        p[0] = p[0] + 1  # perturb constant coefficient
        return p
    globals()['NumL1_poly'] = broken

def tamper_zeroset():
    orig = gate_G3
    def broken():
        for a in range(6, 41):
            for v in range(0, a + 30):
                z = (NumL_a(a, 1, v) == 0)
                assert z == (v <= a - 3), f"corrupt zero set must fail a={a} v={v}"
        return orig()
    globals()['gate_G3'] = broken

TAMPERS = [
    ("lead-3(a-4)", tamper_lead),
    ("extra-root", tamper_roots),
    ("engine-t5", tamper_engine),
    ("poly-const", tamper_poly),
    ("zeroset-offby1", tamper_zeroset),
]

def run_all():
    total = 0
    results = {}
    for name, fname in GATES:
        n = globals()[fname]()
        results[name] = {"pass": True, "checks": n}
        total += n
    return results, total

def self_test():
    run_all()
    caught = 0
    for tname, tfn in TAMPERS:
        saved = dict(globals())
        tfn()
        try:
            run_all()
            print(f"TAMPER NOT CAUGHT: {tname}")
        except AssertionError:
            caught += 1
        finally:
            globals().clear()
            globals().update(saved)
    print(f"self-test: {caught}/{len(TAMPERS)} tampers caught")
    return caught == len(TAMPERS)

def main():
    if "--self-test" in sys.argv:
        ok = self_test()
        sys.exit(0 if ok else 1)
    results, total = run_all()
    out = {
        "all_pass": True,
        "gates": {k: {"checks": v["checks"], "pass": True} for k, v in results.items()},
        "kit": "K8436-caps-m4row-k1row",
        "total_checks": total,
    }
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "k1row_verification.json"), "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
