#!/usr/bin/env python3
"""verify_tail_binomial.py — fail-closed verifier for the tail-binomial
normalization of the caps m=4-row beyond region (provisional K8365).

Constructor (K8331 lineage, exact integers):
  NumL_a(t,v) = 4 t1 + 2 t2 - 2 t3 - t4 - 2 t5 - t6
    N = t(v+1), tv = tv
    t1 = prod_{j=4}^{a-1}(N-j) * prod_{i=0}^{3}(tv-i)
    t2 = (t-1) t prod_{j=4}^{a-1}(N-j) * prod_{i=0}^{2}(tv-i)
    t3 = tv * prod_{j=1}^{a-1}(N-j)
    t4 = (t-a) t prod_{j=1}^{a-1}(N-j)
    t5 = prod_{i=0}^{a-1}(tv-i)
    t6 = (t-1) t prod_{i=0}^{a-2}(tv-i)
  M = (a-1)//(v+1);  d_k(t0,v) = Delta^k_t NumL_a(t0, v).

RESULTS VERIFIED (all universal statements hand-proved; gates corroborate):

TAIL-BINOMIAL.  p := M+1-t0 in [0,M+1], n := t0+k-(M+1)  (n=0 antidiagonal,
  n>=1 beyond).  s_u := NumL_a(M+1+u, v).  Then
    D(p,n) := d_{p+n}(M+1-p, v) = sum_{u=0}^{n} (-1)^{n-u} C(p+n, p+u) s_u.
  Pascal:  D(p,n) = D(p-1,n) - D(p,n-1),  D(p,0) = s_0 (=Num(M+1)>0 by
  BFP-ALL), D(0,n) = Delta^n s_0.
  GF:  sum_n D(p,n) x^n = (1+x)^{-p-1} S(x/(1+x)),  S(y)=sum_u s_u y^u.

ROW-LEIBNIZ.  g := Num / t^{(M+1)}  (polynomial by EXT-ZROW).  Then
    d_k(t0)/k! = sum_{j=0}^{min(k,M+1)} (M+1)!/j! * C(t0, M+1-j) * g[t0+j..t0+k]
  (C(t0,m)=0 outside [0,t0]); divided differences over consecutive integers.
  Row 0 (t0=0) keeps only j=M+1  => ROW0-NEWTON (K8363).
  Antidiagonal k=M+1-t0 keeps only j=p  => d = Num(M+1) (STAIRCASE-EXT).

ROW-0-DOMINANCE.  With row 0 entries d_{M+1+m}(0) = (M+1+m)! g[M+1..M+1+m],
    D(p,n) = sum_{m=0}^{n} alpha(p,n,m) d_{M+1+m}(0),
    alpha(p,n,m) = k! * m!/(M+1+m)! * sum_j (M+1)!/j! C(t0,M+1-j)
                   * C(j-p, m-(k-j)) / (k-j)!     (k=p+n, t0=M+1-p)
  all alpha >= 0 and alpha(p,n,n) > 0.  Hence:
  (i) if row 0 is positive up to Newton order n (d_{M+1+m}(0)>0, m<=n)
      then D(p,n) > 0 for EVERY p  -> whole column n positive;
  (ii) if row 0 crosses at n0 (first negative Newton coefficient) then
      columns n < n0 are positive in all rows, so n*(p) >= n0 = n*(M+1)
      for every row (row 0 crosses first).

COL1-AFFINE.  D(p,1) = (M+1)! * [ (M+2) g(M+2) - (p+1) g(M+1) ]
  = Num(M+2) - (p+1) Num(M+1);  affine in p;  positivity of the whole
  first beyond column <=> g(M+2) > g(M+1) <=> D(M+1,1) > 0
  (<=> Delta^{M+2} Num(0) > 0).

TAIL-5TERM.  a-1 = M(v+1)+r, c := v-r, tau = M+1, N(u) = a+c+u(v+1),
  tv(u) = a-1+c-M+uv:
    s_u = P_u [4 Q3'_u + 2(t-1)t Q2'_u + t R3'_u ((M-2)v+r-u)] - 2 t5(u) - t6(u)
  P_u = prod_{j=4}^{a-1}(N(u)-j) > 0, R3'_u = prod_{j=1}^{3}(N(u)-j),
  Q3'_u = prod_{i=0}^{3}(tv(u)-i), Q2'_u = prod_{i=0}^{2}(tv(u)-i),
  t5(u) = prod_{i=0}^{a-1}(tv(u)-i), t6(u) = (t-1)t prod_{i=0}^{a-2}(tv(u)-i).
  Vanishing fronts: t5(u)=0 <=> uv <= M-c ; t6(u)=0 <=> uv <= M-c-1
  (given 0 <= B+uv, B := a-1+c-M; plus the (t-1)t factor at M=0,u=0).

G-STEP census (conjecture): s_1 > (M+2) s_0 on the swept grid.

All arithmetic exact (integers / fractions.Fraction).  Fail-closed: any
gate failure => exit code 1, no report written.  Deterministic.
"""
import json
import sys
import time
from datetime import datetime, timezone
from fractions import Fraction
from math import comb, factorial

FAILURES = []
CHECKS = {}

def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r

def Num(a, t, v):
    N = t * (v + 1); tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6

def Mval(a, v):
    return (a - 1) // (v + 1)

def direct_d(a, v, k, t0):
    return sum((-1) ** (k - i) * comb(k, i) * Num(a, t0 + i, v) for i in range(k + 1))

def C_ext(n, m):
    if m < 0 or m > n:
        return 0
    return comb(n, m)

def wfall(t, M):
    r = 1
    for i in range(M + 1):
        r *= (t - i)
    return r

def gval(a, t, v, M):
    return Fraction(Num(a, t, v), wfall(t, M))

def dd_g(a, v, M, nodes):
    total = Fraction(0)
    for i, x in enumerate(nodes):
        denom = 1
        for j, y in enumerate(nodes):
            if i != j:
                denom *= (x - y)
        total += Fraction(Num(a, x, v), wfall(x, M)) / denom
    return total

def gate(name):
    def deco(fn):
        def wrapped():
            t0 = time.time()
            n, fails, extra = fn()
            CHECKS[name] = {"checks": n, "failures": fails,
                            "seconds": round(time.time() - t0, 1),
                            **(extra or {})}
            if fails:
                FAILURES.append(name)
            print(f"  {name}: {n} checks, {fails} failures "
                  f"({CHECKS[name]['seconds']}s)")
            return n, fails
        wrapped.__name__ = fn.__name__
        return wrapped
    return deco

# ---------------- G1: TAIL-BINOMIAL formula vs direct ----------------
@gate("G1_tail_binomial_formula")
def g1():
    n = 0; fails = 0
    for a in range(6, 31):
        for v in range(2, 9):
            M = Mval(a, v)
            s = [Num(a, M + 1 + u, v) for u in range(0, a + 2)]
            for p in range(0, M + 2):
                for nn in range(0, a + 2 - p):
                    k = p + nn
                    if k > a + 1:
                        continue
                    t0 = M + 1 - p
                    direct = direct_d(a, v, k, t0)
                    form = sum((-1) ** (nn - u) * comb(p + nn, p + u) * s[u]
                               for u in range(nn + 1))
                    n += 1
                    if direct != form:
                        fails += 1
                        if fails <= 5:
                            print(f"    FAIL a={a} v={v} p={p} n={nn}: "
                                  f"{direct} vs {form}")
    return n, fails, None

# ---------------- G2: Pascal recurrence + boundaries ----------------
@gate("G2_pascal_and_boundaries")
def g2():
    n = 0; fails = 0
    for a in range(6, 31):
        for v in range(2, 9):
            M = Mval(a, v)
            P = M + 1; N = a + 1
            s0 = Num(a, M + 1, v)
            if s0 <= 0:
                fails += 1
                print(f"    FAIL antidiagonal positivity a={a} v={v}")
            n += 1
            s = [Num(a, M + 1 + u, v) for u in range(0, N + 1)]
            row0 = [s[0]]
            cd = s[:]
            for j in range(1, N + 1):
                cd = [cd[i + 1] - cd[i] for i in range(len(cd) - 1)]
                row0.append(cd[0])
            D = [[None] * (N + 2) for _ in range(P + 1)]
            for p in range(P + 1):
                D[p][0] = s0
            for j in range(1, N + 1):
                D[0][j] = row0[j]
            for p in range(1, P + 1):
                for j in range(1, N + 1 - p):
                    D[p][j] = D[p - 1][j] - D[p][j - 1]
            for p in range(0, P + 1):
                for j in range(0, N + 1 - p):
                    k = p + j
                    if k > a + 1:
                        continue
                    t0 = M + 1 - p
                    n += 1
                    if D[p][j] != direct_d(a, v, k, t0):
                        fails += 1
                        if fails <= 5:
                            print(f"    PASCAL FAIL a={a} v={v} p={p} n={j}")
            # D(0,n) = Delta^n s_0 spot check
            for j in range(1, min(N + 1, 8)):
                dd = sum((-1) ** (j - u) * comb(j, u) * s[u] for u in range(j + 1))
                n += 1
                if D[0][j] != dd:
                    fails += 1
    return n, fails, None

# ---------------- G3: generating function identity ----------------
@gate("G3_generating_function")
def g3():
    n = 0; fails = 0
    for a in range(6, 22):
        for v in range(2, 7):
            M = Mval(a, v)
            N = a + 1
            s = [Num(a, M + 1 + u, v) for u in range(0, N + 1)]
            for p in range(0, M + 2):
                # coefficient of x^nn in (1+x)^{-p-1} S(x/(1+x))
                #      = sum_u s_u * [x^{nn-u}] (1+x)^{-p-1-u}
                for nn in range(0, N + 1 - p):
                    if p + nn > a + 1:
                        continue
                    acc = Fraction(0)
                    for u in range(0, nn + 1):
                        q = p + 1 + u
                        m = nn - u
                        # [x^m] (1+x)^{-q} = (-1)^m C(q+m-1, m)
                        acc += s[u] * ((-1) ** m) * comb(q + m - 1, m)
                    t0 = M + 1 - p
                    direct = direct_d(a, v, p + nn, t0)
                    n += 1
                    if Fraction(direct) != acc:
                        fails += 1
                        if fails <= 5:
                            print(f"    GF FAIL a={a} v={v} p={p} n={nn}")
    return n, fails, None

# ---------------- G4: ROW-LEIBNIZ ----------------
@gate("G4_row_leibniz")
def g4():
    n = 0; fails = 0
    for a in range(6, 26):
        for v in range(2, 9):
            M = Mval(a, v)
            for t0 in range(0, M + 2):
                for k in range(0, a + 2 - t0):
                    if k > a + 1:
                        continue
                    direct = Fraction(direct_d(a, v, k, t0), factorial(k))
                    acc = Fraction(0)
                    for j in range(0, min(k, M + 1) + 1):
                        w = Fraction(factorial(M + 1), factorial(j)) * C_ext(t0, M + 1 - j)
                        if w == 0:
                            continue
                        acc += w * dd_g(a, v, M, list(range(t0 + j, t0 + k + 1)))
                    n += 1
                    if direct != acc:
                        fails += 1
                        if fails <= 5:
                            print(f"    LEIBNIZ FAIL a={a} v={v} t0={t0} k={k}")
    return n, fails, None

# ---------------- G5: ROW-0-DOMINANCE ----------------
def alpha_coeff(M, p, nn, m):
    k = p + nn
    t0 = M + 1 - p
    total = Fraction(0)
    for j in range(p, min(k, M + 1) + 1):
        w = Fraction(factorial(M + 1), factorial(j)) * C_ext(t0, M + 1 - j)
        if w == 0:
            continue
        np_ = k - j
        total += w * C_ext(j - p, m - np_) / factorial(np_)
    return total * factorial(k) * factorial(m) / factorial(M + 1 + m)

@gate("G5_row0_dominance")
def g5():
    n = 0; fails = 0
    for a in range(6, 26):
        for v in range(2, 9):
            M = Mval(a, v)
            row0 = [direct_d(a, v, M + 1 + m, 0) for m in range(0, a - M + 1)]
            for p in range(0, M + 2):
                for nn in range(1, a + 2 - p):
                    k = p + nn
                    if k > a + 1 or nn > a - M:
                        continue
                    direct = direct_d(a, v, k, M + 1 - p)
                    acc = Fraction(0)
                    for m in range(0, nn + 1):
                        al = alpha_coeff(M, p, nn, m)
                        n += 1
                        if al < 0:
                            fails += 1
                            if fails <= 5:
                                print(f"    NEG ALPHA a={a} v={v} p={p} n={nn} m={m}")
                        acc += al * row0[m]
                    if Fraction(direct) != acc:
                        fails += 1
                        if fails <= 5:
                            print(f"    DOM FAIL a={a} v={v} p={p} n={nn}")
                    top = alpha_coeff(M, p, nn, nn)
                    n += 1
                    if top <= 0:
                        fails += 1
                        if fails <= 5:
                            print(f"    TOP FAIL a={a} v={v} p={p} n={nn}: {top}")
    return n, fails, None

# ---------------- G6: COL1-AFFINE + collapse ----------------
@gate("G6_col1_affine_collapse")
def g6():
    n = 0; fails = 0
    for a in range(6, 41):
        for v in range(2, 13):
            M = Mval(a, v)
            g1v = gval(a, M + 1, v, M)
            g2v = gval(a, M + 2, v, M)
            for p in range(0, M + 2):
                direct = direct_d(a, v, p + 1, M + 1 - p)
                affine = factorial(M + 1) * ((M + 2) * g2v - (p + 1) * g1v)
                n += 1
                if Fraction(direct) != affine:
                    fails += 1
                    if fails <= 5:
                        print(f"    COL1 FAIL a={a} v={v} p={p}")
            # collapse: D(M+1,1) = (M+2)! (g(M+2)-g(M+1)) = Delta^{M+2} Num(0)
            d01 = direct_d(a, v, M + 2, 0)
            coll = factorial(M + 2) * (g2v - g1v)
            n += 1
            if Fraction(d01) != coll:
                fails += 1
                print(f"    COLLAPSE FAIL a={a} v={v}")
    return n, fails, None

# ---------------- G7: TAIL-5TERM + vanishing fronts ----------------
@gate("G7_tail5term_fronts")
def g7():
    n = 0; fails = 0
    for a in range(6, 51):
        for v in range(2, 13):
            M = Mval(a, v)
            r = (a - 1) - M * (v + 1)
            c = v - r
            B = a - 1 + c - M
            for u in range(0, min(a + 2, 16)):
                t = M + 1 + u
                N = t * (v + 1); tv = t * v
                P = prodr(N - j for j in range(4, a))
                R3 = prodr(N - j for j in range(1, 4))
                Q3 = prodr(tv - i for i in range(0, 4))
                Q2 = prodr(tv - i for i in range(0, 3))
                t5 = prodr(tv - i for i in range(0, a))
                t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
                bracket = 4 * Q3 + 2 * (t - 1) * t * Q2 + t * R3 * ((M - 2) * v + r - u)
                ident = P * bracket - 2 * t5 - t6
                n += 1
                if ident != Num(a, t, v):
                    fails += 1
                    if fails <= 5:
                        print(f"    5TERM FAIL a={a} v={v} u={u}")
                # fronts
                n += 2
                pred5 = (0 <= B + u * v <= a - 1)
                if (t5 == 0) != pred5:
                    fails += 1
                    print(f"    FRONT5 FAIL a={a} v={v} u={u}")
                pred6 = (0 <= B + u * v <= a - 2) or (t == 1)
                if (t6 == 0) != pred6:
                    fails += 1
                    print(f"    FRONT6 FAIL a={a} v={v} u={u}")
    return n, fails, None

# ---------------- G8: G-STEP census ----------------
@gate("G8_gstep_census")
def g8():
    n = 0; fails = 0
    worst = None
    for a in range(6, 81):
        for v in range(2, 21):
            M = Mval(a, v)
            s0 = Num(a, M + 1, v)
            s1 = Num(a, M + 2, v)
            n += 1
            if s0 <= 0:
                fails += 1
                print(f"    BFP VIOLATION a={a} v={v}")
                continue
            if s1 <= (M + 2) * s0:
                fails += 1
                print(f"    G-STEP VIOLATION a={a} v={v}: s1={s1} (M+2)s0={(M+2)*s0}")
            margin = Fraction(s1, s0) - (M + 2)
            if worst is None or margin < worst[0]:
                worst = (margin, a, v, M)
    return n, fails, {"worst_margin": [str(worst[0]), worst[1], worst[2], worst[3]]}

# ---------------- G9: conditional positivity (dominance corollary) ----
@gate("G9_conditional_positivity")
def g9():
    n = 0; fails = 0
    crossings = {}
    for a in range(6, 41):
        for v in range(2, 11):
            M = Mval(a, v)
            row0 = [direct_d(a, v, M + 1 + m, 0) for m in range(0, a - M + 1)]
            n0 = next((m for m in range(len(row0)) if row0[m] < 0), None)
            crossings[f"{a},{v}"] = n0
            if n0 is None:
                continue
            # all rows: columns n < n0 must be positive; n*(p) >= n0
            for p in range(0, M + 2):
                nstar = None
                for nn in range(1, a + 2 - p):
                    if p + nn > a + 1 or nn > a - M:
                        continue
                    val = direct_d(a, v, p + nn, M + 1 - p)
                    if val < 0:
                        nstar = nn
                        break
                n += 1
                if nstar is not None and nstar < n0:
                    fails += 1
                    print(f"    ORDER FAIL a={a} v={v} p={p}: n*={nstar} < n0={n0}")
    return n, fails, None

# ---------------- G10: published regressions ----------------
@gate("G10_regressions")
def g10():
    n = 0; fails = 0
    # SEED-T
    for a in range(6, 40):
        for v in range(2, 12):
            n += 1
            if (Num(a, 4, v) == 0) != (a >= 4 * v + 5):
                fails += 1
                print(f"    SEED-T FAIL a={a} v={v}")
    # m(2)(85) = 72  (m = max{k: d_k(4,v)>0})
    a, v = 85, 2
    row4 = [direct_d(a, v, k, 4) for k in range(0, a + 2)]
    m85 = max(k for k in range(a + 2) if row4[k] > 0)
    n += 1
    if m85 != 72:
        fails += 1
        print(f"    m(2)(85) = {m85} != 72")
    # e(2)(29) = 66
    a, v = 29, 2
    e = max(t for t in range(0, 8 * a + 100) if Num(a, t, v) > 0)
    n += 1
    if e != 66:
        fails += 1
        print(f"    e(2)(29) = {e} != 66")
    # row-0 crossing k* for a=85, v=2 is 75 (published k*(0)(85)=75)
    a, v = 85, 2
    M = Mval(a, v)
    row0 = [direct_d(a, v, M + 1 + m, 0) for m in range(0, a - M + 1)]
    n0 = next((m for m in range(len(row0)) if row0[m] < 0), None)
    n += 1
    if M + 1 + n0 != 75:
        fails += 1
        print(f"    k*(0)(85) = {M+1+n0} != 75")
    # antidiagonal constancy spot (STAIRCASE-EXT)
    for (a, v) in [(30, 2), (40, 3)]:
        M = Mval(a, v)
        vals = {direct_d(a, v, M + 1 - t0, t0) for t0 in range(0, M + 2)}
        n += 1
        if len(vals) != 1 or vals.pop() != Num(a, M + 1, v):
            fails += 1
            print(f"    ANTIDIAG FAIL a={a} v={v}")
    # BFP-ALL spot: Num(M+1) > 0 across shallow M
    for a in range(6, 60):
        for v in range(2, 30):
            M = Mval(a, v)
            n += 1
            if Num(a, M + 1, v) <= 0:
                fails += 1
                print(f"    BFP-ALL FAIL a={a} v={v}")
    return n, fails, None

def main():
    print("verify_tail_binomial.py — provisional K8365 (tail-binomial kit)")
    t0 = time.time()
    g1(); g2(); g3(); g4(); g5(); g6(); g7(); g8(); g9(); g10()
    total = sum(c["checks"] for c in CHECKS.values())
    status = "ALL GATES PASS" if not FAILURES else "GATES FAILED: " + ",".join(FAILURES)
    report = {
        "kit": "caps-m4row-tail-binomial-20261231",
        "generated": datetime.now(timezone.utc).isoformat(),
        "status": status,
        "total_checks": total,
        "gates": CHECKS,
        "seconds_total": round(time.time() - t0, 1),
    }
    print(json.dumps({"status": status, "total_checks": total,
                      "seconds": report["seconds_total"]}, ensure_ascii=False))
    if FAILURES:
        json.dump(report, open("/tmp/tail_binomial_verification_FAIL.json", "w"),
                  indent=1, ensure_ascii=False)
        sys.exit(1)
    json.dump(report, open("output/tail_binomial_verification.json", "w"),
              indent=1, ensure_ascii=False)
    print("report written to output/tail_binomial_verification.json")

if __name__ == "__main__":
    main()
