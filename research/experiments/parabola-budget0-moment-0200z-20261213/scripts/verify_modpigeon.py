#!/usr/bin/env python3
# verify_modpigeon.py — INDEPENDENT re-implementation of the residue-pigeonhole
# feasibility check (cross-check for modpigeon.mjs).
#
# Deliberately different implementation strategy from the JS version:
#   * triple counts are computed by brute force over the EXPANDED residue
#     element list via itertools.combinations of positions (no closed-form
#     multiplicity formulas);
#   * distributions are enumerated by explicit recursion capped by the board
#     residue counts B_r;
#   * feasibility is evaluated as a componentwise inequality over residues,
#     derived directly from the lemma:
#       for every r (mod q):  #{p in board\T : p = r (mod q)}
#                             <= #{3-subsets of T with sum = -r (mod q)}
#     (each exterior point needs a triple summing to EXACTLY -p, and distinct
#     exterior points need distinct triples, so per residue class the counts
#     must fit; different residues draw from disjoint triple classes).
#
# Claims to verify (headline):
#   (k=9,  n=45): feasible-distribution count is 0 at q=11  -> 9 impossible at 45
#   (k=9,  n=46): 0 at q=2                                  -> 9 impossible at 46
#   (k=10, n=64): 0 at q=9                                  -> 10 impossible at 64
# Sanity (must all be feasible at every q):
#   published 9-point n=32 witness  [-20,-10,-7,-4,-3,-1,1,19,32]
#   published 10-point n=40 witness [-24,-15,-12,-4,-1,0,1,6,32,34]
# Any sanity failure indicates an implementation bug, not a theorem.
from __future__ import annotations
import itertools
import sys

def board_counts(n: int, q: int) -> list[int]:
    B = [0] * q
    for p in range(-n, n + 1):
        B[p % q] += 1
    return B

def triple_counts(elements: list[int], q: int) -> list[int]:
    tri = [0] * q
    for combo in itertools.combinations(elements, 3):
        tri[sum(combo) % q] += 1
    return tri

def n_feasible(n: int, k: int, q: int) -> tuple[int, str | None]:
    """Number of residue distributions (c_r) of k points, c_r <= B_r, satisfying
    the lemma inequality for all residues. 0 => k impossible on board [-n,n]."""
    B = board_counts(n, q)
    total = sum(B)
    plain = k * (k - 1) * (k - 2) // 6
    if total - k > plain:
        return 0, 'plain-pigeonhole'
    cnt = [0] * q
    nfeas = 0
    def rec(idx: int, rem: int) -> None:
        nonlocal nfeas
        if idx == q:
            if rem == 0:
                elements: list[int] = []
                for r in range(q):
                    elements.extend([r] * cnt[r])
                tri = triple_counts(elements, q)
                ok = True
                for r in range(q):
                    if B[r] - cnt[r] > tri[(-r) % q]:
                        ok = False
                        break
                if ok:
                    nfeas += 1
            return
        for v in range(0, min(rem, B[idx]) + 1):
            cnt[idx] = v
            rec(idx + 1, rem - v)
        cnt[idx] = 0
    rec(0, k)
    return nfeas, None

def witness_ok(witness: list[int], n: int, q: int) -> bool:
    B = board_counts(n, q)
    c = [0] * q
    for x in witness:
        c[x % q] += 1
    tri = triple_counts([x % q for x in witness], q)
    return all(B[r] - c[r] <= tri[(-r) % q] for r in range(q))

def main() -> int:
    jobs: list[tuple[int, list[int], int]] = []
    # (k, n values, qmax) — boundary regions only (runtime-bounded).
    jobs.append((9, [43, 44, 45, 46], 13))
    jobs.append((10, [62, 63, 64], 13))
    fails = 0
    for k, ns, qmax in jobs:
        for n in ns:
            row = []
            for q in range(2, qmax + 1):
                cnt, reason = n_feasible(n, k, q)
                row.append((q, cnt, reason))
                if cnt == 0:
                    fails += 1
            line = ' '.join(
                (f"q={q}:{'PLAIN' if reason else cnt}") for q, cnt, reason in row
            )
            print(f"k={k} n={n} :: {line}", flush=True)
    # headline claims
    checks = [
        (9, 45, 11, 0, 'k=9 impossible at n=45 (q=11)'),
        (9, 46, 2, 0, 'k=9 impossible at n=46 (q=2)'),
        (10, 64, 9, 0, 'k=10 impossible at n=64 (q=9)'),
    ]
    print('# headline claims:')
    for k, n, q, expect, label in checks:
        cnt, _ = n_feasible(n, k, q)
        status = 'OK' if cnt == expect else 'MISMATCH'
        if cnt != expect:
            fails += 1
        print(f"  {label}: feasible_distributions={cnt} (expected {expect}) [{status}]")
    # sanity witnesses
    w32 = [-20, -10, -7, -4, -3, -1, 1, 19, 32]
    w40 = [-24, -15, -12, -4, -1, 0, 1, 6, 32, 34]
    print('# sanity (real saturated witnesses must be feasible at every q):')
    for label, w, n in [('n32-9pt', w32, 32), ('n40-10pt', w40, 40)]:
        bad = [q for q in range(2, 21) if not witness_ok(w, n, q)]
        if bad:
            fails += 1
        print(f"  {label}: infeasible-q list = {bad} (empty = pass)")
    print(f"# total mismatches/failed-sanity: {fails}")
    return 0 if fails == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
