#!/usr/bin/env python3
import json
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "out"
s = json.loads((OUT / "B_system.json").read_text())
rows = [sum(1 << v for v in r["vars"]) for r in s["point_rows"]]
basis = {}
rank = 0
for m in rows:
    x = m
    while x:
        p = x.bit_length() - 1
        if p in basis:
            x ^= basis[p]
        else:
            basis[p] = x
            rank += 1
            break
print("GF2 row rank", rank, "nullity", 204 - rank, "left nullity", 200 - rank)
# Check first 1428 known solutions against GF2 kernel.
solpath = Path("research/experiments/w37-disjoint-2cover-trivial-stabilizer-20261226/output/pseudo_full_240.log")
if solpath.exists():
    masks = []
    for line in solpath.read_text().splitlines():
        if line.startswith("sol "):
            b = line.split()[1]
            m = sum(1 << i for i, c in enumerate(b) if c == "1")
            masks.append(m)
    bad = sum(1 for m in masks if (m.bit_count() % 2))
    # parity row checks: m & row has even popcount
    badrows = 0
    for m in masks:
        if any((m & r).bit_count() % 2 for r in rows):
            badrows += 1
    print("old solutions parsed", len(masks), "weight histogram", Counter(m.bit_count() for m in masks))
print("violating GF2 rows", badrows)


def rank_mod(rows, n, p):
    A = [[0] * n for _ in rows]
    for i, r in enumerate(rows):
        for v in r["vars"]:
            A[i][v] = 1
    rk = 0
    for c in range(n):
        piv = None
        for i in range(rk, len(A)):
            if A[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][c], p - 2, p)
        A[rk] = [(x * inv) % p for x in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c] % p:
                fac = A[i][c]
                A[i] = [(x - fac * y) % p for x, y in zip(A[i], A[rk])]
        rk += 1
        if rk == len(A):
            break
    return rk


for p in (3, 5, 7, 11, 13, 17):
    print("rank mod", p, rank_mod(s["point_rows"], 204, p))
