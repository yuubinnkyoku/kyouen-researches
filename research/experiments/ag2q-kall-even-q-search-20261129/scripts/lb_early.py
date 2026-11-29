#!/usr/bin/env python3
"""Early-stopping version of the published K1410 lemma exclusion (Lemmas A/B2/C),
logic taken verbatim from research/experiments/ag2q-primepower-complete-cap-bounds-20261129/scripts/lemma_bounds_fieldfree.py
(published kit; the lemmas are field-free, PROOF.md there). The published
script computes verdicts for all k<=q+2, which is needlessly expensive; here we
stop at the first admissible k. Calibration: must reproduce the published
first-admissible-k values 12/13/15/18/18/18/20 for q=49/64/81/121/125/128/169.
"""
import json, functools, sys
from math import comb


def maxsum(q, k, M):
    h = k // 2
    C = q + 1

    @functools.lru_cache(None)
    def f(rem, cls):
        if rem == 0:
            return 0
        if cls == 0:
            return -10**18
        return max(comb(s, 2) + f(rem - s, cls - 1) for s in range(min(h, rem) + 1))

    return f(M, C)


def first_admissible_k(q, cap=400):
    for k in range(2, cap + 1):
        M = comb(k, 2)
        h = k // 2
        if M * (q - 2) < q * q - k:
            continue  # excluded by A
        if M > (q + 1) * h:
            continue  # excluded by B2
        P2min = comb(M, 2) - k * comb(k - 1, 2) - maxsum(q, k, M)
        slack = M * (q - 2) - (q * q - k)
        if slack * h < 2 * P2min:
            continue  # excluded by C
        return k
    return None


if __name__ == "__main__":
    qs = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else [49, 64, 81, 121, 125, 128, 169, 256]
    res = {}
    for q in qs:
        res[q] = first_admissible_k(q)
    print(json.dumps(res))
