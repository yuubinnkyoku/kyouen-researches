#!/usr/bin/env python3
"""verify_gstep_deep.py — fail-closed verifier for Theorem G-STEP-DEEP
(provisional K8366, 2345z fast lane).

THEOREM (universal, hand-proved; this script machine-checks every step):
For v >= 2, a >= 6, M = (a-1)//(v+1), r = (a-1) mod (v+1), c = v-r,
under the DEEP condition 2v <= M+r-1:
    s_1 > (M+2) * s_0        i.e.    g(M+2) > g(M+1)
where s_u = NumL_a(M+1+u, v) (K8331 lineage), g = Num / t^{(M+1)} (falling factorial).

PROOF CHAIN (each step is a gate below):
  (G2) fronts: deep => t5(u)=t6(u)=0 for u in {0,1} => s_u = P_u * Br_u
        (TAIL-5TERM, K8365). P_u = prod_{j=4}^{a-1}(N_u-j), N_u=(M+1+u)(v+1).
  (G3) P_0,P_1,Br_0,Br_1 > 0 and Br_1 > Br_0 (part-wise strict increase).
        part3 increase uses: phi(1)/phi(0) >= (1+1/(M+1))^4 * (1-1/w0) > 1
        because 4*w0 > M+5, certified by 4*w0-(M+5) >= M*(4v-5)-1 > 0
        (deep: r >= 2v+1-M => 4r >= 8v+4-4M; M >= v+1 >= 3).
  (G1) W telescope (unconditional hockey-stick):
        W := P_1/P_0 = prod_{i=0}^{v} (N0-3+i)/(c+1+i), N0=(M+1)(v+1).
  (G5) W bound: each factor >= f(v) = (N0-3+v)/(c+1+v) >= (N0-3+v)/(2v+1)
        >= (M+1)/2  (cert M+2v >= 5), so W >= ((M+1)/2)^(v+1) >=
        ((M+1)/2)^3 > M+2  (cert (M+1)^3 > 8(M+2) for M >= 3).
  (G6) end-to-end: s_1 - (M+2)s_0 = P0*Br0*(W*Br1/Br0 - (M+2))
        > P0*Br0*(W-(M+2)) > 0.
  (G7) equivalence with the g-form: (M+2)^(M+1) / (M+1)^(M+1) = M+2
        (falling factorials), so s_1 > (M+2)s_0 <=> g(M+2) > g(M+1).

NOT COVERED: shallow rows (2v >= M+r). The census worst case (a,v,M,r)=(7,2,2,0)
is shallow; G-STEP there remains conjectural (finite evidence only).

11x11 empty board: UNKNOWN. Verdicts not consumed. All-row results are
adoption-pending scratch. check.py / build.py not run (PC unreachable).
Deterministic: no randomness, no floats, exact Fractions, stdlib only.
"""
import json
import sys
import time
from fractions import Fraction
from math import prod

GATES = []
FAILED = {"n": 0}
CHECKS = {"n": 0}


def gate(name):
    def deco(fn):
        GATES.append((name, fn))
        return fn
    return deco


def check(cond, label):
    CHECKS["n"] += 1
    if not cond:
        FAILED["n"] += 1
        print(f"  FAIL: {label}")


def prodr(xs):
    out = 1
    for x in xs:
        out *= x
    return out


def Num(a, t, v):
    """NumL_a(t, v) — K8331 lineage constructor (exact integers)."""
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def geom(a, u, v):
    """All quantities at t = M+1+u. Returns dict of exact ints."""
    M = (a - 1) // (v + 1)
    r = (a - 1) - M * (v + 1)
    c = v - r
    t = M + 1 + u
    N = t * (v + 1)
    tv = t * v
    P = prodr(N - j for j in range(4, a))
    R3 = prodr(N - j for j in range(1, 4))
    Q3 = prodr(tv - i for i in range(0, 4))
    Q2 = prodr(tv - i for i in range(0, 3))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    part1 = 4 * Q3
    part2 = 2 * (t - 1) * t * Q2
    part3 = t * R3 * ((M - 2) * v + r - u)
    return dict(M=M, r=r, c=c, t=t, N=N, tv=tv, P=P, R3=R3, Q3=Q3, Q2=Q2,
                part1=part1, part2=part2, part3=part3,
                Br=part1 + part2 + part3, t5=t5, t6=t6, w0=(M - 2) * v + r)


def deep_grid(vmax, Mmax):
    """All (a,v,M,r) with v>=2, r in [0,v], M in [2v+1-r, Mmax], a>=6."""
    for v in range(2, vmax + 1):
        for r in range(0, v + 1):
            for M in range(2 * v + 1 - r, Mmax + 1):
                a = M * (v + 1) + r + 1
                if a >= 6:
                    yield (a, v, M, r)


def is_deep(v, M, r):
    return 2 * v <= M + r - 1


@gate("G1-W-TELESCOPE")
def g1():
    """W = P1/P0 equals the v+1-factor hockey-stick product (unconditional)."""
    n = 0
    for v in range(2, 9):
        for a in range(6, 60):
            M = (a - 1) // (v + 1)
            r = (a - 1) - M * (v + 1)
            c = v - r
            N0 = (M + 1) * (v + 1)
            g0 = geom(a, 0, v)
            g1_ = geom(a, 1, v)
            W = Fraction(g1_["P"], g0["P"])
            Wid = prod(Fraction(N0 - 3 + i, c + 1 + i) for i in range(0, v + 1))
            check(W == Wid, f"W-telecope a={a} v={v}")
            n += 1
    return n


@gate("G2-FRONTS")
def g2():
    """Deep => t5=t6=0 at u in {0,1} and s_u = P_u*Br_u exactly."""
    n = 0
    for (a, v, M, r) in deep_grid(8, 40):
        g0 = geom(a, 0, v)
        g1_ = geom(a, 1, v)
        check(g0["t5"] == 0 and g0["t6"] == 0, f"front u=0 a={a} v={v}")
        check(g1_["t5"] == 0 and g1_["t6"] == 0, f"front u=1 a={a} v={v}")
        s0 = Num(a, M + 1, v)
        s1 = Num(a, M + 2, v)
        check(s0 == g0["P"] * g0["Br"], f"s0=P0Br0 a={a} v={v}")
        check(s1 == g1_["P"] * g1_["Br"], f"s1=P1Br1 a={a} v={v}")
        n += 4
    return n


@gate("G3-POS-ORDER")
def g3():
    """Positivity and part-wise strict increase of Br."""
    n = 0
    for (a, v, M, r) in deep_grid(8, 40):
        g0 = geom(a, 0, v)
        g1_ = geom(a, 1, v)
        check(g0["P"] > 0 and g1_["P"] > 0, f"P>0 a={a} v={v}")
        check(g0["Br"] > 0 and g1_["Br"] > 0, f"Br>0 a={a} v={v}")
        check(g1_["Br"] > g0["Br"], f"Br1>Br0 a={a} v={v}")
        check(g1_["part1"] > g0["part1"], f"part1 inc a={a} v={v}")
        check(g1_["part2"] > g0["part2"], f"part2 inc a={a} v={v}")
        check(g1_["part3"] > g0["part3"], f"part3 inc a={a} v={v}")
        n += 6
    return n


@gate("G4-PART3-RATIO")
def g4():
    """part3 certificate: (1+1/(M+1))^4*(1-1/w0) > 1 via 4w0 > M+5."""
    n = 0
    for (a, v, M, r) in deep_grid(8, 60):
        w0 = (M - 2) * v + r
        check(4 * w0 > M + 5, f"4w0>M+5 a={a} v={v} M={M} r={r}")
        # certificate: 4w0-(M+5) >= M(4v-5)-1 via 4r >= 8v+4-4M (deep)
        check(r >= 2 * v + 1 - M, f"deep r-bound a={a} v={v}")
        lb = 4 * (M - 2) * v + 4 * (2 * v + 1 - M) - M - 5
        check(4 * w0 - (M + 5) >= lb, f"cert-lb a={a} v={v}")
        check(lb == M * (4 * v - 5) - 1, f"cert-identity a={a} v={v}")
        check(M * (4 * v - 5) - 1 > 0, f"cert-pos a={a} v={v}")
        ratio = (1 + Fraction(1, M + 1)) ** 4 * (1 - Fraction(1, w0))
        check(ratio > 1, f"ratio>1 a={a} v={v}")
        # the ratio bound itself implies part3 increase
        g0 = geom(a, 0, v)
        g1_ = geom(a, 1, v)
        check(Fraction(g1_["part3"], g0["part3"]) >= ratio, f"part3>=ratio a={a} v={v}")
        n += 7
    return n


@gate("G5-W-BOUND")
def g5():
    """W >= ((M+1)/2)^(v+1) >= ((M+1)/2)^3 > M+2, factor-wise."""
    n = 0
    for (a, v, M, r) in deep_grid(8, 40):
        c = v - r
        N0 = (M + 1) * (v + 1)
        g0 = geom(a, 0, v)
        g1_ = geom(a, 1, v)
        W = Fraction(g1_["P"], g0["P"])
        fv = Fraction(N0 - 3 + v, c + 1 + v)
        for i in range(0, v + 1):
            check(Fraction(N0 - 3 + i, c + 1 + i) >= fv, f"factor>=fv i={i} a={a} v={v}")
        rho = Fraction(N0 - 3 + v, 2 * v + 1)
        check(fv >= rho, f"fv>=rho a={a} v={v}")
        half = Fraction(M + 1, 2)
        check(rho >= half, f"rho>=(M+1)/2 a={a} v={v}")
        check(M + 2 * v >= 5, f"cert M+2v>=5 a={a} v={v}")
        # rho >= (M+1)/2  <=>  2(N0-3+v) >= (M+1)(2v+1) <=> M+2v >= 5
        check(2 * (N0 - 3 + v) - (M + 1) * (2 * v + 1) == M + 2 * v - 5,
              f"rho-cert-identity a={a} v={v}")
        check(W >= half ** (v + 1), f"W>=half^(v+1) a={a} v={v}")
        check(half ** (v + 1) >= half ** 3, f"half^(v+1)>=half^3 a={a} v={v}")
        check(half ** 3 > M + 2, f"half^3>M+2 a={a} v={v}")
        n += 6 + (v + 1)
    # (M+1)^3 > 8(M+2) for all M >= 3 (monotone certificate)
    prev = 0
    for M in range(3, 2000):
        d = (M + 1) ** 3 - 8 * (M + 2)
        check(d > 0, f"cube-cert M={M}")
        check(d >= prev, f"cube-monotone M={M}")
        prev = d
        n += 2
    return n


@gate("G6-END2END")
def g6():
    """s_1 > (M+2) s_0 directly, over deep grid + boundary + large spots."""
    n = 0
    worst = None
    for (a, v, M, r) in deep_grid(8, 40):
        s0 = Num(a, M + 1, v)
        s1 = Num(a, M + 2, v)
        check(s1 > (M + 2) * s0, f"end2end a={a} v={v} M={M} r={r}")
        marg = Fraction(s1, s0) - (M + 2)
        if worst is None or marg < worst[0]:
            worst = (marg, a, v, M, r)
        n += 1
    # boundary lambda=0 (minimal deep M) for larger v
    for v in range(9, 31):
        for r in range(0, v + 1):
            M = 2 * v + 1 - r
            a = M * (v + 1) + r + 1
            s0 = Num(a, M + 1, v)
            s1 = Num(a, M + 2, v)
            check(s1 > (M + 2) * s0, f"boundary a={a} v={v} M={M} r={r}")
            n += 1
    # large-M spots
    for v in range(2, 7):
        for r in range(0, v + 1):
            for M in [2 * v + 1 - r, 60, 120]:
                if M < 2 * v + 1 - r:
                    continue
                a = M * (v + 1) + r + 1
                s0 = Num(a, M + 1, v)
                s1 = Num(a, M + 2, v)
                check(s1 > (M + 2) * s0, f"largeM a={a} v={v} M={M} r={r}")
                n += 1
    print(f"  worst deep margin s1/s0-(M+2) = {worst}")
    return n


@gate("G7-G-FORM")
def g7():
    """(M+2)^(M+1) / (M+1)^(M+1) = M+2 (falling factorials): g-form equiv."""
    n = 0
    for M in range(0, 500):
        f1 = prodr(range(M + 2, M + 2 - (M + 1), -1))  # (M+2) falling M+1
        f0 = prodr(range(M + 1, M + 1 - (M + 1), -1))  # (M+1) falling M+1
        check(Fraction(f1, f0) == M + 2, f"falling ratio M={M}")
        n += 1
    return n


@gate("G8-REGRESSION")
def g8():
    """Regression anchors incl. shallow non-coverage statement."""
    n = 0
    # published deep worst-margin anchor (from exploration, deep grid 8/40)
    a, v, M, r = 16, 2, 5, 0
    s0 = Num(a, M + 1, v)
    s1 = Num(a, M + 2, v)
    check(Fraction(s1, s0) - (M + 2) == Fraction(347641, 2850), "deep worst anchor")
    check(is_deep(v, M, r), "anchor is deep")
    n += 2
    # shallow census worst (7,2,2,0): G-STEP holds but NOT covered by theorem
    a, v, M, r = 7, 2, 2, 0
    s0 = Num(a, M + 1, v)
    s1 = Num(a, M + 2, v)
    check(s1 > (M + 2) * s0, "shallow worst holds (census)")
    check(not is_deep(v, M, r), "shallow worst is NOT deep (out of theorem)")
    g0 = geom(a, 0, v)
    g1_ = geom(a, 1, v)
    check(g1_["t5"] != 0, "shallow worst has t5(1) != 0 (front does not vanish)")
    check(Fraction(s1, s0) / (M + 2) == Fraction(959, 195), "shallow worst ratio anchor")
    n += 4
    # deep implies M >= v+1 and a >= (v+1)^2+1
    for (a, v, M, r) in deep_grid(6, 30):
        check(M >= v + 1, f"M>=v+1 a={a} v={v}")
        check(a >= (v + 1) ** 2 + 1, f"a>=(v+1)^2+1 a={a} v={v}")
        n += 2
    return n


def main():
    t0 = time.time()
    print("verify_gstep_deep.py — provisional K8366 (G-STEP-DEEP kit)")
    results = {}
    for name, fn in GATES:
        t1 = time.time()
        n = fn()
        dt = time.time() - t1
        status = "PASS" if FAILED["n"] == 0 else "FAIL"
        print(f"{name}: {n} checks ({dt:.1f}s) [{status}]")
        results[name] = n
    total = sum(results.values())
    ok = FAILED["n"] == 0
    print(f"TOTAL: {total} checks, {FAILED['n']} failures, "
          f"{'ALL GATES PASS' if ok else 'GATES FAILED'} "
          f"({time.time() - t0:.1f}s)")
    report = {
        "kit": "caps-m4row-gstep-deep-20261231",
        "theorem": "G-STEP-DEEP (provisional K8366)",
        "statement": "deep rows (2v <= M+r-1) => s_1 > (M+2)s_0 <=> g(M+2) > g(M+1)",
        "grade": "universal, hand proof; machine-checked chain",
        "gates": results,
        "total_checks": total,
        "failures": FAILED["n"],
        "all_pass": ok,
        "not_covered": "shallow rows (2v >= M+r); census worst (7,2,2,0) ratio 959/195",
        "epistemic": "11x11 empty board UNKNOWN; verdicts not consumed; "
                     "all-row adoption-pending scratch; check.py/build.py not run (PC unreachable)",
        "deterministic": True,
        "stdlib_only": True,
        "exact_fractions": True,
    }
    with open(__file__.replace("scripts/verify_gstep_deep.py",
                               "output/gstep_deep_verification.json"), "w") as f:
        json.dump(report, f, indent=1, ensure_ascii=False)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
