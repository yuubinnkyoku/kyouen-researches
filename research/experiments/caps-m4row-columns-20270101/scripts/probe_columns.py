#!/usr/bin/env python3
"""COLUMNS census: complete t=0 columns d_k(0)|(a,v) of the caps m=4 row.

For each board (a, v) in the four windows below, evaluate
NumL_a(a, t, v) at t = 0..a+1 (published caps-m4row-frontier-arith
semantics), build the forward difference table in place, and record
the sign structure of the column d_k(0) = Delta^k NumL(0), k = 0..a+1.

Per board record [a, k_lo, neg_count, zeros_below]:
  k_lo        min k with d_k(0)|(a,v) < 0 (null if no negative cell)
  neg_count   number of negative cells in the column
  zeros_below number of zero cells strictly below k_lo
              (whole column when k_lo is null)

Derived tables (also written to the output):
  staircase  A_j(v) = min{a : j*(a) >= j},  j*(a) = a+1-k_lo
  frontier   k_f(j, v) = A_{j+1}(v) - j   (FRONTIER-STAIR dictionary)

Deterministic exact integer arithmetic, stdlib only. The output file
is byte-identical across runs (no timestamps). NOT a universal
theorem: this is a complete finite census over the stated windows.

Usage: python3 probe_columns.py [output.json]   (default: columns_census.json)
"""
import json
import sys

WINDOWS = {1: (6, 345), 2: (6, 575), 3: (6, 405), 4: (6, 450)}


def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def NumL_a(a, t, v):
    """Published caps m=4 row NumL (frontier-arith / frontier-deep semantics)."""
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def column(a, v):
    """Full t=0 column [d_0(0), ..., d_{a+1}(0)] via in-place difference table."""
    arr = [NumL_a(a, t, v) for t in range(a + 2)]
    col = [arr[0]]
    n = a + 2
    for _ in range(1, n):
        for i in range(n - 1):
            arr[i] = arr[i + 1] - arr[i]
        n -= 1
        col.append(arr[0])
    return col


def board_record(a, v):
    col = column(a, v)
    negs = [k for k in range(a + 2) if col[k] < 0]
    k_lo = negs[0] if negs else None
    zeros_below = sum(1 for k in range(a + 2)
                      if col[k] == 0 and (not negs or k < negs[0]))
    return [a, k_lo, len(negs), zeros_below]


def staircase(records):
    """A_j = min{a : j*(a) >= j} with j*(a) = a+1-k_lo."""
    A = {}
    for a, k_lo, _neg, _zb in records:
        if k_lo is None:
            continue
        for j in range(1, a + 1 - k_lo + 1):
            if j not in A:
                A[j] = a
    return [[j, A[j]] for j in sorted(A)]


def frontier_from_staircase(stair):
    """FRONTIER-STAIR: k_f(j, v) = A_{j+1}(v) - j."""
    A = dict(stair)
    return [[j - 1, A[j] - (j - 1)] for j in sorted(A) if j - 1 >= 1]


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "columns_census.json"
    boards = {}
    stair = {}
    front = {}
    total_cells = 0
    for v, (alo, ahi) in sorted(WINDOWS.items()):
        recs = [board_record(a, v) for a in range(alo, ahi + 1)]
        boards[str(v)] = recs
        stair[str(v)] = staircase(recs)
        front[str(v)] = frontier_from_staircase(stair[str(v)])
        total_cells += sum(a + 2 for a, *_ in recs)
    census = {
        "meta": {
            "kit": "caps-m4row-columns-20270101",
            "semantics": "NumL_a(a,t,v) caps m=4 row (frontier-arith 20270101); "
                         "d_k(0)|(a,v) = Delta^k NumL_a(a,.,v)(0), k = 0..a+1",
            "windows": {str(v): list(w) for v, w in sorted(WINDOWS.items())},
            "boards": sum(len(r) for r in boards.values()),
            "cells": total_cells,
        },
        "boards": boards,
        "staircase": stair,
        "frontier": front,
    }
    with open(out, "w") as f:
        json.dump(census, f, sort_keys=True, separators=(",", ":"))
    print(json.dumps({"written": out, "boards": census["meta"]["boards"],
                      "cells": total_cells}))


if __name__ == "__main__":
    main()
