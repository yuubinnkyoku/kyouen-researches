#!/usr/bin/env python3
"""verify_tier_levels.py â machine cross-check for K8181 (general-j tier levels).

Fail-closed verifier, standard library only. Any gate failure exits 1.

Claims under test (hand proofs in README.md):
  SJ  D_2 = 5C(N-3,t-1)+(3t-3)C(N-3,t-2)+(t-2)C(N-3,t-3)-9 > 0
      D_3 = 2C(N-3,t-1)+(2t-4)C(N-3,t-2)+(t-3)C(N-3,t-3)-10 > 0   (all t>=4, w>=4)
  TS  S(j) strictly decreasing in j  =>  tier set in j is a suffix with j0 >= 4
  LI  level identities: F(0)=0, F(1)=11-3j, F(t)=D_j+j+7,
      D_j(w+1) = sum_k C(t,k)F(k) - j - 7,  Delta_j = sum_{k<=t-1} C(t,k)F(k)
  LC  criterion: F non-increasing on k in [0,t-1] and j>=4
      =>  Delta_j < 0 and D_j(w+1) < 0  (deepening + tier persistence)
  Observations (NOT universal claims):
  LM  tier member => F non-increasing on [0,t-1]  (grid, 0 violations)
  RM  region map: j=4 all-levels from w=t-1, tier from w=t; j>=6 from w=4
"""
import json, sys
from math import comb

def C(n, k):
    if k < 0 or n < 0 or k > n:
        return 0
    return comb(n, k)

def Phi(d, t, w):
    N = t * (w - 1)
    return 2 * C(N - d + 1, t) + (t - 1) * C(N - d + 1, t - 1) - 2 * (w - d) + (t - 1)

def S_ladder(j, t, w):
    N = t * (w - 1)
    return (2 * C(N - j, t) + (t - 1) * C(N - j, t - 1) + 2 * C(N - 1, t)
            + (t - j) * C(N - 1, t - 1) - 4 * (w - 2) + 2 * t - 1 - j)

def D_gen(j, t, w):
    N = t * (w - 1)
    return (2 * C(N - j, t) + (t - 1) * C(N - j, t - 1) + 2 * C(N - 1, t)
            - 4 * C(N - 3, t) + (t - j) * C(N - 1, t - 1)
            - 2 * (t - 1) * C(N - 3, t - 1) - j - 7)

def Fgen(j, t, w, k):
    N = t * (w - 1)
    return (2 * C(N - j, k) + (t - 1) * C(N - j, k - 1) + 2 * C(N - 1, k)
            - 4 * C(N - 3, k) + (t - j) * C(N - 1, k - 1)
            - 2 * (t - 1) * C(N - 3, k - 1))

def D2_closed(t, w):
    N = t * (w - 1)
    return 5 * C(N - 3, t - 1) + (3 * t - 3) * C(N - 3, t - 2) + (t - 2) * C(N - 3, t - 3) - 9

def D3_closed(t, w):
    N = t * (w - 1)
    return 2 * C(N - 3, t - 1) + (2 * t - 4) * C(N - 3, t - 2) + (t - 3) * C(N - 3, t - 3) - 10

def main():
    gates = {}
    ok = True

    # H1 engine regression (D_gen = S_ladder - 2*Phi(4))
    bad = 0; checked = 0
    for t in range(4, 16):
        for j in range(2, t + 1):
            for w in range(4, 12):
                checked += 1
                if D_gen(j, t, w) != S_ladder(j, t, w) - 2 * Phi(4, t, w):
                    bad += 1
    gates["H1_engine_regression"] = {"checked": checked, "failures": bad}
    ok &= bad == 0

    # H2/H3 closed-form identities
    b2 = b3 = 0
    for t in range(4, 45):
        for w in range(4, 50):
            if D_gen(2, t, w) != D2_closed(t, w): b2 += 1
            if D_gen(3, t, w) != D3_closed(t, w): b3 += 1
    gates["H2_D2_closed_form"] = {"failures": b2}
    gates["H3_D3_closed_form"] = {"failures": b3}
    ok &= (b2 == 0 and b3 == 0)

    # H4 positivity + term monotonicity (hand proof: each term minimized at t=4,w=4)
    bad = 0
    for t in range(4, 45):
        for w in range(4, 50):
            if D2_closed(t, w) < 753: bad += 1
            if D3_closed(t, w) < 311: bad += 1
    # boundary values
    if D2_closed(4, 4) != 753 or D3_closed(4, 4) != 311: bad += 1
    # term monotonicity in (t,w): C(N-3,t-r) nondecreasing stepwise
    for t in range(4, 30):
        for w in range(4, 40):
            N = t * (w - 1)
            for r in (1, 2, 3):
                if C(N - 3 + t, t - r) < C(N - 3, t - r): bad += 1   # w step
                if C((t + 1) * (w - 1) - 3, t + 1 - r) < C(N - 3, t - r): bad += 1  # t step
    gates["H4_positivity"] = {"failures": bad}
    ok &= bad == 0

    # H5 S(j) strictly decreasing in j
    bad = 0
    for t in range(4, 30):
        for w in range(4, 40):
            for j in range(2, t):
                if S_ladder(j, t, w) <= S_ladder(j + 1, t, w): bad += 1
    gates["H5_ladder_strict_decreasing_j"] = {"failures": bad}
    ok &= bad == 0

    # H6 level identities
    bad = 0; checked = 0
    for t in range(4, 26):
        for j in range(2, t + 1):
            for w in range(4, 40):
                checked += 1
                if Fgen(j, t, w, 0) != 0: bad += 1
                if Fgen(j, t, w, 1) != 11 - 3 * j: bad += 1
                if Fgen(j, t, w, t) != D_gen(j, t, w) + j + 7: bad += 1
                if D_gen(j, t, w + 1) != sum(C(t, k) * Fgen(j, t, w, k) for k in range(0, t + 1)) - j - 7: bad += 1
                if D_gen(j, t, w + 1) - D_gen(j, t, w) != sum(C(t, k) * Fgen(j, t, w, k) for k in range(0, t)): bad += 1
    gates["H6_level_identities"] = {"checked": checked, "failures": bad}
    ok &= bad == 0

    # H7 criterion theorem: mono on [0,t-1] & j>=4 => Delta<0 & D(w+1)<0
    bad = 0; checked = 0
    for t in range(4, 35):
        for j in range(4, t + 1):
            for w in range(4, 60):
                v = [Fgen(j, t, w, k) for k in range(0, t)]
                if all(v[i] >= v[i + 1] for i in range(t - 1)):
                    checked += 1
                    d = D_gen(j, t, w + 1) - D_gen(j, t, w)
                    if not (d < 0 and D_gen(j, t, w + 1) < 0): bad += 1
    gates["H7_criterion"] = {"hypothesis_cases": checked, "failures": bad}
    ok &= bad == 0

    # H8 observation LM: tier member => F non-increasing on [0,t-1]
    viol = 0; checked = 0
    for t in range(4, 41):
        for j in range(2, t + 1):
            for w in range(4, 81):
                if D_gen(j, t, w) < 0:
                    checked += 1
                    v = [Fgen(j, t, w, k) for k in range(0, t)]
                    if any(v[i] < v[i + 1] for i in range(t - 1)): viol += 1
    gates["H8_LM_observation"] = {"tier_members_checked": checked, "violations": viol}

    # H9 observation RM: region map spot checks
    rm_bad = []
    for t in range(6, 26):
        # j=4: all-levels from w=t-1, tier from w=t
        for w in range(4, t + 3):
            al = all(Fgen(4, t, w, k) <= 0 for k in range(0, t))
            tier = D_gen(4, t, w) < 0
            if al != (w >= t - 1): rm_bad.append(("j4-alllev", t, w))
            if tier != (w >= t): rm_bad.append(("j4-tier", t, w))
        # j>=7: tier from w=4 (j=6 boundary: w=5 for t>=20, observation)
        for j in range(7, t + 1):
            if not (D_gen(j, t, 4) < 0): rm_bad.append(("j>=7-tier-w4", t, j))
        for j in range(5, t + 1):
            if not (D_gen(j, t, 6) < 0): rm_bad.append(("j>=5-tier-w6", t, j))
    gates["H9_region_map_observation"] = {"spot_failures": len(rm_bad), "examples": rm_bad[:5]}

    # H10 K8179 regression: j=t levels all <= 0 (Lemma F) and Delta <= -4
    bad = 0
    for t in range(4, 40):
        for w in range(4, 40):
            for k in range(0, t):
                if Fgen(t, t, w, k) > 0: bad += 1
            if D_gen(t, t, w + 1) - D_gen(t, t, w) > -4: bad += 1
    gates["H10_K8179_regression"] = {"failures": bad}
    ok &= bad == 0

    result = {
        "status": "pass" if ok else "fail",
        "kit": "caps-tier-levels-20261230",
        "claim": "K8181: small-j closed forms (D2,D3>0), tier-suffix corollary, level identities, level-monotonicity criterion (proved); LM/RM observations",
        "gates": gates,
    }
    print(json.dumps(result, indent=2))
    with open("output_tier_levels.json", "w") as f:
        json.dump(result, f, indent=2)
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
