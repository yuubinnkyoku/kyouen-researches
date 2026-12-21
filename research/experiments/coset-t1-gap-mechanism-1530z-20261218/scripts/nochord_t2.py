#!/usr/bin/env python3
"""Theorem T2 (no-chord) machine verification.

T2 (universal, elementary, hand-proved in proof.md 3.5): for odd m, let X be any of
the four proper cosets of C_m (type c: x=0 mod 4; type b: x=2 mod 4; type d: x odd,
y=0 mod 4; type b': x odd, y=2 mod 4). Then T(X) = {(x-y, x+y)} contains NO equal-u
pair and NO equal-v pair. Reason: an equal-v pair in T(X) pulls back to a swap pair
(x,y),(y,x) in X, an equal-u pair to a swap-negation pair (x,y),(-y,-x); all four
cosets exclude both (the swapped x-coordinate leaves the coset's parity class).
By K2615 (witness-window: failure requires an equal-y or equal-x chord), T(X) is
NEVER a failure, i.e. W(T(X)) < D(T(X)), i.e. D(X) <= 2W(X) - 2.
This closes the K2624 sec.5 open problem for T(B), T(A) completely (all D mod 8).

Checks:
 (1) swap/swap-negation exclusion for all four cosets, m <= LIMIT_CHORD;
 (2) distinct u and distinct v in T(X) for all four cosets, m <= LIMIT_CHORD;
 (3) direct non-failure W(T(X)) < D(T(X)) and the T-identities W(T(X))=D(X),
     D(T(X))=2W(X), for all four cosets, m <= LIMIT_DIRECT.
Output: outputs/nochord-t2.json
"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kyouen_lib import spf_sieve, circle_points, spans

def cosets(m, spf):
    C = circle_points(m, spf)
    out = {"c": [], "b": [], "d": [], "b2": []}
    for (x, y) in C:
        if x % 2 == 0:
            if y % 2 == 1:
                out["c" if x % 4 == 0 else "b"].append((x, y))
        else:
            if y % 4 == 0: out["d"].append((x, y))
            elif y % 4 == 2: out["b2"].append((x, y))
    return out

def main():
    LIMIT_CHORD = 200000
    LIMIT_DIRECT = 3000
    spf = spf_sieve(LIMIT_CHORD + 1)
    n_coset = 0; viol_swap = 0; viol_distinct = 0
    per_type = {"c": 0, "b": 0, "d": 0, "b2": 0}
    for m in range(5, LIMIT_CHORD + 1, 2):
        cs = cosets(m, spf)
        for t, X in cs.items():
            if len(X) < 5: continue
            n_coset += 1; per_type[t] += 1
            Xs = set(X)
            ok = True
            for (x, y) in X:
                if (y, x) in Xs or (-y, -x) in Xs: ok = False; break
            if not ok:
                viol_swap += 1
                if viol_swap <= 3: print("SWAP VIOLATION m=", m, t)
                continue
            TX = [(x - y, x + y) for (x, y) in X]
            us = [p[0] for p in TX]; vs = [p[1] for p in TX]
            if len(set(us)) != len(us) or len(set(vs)) != len(vs):
                viol_distinct += 1
                if viol_distinct <= 3: print("DISTINCT VIOLATION m=", m, t)
    print(f"chord check m<={LIMIT_CHORD}: {n_coset} cosets {per_type}, swap-viol {viol_swap}, distinct-viol {viol_distinct}")
    # direct conclusion + T-identities
    n_dir = 0; viol_fail = 0; viol_id = 0; min_margin = None
    for m in range(5, LIMIT_DIRECT + 1, 2):
        cs = cosets(m, spf)
        for t, X in cs.items():
            if len(X) < 5: continue
            TX = sorted(set((x - y, x + y) for (x, y) in X))
            w_tb, d_tb = spans(TX)
            w_x, d_x = spans(sorted(set(X)))
            n_dir += 1
            if not (w_tb < d_tb):
                viol_fail += 1; print("FAILURE VIOLATION m=", m, t, w_tb, d_tb)
            if w_tb != d_x or d_tb != 2 * w_x:
                viol_id += 1; print("IDENTITY VIOLATION m=", m, t)
            marg = d_tb - w_tb
            if min_margin is None or marg < min_margin: min_margin = marg
    print(f"direct check m<={LIMIT_DIRECT}: {n_dir} cosets, failure-viol {viol_fail}, identity-viol {viol_id}, min D(T)-W(T) = {min_margin}")
    out = {"limit_chord": LIMIT_CHORD, "n_cosets_checked": n_coset, "per_type": per_type,
           "swap_violations": viol_swap, "distinct_violations": viol_distinct,
           "limit_direct": LIMIT_DIRECT, "n_direct": n_dir,
           "failure_violations": viol_fail, "identity_violations": viol_id,
           "min_Dt_minus_Wt_direct": min_margin,
           "theorem": "T2 no-chord: all four proper cosets X of C_m exclude swap and swap-negation pairs, so T(X) has no equal-u/equal-v pair; K2615 witness-window then gives: T(X) is never a failure, D(X) <= 2W(X)-2 universally. Resolves K2624 sec.5 open (T(B), T(A)) for ALL D mod 8."}
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outputs", "nochord-t2.json")
    json.dump(out, open(path, "w"), indent=1)
    print("output:", path)

if __name__ == "__main__":
    main()
