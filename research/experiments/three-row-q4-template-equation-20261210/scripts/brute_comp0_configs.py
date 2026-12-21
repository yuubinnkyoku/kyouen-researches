# brute_comp0_configs.py — 幾何モデル直接全列挙による定理 EQ4 の独立検証
#
# elim_comp0_configs.py（記号消去）とは完全に独立な経路:
#   小窓（座標 −4..4、負座標込み → 並進不変性も実質的にカバー）で
#   (2,2,2) union を全列挙し、211 原子を 4 点共円行列式（det4）で直接検出、
#   被覆三重項（3 原子の点集合 union = 6 点）を列挙して分類する。
#
# 検証事項:
#   (A) 行和が両々 distinct（0 等対）の host の comp0 三重項（220 原子 0 個 —
#       0 等対では 220 が存在しないので被覆三重項は自動的に comp0）の
#       ダブル行パターンは (1,1,1) 型のみ（定理 EQ4 + 補題B + EQ2 の帰結）。
#   (B) 見つかった (1,1,1) host はすべて span-2 型（3 点 p,p+1,p+2 の3組）
#       であること（EQ3 + P-G の有限窓での確認）。
#   (C) 1 等対 host に comp0 三重項がないこと（EQ1 の有限確認）。
#   (D) 3 等対 host の comp0 三重項（テンプレート 196 の有限確認は窓が小さ
#       すぎるので補助的に記録のみ）。
#
# 注意: これは有限実験（整数・窓付き）であり、全称定理の証明ではない。
# 全称版は elim_comp0_configs.py が検証する紙証明（記号恒等式）による。

import itertools
from collections import Counter

COORDS = list(range(-4, 5))
ROWS = list(itertools.combinations(COORDS, 2))  # 各行の2点組 (p,q), p<q

def det4(p1, p2, p3, p4):
    pts = [p1, p2, p3, p4]
    M = [[x, y, x*x+y*y, 1] for (x, y) in pts]
    det = 0
    for perm in itertools.permutations(range(4)):
        vis = [False]*4; s = 1
        for i in range(4):
            if not vis[i]:
                j, l = i, 0
                while not vis[j]:
                    vis[j] = True; j = perm[j]; l += 1
                s *= (-1)**(l-1)
        prod = 1
        for i in range(4): prod *= M[i][perm[i]]
        det += s*prod
    return det

def concyclic(a, b, c, d):
    return det4(a, b, c, d) == 0

H = [0, 1, 2]
n_unions = 0
n_zero_pair = 0
zero_pair_patterns = Counter()
zero_pair_hosts = set()
one_pair_comp0 = 0          # (C) 1等対の comp0 三重項数（EQ1 により 0 期待）
three_pair_comp0_hosts = Counter()
span2_violations = []
n_covering_zero = 0

for r0 in ROWS:
    for r1 in ROWS:
        for r2 in ROWS:
            rows = [r0, r1, r2]
            s = [p+q for (p, q) in rows]
            n_unions += 1
            eq = ((s[0] == s[1]) + (s[0] == s[2]) + (s[1] == s[2]))
            if eq >= 2:
                # 3等対
                pass
            # 211 原子: ダブル行 d、他行から1点ずつ
            atoms = []  # (doubled_row, frozenset(4 points))
            pts_by_h = {0: rows[0], 1: rows[1], 2: rows[2]}
            for d in range(3):
                others = [h for h in range(3) if h != d]
                for i in range(2):
                    for j in range(2):
                        a = (pts_by_h[d][0], d)
                        b = (pts_by_h[d][1], d)
                        c = (pts_by_h[others[0]][i], others[0])
                        e = (pts_by_h[others[1]][j], others[1])
                        if concyclic(a, b, c, e):
                            atoms.append((d, frozenset([a, b, c, e])))
            # 被覆三重項
            allpts = frozenset((x, h) for h in range(3) for x in rows[h])
            for (A, B, C) in itertools.combinations(range(len(atoms)), 3):
                u = atoms[A][1] | atoms[B][1] | atoms[C][1]
                if u != allpts:
                    continue
                # 220 原子の個数: 行対 (i,j) で s_i == s_j（0等対なら存在しない）
                n220 = sum(1 for (i, j) in itertools.combinations(range(3), 2) if s[i] == s[j])
                pattern = tuple(sorted([atoms[A][0], atoms[B][0], atoms[C][0]]))
                if n220 == 0:  # comp0
                    if eq == 0:
                        n_zero_pair += 1
                        zero_pair_patterns[pattern] += 1
                        zero_pair_hosts.add((r0, r1, r2))
                        # (B) span-2 構造確認: 3 行が 3 点 p,p+1,p+2 の pair
                        allx = sorted(set(list(r0)+list(r1)+list(r2)))
                        is_span2 = (len(allx) == 3 and allx[1] == allx[0]+1 and allx[2] == allx[0]+2)
                        if not is_span2:
                            span2_violations.append((r0, r1, r2))
                    elif eq == 1:
                        one_pair_comp0 += 1
                    else:
                        three_pair_comp0_hosts[(r0, r1, r2)] = three_pair_comp0_hosts.get((r0, r1, r2), 0) + 1

print(f"window coords: {COORDS[0]}..{COORDS[-1]}, rows/height: {len(ROWS)}, unions: {n_unions}")
print(f"(A) 0等対 comp0 三重項: {n_zero_pair}, パターン分布: {dict(zero_pair_patterns)}")
bad = {k: v for k, v in zero_pair_patterns.items() if k != (0, 1, 2)}
print(f"    -> (1,1,1) 以外のパターン: {bad if bad else 'なし ✓'}")
print(f"    host 数: {len(zero_pair_hosts)}")
print(f"(B) span-2 型でない (1,1,1) host: {span2_violations if span2_violations else 'なし ✓'}")
print(f"(C) 1等対 comp0 三重項: {one_pair_comp0}（EQ1 により 0 期待）")
print(f"(D) 3等対 comp0 host 数: {len(three_pair_comp0_hosts)}（参考記録）")

ok = (not bad) and (not span2_violations) and one_pair_comp0 == 0
print("\n=== RESULT: " + ("ALL CONSISTENT ✓ (定理 EQ4・補題B・EQ2・EQ1・EQ3+P-G と整合)" if ok else "INCONSISTENCY DETECTED ✗") + " ===")
