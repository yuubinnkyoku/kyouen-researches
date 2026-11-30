"""Diagnose the W(3,3) t=2 count: two independent methods.

Method 1: GF(2)-kernel enumeration.  If x in {0,1}^40 with A x = 2*1 over Q then
reducing mod 2 gives A x = 0, so x lies in ker_{GF(2)}(A) (dimension 15 by the
modular rank).  Enumerate all 2^15 kernel vectors with bitmask popcounts and keep
the ones with A x = 2*1 over the integers.

Method 2: check whether the solutions recorded in
cis-constant-intersection-20261201/independent_gq/result.json are valid 2-ovoids
of the W(3,3) board built here.
"""
from __future__ import annotations

import itertools
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))

from s10_recompute import PrimeField, symplectic  # noqa: E402


def gf2_kernel(rows_int, n):
    """Basis of {x : rows . x = 0 over GF(2)}, rows as ints with bit i = column i."""
    basis = []
    pivots = {}
    for r in rows_int:
        cur = r
        while cur:
            p = cur.bit_length() - 1
            if p in pivots:
                cur ^= pivots[p]
            else:
                pivots[p] = cur
                basis.append(cur)
                break
    # solve for kernel: free variables = columns that are not pivots
    pivot_cols = set(pivots)
    free = [c for c in range(n) if c not in pivot_cols]
    kern = []
    for f in free:
        vec = 1 << f
        # back-substitute: for each pivot row (in increasing pivot order), ensure
        # the dot product with vec is 0
        for p in sorted(pivots):
            row = pivots[p]
            if bin(row & vec).count("1") & 1:
                vec |= 1 << p
        kern.append(vec)
    # verify
    for k in kern:
        for r in rows_int:
            assert bin(r & k).count("1") % 2 == 0
    assert len(kern) == n - len(pivots), (len(kern), n - len(pivots))
    return kern


def main():
    F = PrimeField(3)
    pts, lines, _ = symplectic(F)
    v = len(pts)
    print("v,b =", v, len(lines))

    row_ints = []
    for L in lines:
        r = 0
        for p in L:
            r |= 1 << p
        row_ints.append(r)
    kern = gf2_kernel(row_ints, v)
    print("ker_GF2 dimension:", len(kern))

    sols = []
    for coeffs in itertools.product([0, 1], repeat=len(kern)):
        x = 0
        for c, k in zip(coeffs, kern):
            if c:
                x ^= k
        ok = True
        for r in row_ints:
            if bin(r & x).count("1") != 2:
                ok = False
                break
        if ok:
            sols.append(x)
    print("GF(2)-kernel method: t=2 solutions =", len(sols))
    sizes = {bin(x).count("1") for x in sols}
    print("sizes:", sizes)
    sets = [frozenset(i for i in range(v) if (x >> i) & 1) for x in sols]
    print("distinct:", len(set(sets)))
    for t in (1, 3):
        cnt = 0
        for coeffs in itertools.product([0, 1], repeat=len(kern)):
            x = 0
            for c, k in zip(coeffs, kern):
                if c:
                    x ^= k
            if all(bin(r & x).count("1") == t for r in row_ints):
                cnt += 1
        print(f"GF(2)-kernel method: t={t} solutions =", cnt)

    # Method 2: the recorded independent_gq solutions, if the file exists
    p = os.path.join(ROOT, "research", "experiments",
                     "cis-constant-intersection-20261201", "independent_gq", "result.json")
    with open(p, "r", encoding="utf-8") as fh:
        gq = json.load(fh)
    rec = gq.get("W(3,3)_GQ(3,3)", {})
    sol_list = rec.get("per_t", {}).get("2", {}).get("solutions") or []
    print("recorded W(3,3) t=2 solutions:", len(sol_list))
    index = {p: i for i, p in enumerate(pts)}
    valid = 0
    found = 0
    sol_sets = set(sets)
    for sol in sol_list:
        idx = set()
        ok = True
        for vec in sol:
            tv = tuple(vec)
            if tv not in index:
                ok = False
                break
            idx.add(index[tv])
        if ok and all(len(idx & set(L)) == 2 for L in lines):
            valid += 1
            if frozenset(idx) in sol_sets:
                found += 1
    print("recorded solutions valid in my board:", valid, "of", len(sol_list))
    print("recorded solutions found by my kernel enumeration:", found)
    print("example recorded solution (first 5 pts):",
          sol_list[0][:5] if sol_list else None)


if __name__ == "__main__":
    main()
