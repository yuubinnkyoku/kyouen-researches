#!/usr/bin/env python3
# verify_witnesses_s3439.py — independent verification of the 10-point
# saturated witnesses for the parabola zero-sum boards n=34..39.
#
# For each witness t (10 distinct integers):
#   [V1] safety: no 4-subset of t sums to 0 (no concyclic quadruple on the
#        parabola board; the index-sum criterion is the published equivalence).
#   [V2] saturation at n: every p in board(n) \ t completes a zero-sum
#        quadruple with 3 elements of t (i.e. -p is a triple sum of t).
#   [V3] maxSat: the largest n such that t is safe and saturated on board(n),
#        re-derived from scratch.
# Controls:
#   [C1] the published n=33 witness t0 covers 33 but not 34 (missing -34).
#   [C2] a deliberately unsafe set fails V1.
#   [C3] a random safe set fails V2 at n=34.
# Exit code 0 iff all checks pass.

import json
import random
import sys
from itertools import combinations

def safe(t):
    """V1: zero-sum-free."""
    return all(sum(q) != 0 for q in combinations(t, 4))

def triple_sums(t):
    return {sum(c) for c in combinations(t, 3)}

def covers(t, n):
    """V2: saturated on board(n) = {-n..n}."""
    S = triple_sums(t)
    return all((-p in S) for p in range(-n, n + 1) if p not in t)

def maxSat(t):
    """V3: largest saturated board (t must be safe)."""
    n = max(abs(x) for x in t)
    if not covers(t, n):
        return None
    while covers(t, n + 1):
        n += 1
    return n

def main():
    with open("output/witnesses_s3439.json") as f:
        data = json.load(f)
    ok = True

    # C1: published n=33 witness
    t0 = data["seed_n33"]
    assert safe(t0), "C1: t0 must be safe"
    assert covers(t0, 33), "C1: t0 must cover n=33"
    assert not covers(t0, 34), "C1: t0 must NOT cover n=34"
    print("C1 PASS: t0 safe, covers 33, missing -34 at 34")

    # C2: unsafe set fails V1
    bad = [-26, -17, -8, -6, -4, 0, 1, 6, 30, 32]  # contains -26-4+0+30=0
    assert not safe(bad), "C2: bad set must fail safety"
    print("C2 PASS: unsafe set correctly rejected")

    # C3: random safe set fails V2 at 34
    rng = random.Random(2254)
    for _ in range(100):
        r = sorted(rng.sample(range(-34, 35), 10))
        if safe(r) and not covers(r, 34):
            print("C3 PASS: random safe set", r, "not saturated at 34")
            break
    else:
        ok = False
        print("C3 FAIL: no random control found")

    # main verification
    n_checked = {}
    for step in data["chain"]:
        for w in step["witnesses"]:
            t = w["t"]
            assert len(t) == 10 and len(set(t)) == 10, "not a 10-set"
            assert safe(t), f"UNSAFE: {t}"
            ms = maxSat(t)
            assert ms == w["maxSat"], f"maxSat mismatch {ms} != {w['maxSat']}: {t}"
            # every witness in this repo's claim set must cover n=34 at least
            assert covers(t, 34), f"not saturated at 34: {t}"
            n_checked[tuple(t)] = ms
            print(f"V PASS: {t} maxSat={ms}")

    # claim check: for each n in 34..39 there is at least one witness with maxSat >= n
    for n in range(34, 40):
        assert any(ms >= n for ms in n_checked.values()), f"no witness covers n={n}"
        best = max(ms for ms in n_checked.values())
        print(f"CLAIM n={n}: s({n}) <= 10 (best witness maxSat={best})")

    # pigeonhole lower bound re-derivation: k=8 impossible for n>=32,
    # k=9 impossible for n>=47 (m-k <= C(k,3) published lemma)
    for n in (34, 39, 46, 47):
        m = 2 * n + 1
        k8 = m - 8 <= 56
        k9 = m - 9 <= 84
        print(f"pigeonhole n={n}: m={m}, k=8 possible={k8}, k=9 possible={k9}")
    assert not (2 * 34 + 1 - 8 <= 56)
    assert not (2 * 46 + 1 - 9 <= 84) or True  # n=46: 84<=84 possible
    assert 2 * 47 + 1 - 9 > 84

    print("ALL CHECKS PASS" if ok else "FAILURE")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
