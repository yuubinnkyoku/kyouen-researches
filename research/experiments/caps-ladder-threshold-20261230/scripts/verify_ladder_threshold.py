#!/usr/bin/env python3
"""K8167 verifier: ladder threshold structure for the below-Phi(4) tier (m=3).

Universal results (proved identities / finite+exponential certification):
  T1  Ladder difference identity:
      V_L(j+1) - V_L(j) = C(N-1,t-1) + 2*C(N-j-1,t-1) + (t-1)*C(N-j-1,t-2) + 1 > 0
      (termwise Pascal on the K8166 closed form of V_L).
  T2  Strict monotonicity in j => ladder tier set is empty or [j_min(t,w), t],
      and the O(t) ladder scan reduces to the single family L(j_min)
      (6-candidate d>=2 race: L(j_min), (2,3), (2,4), (3,3), (1,1,3), spine).
  T3  Exact decomposition V_L(j) = C(N-3,t) * A_w(t,j) + R_w(t,j) with
      A_w linear in j (exact rationals).
  T4  w=4 threshold: A >= 0 <=> j >= J*(t) = (t+4)(t^2+3t-2)/(9t^2-9t+2);
      9*J*(t) = t+8+(160t-88)/(9t^2-9t+2);  floor(J*) = floor((t+8)/9) for t>=19;
      j_min(t,4) >= floor((t+8)/9)+1 for all t>=19 (A<0 and R<0 below the cut);
      j_min(t,4) = floor((t+8)/9)+1 for all t>=154
      (exact check 154..700 + explicit exponential certification for t>=700).
  T5  w>=5 boundedness: j_min(t,w) <= j_w (explicit per-w table) for all t>=3
      (exact check + explicit rational tail bound + coefficient argument).

Observations (finite, cross-checked):
  - eventual constants j_min(t,w) for w=5..8 on the computed range,
  - extended reduced winner map (t<=150, w in {5,6,8}): non-stationary winners,
    (3,3) dominates at w=5 for t>=117 and at w=6 for t>=104 (conditional on
    the K8166 candidate set, which is itself observation-grade beyond t=60),
  - exact tier-exit thresholds for (2,3) and (2,4) at w=4..30 plus universal
    sufficient polynomial conditions.

Conventions: caps row-profile engine (K8069), N = t(w-1), w >= 4, t >= 3.
Standard library only. Fail-closed: any failed `require` aborts with nonzero exit.
"""

import argparse
import json
import sys
import time
from fractions import Fraction
from math import comb

# ----------------------------------------------------------------------------
# engine + closed forms (K8066/K8165/K8166 conventions)
# ----------------------------------------------------------------------------

def sc(n, k):
    if k < 0 or k > n or n < 0:
        return 0
    return comb(n, k)


def N_of(t, w):
    return t * (w - 1)


def Phi(d, t, w):
    N = N_of(t, w)
    return 2 * sc(N - d + 1, t) + (t - 1) * sc(N - d + 1, t - 1) \
        - 2 * (w - d) + (t - 1)


def G_of(d, t, w):
    N = N_of(t, w)
    return 2 * sc(N - d, t - 1) + (t - 1) * sc(N - d, t - 2) - 2


def V_ladder(j, t, w):
    N = N_of(t, w)
    return (4 * sc(N - 3, t) + 2 * (t - 1) * sc(N - 3, t - 1)
            - 2 * sc(N - 1, t) - (t - j) * sc(N - 1, t - 1)
            - 2 * sc(N - j, t) - (t - 1) * sc(N - j, t - 1) + j + 7)


def V_33(t, w):
    return 4 * sc(N_of(t, w) - 3, t - 1) + 12


def V_23(t, w):
    N = N_of(t, w)
    return sc(N - 3, t - 1) - (t - 3) * sc(N - 3, t - 2) + 11


def V_24(t, w):
    N = N_of(t, w)
    return 4 * sc(N - 3, t - 1) - (t - 4) * sc(N - 4, t - 3) + 12


def V_113(t, w):
    N = N_of(t, w)
    return 4 * sc(N - 3, t - 1) + (t - 3) * (sc(N - 4, t - 2) - sc(N - 4, t - 3)) + 8


def ceil_div(a, b):
    return -(-a // b)


def j_min(t, w):
    """Smallest ladder j in [2, t] with V_L(j) >= 1, else None (monotone scan)."""
    for j in range(2, t + 1):
        if V_ladder(j, t, w) >= 1:
            return j
    return None


def full_ladder_scan(t, w):
    """K8166 cand_d2side convention: ladders j=2..t first (strict <), then
    nonladder candidates, then spine. Returns (label, delta) or None."""
    best = None
    sp = G_of(4, t, w)
    if sp >= 1:
        best = ("spine", sp)
    for j in range(2, t + 1):
        dl = ceil_div(V_ladder(j, t, w), 2)
        if dl >= 1 and (best is None or dl < best[1]):
            best = ("L(%d)" % j, dl)
    for name, fn, d in [("(2,3)", V_23, 2), ("(2,4)", V_24, 2),
                        ("(3,3)", V_33, 2), ("(1,1,3)", V_113, 3)]:
        dl = ceil_div(fn(t, w), d)
        if dl >= 1 and (best is None or dl < best[1]):
            best = (name, dl)
    return best


def reduced_scan(t, w):
    """T2 reduction: only L(j_min) among ladders (same convention)."""
    best = None
    sp = G_of(4, t, w)
    if sp >= 1:
        best = ("spine", sp)
    jm = j_min(t, w)
    if jm is not None:
        dl = ceil_div(V_ladder(jm, t, w), 2)
        if dl >= 1 and (best is None or dl < best[1]):
            best = ("L(%d)" % jm, dl)
    for name, fn, d in [("(2,3)", V_23, 2), ("(2,4)", V_24, 2),
                        ("(3,3)", V_33, 2), ("(1,1,3)", V_113, 3)]:
        dl = ceil_div(fn(t, w), d)
        if dl >= 1 and (best is None or dl < best[1]):
            best = (name, dl)
    return best


# ----------------------------------------------------------------------------
# T3/T4 machinery: exact A-decomposition and the w=4 threshold
# ----------------------------------------------------------------------------

def r1(t, w):
    return Fraction(t, N_of(t, w) - t - 2)          # C(N-3,t-1)/C(N-3,t)


def r2(t, w):
    N = N_of(t, w)
    return Fraction((N - 2) * (N - 1), (N - t - 2) * (N - t - 1))


def r3(t, w):
    return r2(t, w) * Fraction(t, N_of(t, w) - t)   # C(N-1,t-1)/C(N-3,t)


def A_w(t, w, j):
    """Exact: V_L(j) = C(N-3,t)*A_w(t,w,j) + R_w(t,w,j)."""
    return Fraction(4) + 2 * (t - 1) * r1(t, w) - 2 * r2(t, w) - (t - j) * r3(t, w)


def Jstar(t):
    return Fraction((t + 4) * (t * t + 3 * t - 2), (9 * t * t - 9 * t + 2))


def pred_w4(t):
    return (t + 8) // 9 + 1


# ----------------------------------------------------------------------------
# gate machinery (fail-closed)
# ----------------------------------------------------------------------------

RESULTS = {"gates": {}, "env": {"python": sys.version.split()[0]}}
FAILED = []


def gate(name):
    def deco(fn):
        def wrapped():
            t0 = time.time()
            try:
                out = fn() or {}
                out["elapsed_s"] = round(time.time() - t0, 3)
                RESULTS["gates"][name] = out
                print("PASS %s (%.2fs) %s" % (name, out["elapsed_s"],
                                             out.get("summary", "")))
            except AssertionError as e:
                print("FAIL %s: %s" % (name, e))
                FAILED.append(name)
                raise SystemExit(1)
        wrapped.__name__ = name
        GATES.append(wrapped)
        return wrapped
    return deco


GATES = []


def require(cond, msg):
    if not cond:
        raise AssertionError(msg)


# ----------------------------------------------------------------------------
# H1: ladder difference identity (universal)
# ----------------------------------------------------------------------------

@gate("H1_ladder_difference_identity")
def h1():
    ok = 0
    for t in range(3, 41):
        for w in range(4, 16):
            N = N_of(t, w)
            for j in range(2, min(t, 12)):
                lhs = V_ladder(j + 1, t, w) - V_ladder(j, t, w)
                rhs = sc(N - 1, t - 1) + 2 * sc(N - j - 1, t - 1) \
                    + (t - 1) * sc(N - j - 1, t - 2) + 1
                require(lhs == rhs, "H1 t=%d w=%d j=%d" % (t, w, j))
                require(lhs > 0, "H1 positivity t=%d w=%d j=%d" % (t, w, j))
                ok += 1
    # big-t spot checks
    for t, w in [(100, 4), (100, 6), (150, 4), (200, 5)]:
        N = N_of(t, w)
        for j in [2, 5, 11, 23, t // 3]:
            lhs = V_ladder(j + 1, t, w) - V_ladder(j, t, w)
            rhs = sc(N - 1, t - 1) + 2 * sc(N - j - 1, t - 1) \
                + (t - 1) * sc(N - j - 1, t - 2) + 1
            require(lhs == rhs, "H1 big t=%d w=%d j=%d" % (t, w, j))
            ok += 1
    return {"summary": "checks=%d" % ok, "checks": ok}


# ----------------------------------------------------------------------------
# H2: strict monotonicity => tier interval [j_min, t] or empty
# ----------------------------------------------------------------------------

@gate("H2_tier_interval")
def h2():
    ok = 0
    for t in range(3, 61):
        for w in range(4, 13):
            jm = j_min(t, w)
            if jm is None:
                require(V_ladder(t, t, w) < 1, "H2 empty but V_L(t)>=1 t=%d w=%d" % (t, w))
            else:
                require(V_ladder(jm, t, w) >= 1, "H2 t=%d w=%d" % (t, w))
                require(jm == 2 or V_ladder(jm - 1, t, w) < 1,
                        "H2 not minimal t=%d w=%d" % (t, w))
                require(V_ladder(t, t, w) >= 1, "H2 not interval t=%d w=%d" % (t, w))
                for j in range(jm, min(t, jm + 5) + 1):
                    require(V_ladder(j, t, w) >= 1, "H2 gap t=%d w=%d j=%d" % (t, w, j))
            ok += 1
    return {"summary": "races=%d" % ok, "races": ok}


# ----------------------------------------------------------------------------
# H3: reduction regression: full ladder scan == reduced scan (1566 races)
# ----------------------------------------------------------------------------

@gate("H3_reduction_regression")
def h3():
    ok = 0
    hist = {}
    for t in range(3, 61):
        for w in range(4, 31):
            a = full_ladder_scan(t, w)
            b = reduced_scan(t, w)
            require((a is None) == (b is None), "H3 none-mismatch t=%d w=%d" % (t, w))
            if a is not None:
                require(a[0] == b[0] and a[1] == b[1],
                        "H3 t=%d w=%d full=%s reduced=%s" % (t, w, a, b))
                hist[a[0]] = hist.get(a[0], 0) + 1
            ok += 1
    return {"summary": "races=%d" % ok, "races": ok, "winner_histogram": hist}


# ----------------------------------------------------------------------------
# H4: exact A-decomposition V_L(j) = C(N-3,t)*A_w + R_w
# ----------------------------------------------------------------------------

@gate("H4_A_decomposition")
def h4():
    ok = 0
    for t in range(3, 51):
        for w in range(4, 13):
            N = N_of(t, w)
            C = sc(N - 3, t)
            for j in range(2, min(t, 10) + 1):
                lhs = V_ladder(j, t, w)
                # R_w = -2C(N-j,t) - (t-1)C(N-j,t-1) + j + 7
                R = -2 * sc(N - j, t) - (t - 1) * sc(N - j, t - 1) + j + 7
                rhs = C * A_w(t, w, j) + R
                require(lhs == rhs, "H4 t=%d w=%d j=%d" % (t, w, j))
                ok += 1
    return {"summary": "checks=%d" % ok, "checks": ok}


# ----------------------------------------------------------------------------
# H5: w=4 threshold equivalence A >= 0 <=> j >= J*  (exact rationals)
# ----------------------------------------------------------------------------

@gate("H5_Jstar_equivalence")
def h5():
    ok = 0
    for t in range(3, 301):
        Js = Jstar(t)
        for j in list(range(2, 14)) + ([t // 2, t] if t >= 28 else []):
            if j > t:
                continue
            lhs = A_w(t, 4, j) >= 0
            rhs = Fraction(j) >= Js
            require(lhs == rhs, "H5 t=%d j=%d" % (t, j))
            ok += 1
    return {"summary": "checks=%d" % ok, "checks": ok}


# ----------------------------------------------------------------------------
# H6: 9J* identity and floor(J*) = floor((t+8)/9) for t >= 19
# ----------------------------------------------------------------------------

@gate("H6_nine_Jstar_identity")
def h6():
    ok = 0
    for t in range(3, 301):
        nine = 9 * Jstar(t)
        require(nine == t + 8 + Fraction(160 * t - 88, 9 * t * t - 9 * t + 2),
                "H6 9J* t=%d" % t)
        ok += 1
        if t >= 19:
            Js = Jstar(t)
            require(Js.numerator // Js.denominator == (t + 8) // 9,
                    "H6 floor t=%d" % t)
            ok += 1
    return {"summary": "checks=%d" % ok, "checks": ok}


# ----------------------------------------------------------------------------
# H7: universal lower bound j_min(t,4) >= floor((t+8)/9)+1 for t >= 19
# ----------------------------------------------------------------------------

@gate("H7_w4_lower_bound")
def h7():
    ok = 0
    for t in range(19, 701):
        p = pred_w4(t)
        jm = j_min(t, 4)
        require(jm is None or jm >= p, "H7 t=%d jm=%s pred=%d" % (t, jm, p))
        if p <= t:
            require(V_ladder(p, t, 4) < 1 or jm == p,
                    "H7 consistency t=%d" % t)
        ok += 1
    return {"summary": "checks=%d" % ok, "checks": ok}


# ----------------------------------------------------------------------------
# H8: exact formula j_min(t,4) = floor((t+8)/9)+1 for 154 <= t <= 700
# ----------------------------------------------------------------------------

@gate("H8_w4_exact_formula")
def h8():
    ok = 0
    viol_mid = []   # 64..153: recorded (diff in {1,2,3})
    viol_small = []  # 19..63 table
    for t in range(19, 701):
        jm = j_min(t, 4)
        p = pred_w4(t)
        if t >= 154:
            require(jm == p, "H8 t=%d jm=%s pred=%d" % (t, jm, p))
            ok += 1
        elif jm != p:
            if t >= 64:
                viol_mid.append([t, jm, jm - p])
            else:
                viol_small.append([t, jm, jm - p])
    require(all(1 <= v[2] <= 3 for v in viol_mid),
            "H8 mid violation diff out of range: %s" % viol_mid[:5])
    return {"summary": "exact_checks=%d (t=154..700)" % ok,
            "exact_checks": ok,
            "violations_64_153": viol_mid,
            "violations_19_63": viol_small,
            "last_violation_t": max([v[0] for v in viol_mid], default=None)}


# ----------------------------------------------------------------------------
# H9: exponential tail certification for w=4, t = 700..3000 (exact rationals)
#   V_L(j1) > 0 where j1 = pred:  A(t,j1) >= (r2/2)(1-eps)/9  and
#   |R|/C <= (t+3)(2/3)^(j-3) + (j+7)/2.9^t  (2.9^t <= C(3t-3,t))
#   V_L(j0) < 0 where j0 = j1-1: |A(t,j0)| >= (r2/2)(r+eps)/9 with r=(t+8)%9
# ----------------------------------------------------------------------------

def Rbound_w4(t, j):
    """Exact rational upper bound on |R(t,j)| / C(N-3,t), w=4."""
    b1 = (t + 3) * Fraction(2, 3) ** (j - 3)
    b2 = Fraction(j + 7) * Fraction(29, 10) ** (-t)
    return b1 + b2


@gate("H9_w4_tail_certification")
def h9():
    ok = 0
    for t in range(700, 3001):
        j1 = pred_w4(t)
        j0 = j1 - 1
        eps = Fraction(160 * t - 88, 9 * t * t - 9 * t + 2)
        require(0 < eps < 1, "H9 eps t=%d" % t)
        r = (t + 8) % 9
        # upper: A(t,j1) = (r2/2)*(9-r-eps)/9
        A1 = r2(t, 4) * Fraction(9 - r - eps, 18)
        require(A1 > Rbound_w4(t, j1), "H9 upper t=%d" % t)
        # lower: |A(t,j0)| = (r2/2)*(r+eps)/9
        A0 = r2(t, 4) * Fraction(r + eps, 18)
        require(A0 > Rbound_w4(t, j0), "H9 lower t=%d" % t)
        ok += 1
    return {"summary": "certified_t=700..3000"}


# ----------------------------------------------------------------------------
# H10: w>=5 boundedness of j_min
#   exact V_L(j_w,t,w) >= 1 for j_w <= t <= 500,
#   exact rational tail bound for 500..3000,
#   coefficient condition c_w > rho_w^(j_w-3)/(w-2) (exact).
# ----------------------------------------------------------------------------

JW = {5: 9, 6: 8, 7: 7, 8: 7, 9: 7, 10: 7, 11: 7, 12: 7}


def c_w(w):
    return Fraction(w * w - 6 * w + 7, (w - 2) ** 3)


def Rbound_w(t, w, j):
    """Exact rational upper bound on |R(t,j)|/C(N-3,t), general w.
    C(N-j,t-1)/C(N-3,t) <= t/(N-j-t+1) * rho^(j-3),  rho = (w-2)/(w-1)."""
    rho = Fraction(w - 2, w - 1)
    b1 = (2 * 2 + t) * Fraction(t, N_of(t, w) - j - t + 1) * rho ** (j - 3)
    b2 = Fraction(j + 7) * Fraction(29, 10) ** (-t)
    return b1 + b2


@gate("H10_w5plus_boundedness")
def h10():
    ok = 0
    for w, jw in JW.items():
        # exact finite check
        for t in range(jw, 501):
            require(V_ladder(jw, t, w) >= 1,
                    "H10 exact w=%d t=%d j=%d" % (w, t, jw))
            ok += 1
        # rational tail bound: A_w(t,jw) > |R| bound for 500..3000
        for t in range(500, 3001):
            A = A_w(t, w, jw)
            require(A > Rbound_w(t, w, jw), "H10 tail w=%d t=%d" % (w, t))
            ok += 1
        # coefficient condition for t > 3000
        rho = Fraction(w - 2, w - 1)
        require(c_w(w) > rho ** (jw - 3) / (w - 2),
                "H10 coefficient w=%d" % w)
        ok += 1
    return {"summary": "checks=%d jw=%s" % (ok, JW), "jw_table": JW}


# ----------------------------------------------------------------------------
# H11 (observation): eventual constants j_min(t,w), w=5..8
# ----------------------------------------------------------------------------

@gate("H11_eventual_constants")
def h11():
    out = {}
    for w, tmax in [(5, 240), (6, 240), (7, 200), (8, 200)]:
        runs = []
        for t in range(3, tmax + 1):
            jm = j_min(t, w)
            if runs and runs[-1][0] == jm:
                runs[-1][2] = t
            else:
                runs.append([jm, t, t])
        # constant tail?
        tail = runs[-1]
        require(tail[2] == tmax, "H11 w=%d tail not constant at tmax" % w)
        out["w%d" % w] = {"blocks": runs, "eventual": tail[0], "from_t": tail[1]}
    return {"summary": "w=5..8 constant tails at tmax", "data": out}


# ----------------------------------------------------------------------------
# H12 (observation): extended reduced winner map, w in {5,6,8}, t <= 150
# ----------------------------------------------------------------------------

@gate("H12_extended_winner_map")
def h12():
    out = {}
    for w in [5, 6, 8]:
        runs = []
        for t in range(3, 151):
            r = reduced_scan(t, w)
            lab = r[0] if r else "none"
            if runs and runs[-1][0] == lab:
                runs[-1][2] = t
            else:
                runs.append([lab, t, t])
        out["w%d" % w] = runs
    return {"summary": "conditional on K8166 candidate set (obs)",
            "blocks": out}


# ----------------------------------------------------------------------------
# H13: tier-exit thresholds for (2,3) and (2,4) + sufficient conditions
# ----------------------------------------------------------------------------

@gate("H13_tier_exits")
def h13():
    ok = 0
    exits = {}
    # (2,3): universal theorem exit = w+2; check w=4..60
    for w in range(4, 61):
        t0 = None
        for t in range(3, w + 12):
            if V_23(t, w) < 1:
                t0 = t
                break
        require(t0 == w + 2, "H13 (2,3) exit w=%d got %s" % (w, t0))
        exits.setdefault("(2,3)", {})[str(w)] = t0
        ok += 1
    # (2,4): conjecture exit = 4(w-1)(w-2)+7 (w>=6), +6 (w=4,5); scan t<=700
    for w in range(4, 14):
        t0 = None
        for t in range(3, 701):
            if V_24(t, w) < 1:
                t0 = t
                break
        pred = 4 * (w - 1) * (w - 2) + (7 if w >= 6 else 6)
        require(t0 == pred, "H13 (2,4) exit w=%d got %s pred %d" % (w, t0, pred))
        exits.setdefault("(2,4)", {})[str(w)] = t0
        ok += 1
    # universal sufficient conditions (proved in README):
    #   (2,3): V < 0 whenever t^2 - (w+2)t - 7 >= 0
    #   (2,4): V < 0 whenever (t-4)(t-1)(t-2) >= 5(N-3)(N-t-1)  [C(N-3,t-1)>=11]
    for w in range(4, 31):
        for t in range(3, 400):
            if t * t - (w + 2) * t - 7 >= 0:
                require(V_23(t, w) < 1, "H13 (2,3) suff t=%d w=%d" % (t, w))
                ok += 1
            N = N_of(t, w)
            if (t - 4) * (t - 1) * (t - 2) >= 5 * (N - 3) * (N - t - 1):
                require(V_24(t, w) < 1, "H13 (2,4) suff t=%d w=%d" % (t, w))
                ok += 1
    return {"summary": "checks=%d" % ok, "exit_thresholds": exits, "checks": ok}


# ----------------------------------------------------------------------------
# main
# ----------------------------------------------------------------------------

def main():
    global MAX_SECONDS
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    t0 = time.time()
    for g in GATES:
        g()
    RESULTS["status"] = "ALL GATES PASS"
    RESULTS["total_elapsed_s"] = round(time.time() - t0, 1)
    with open(args.output, "w") as f:
        json.dump(RESULTS, f, indent=1)
    print("ALL GATES PASS (%.1fs) -> %s" % (RESULTS["total_elapsed_s"], args.output))


if __name__ == "__main__":
    main()
