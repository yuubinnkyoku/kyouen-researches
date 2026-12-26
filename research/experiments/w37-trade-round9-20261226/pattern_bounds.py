#!/usr/bin/env python3
"""Round9 multiplicity-pattern enumeration and rigorous reductions for trades.

A trade is t=1_A-1_R with |A|=|R|=a, A,R disjoint subsets of the 400
isotropic lines of W(3,7), equal point incidence k_p.  I=sum_p C(k_p,2).
Writes output/pattern_bounds.json.  Scratch only.
"""
from __future__ import annotations
import json, math
from pathlib import Path

OUT = Path(__file__).resolve().parent / "output"


def all_patterns(a):
    """All nonnegative (n1,n2,n3,n4) with n1+2n2+3n3+4n4=8a."""
    out = []
    for n4 in range((8 * a) // 4 + 1):
        for n3 in range((8 * a - 4 * n4) // 3 + 1):
            rem = 8 * a - 4 * n4 - 3 * n3
            for n2 in range(rem // 2 + 1):
                out.append((rem - 2 * n2, n2, n3, n4))
    return out


def crude_triple_ok(a, n2, n3, n4):
    """56a+42I <= 2*C(a,3), I=n2+3n3+6n4 (proved in report)."""
    I = n2 + 3 * n3 + 6 * n4
    return 56 * a + 42 * I <= 2 * math.comb(a, 3)


def h2(s):
    return 6 * math.comb(s, 2) + math.comb(s, 3)


def n2_max_by_squaresum_lhs(a, nmax=80):
    """Necessary k<=2 inequality with degree constraints.

    For Gamma on a vertices with n edges: sum d_i=2n, edge condition
    d_u+d_v<=a-14 gives Q:=sum d_i^2 <= n(a-14), and d_i<=a-8.
    LHS = 56a+42n+sum_m h2(s_m) >= 56a+42n+a*h2(2n/a) (convexity).
    RHS = 2[C(a,3)-n(a-2)+sum_l C(r_l,2)] <= 2[C(a,3)-n(a-2)+(ms-2n)/2],
    ms = max achievable sum of squares <=Q with a parts in [0,a-8], sum 2n.
    The bitset DP computes ms (relaxation: ignores graphicality/triangle-free,
    so it can only overestimate the RHS; the test is necessary).
    """
    R = a - 8
    Smax = a * R
    dp = [0] * (Smax + 1)
    dp[0] = 1
    for _ in range(a):
        ndp = [0] * (Smax + 1)
        for s in range(Smax + 1):
            v = dp[s]
            if v:
                for d in range(0, min(R, Smax - s) + 1):
                    ndp[s + d] |= v << (d * d)
        dp = ndp
    allowed = []
    for n in range(1, nmax + 1):
        S = 2 * n
        if S > Smax or dp[S] == 0:
            continue
        Q = n * (a - 14)
        mask = dp[S] & ((1 << (Q + 1)) - 1)
        if mask == 0:
            continue
        ms = mask.bit_length() - 1
        RHS = 2 * (math.comb(a, 3) - n * (a - 2) + (ms - 2 * n) // 2)
        q, rem = divmod(S, a)
        LHS = 56 * a + 42 * n + (a - rem) * h2(q) + rem * h2(q + 1)
        if LHS <= RHS:
            allowed.append(dict(n2=n, lhs=LHS, rhs=RHS, slack=RHS - LHS, max_sumsq=ms, Q=Q))
    return allowed


def main():
    OUT.mkdir(exist_ok=True)
    res = {}
    for a in range(14, 24):
        allp = all_patterns(a)
        passed_crude = [p for p in allp if crude_triple_ok(a, *p[1:])]
        rec = dict(all_patterns=len(allp), pass_crude_triple=len(passed_crude))
        if a == 14:
            rec.update(rigorous_nonpartial_possible=False, rigorous_partial_possible=False,
                       note="56a+42I<=2C(a,3) fails for every pattern (a=14 excluded for all trades)")
        elif a == 15:
            rec.update(rigorous_nonpartial_possible=False, rigorous_partial_possible=True,
                       note="k=2 forces a>=16; k>=3 forces a>=24; only partial-spread k<=1 possible")
        else:
            allowed = n2_max_by_squaresum_lhs(a)
            nmax = max(x["n2"] for x in allowed)
            rec.update(
                rigorous_nonpartial_possible=True,
                allowed_n2_nonpartial=list(range(1, nmax + 1)),
                max_n2=nmax,
                k2_bound_evidence=allowed,
                surviving_patterns=[(8 * a - 2 * n, n, 0, 0) for n in range(0, nmax + 1)],
                note="a<=23 => k_p<=2 (n3=n4=0); nonpartial n2>=1 restricted by k<=2 inequality; partial n2=0",
            )
        res[str(a)] = rec
    (OUT / "pattern_bounds.json").write_text(json.dumps(res, indent=1) + "\n")
    print("a | all patterns | pass crude triple bound | max n2 (k<=2 refined) | surviving nonpartial patterns")
    for a in range(14, 24):
        r = res[str(a)]
        mx = r.get("max_n2", 0)
        surv = "none" if a == 14 else ("partial only (n1=120)" if a == 15 else f"{mx} patterns n2=1..{mx}")
        print(f"{a:2d} | {r['all_patterns']:5d} | {r['pass_crude_triple']:3d} | {mx:2d} | {surv}")


if __name__ == "__main__":
    main()
