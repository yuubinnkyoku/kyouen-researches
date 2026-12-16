#!/usr/bin/env python3
# witness_check_independent.py — K0351 出版 witness 21件の言語レベル独立検証（Python）
#
# Node.js 監査ツール (k0351_mathcore_audit.js) に対する独立層:
#   - 言語: Python 3（JS ではない）
#   - 演算: fractions.Fraction の厳密有理数（JS number ではない）
#   - 行列式: 4x4 を 24 順列の全展開で直接計算（余因子展開ではない）
#   - 幾何判定: 4点の lifted 行列 [[x^2+y^2, x, y, 1]] の det==0 ⟺ 共円 or 共線
#     （共線も det==0 で拾う: 4点が一直線なら lifted 行列は特異）
#
# 検証項目（各 witness）:
#   safe      — 全 C(n,4) 組の det がすべて非ゼロ
#   maximal   — 全空セル (x,y) に置いたとき既存3点との何らかの4点組で det==0（置けない）
#   deficient — 行ごとの点数の最小値 ≤ 2（行欠損）
#   rows      — 行ごとの点数
#
# 追加: pair-sum 判定（2行 x1+x2 一致 ⟺ 4点共円）との交叉。円の行制限
#   x^2 + y^2 + Dx + Ey + F = 0 の行 y=r 上の制限は x^2 + Dx + (r^2+Er+F) = 0 で
#   根和は -D（行非依存）→ 2行にまたがる4点組 (2+2) が共円 ⟺ pair-sum 一致。
#   3点以下の行同士の共円は 2+2 分割のみ（円は各行高々2点）。
#
# 使用: python3 witness_check_independent.py <witnesses.txt>
# 出力: 1 witness 1 行の JSONL + 最終 summary 行

import sys
from fractions import Fraction
from itertools import combinations, permutations
import json

# ---- 4x4 行列式: 順列全展開（Fraction 厳密値）----
def det4_frac(pts):
    # pts: 4点 [(x,y)] — lifted 行列 [[x^2+y^2, x, y, 1]]
    M = []
    for (x, y) in pts:
        M.append([Fraction(x * x + y * y), Fraction(x), Fraction(y), Fraction(1)])
    total = Fraction(0)
    rows = list(range(4))
    for perm in permutations(rows):
        sign = 1
        # 順列の符号（転倒数）
        p = list(perm)
        for i in range(4):
            for j in range(i + 1, 4):
                if p[i] > p[j]:
                    sign = -sign
        term = Fraction(sign)
        for i in range(4):
            term *= M[i][perm[i]]
        total += term
    return total

def forbidden4(pts4):
    """4点が共円または共線なら True（lifted det == 0）"""
    return det4_frac(pts4) == 0

def check_safety(stones):
    """全4点組が禁止（共円/共線）でないこと"""
    for quad in combinations(stones, 4):
        if forbidden4(quad):
            return False, quad
    return True, None

def check_maximality(stones, m):
    """全空セルが置けない（置くと何らかの4点組が禁止）こと"""
    occupied = set(stones)
    for y in range(3):
        for x in range(m):
            if (x, y) in occupied:
                continue
            can_place = True
            for triple in combinations(stones, 3):
                if forbidden4(list(triple) + [(x, y)]):
                    can_place = False
                    break
            if can_place:
                return False, (x, y)  # 安全に置ける空セルが残っている
    return True, None

def pair_sum_crosscheck(stones):
    """pair-sum 判定と det 判定の交叉: 2行にまたがる 2+2 点組で
       det==0 ⟺ pair-sum 一致 が全組で成り立つこと"""
    mismatches = 0
    checked = 0
    for (r1, r2) in [(0, 1), (0, 2), (1, 2)]:
        P1 = [(x, y) for (x, y) in stones if y == r1]
        P2 = [(x, y) for (x, y) in stones if y == r2]
        for two1 in combinations(P1, 2):
            for two2 in combinations(P2, 2):
                quad = list(two1) + list(two2)
                d = det4_frac(quad)
                ps = (two1[0][0] + two1[1][0]) == (two2[0][0] + two2[1][0])
                if (d == 0) != ps:
                    mismatches += 1
                checked += 1
    return checked, mismatches

def main():
    path = sys.argv[1]
    n_pass = 0
    n_bad = 0
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            m_str, fname, coord = line.split('|')
            m = int(m_str)
            stones = []
            for tok in coord.split(','):
                x_s, y_s = tok.split(':')
                stones.append((int(x_s), int(y_s)))
            rows = [sum(1 for (x, y) in stones if y == r) for r in range(3)]
            safe, bad_quad = check_safety(stones)
            maximal, free_cell = check_maximality(stones, m)
            deficient = min(rows) <= 2
            ps_checked, ps_mismatch = pair_sum_crosscheck(stones)
            ok = safe and maximal and deficient and ps_mismatch == 0
            rec = {
                'm': m, 'fname': fname, 'stones': len(stones), 'rows': rows,
                'safe': safe, 'maximal': maximal, 'deficient': deficient,
                'pairSumChecked': ps_checked, 'pairSumMismatch': ps_mismatch,
                'verdict': 'PASS' if ok else 'BAD',
            }
            if not safe:
                rec['badQuad'] = [list(p) for p in bad_quad]
            if not maximal:
                rec['freeCell'] = list(free_cell)
            print(json.dumps(rec))
            if ok:
                n_pass += 1
            else:
                n_bad += 1
    print(json.dumps({'summary': {'pass': n_pass, 'bad': n_bad}}))

if __name__ == '__main__':
    main()
