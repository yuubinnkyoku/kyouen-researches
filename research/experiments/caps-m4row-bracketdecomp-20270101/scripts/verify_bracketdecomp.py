#!/usr/bin/env python3
"""verify_bracketdecomp.py - Lemma BRACKET-DECOMP verification kit
(K8419 candidate, fast lane).

Lemma BRACKET-DECOMP (universal algebra, hand proof):
    Let f: Z>=0 -> Z (any f with f(0) = 0) and
        D_k := sum_{j=0}^{k} (-1)^(k-j) C(k,j) f(j)   (k-th difference).
    Then for all k >= 2:
        D_k = f(k) - k*f(k-1) + sum_{j=1}^{k-2} (k-1-j)*C(k,j)*D_j.

Proof: with the shift operator E, (Ef)(n) = f(n+1), and u = E-1,
D_k = (u^k f)(0). Consider
    R_k(u) := (1+u)^k - k(1+u)^(k-1)
              + sum_{j=1}^{k-2} (k-1-j) C(k,j) u^j - u^k.
For 1 <= i <= k-2 the u^i coefficient of R_k is
    C(k,i) - k*C(k-1,i) + (k-1-i)*C(k,i)
  = C(k,i)*(k-i) - k*C(k-1,i) = 0      (by C(k,i)*(k-i) = k*C(k-1,i)).
For i = k-1: C(k,k-1) - k*C(k-1,k-1) = k - k = 0.
For i = k: 1 - 1 = 0.
The constant term is 1 - k = -(k-1). Hence R_k(u) = -(k-1), and
applying R_k(E-1) to f at 0 gives
    D_k - f(k) + k*f(k-1) - sum_{j=1}^{k-2}(k-1-j)C(k,j)D_j
  = -(k-1)*f(0) = 0.  QED.

Consequences (stated, not re-proved here):
- The bracket of d_k(0)|(a,v) is a positive combination of the
  lower differences: with f(t) = NumL_a(a,t,v) (f(0) = NumL(0) = 0),
  d_k = NumL(k) - k*NumL(k-1) + B_k,
  B_k = sum_{j=1}^{k-2} (k-1-j)*C(k,j)*d_j, all coefficients
  positive integers. Instances: k=5: B5 = 10d3+20d2+15d1 (K8414's
  BRACKET = 10NumL(3)-10NumL(2)+5NumL(1)); k=6: B6 = 15d4+40d3+
  45d2+24d1 (K8418); k=7: B7 = 21d5+70d4+105d3+84d2+35d1.
- Induction skeleton for K-EXACT-FIXED (general k): if d_j >= 0
  plane-wide for all j <= k-2 (induction on the T_j-EXACT theorems)
  and NumL(k) - k*NumL(k-1) > 0 in the out regime (G-k-POS via
  PAIR-(k,k-1): (k-1)(kv-m) - k((k-1)v-m) = m >= 0, certificate
  base a0 = 2k-2, constant k*((k-1)/k)^(k-1) exact at a0), then
  d_k > 0 outside band_k for all a >= 2k-2.

Gates (exact integer/Fraction, stdlib only, deterministic, fail-closed):
  G1-COEF    operator coefficient identity, k in [2,40]:
             R_k(u) == -(k-1) exactly (all u^i, i >= 1, vanish).
  G2-RANDOM  deterministic seeded random sequences (f(0)=0),
             k in [2,13], 400 trials.
  G3-ENGINE  NumL engine grid: k in [2,9], a in [7,30], v in [0,30].
  G4-INST    k in {5,6,7} bracket instances vs raw NumL combinations
             (K8414/K8418 cross-ties + the k=7 forward-tie).

Usage:
  python3 verify_bracketdecomp.py [output.json]
  python3 verify_bracketdecomp.py --tamper NAME     (expect exit 1)
"""
import sys, json, hashlib, time, random
from fractions import Fraction as Fr
from math import comb

TAMPER = None

def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r

def NumL_a(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    r = 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6
    if TAMPER == "engine":
        return r + 1
    return r

def diff(k, t0, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0 + j, v)
               for j in range(k + 1))

def cjk(j, k):
    """bracket coefficient (k-1-j)*C(k,j)"""
    c = (k - 1 - j) * comb(k, j)
    if TAMPER == "coef":
        c = (k - j) * comb(k, j)
    return c

class Gate:
    def __init__(self, name):
        self.name = name; self.checks = 0; self.errors = []
    def check(self, cond, msg):
        self.checks += 1
        if not cond:
            self.errors.append(msg)
            if len(self.errors) > 5:
                raise SystemExit("GATE %s FAILED (first errors: %s)"
                                 % (self.name, self.errors[:3]))
        return cond

def run_gates():
    gates = []

    # ============ G1-COEF ============
    g = Gate("G1-COEF")
    for k in range(2, 41):
        p = [Fr(0)] * (k + 1)
        for i in range(k + 1):
            p[i] += Fr(comb(k, i))
            if i <= k - 1:
                p[i] += Fr(-k * comb(k - 1, i))
            if 1 <= i <= k - 2:
                p[i] += Fr((k - 1 - i) * comb(k, i))
        p[k] -= 1
        ok = (p[0] == Fr(-(k - 1))) and all(c == 0 for c in p[1:])
        g.check(ok, "coef k=%d residual %s" % (k, p))
    gates.append(g)

    # ============ G2-RANDOM ============
    g = Gate("G2-RANDOM")
    rng = random.Random(20270101)
    for trial in range(400):
        N = 13
        f = [0] + [rng.randint(-10 ** 9, 10 ** 9) for _ in range(N)]
        Ds = [None] * (N + 1)
        for k in range(0, N + 1):
            Ds[k] = sum((-1) ** (k - j) * comb(k, j) * f[j]
                        for j in range(k + 1))
        for k in range(2, N + 1):
            lhs = Ds[k]
            rhs = f[k] - k * f[k - 1] + sum(cjk(j, k) * Ds[j]
                                           for j in range(1, k - 1))
            g.check(lhs == rhs, "rand %d %d" % (trial, k))
    gates.append(g)

    # ============ G3-ENGINE ============
    g = Gate("G3-ENGINE")
    for k in range(2, 10):
        for a in range(7, 31):
            for v in range(0, 31):
                lhs = diff(k, 0, a, v)
                rhs = (NumL_a(a, k, v) - k * NumL_a(a, k - 1, v)
                       + sum(cjk(j, k) * diff(j, 0, a, v)
                             for j in range(1, k - 1)))
                g.check(lhs == rhs, "engine %d %d %d" % (k, a, v))
    gates.append(g)

    # ============ G4-INST ============
    g = Gate("G4-INST")
    # k=5 instance (K8414 cross-tie):
    #   B5 = 10d3+20d2+15d1 == 10NumL(3)-10NumL(2)+5NumL(1)
    for a in range(6, 31):
        for v in range(0, 31):
            lhs = (10 * NumL_a(a, 3, v) - 10 * NumL_a(a, 2, v)
                   + 5 * NumL_a(a, 1, v))
            rhs = (10 * diff(3, 0, a, v) + 20 * diff(2, 0, a, v)
                   + 15 * diff(1, 0, a, v))
            g.check(lhs == rhs, "inst5 %d %d" % (a, v))
    # k=6 instance (K8418 cross-tie):
    #   B6 = 15d4+40d3+45d2+24d1 == 15NumL(4)-20NumL(3)+15NumL(2)-6NumL(1)
    for a in range(6, 31):
        for v in range(0, 31):
            lhs = (15 * NumL_a(a, 4, v) - 20 * NumL_a(a, 3, v)
                   + 15 * NumL_a(a, 2, v) - 6 * NumL_a(a, 1, v))
            rhs = (15 * diff(4, 0, a, v) + 40 * diff(3, 0, a, v)
                   + 45 * diff(2, 0, a, v) + 24 * diff(1, 0, a, v))
            g.check(lhs == rhs, "inst6 %d %d" % (a, v))
    # k=7 instance (forward-tie for T7-EXACT):
    #   B7 = 21d5+70d4+105d3+84d2+35d1
    #      == 21NumL(5)-35NumL(4)+35NumL(3)-21NumL(2)+7NumL(1)
    for a in range(6, 31):
        for v in range(0, 31):
            lhs = (21 * NumL_a(a, 5, v) - 35 * NumL_a(a, 4, v)
                   + 35 * NumL_a(a, 3, v) - 21 * NumL_a(a, 2, v)
                   + 7 * NumL_a(a, 1, v))
            rhs = (21 * diff(5, 0, a, v) + 70 * diff(4, 0, a, v)
                   + 105 * diff(3, 0, a, v) + 84 * diff(2, 0, a, v)
                   + 35 * diff(1, 0, a, v))
            g.check(lhs == rhs, "inst7 %d %d" % (a, v))
    gates.append(g)

    return gates

def main():
    global TAMPER
    args = sys.argv[1:]
    if args and args[0] == "--tamper":
        TAMPER = args[1]
        if TAMPER not in ("engine", "coef"):
            raise SystemExit("unknown tamper: %s" % TAMPER)
    outpath = None
    for a in args:
        if a.endswith(".json"):
            outpath = a
    t0 = time.time()
    gates = run_gates()
    dt = time.time() - t0
    total = sum(g.checks for g in gates)
    failed = [g.name for g in gates if g.errors]
    report = {
        "lemma": "BRACKET-DECOMP",
        "kit": "caps-m4row-bracketdecomp-20270101",
        "gates": [{"name": g.name, "checks": g.checks,
                   "errors": g.errors[:10]} for g in gates],
        "total_checks": total,
        "failed_gates": failed,
        "seconds": round(dt, 3),
        "tamper": TAMPER,
        "all_pass": not failed,
    }
    det = {k: report[k] for k in ("lemma", "kit", "gates", "total_checks",
                                  "failed_gates", "tamper", "all_pass")}
    report["md5"] = hashlib.md5(json.dumps(det, sort_keys=True,
                                           indent=1).encode()).hexdigest()
    if outpath:
        with open(outpath, "w") as f:
            json.dump(report, f, sort_keys=True, indent=1)
    print(json.dumps(report, sort_keys=True, indent=1))
    if failed:
        sys.exit(1)

if __name__ == "__main__":
    main()
