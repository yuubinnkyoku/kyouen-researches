#!/usr/bin/env python3
"""DC構造ブロック直接列挙: 薄類反例の計数と全 m ≥ 10 の存在定理（K1836 follow-up）。

定理T3（実験README・証明付き）: 薄類（全 x類・y類サイズ ≤ 3）では
  反例（count m−1 実現 ∧ count m−3 非実現）⟺ DC構造。
DC構造の圧縮類行列は 0/1 行列で:
  - 4隅類は単独で対角配置（主対角 or 反対角の2通り）
  - 端から2番目の行・列（第2類）はすべて和 3
  - 内部行・列は和 1..3（類は空でない）
  - 中心ブロック（(r−2)×(s−2)）は端行和・端列和 = 3、内部行/列和 ∈ [1,3]、
    総和 T = m−2 の 0/1 行列

Part 1: T = 8..10（m = 10..12）のブロック全列挙 + 完全検証（薄類・反例・
  スペクトラム2方法一致・missing = {m−3}）。m=10 は 6×6 暴力列挙
  （148,284,540 葉）の 18 行列・by_rs と、m=11 は r,s ≤ 6 の 130 行列と
  完全一致するはず（T3の強い交叉検証）。
Part 2: 全 m ≥ 10 の存在定理の構成的証明のレシピを m = 10..60 で機械検証。
  - m = 10 (T=8): B8 = [[1,1,1],[1,0,1],[1,1,1]]（P10 のブロック）
  - T ≡ 0 (mod 3), T ≥ 9: Cyclic(T/3)（行・列和すべて3の循環バンド）
  - m = 12 (T=10): B10（下記）
  - m = 13 (T=11): Cyclic(4) − (1,2)
  - T ≡ 1 (mod 3), T ≥ 13: Cyclic(n+1) − (1,3) − (2,3), n = (T−1)/3
  - T ≡ 2 (mod 3), T ≥ 14: Cyclic(n+1) − (1,3), n = (T−2)/3
  各レシピの行/列和は構成から明らか（端 3・内部 1..3・総和 T）で、
  定理T2により反例になる。
"""
import json
import sys
from collections import Counter
from itertools import combinations

OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "dc_block_enum_out.json"

# ---------- 検証 ----------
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

def spectrum_direct(M):
    r, s = len(M), len(M[0])
    pts = [(i, j) for i in range(r) for j in range(s) if M[i][j]]
    counts = set([0])
    xb = list(range(-1, r + 2))
    yb = list(range(-1, s + 2))
    for a in xb:
        for b in xb:
            if b <= a:
                continue
            for c in yb:
                for d in yb:
                    if d <= c:
                        continue
                    counts.add(sum(1 for p in pts if a <= p[0] < b and c <= p[1] < d))
    return counts

def check_full(M):
    """完全行列 M（隅込み）: thin / CE / 2方法スペクトラム一致 / missing={m−3}。"""
    r, s = len(M), len(M[0])
    m = sum(sum(row) for row in M)
    rs = [sum(row) for row in M]
    cs = [sum(M[i][j] for i in range(r)) for j in range(s)]
    thin = max(rs) <= 3 and max(cs) <= 3
    s1 = spectrum_blocks(M)
    s2 = spectrum_direct(M)
    if s1 != s2:
        return {"ok": False, "err": "spectrum method mismatch"}
    missing = sorted(set(range(m + 1)) - s1)
    ce = (m - 1) in s1 and (m - 3) not in s1
    return {"ok": True, "m": m, "r": r, "s": s, "thin": thin, "ce": ce,
            "missing": missing}

# ---------- Part 1: ブロック全列挙 ----------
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

# ---------- Part 2: 存在レシピ ----------
def cyclic(n):
    """n×n 0/1: (j−i) mod n ∈ {0,1,2}。行・列和すべて 3。"""
    return [[1 if ((j - i) % n) in (0, 1, 2) else 0 for j in range(n)] for i in range(n)]

def recipe_block(m):
    """m ≥ 10 に対する DC ブロック（存在定理の構成）。"""
    T = m - 2
    if T == 8:
        return [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    if T == 10:
        return [[1, 1, 0, 1], [0, 0, 1, 0], [1, 1, 0, 1], [1, 1, 0, 1]]
    if T == 11:
        B = cyclic(4)
        B[1][2] = 0
        return B
    if T % 3 == 0:
        return cyclic(T // 3)
    n = T // 3  # T = 3n+1 or 3n+2, n >= 4
    B = cyclic(n + 1)
    B[1][3] = 0
    if T % 3 == 1:
        B[2][3] = 0
    return B

def block_ok(B, T):
    """ブロックの構造不変量: 端行/列和 3・内部 1..3・総和 T・0/1。"""
    R, S = len(B), len(B[0])
    if R < 3 or S < 3:
        return False
    for row in B:
        for v in row:
            if v not in (0, 1):
                return False
    rs = [sum(row) for row in B]
    cs = [sum(B[i][j] for i in range(R)) for j in range(S)]
    if rs[0] != 3 or rs[-1] != 3 or cs[0] != 3 or cs[-1] != 3:
        return False
    if any(not (1 <= v <= 3) for v in rs[1:-1]):
        return False
    if any(not (1 <= v <= 3) for v in cs[1:-1]):
        return False
    return sum(rs) == T

def main():
    out = {"part1_counts": {}, "part2_recipes": {}, "failures": [], "all_pass": True}
    fail = out["failures"]

    # ---- Part 1: m = 10..12 全列挙 + 完全検証 ----
    for m in (10, 11, 12):
        T = m - 2
        blocks = enum_blocks(T)
        mats = {}
        by_rs = Counter()
        for blk in blocks:
            for anti in (False, True):
                M = full_matrix(blk, anti)
                k = mat_key(M)
                if k in mats:
                    continue
                chk = check_full(M)
                if not chk.get("ok") or not (chk["thin"] and chk["ce"]) \
                        or chk["missing"] != [m - 3] or chk["m"] != m:
                    out["all_pass"] = False
                    fail.append(f"m={m}: verification failed {chk}")
                    continue
                mats[k] = M
                by_rs[(chk["r"], chk["s"])] += 1
        out["part1_counts"][m] = {
            "blocks": len(blocks), "matrices": len(mats),
            "by_rs": {f"{r},{s}": c for (r, s), c in sorted(by_rs.items())},
        }
        print(f"m={m}: blocks={len(blocks)} matrices={len(mats)} "
              f"by_rs={dict(sorted(by_rs.items()))}", flush=True)

    # 交叉検証（6×6 暴力列挙・thin_excl3_indep.js との照合）
    p10 = out["part1_counts"][10]
    if p10["matrices"] == 18 and p10["by_rs"] == {"5,5": 2, "5,6": 4, "6,5": 4, "6,6": 8}:
        fail.append("m=10 cross-check vs 6x6 brute force: PASS (18 matrices, by_rs exact match)")
    else:
        out["all_pass"] = False
        fail.append(f"m=10 cross-check FAILED: {p10}")
    p11 = out["part1_counts"][11]
    n66 = sum(c for k, c in p11["by_rs"].items() if max(map(int, k.split(","))) <= 6)
    if n66 == 130:
        fail.append(f"m=11 r,s<=6 cross-check vs 6x6 brute force: PASS (130; "
                    f"r=7/s=7 side adds {p11['matrices'] - 130} matrices)")
    else:
        out["all_pass"] = False
        fail.append(f"m=11 r,s<=6 cross-check FAILED: {n66} != 130")

    # ---- Part 2: 存在レシピ m = 10..60 ----
    for m in range(10, 61):
        T = m - 2
        B = recipe_block(m)
        if not block_ok(B, T):
            out["all_pass"] = False
            fail.append(f"m={m}: recipe block invariants FAILED")
            continue
        # 両対称形（主対角・反対角）を完全行列として CE 検証
        oks = []
        for anti in (False, True):
            M = full_matrix((len(B), len(B[0]), [sum(1 << j for j in range(len(B[0])) if B[i][j]) for i in range(len(B))]), anti)
            chk = check_full(M)
            oks.append(chk.get("ok") and chk["thin"] and chk["ce"]
                       and chk["missing"] == [m - 3] and chk["m"] == m)
        if all(oks):
            out["part2_recipes"][m] = {"R": len(B), "S": len(B[0]), "ok": True}
        else:
            out["all_pass"] = False
            out["part2_recipes"][m] = {"R": len(B), "S": len(B[0]), "ok": False}
            fail.append(f"m={m}: recipe CE verification FAILED")
    n_ok = sum(1 for v in out["part2_recipes"].values() if v["ok"])
    fail.append(f"existence recipes verified for m=10..60: {n_ok}/51")

    with open(OUT_PATH, "w") as f:
        json.dump(out, f, indent=1)
    print("all_pass:", out["all_pass"])
    for msg in fail:
        print(" -", msg)

if __name__ == "__main__":
    main()
