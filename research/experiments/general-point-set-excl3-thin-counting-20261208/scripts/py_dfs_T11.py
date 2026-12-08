#!/usr/bin/env python3
"""py_dfs_T11.py --- published Python DFS (dc_block_enum.py, K1836) restricted to a
single T, for independent full verification of T=11 (m=13) matrices.
Usage: python3 py_dfs_T11.py T
"""
import json
import sys
from collections import Counter
from itertools import combinations

T = int(sys.argv[1])
M_TARGET = T + 2

def spectrum_blocks(M):
    r, s = len(M), len(M[0])
    PR = [[0] * (s + 1) for _ in range(r + 1)]
    for i in range(r):
        for j in range(s):
            PR[i + 1][j + 1] = PR[i][j + 1] + PR[i + 1][j] - PR[i][j] + M[i][j]
    counts = set()
    for i in range(r + 1):
        for j in range(i + 1, r + 1):
            for k in range(s + 1):
                for h in range(k + 1, s + 1):
                    counts.add(PR[j][h] - PR[j][k] - PR[i][h] + PR[i][k])
    return counts

def check_full(M):
    r, s = len(M), len(M[0])
    m = sum(sum(row) for row in M)
    rs = [sum(row) for row in M]
    cs = [sum(M[i][j] for i in range(r)) for j in range(s)]
    thin = max(rs) <= 3 and max(cs) <= 3 and min(rs) >= 1 and min(cs) >= 1
    s1 = spectrum_blocks(M)
    missing = sorted(set(range(1, m + 1)) - s1)
    ce = (m - 1) in s1 and (m - 3) not in s1
    return {"ok": True, "m": m, "r": r, "s": s, "thin": thin, "ce": ce, "missing": missing}

def enum_blocks(T):
    blocks = []
    def rng():
        lo = 2 + max(1, -(-(T - 6) // 3))
        hi = 2 + (T - 6)
        return range(max(3, lo), hi + 1)
    def masks_of(S, k):
        out = []
        for comb in combinations(range(S), k):
            mk = 0
            for c in comb:
                mk |= 1 << c
            out.append(mk)
        return out
    def interior_sums(n, total):
        if n == 0:
            yield []
            return
        for v in range(1, 4):
            if total - v >= 1 * (n - 1) and total - v <= 3 * (n - 1):
                for rest in interior_sums(n - 1, total - v):
                    yield [v] + rest
    for R in rng():
        for irow_sums in interior_sums(R - 2, T - 6):
            row_sums = [3] + irow_sums + [3]
            for S in rng():
                col_cnt = [0] * S
                rows = [0] * R
                cand = [masks_of(S, k) for k in row_sums]
                def dfs(i):
                    if i == R:
                        cs = col_cnt[:]
                        if cs[0] == 3 and cs[S - 1] == 3 and all(1 <= c <= 3 for c in cs[1:S - 1]):
                            blocks.append((R, S, rows[:]))
                        return
                    for mk in cand[i]:
                        bad = False
                        for j in range(S):
                            if (mk >> j) & 1 and col_cnt[j] == 3:
                                bad = True
                                break
                        if bad:
                            continue
                        for j in range(S):
                            if (mk >> j) & 1:
                                col_cnt[j] += 1
                        rows[i] = mk
                        dfs(i + 1)
                        for j in range(S):
                            if (mk >> j) & 1:
                                col_cnt[j] -= 1
                dfs(0)
    return blocks

def full_matrix(blk, anti=False):
    R, S, rows = blk
    r, s = R + 2, S + 2
    M = [[0] * s for _ in range(r)]
    for i in range(R):
        mk = rows[i]
        for j in range(S):
            if (mk >> j) & 1:
                M[i + 1][j + 1] = 1
    if not anti:
        M[0][0] = 1
        M[r - 1][s - 1] = 1
    else:
        M[0][s - 1] = 1
        M[r - 1][0] = 1
    return M

def mat_key(M):
    return ";".join(",".join(map(str, row)) for row in M)

def main():
    blocks = enum_blocks(T)
    mats = {}
    by_rs = Counter()
    fails = 0
    dupes = 0
    for blk in blocks:
        for anti in (False, True):
            M = full_matrix(blk, anti)
            k = mat_key(M)
            if k in mats:
                dupes += 1
                continue
            chk = check_full(M)
            if not (chk["ok"] and chk["thin"] and chk["ce"]) or chk["missing"] != [M_TARGET - 3] or chk["m"] != M_TARGET:
                fails += 1
                print("FAIL", chk, flush=True)
                continue
            mats[k] = M
            by_rs[(chk["r"], chk["s"])] += 1
    out = {
        "T": T, "m": M_TARGET, "blocks": len(blocks), "matrices": len(mats),
        "verifyFails": fails, "dupes": dupes,
        "byRS": {f"{r},{s}": c for (r, s), c in sorted(by_rs.items())},
    }
    print(json.dumps(out, indent=1))
    with open(f"py_dfs_T{T}.json", "w") as f:
        json.dump(out, f, indent=1)

if __name__ == "__main__":
    main()
