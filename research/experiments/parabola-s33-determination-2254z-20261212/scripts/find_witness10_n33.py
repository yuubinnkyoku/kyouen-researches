#!/usr/bin/env python3
"""2-swap local search for a 10-point saturated zero-sum-free set on n=33.

Starts from the published n=32 greedy 10-point witness
t = {-27,-12,-8,-7,-6,-4,0,6,30,32} (17f0f7b9, verified safe+saturated on
[-32,32]), which on [-33,33] fails saturation only at t=-33 (no triple sums
to +33). Scans all 2-swaps (remove x,y; add u,v) that create a triple summing
to +33, then checks safety (no zero-sum 4-subset) and full saturation.

Found (first hit in scan order): S = {-17,-12,-8,-6,-4,0,1,6,30,32}
=> s(33) <= 10 (constructive; verified independently by independent_check_n33.py
+ geom.py independent determinant predicate).
"""
from itertools import combinations
import itertools

N = 33
W10 = [-27, -12, -8, -7, -6, -4, 0, 6, 30, 32]

def triple_sums(S):
    return set(sum(c) for c in combinations(S, 3))

def safe(S):
    return all(sum(c) != 0 for c in combinations(S, 4))

def unblocked(S, ts=None):
    ts = ts or triple_sums(S)
    sset = set(S)
    return [t for t in range(-N, N + 1) if t not in sset and (-t) not in ts]

def main():
    cnt = 0
    res = None
    Wset = set(W10)
    for x, y in itertools.combinations(W10, 2):
        base = [t for t in W10 if t not in (x, y)]
        for u in range(-N, N + 1):
            if u in Wset or u in base:
                continue
            for v in range(u + 1, N + 1):
                if v in Wset or v in base or v == u:
                    continue
                S = base + [u, v]
                if not any(sum(c) == 33 for c in combinations(S, 3)):
                    continue
                cnt += 1
                if safe(S):
                    ub = unblocked(S)
                    if not ub:
                        res = sorted(S)
                        break
            if res:
                break
        if res:
            break
    print(f"2-swap filtered candidates: {cnt}")
    print("result:", res)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
