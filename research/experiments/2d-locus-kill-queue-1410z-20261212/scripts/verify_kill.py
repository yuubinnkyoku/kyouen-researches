#!/usr/bin/env python3
# verify_kill.py — independent verification of a kill_forced SAT witness.
# Usage: python3 verify_kill.py <result.json> [--quiet]
# Fully independent of ablib.js (Ptolemy / rational circumcenter) and of
# twod_capacity3.js (4x4 determinant in JS): uses exact integer Bareiss
# determinants in Python.
#   (V1) status SAT, witness length T, cells distinct and in range.
#   (V2) column profile: exactly t3 3-cols, t2 2-cols, t1 1-cols (from the
#        result's own profile), no other column counts.
#   (V3) pair sums: 3 per 3-col, 1 per 2-col, all distinct, exactly [1, S].
#   (V4) no 4-subset concyclic or collinear: det[[x^2+y^2, x, y, 1]] != 0
#        for all C(T,4) subsets.
import json, sys
from itertools import combinations
from collections import Counter


def det4_bareiss(M):
    M = [row[:] for row in M]
    n = 4
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return M[n - 1][n - 1]


def main():
    path = sys.argv[1]
    quiet = "--quiet" in sys.argv
    res = json.load(open(path))
    a, b, T, S = res["a"], res["b"], res["T"], res["S"]
    prof = res["profile"]
    wit = res["witness"]
    errs = []
    if res["status"] != "SAT":
        errs.append(f"status {res['status']} != SAT")
    if not wit:
        print("WITNESS_BAD: no witness")
        return 1
    if len(wit) != T:
        errs.append(f"len {len(wit)} != T={T}")
    if len(set(wit)) != len(wit):
        errs.append("duplicate cell")
    if any(i < 0 or i >= a * b for i in wit):
        errs.append("cell out of range")
    pts = [(i // b, i % b) for i in wit]
    cc = Counter(x for x, _ in pts)
    c3 = sum(1 for v in cc.values() if v == 3)
    c2 = sum(1 for v in cc.values() if v == 2)
    c1 = sum(1 for v in cc.values() if v == 1)
    if (c3, c2, c1) != (prof["t3"], prof["t2"], prof["t1"]):
        errs.append(f"profile ({c3},{c2},{c1}) != {prof}")
    sums = []
    for cx in range(a):
        hs = sorted(y for x, y in pts if x == cx)
        for u in range(len(hs)):
            for v in range(u + 1, len(hs)):
                sums.append(hs[u] + hs[v])
    if len(set(sums)) != len(sums):
        errs.append("pair-sum collision")
    if sorted(sums) != list(range(1, S + 1)):
        errs.append(f"pair sums != [1..{S}]")
    n = len(pts)
    bad = []
    nsub = 0
    for comb in combinations(range(n), 4):
        nsub += 1
        M = [[x * x + y * y, x, y, 1] for x, y in (pts[i] for i in comb)]
        if det4_bareiss(M) == 0:
            bad.append([wit[i] for i in comb])
    if bad:
        errs.append(f"{len(bad)} forbidden 4-subsets, e.g. {bad[:3]}")
    out = {"ok": not errs, "errors": errs, "a": a, "b": b, "T": T,
           "n4subsets": nsub, "nForbidden": len(bad), "witness": wit}
    if quiet:
        print("WITNESS_OK" if not errs else "WITNESS_BAD: " + "; ".join(errs))
    else:
        print(json.dumps(out))
    return 0 if not errs else 1


if __name__ == "__main__":
    sys.exit(main())
