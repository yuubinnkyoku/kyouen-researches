#!/usr/bin/env python3
"""verify_dt_wmonotone.py â machine cross-check for K8179 (D_t w-monotonicity).

Fail-closed verifier: every gate must pass; any failure exits 1 and the
output JSON records status "fail". Standard library only.

Theorem under test (hand proof in README.md; this script is the machine
witness / regression harness, NOT the proof):
  For all t >= 4, w >= 4 (N = t(w-1)):
    D_t(w) := S(1,t,w) - 2*Phi(4,t,w) satisfies D_t(w+1) < D_t(w),
    with decrement >= 4, hence deficit -D_t >= -D_t(4) + 4(w-4) and the
    gap Phi(4) - B(1,t) is strictly increasing in w (step >= 2).

Gates:
  G1  engine regression: closed form of D_t matches engine S(1,t)-2*Phi(4)
  G2  Vandermonde decomposition Delta = sum_j C(t,j) F_j (exact)
  G3  Lemma-F rewrite identity (Pascal hockey-stick form)
  G4  Lemma-F signs: F_t = 0, F_{t-1} = 11-3t < 0, all F_j <= 0
  G5  inequality steps used in the hand proof
  G6  main claim direct: strict decrease, decrement >= 4
  G7  corollaries: deficit growth, gap strictly increasing, gap >= gap4 + 2(w-4)
  G8  observation (NOT a claim): general-j tier-deepening on a grid
  G9  K8170 regression: D_t < 0 and t=4 closed form 2N-19-C(N-4,3)
"""
import json, sys, itertools
from math import comb

def C(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return comb(n, k)

# --- engine (K8069 conventions; raw_S/B/Phi, N=t(w-1)) ---
def Phi(d, t, w):
    N = t * (w - 1)
    return 2 * C(N - d + 1, t) + (t - 1) * C(N - d + 1, t - 1) - 2 * (w - d) + (t - 1)

def S_ladder(j, t, w):
    # K8169 Lemma L closed form for raw S(j,t,w)
    N = t * (w - 1)
    return (2 * C(N - j, t) + (t - 1) * C(N - j, t - 1) + 2 * C(N - 1, t)
            + (t - j) * C(N - 1, t - 1) - 4 * (w - 2) + 2 * t - 1 - j)

def D_engine(t, w):
    # label (1,t): ladder index j = t (K8069 label convention)
    return S_ladder(t, t, w) - 2 * Phi(4, t, w)

def D_closed(t, w):
    N = t * (w - 1)
    return (2 * C(N - t, t) + (t - 1) * C(N - t, t - 1) + 2 * C(N - 1, t)
            - 4 * C(N - 3, t) - 2 * (t - 1) * C(N - 3, t - 1) - t - 7)

def F_j(j, t, w):
    N = t * (w - 1); k = t - j
    return (2 * C(N - t, k) + 2 * C(N - 1, k) - 4 * C(N - 3, k)
            + (t - 1) * C(N - t, k - 1) - 2 * (t - 1) * C(N - 3, k - 1))

def F_rewrite(j, t, w):
    N = t * (w - 1); k = t - j; a = N - t; b = N - 3
    return ((t - 1) * C(a, k - 1) - 2 * sum(C(m, k - 1) for m in range(a, b))
            - 2 * (t - 3) * C(b, k - 1) + 2 * C(b, k - 2))

def D_gen(j, t, w):
    N = t * (w - 1)
    return (2 * C(N - j, t) + (t - 1) * C(N - j, t - 1) + 2 * C(N - 1, t)
            - 4 * C(N - 3, t) + (t - j) * C(N - 1, t - 1)
            - 2 * (t - 1) * C(N - 3, t - 1) - j - 7)

def main():
    gates = {}
    ok = True

    # G1 engine regression
    bad = 0; checked = 0
    for t in range(4, 13):
        for w in range(4, 11):
            checked += 1
            if D_engine(t, w) != D_closed(t, w):
                bad += 1
    # general-j closed form vs S_ladder - 2*Phi(4)
    for t in range(4, 13):
        for j in range(1, t + 1):
            for w in range(4, 11):
                checked += 1
                if D_gen(j, t, w) != S_ladder(j, t, w) - 2 * Phi(4, t, w):
                    bad += 1
    gates["G1_engine_regression"] = {"checked": checked, "failures": bad}
    ok &= bad == 0

    # G2 Vandermonde decomposition
    bad = 0; checked = 0
    for t in range(4, 31):
        for w in range(4, 35):
            N = t * (w - 1)
            delta = D_closed(t, w + 1) - D_closed(t, w)
            dec = sum(C(t, j) * F_j(j, t, w) for j in range(1, t + 1))
            checked += 1
            if delta != dec:
                bad += 1
    gates["G2_vandermonde_decomposition"] = {"checked": checked, "failures": bad}
    ok &= bad == 0

    # G3 Lemma-F rewrite identity
    bad = 0; checked = 0
    for t in range(4, 40):
        for w in range(4, 30):
            for j in range(1, t + 1):
                checked += 1
                if F_j(j, t, w) != F_rewrite(j, t, w):
                    bad += 1
    gates["G3_F_rewrite_identity"] = {"checked": checked, "failures": bad}
    ok &= bad == 0

    # G4 Lemma-F signs
    bad = 0; special = 0; checked = 0
    for t in range(4, 70):
        for w in range(4, 50):
            for j in range(1, t + 1):
                checked += 1
                v = F_j(j, t, w)
                if v > 0:
                    bad += 1
                if j == t and v != 0:
                    special += 1
                if j == t - 1 and v != 11 - 3 * t:
                    special += 1
    gates["G4_F_signs"] = {"checked": checked, "positive_F": bad, "special_value_failures": special}
    ok &= (bad == 0 and special == 0)

    # G5 inequality steps
    bad = 0
    for t in range(4, 200):
        if 11 - 3 * t >= 0: bad += 1          # F_{t-1} < 0 needs t>=4
        if t >= 5 and 2 * t * t - 7 * t + 2 <= 0: bad += 1  # (t-3)(b-k+2)>k-1
    for t in range(4, 60):                      # t=4 step: 3k < N+1, k<=3, N>=12
        for w in range(4, 40):
            N = t * (w - 1)
            for k in range(2, t):
                if 3 * k >= N + 1: bad += 1
    gates["G5_inequality_steps"] = {"failures": bad}
    ok &= bad == 0

    # G6 main claim direct
    bad = 0; badstep = 0; checked = 0
    for t in range(4, 50):
        prev = None
        for w in range(4, 60):
            d = D_closed(t, w)
            if prev is not None:
                checked += 1
                if d >= prev: bad += 1
                if prev - d < 4: badstep += 1
            prev = d
    gates["G6_strict_decrease"] = {"steps_checked": checked, "non_decreasing": bad, "decrement_lt_4": badstep}
    ok &= (bad == 0 and badstep == 0)

    # G7 corollaries
    badD = 0; badGap = 0; badG2 = 0
    for t in range(4, 45):
        d4 = D_closed(t, 4)
        g0 = Phi(4, t, 4) - (2 * Phi(4, t, 4) + d4) // 2
        prevGap = None
        for w in range(4, 55):
            d = D_closed(t, w)
            if -d < -d4 + 4 * (w - 4): badD += 1
            gap = Phi(4, t, w) - (2 * Phi(4, t, w) + d) // 2
            if prevGap is not None and gap <= prevGap: badGap += 1
            if gap < g0 + 2 * (w - 4): badG2 += 1
            prevGap = gap
    gates["G7_corollaries"] = {"deficit_growth_failures": badD,
                               "gap_nonincrease_failures": badGap,
                               "gap_lower_bound_failures": badG2}
    ok &= (badD == 0 and badGap == 0 and badG2 == 0)

    # G8 observation: general-j tier deepening (observation grade, not a claim)
    viol = 0; checked = 0
    for t in range(4, 26):
        for j in range(2, t + 1):
            for w in range(4, 50):
                if D_gen(j, t, w) < 0:
                    checked += 1
                    if D_gen(j, t, w + 1) >= D_gen(j, t, w):
                        viol += 1
    gates["G8_tier_deepening_observation"] = {"tier_members_checked": checked, "violations": viol}

    # G9 K8170 regression
    bad = 0
    for w in range(4, 60):
        N = 4 * (w - 1)
        if D_closed(4, w) != 2 * N - 19 - C(N - 4, 3): bad += 1
    for t in range(4, 50):
        for w in range(4, 40):
            if D_closed(t, w) >= 0: bad += 1
    gates["G9_K8170_regression"] = {"failures": bad}
    ok &= bad == 0

    result = {
        "status": "pass" if ok else "fail",
        "kit": "caps-dt-wmonotone-20261230",
        "claim": "K8179: for all t>=4, w>=4: D_t(w+1) < D_t(w) with decrement >= 4 (hand proof; machine cross-check)",
        "gates": gates,
    }
    print(json.dumps(result, indent=2))
    with open("output_dt_wmonotone.json", "w") as f:
        json.dump(result, f, indent=2)
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
