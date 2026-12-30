#!/usr/bin/env python3
"""
verify_landing_existence.py — fail-closed verifier for Theorem LE (landing
existence, universal) and its corollaries.

KIT: caps-landing-existence-20261230
CLAIM (universal, hand-proved in README.md):
  For all t >= 4, w >= 4:  B(1,t) < Phi(4), hence the landing rung
  j4 = min{j <= t : B(1,j) < Phi(4)} exists (and 4 <= j4 <= t by R3).
  Corollary 1: Theorem L4 (L4 >= Phi(5)) holds UNCONDITIONALLY for t>=4, w>=5
  (K8169 proved it conditional on landing existence).
  Corollary 2: Theorem BT4 (7-candidate assembly) is unconditional for t>=4.

ENGINE CONVENTIONS (K8069/K8086/K8091/K8165/K8169): raw_S/B/Phi, N=t(w-1),
t=q-1, deficit labels, Phi(d) is the exact B-value (S(1^d) = d*Phi(d)).

PROOF BACKBONE (all identities machine-checked here):
  Key identity:  D_t := S(1,t) - 2*Phi(4)
                 = G(2)+G(3) - sum_{d=4}^{t} G(d) - (t-1)[C(N-1,t-1)+3]
    [S(1,t) = S(1,1) - sum_{m=1}^{t-1} Delta_m, Delta_m = G(m+1)+C(N-1,t-1)+3,
     S(1,1) = 2*Phi(2), Phi(2)-Phi(4) = G(2)+G(3)]
  Chain:  sum_{d=4}^{t} G(d) >= G(4)+(t-4)G(t)          (G decreasing)
          (t-1)C(N-1,t-1) - G(2) = (t-3)C(N-2,t-1)+2   (Pascal)
          G(3)-G(4) = 2C(N-4,t-2)+(t-1)C(N-4,t-3)
          (t-3)C(N-2,t-1) >= 2C(N-4,t-2)+(t-1)C(N-4,t-3)  (t>=5; divided form
            (t-3)(N-t-2)/(t-1) >= 2+(t-1)(t-2)/(N-t-1), worst w=4 (N=3t),
            margin 3(t^2-5t+2) >= 0 for t>=5)
          G(t) > 0
  =>  D_t <= -(t-4)G(t) - 3(t-1) - 2 < 0   for t >= 5
  t=4 exact:  D_4 = 2N-19-C(N-4,3) < 0  (f(N)=C(N-4,3)-2N+19 increasing
              for N>=12, f(12)=51>0)
  D_t < 0  <=>  S(1,t) < 2*Phi(4)  <=>  B(1,t) = S(1,t)//2 < Phi(4).

GRADE: universal claims hand-proved; machine gates are regressions of every
identity and inequality step on wide grids + direct claim checks.  A gate
failure means the claim is WRONG (fail-closed).

OUTPUT: JSON to stdout (and file given as argv[1]).
"""

import json
import sys
from fractions import Fraction
from math import comb

# ---------------------------------------------------------------- engine ----

def raw_S(actual, t, w):
    k = sum(actual)
    D = [r for r in actual if r <= t - 1]
    h = len(actual) - len(D)
    s = 0
    for r in D:
        s += 2 * comb(k - r, t) + r * comb(k - r, t - 1) - 2 * h
    return s + sum(D)


def B_label(label, t, w):
    d = len(label)
    actual = [t - a for a in label] + [t] * (w - d)
    return raw_S(actual, t, w) // d


def S_label(label, t, w):
    d = len(label)
    actual = [t - a for a in label] + [t] * (w - d)
    return raw_S(actual, t, w)


def N_of(t, w):
    return t * (w - 1)


def G(d, t, w):
    N = N_of(t, w)
    return 2 * comb(N - d, t - 1) + (t - 1) * comb(N - d, t - 2) - 2


def Phi(d, t, w):
    N = N_of(t, w)
    return (2 * comb(N - d + 1, t) + (t - 1) * comb(N - d + 1, t - 1)
            - 2 * (w - d) + (t - 1))


def S_ladder(j, t, w):
    N = N_of(t, w)
    return (2 * comb(N - j, t) + (t - 1) * comb(N - j, t - 1)
            + 2 * comb(N - 1, t) + (t - j) * comb(N - 1, t - 1)
            - 4 * (w - 2) + 2 * t - 1 - j)


def D(j, t, w):
    return S_ladder(j, t, w) - 2 * Phi(4, t, w)


# ------------------------------------------------------------------ gates ----

class GateFailure(Exception):
    pass


def check(cond, msg):
    if not cond:
        raise GateFailure(msg)


def gate_g1_engine_regression():
    """Champions, ladder closed form, Delta identity, strict decrease."""
    races = 0
    for t in range(3, 9):
        for w in range(4, 8):
            for d in range(2, min(w, 5) + 1):
                check(B_label((1,) * d, t, w) == Phi(d, t, w),
                      f"G1 champion t={t} w={w} d={d}")
            for j in range(1, t + 1):
                check(S_ladder(j, t, w) == S_label((1, j), t, w),
                      f"G1 ladder cf t={t} w={w} j={j}")
            for j in range(1, t):
                N = N_of(t, w)
                delta = S_ladder(j, t, w) - S_ladder(j + 1, t, w)
                check(delta == G(j + 1, t, w) + comb(N - 1, t - 1) + 3,
                      f"G1 Delta t={t} w={w} j={j}")
                check(B_label((1, j), t, w) > B_label((1, j + 1), t, w),
                      f"G1 strict decrease t={t} w={w} j={j}")
            races += 1
    return {"races": races}


def gate_g2_key_identity():
    """D_t = G(2)+G(3)-sum_{d=4}^{t}G(d)-(t-1)[C(N-1,t-1)+3]."""
    races = 0
    for t in range(4, 31):
        for w in range(4, 21):
            N = N_of(t, w)
            rhs = (G(2, t, w) + G(3, t, w)
                   - sum(G(d, t, w) for d in range(4, t + 1))
                   - (t - 1) * (comb(N - 1, t - 1) + 3))
            check(D(t, t, w) == rhs, f"G2 key identity t={t} w={w}")
            races += 1
    return {"races": races}


def gate_g3_chain_identities():
    """(A) (t-1)C(N-1,t-1)-G(2) = (t-3)C(N-2,t-1)+2
       (B) G(3)-G(4) = 2C(N-4,t-2)+(t-1)C(N-4,t-3)"""
    races = 0
    for t in range(4, 31):
        for w in range(4, 21):
            N = N_of(t, w)
            check((t - 1) * comb(N - 1, t - 1) - G(2, t, w)
                  == (t - 3) * comb(N - 2, t - 1) + 2,
                  f"G3 chain A t={t} w={w}")
            check(G(3, t, w) - G(4, t, w)
                  == 2 * comb(N - 4, t - 2) + (t - 1) * comb(N - 4, t - 3),
                  f"G3 chain B t={t} w={w}")
            races += 1
    return {"races": races}


def gate_g4_sum_bound():
    """G decreasing; sum_{d=4}^{t}G(d) >= G(4)+(t-4)G(t); G(t) > 0."""
    races = 0
    for t in range(4, 31):
        for w in range(4, 21):
            for d in range(2, t):
                check(G(d, t, w) >= G(d + 1, t, w),
                      f"G4 G decreasing t={t} w={w} d={d}")
            s = sum(G(d, t, w) for d in range(4, t + 1))
            check(s >= G(4, t, w) + (t - 4) * G(t, t, w),
                  f"G4 sum bound t={t} w={w}")
            check(G(t, t, w) > 0, f"G4 G(t)>0 t={t} w={w}")
            races += 1
    return {"races": races}


def gate_g5_divided_inequality():
    """(t-3)C(N-2,t-1) >= 2C(N-4,t-2)+(t-1)C(N-4,t-3) for t>=5, plus the
    worst-case reduction: both divided sides monotone in N, worst N=3t,
    margin 3(t^2-5t+2) >= 0 for t>=5."""
    races = 0
    for t in range(5, 51):
        for w in range(4, 31):
            N = N_of(t, w)
            check((t - 3) * comb(N - 2, t - 1)
                  >= 2 * comb(N - 4, t - 2) + (t - 1) * comb(N - 4, t - 3),
                  f"G5 integer form t={t} w={w}")
            # divided form monotonicity in N (as exact rationals)
            lhs = Fraction((t - 3) * (N - t - 2), t - 1)
            rhs = Fraction(2) + Fraction((t - 1) * (t - 2), N - t - 1)
            lhs_up = Fraction((t - 3) * (N - t - 2 + t), t - 1)  # N -> N+t
            rhs_up = Fraction(2) + Fraction((t - 1) * (t - 2), N - t - 1 + t)
            check(lhs_up >= lhs, f"G5 lhs increasing t={t} w={w}")
            check(rhs_up <= rhs, f"G5 rhs decreasing t={t} w={w}")
            check(lhs >= rhs, f"G5 divided form t={t} w={w}")
            races += 1
    # worst case N=3t (w=4): margin numerator 3(t^2-5t+2) >= 0, t>=5
    for t in range(5, 1001):
        check(3 * (t * t - 5 * t + 2) >= 0, f"G5 worst-case margin t={t}")
    # and at N=3t the divided inequality is exactly the worst case
    for t in range(5, 60):
        lhs = Fraction((t - 3) * (2 * t - 2), t - 1)
        rhs = Fraction(2) + Fraction((t - 1) * (t - 2), 2 * t - 1)
        check(lhs >= rhs, f"G5 worst case w=4 t={t}")
    return {"races": races}


def gate_g6_t4_closed_form():
    """D_4 = 2N-19-C(N-4,3) < 0; f(N)=C(N-4,3)-2N+19 increasing, f(12)=51."""
    races = 0
    for w in range(4, 61):
        N = N_of(4, w)
        check(D(4, 4, w) == 2 * N - 19 - comb(N - 4, 3),
              f"G6 t=4 closed form w={w}")
        check(D(4, 4, w) < 0, f"G6 t=4 negative w={w}")
        races += 1
    f = lambda N: comb(N - 4, 3) - 2 * N + 19
    check(f(12) == 51, "G6 f(12)=51")
    for N in range(12, 300):
        check(f(N + 1) > f(N), f"G6 f increasing N={N}")
        check(f(N) > 0, f"G6 f positive N={N}")
    return {"races": races}


def gate_g7_claim_direct():
    """D_t < 0 and landing exists with 4 <= j4 <= t (t>=4); t=3 no landing."""
    races = 0
    for t in range(3, 61):
        for w in range(4, 31):
            phi4 = Phi(4, t, w)
            if t >= 4:
                check(D(t, t, w) < 0, f"G7 D_t<0 t={t} w={w}")
                check(B_label((1, t), t, w) < phi4,
                      f"G7 B(1,t)<Phi(4) t={t} w={w}")
            landing = None
            for j in range(1, t + 1):
                if B_label((1, j), t, w) < phi4:
                    landing = j
                    break
            if t == 3:
                check(landing is None, f"G7 t=3 no landing w={w}")
            else:
                check(landing is not None, f"G7 landing exists t={t} w={w}")
                check(4 <= landing <= t, f"G7 4<=j4<=t t={t} w={w}")
            races += 1
    return {"races": races}


def gate_g8_l4_unconditional():
    """L4 >= Phi(5) directly, t>=4, w>=5 (no landing-existence condition)."""
    races = 0
    for t in range(4, 51):
        for w in range(5, 26):
            phi4 = Phi(4, t, w)
            landing = None
            for j in range(1, t + 1):
                if B_label((1, j), t, w) < phi4:
                    landing = j
                    break
            check(landing is not None, f"G8 landing t={t} w={w}")
            check(B_label((1, landing), t, w) >= Phi(5, t, w),
                  f"G8 L4>=Phi(5) t={t} w={w} j4={landing}")
            races += 1
    return {"races": races}


def all_labels(t, w):
    out = []
    def rec(prefix, maxv, left):
        if left == 0:
            out.append(tuple(prefix))
            return
        for a in range(1, maxv + 1):
            rec(prefix + [a], a, left - 1)
    for d in range(1, w + 1):
        rec([], t, d)
    return out


def candidate_set(t, w):
    cands = {}
    ladder = []
    for j in range(1, t + 1):
        if B_label((1, j), t, w) < Phi(4, t, w):
            ladder.append((j, B_label((1, j), t, w)))
    if ladder:
        cands['L4'] = max(v for _, v in ladder)
    if t >= 3:
        cands['(2,3)'] = B_label((2, 3), t, w)
    if t >= 4:
        cands['(2,4)'] = B_label((2, 4), t, w)
    if t >= 5:
        cands['(2,5)'] = B_label((2, 5), t, w)
    cands['(3,3)'] = B_label((3, 3), t, w)
    cands['(1,1,3)'] = B_label((1, 1, 3), t, w)
    cands['(1,1,1,2)'] = B_label((1, 1, 1, 2), t, w)
    phi4 = Phi(4, t, w)
    return {k: v for k, v in cands.items() if v < phi4}


def gate_g9_assembly_unconditional():
    """BT4 assembly with L4 ALWAYS present for t>=4 (full enumeration)."""
    races = 0
    for t in range(3, 10):
        for w in range(4, 9):
            phi4 = Phi(4, t, w)
            cands = candidate_set(t, w)
            if t >= 4:
                check('L4' in cands, f"G9 L4 present t={t} w={w}")
            cand_max = max(cands.values())
            true_max = None
            for lab in all_labels(t, w):
                if len(lab) < 2:
                    continue
                v = B_label(lab, t, w)
                if v < phi4 and (true_max is None or v > true_max):
                    true_max = v
            check(true_max == cand_max,
                  f"G9 assembly t={t} w={w} true={true_max} cand={cand_max}")
            races += 1
    return {"races": races}


def gate_g10_observation():
    """Observation: D_t strictly decreasing in w (data only, not a claim)."""
    nonmono = 0
    for t in range(4, 25):
        prev = None
        for w in range(4, 51):
            v = D(t, t, w)
            if prev is not None and v >= prev:
                nonmono += 1
            prev = v
    return {"nonmonotone_pairs": nonmono}


GATES = [
    ("G1_engine_regression", gate_g1_engine_regression),
    ("G2_key_identity", gate_g2_key_identity),
    ("G3_chain_identities", gate_g3_chain_identities),
    ("G4_sum_bound", gate_g4_sum_bound),
    ("G5_divided_inequality", gate_g5_divided_inequality),
    ("G6_t4_closed_form", gate_g6_t4_closed_form),
    ("G7_claim_direct", gate_g7_claim_direct),
    ("G8_l4_unconditional", gate_g8_l4_unconditional),
    ("G9_assembly_unconditional", gate_g9_assembly_unconditional),
    ("G10_observation", gate_g10_observation),
]


def main():
    result = {
        "kit": "caps-landing-existence-20261230",
        "claim": "Theorem LE: B(1,t) < Phi(4) for all t>=4, w>=4 (landing "
                 "rung exists); Corollaries: L4>=Phi(5) and BT4 assembly "
                 "unconditional (universal, hand-proved; fail-closed gates)",
        "engine_conventions": "K8069/K8086/K8091/K8165/K8169",
        "gates": {},
        "all_pass": False,
    }
    for name, fn in GATES:
        try:
            info = fn()
            result["gates"][name] = {"status": "PASS", **(info or {})}
        except GateFailure as e:
            result["gates"][name] = {"status": "FAIL", "error": str(e)}
            result["all_pass"] = False
            print(json.dumps(result, indent=1))
            sys.exit(1)
    result["all_pass"] = True
    out = json.dumps(result, indent=1)
    print(out)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as f:
            f.write(out + "\n")


if __name__ == "__main__":
    main()
