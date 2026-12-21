#!/usr/bin/env python3
"""
verify_fprime_surfaces_indep.py — K2071 f′ 族 (Type M / Type O) の独立検証 (4 パート)

対象: research/knowledge/items/K2071-three-row-q4-fprime-surface-unification.md
  Type M  = Σ₁: K² + W² = 2u² − 8 (K=2a−T, W=2b−T, u=T−2p, K ≡ W ≡ u mod 2,
           K ≠ W, K+W ≠ 0, u ≥ 1)・行 0=行 2 同一対 {a,b}・1 クラス/解
           T = max(−K,−W,u) 正規化・span = (max(K,W,u)+max(−K,−W,u))/2
  Type O  = Σ₃: D² − u² − 8d² = 8 (D=S−T, d=near 行 half-diff)・
           g = (4d−D−u)/2 強制・far={0,4d}, near={d,3d}, odd={g,g+u}・
           span = max(4d, g+u) − min(0,g)・行反転鏡映で 2 クラス/解
  f′(m)   = Σ_s [nM(s) + 2·nO(s)]·(m−s)   (非テンプレート活動類の質量)

パート:
  A. Σ₁/Σ₃ から span 表 (≤99) を独立再計算し、K2071 出版表と照合
     (Type M 27 span・108 クラス / Type O 30 span・66 解 = 132 クラス)
  B. 全 Type M/O クラス (span ≤ 99) を幾何直接解析 (det4 共円・被覆トリプル
     全数調査) し、per-U (0,1,0,0)・弦和パターンを確認 — fp 残差照合
     (span ≤ 78) に対し独立経路かつ span ≤ 99 への拡張
  C. f′(m) の全出版値照合 (m=4..12, 33, 34, 35, 77..100 の 36 点)
  D. span ≤ 10 の (2,2,2) 完全全列挙 (min=0 正規化 75,250 配置) により
     分類完備性 (非等和活性クラス = Type M / Type O / span-2 特殊 のみ)
     を独立実装で確認

規約 (K1671): 行 0,1,2 (高さ 0,1,2)・整数列・220 原子 = [2+2+0 等列和]
(平行弦の等列和 ⟺ 共円)・211 原子 = [2+1+1 det4=0]・被覆トリプル =
3 原子の点和集合が 6 点 U と一致 (12 スロット → 各点ちょうど 2 回)・
comp_c = トリプル内の 220 原子数。
実行: python3 verify_fprime_surfaces_indep.py (決定論的・外部依存なし)
"""

import sys

def is_square(n):
    if n < 0:
        return -1
    r = int(round(n ** 0.5))
    while r * r > n:
        r -= 1
    while (r + 1) * (r + 1) <= n:
        r += 1
    return r if r * r == n else -1

def det4(m):
    """4x4 整数行列式 (24 項直接展開)。"""
    d = 0
    for c0 in range(4):
        for c1 in range(4):
            if c1 == c0:
                continue
            for c2 in range(4):
                if c2 == c0 or c2 == c1:
                    continue
                c3 = 6 - c0 - c1 - c2
                perm = (c0, c1, c2, c3)
                inv = 0
                for i in range(4):
                    for j in range(i + 1, 4):
                        if perm[i] > perm[j]:
                            inv += 1
                s = 1 if inv % 2 == 0 else -1
                d += s * m[0][c0] * m[1][c1] * m[2][c2] * m[3][c3]
    return d

def analyze(rows):
    """rows = [row0 の 2 列, row1 の 2 列, row2 の 2 列] → (弦和, per-U, 原子数)。
    220: 2+2+0 等列和 (3 サブセット・和判定のみ)。
    211: 2+1+1 det4=0 (12 サブセット)。3+1+0 等は原子でない。"""
    pts = [(x, h) for h, pr in enumerate(rows) for x in pr]
    sums = [pr[0] + pr[1] for pr in rows]
    atoms = []  # (frozenset(点番号), is220)
    # 220 原子 (2+2+0): 空行を選び残 2 行の両方の点を取る
    for empty in range(3):
        i, j = [r for r in range(3) if r != empty]
        if sums[i] == sums[j]:
            idx = frozenset([2 * i, 2 * i + 1, 2 * j, 2 * j + 1])
            atoms.append((idx, True))
    # 211 原子 (2+1+1): 2 点行を選び他方の各行から 1 点ずつ
    for two in range(3):
        o1, o2 = [r for r in range(3) if r != two]
        for q1 in (2 * o1, 2 * o1 + 1):
            for q2 in (2 * o2, 2 * o2 + 1):
                sub = [pts[2 * two], pts[2 * two + 1], pts[q1], pts[q2]]
                m = [[x * x + h * h, x, h, 1] for (x, h) in sub]
                if det4(m) == 0:
                    atoms.append((frozenset([2 * two, 2 * two + 1, q1, q2]), False))
    perU = [0, 0, 0, 0]
    n = len(atoms)
    for i in range(n):
        s1, t1 = atoms[i]
        for j in range(i + 1, n):
            s2, t2 = atoms[j]
            for k in range(j + 1, n):
                s3, t3 = atoms[k]
                if len(s1 | s2 | s3) == 6:
                    perU[(1 if t1 else 0) + (1 if t2 else 0) + (1 if t3 else 0)] += 1
    return sums, perU, n

# ---------- 出版値 (K2071) ----------
PUB_M = {3: 4, 7: 2, 8: 4, 13: 4, 17: 4, 18: 4, 21: 4, 30: 4, 31: 4, 32: 4,
         41: 2, 43: 4, 46: 4, 47: 8, 50: 4, 55: 4, 57: 4, 68: 4, 72: 4, 73: 4,
         75: 4, 76: 4, 83: 4, 91: 4, 93: 4, 98: 4, 99: 4}
PUB_O = {6: 4, 9: 4, 12: 4, 14: 4, 16: 4, 23: 4, 25: 4, 26: 4, 32: 4, 34: 4,
         36: 4, 39: 4, 42: 8, 49: 4, 52: 4, 53: 4, 59: 4, 60: 4, 62: 4, 64: 4,
         68: 4, 72: 4, 81: 4, 82: 4, 83: 4, 84: 4, 86: 8, 92: 4, 94: 8, 99: 4}
PUB_F = {4: 4, 5: 8, 6: 12, 7: 20, 8: 30, 9: 44, 10: 62, 11: 80, 12: 98,
         33: 1084, 34: 1158, 35: 1236,
         77: 6656, 78: 6836, 79: 7016, 80: 7196, 81: 7376, 82: 7560, 83: 7748,
         84: 7944, 85: 8144, 86: 8344, 87: 8552, 88: 8760, 89: 8968, 90: 9176,
         91: 9384, 92: 9596, 93: 9812, 94: 10032, 95: 10260, 96: 10488,
         97: 10716, 98: 10944, 99: 11176, 100: 11416}

def main():
    ok_all = True

    # ===== パート A+B: Σ₁ / Σ₃ 全解列挙・span 表再計算・幾何検証 =====
    m_tab, o_tab = {}, {}
    m_geo_bad, o_geo_bad = [], []
    m_sols, o_sols = [], []
    for u in range(1, 221):
        rhs = 2 * u * u - 8
        for K in range(-220, 221):
            W2 = rhs - K * K
            if W2 < 0:
                continue
            W = is_square(W2)
            if W < 0:
                continue
            for Wv in ([0] if W == 0 else [W, -W]):
                if K == Wv or K + Wv == 0 or K > Wv:
                    continue
                if (K - u) % 2 or (Wv - u) % 2:
                    continue
                T = max(-K, -Wv, u)
                span = (max(K, Wv, u) + max(-K, -Wv, u)) // 2
                if span > 99:
                    continue
                m_tab[span] = m_tab.get(span, 0) + 1
                m_sols.append((K, Wv, u, span))
                # 幾何検証 (パート B): 行 0=行 2 = {a,b}, 行 1 = {p, T−p}
                a, b, p = (T + K) // 2, (T + Wv) // 2, (T - u) // 2
                sums, perU, n_atoms = analyze([[a, b], [p, T - p], [a, b]])
                if not (perU == [0, 1, 0, 0] and sums[0] == sums[2]
                        and sums[0] != sums[1]):
                    m_geo_bad.append((K, Wv, u, perU, sums))
    for d in range(1, 81):
        for u in range(1, 221):
            D2 = 8 + u * u + 8 * d * d
            D = is_square(D2)
            if D < 0:
                continue
            for Dv in ([0] if D == 0 else [D, -D]):
                if (Dv + u) % 2:
                    continue
                g = (4 * d - Dv - u) // 2
                span = max(4 * d, g + u) - min(0, g)
                if span > 99:
                    continue
                o_tab[span] = o_tab.get(span, 0) + 1
                o_sols.append((Dv, u, d, span))
                # 幾何検証 (パート B): 両鏡映 (k=2: far,near,odd / k=0: odd,near,far)
                far, near, odd = [0, 4 * d], [d, 3 * d], [g, g + u]
                for rows in ([far, near, odd], [odd, near, far]):
                    sums, perU, n_atoms = analyze(rows)
                    pair_ok = (sums[0] == sums[1] and sums[1] != sums[2]) or \
                              (sums[1] == sums[2] and sums[0] != sums[1])
                    if not (perU == [0, 1, 0, 0] and pair_ok):
                        o_geo_bad.append((Dv, u, d, perU, sums))
    n_m = sum(m_tab.values())
    n_o = sum(o_tab.values())
    print("A. span 表の曲面からの独立再計算 (span ≤ 99)")
    print("   Type M: %d クラス (出版 %d)" % (n_m, sum(PUB_M.values())))
    print("   Type O: %d 解 = %d クラス (出版 %d)" % (n_o, 2 * n_o, sum(PUB_O.values())))
    m_ok = all(m_tab.get(s, 0) == c for s, c in PUB_M.items()) and \
        all(PUB_M.get(s, 0) == c for s, c in m_tab.items())
    o_ok = all(2 * o_tab.get(s, 0) == c for s, c in PUB_O.items()) and \
        all(PUB_O.get(s, 0) == 2 * c for s, c in o_tab.items())
    print("   A-M span 表照合 (27 span): %s" % ("PASS" if m_ok else "FAIL"))
    print("   A-O span 表照合 (30 span・×2 鏡映): %s" % ("PASS" if o_ok else "FAIL"))
    print("B. 全クラスの幾何直接解析 (det4 共円・被覆トリプル全数調査)")
    print("   Type M %d クラス: per-U (0,1,0,0)・弦和 S0=S2≠S1 違反 %d" % (n_m, len(m_geo_bad)))
    print("   Type O %d 解 × 2 鏡映 = %d クラス: per-U (0,1,0,0)・隣接等対 違反 %d"
          % (n_o, 2 * n_o, len(o_geo_bad)))
    print("   B-M: %s / B-O: %s" % ("PASS" if not m_geo_bad else "FAIL",
                                    "PASS" if not o_geo_bad else "FAIL"))
    ok_all = ok_all and m_ok and o_ok and not m_geo_bad and not o_geo_bad
    if m_geo_bad:
        print("   m_geo_bad sample:", m_geo_bad[:3])
    if o_geo_bad:
        print("   o_geo_bad sample:", o_geo_bad[:3])

    # ===== パート C: f′(m) 全出版値照合 =====
    def fprime(m):
        return sum((m_tab.get(s, 0) + 2 * o_tab.get(s, 0)) * (m - s)
                   for s in range(3, min(99, m - 1) + 1))
    bad_f = [(m, v, fprime(m)) for m, v in sorted(PUB_F.items()) if fprime(m) != v]
    print("C. f′(m) = Σ_s [nM(s)+2·nO(s)](m−s) 出版値照合 (%d 点)" % len(PUB_F))
    print("   m=4..12, 33..35, 77..100 → 違反 %d" % len(bad_f))
    print("   C: %s" % ("PASS" if not bad_f else "FAIL"))
    if bad_f:
        print("   mismatch sample:", bad_f[:5])
    ok_all = ok_all and not bad_f

    # ===== パート D: span ≤ 10 完全全列挙・分類完備性 =====
    W = 10
    pairs = [[x, y] for x in range(W + 1) for y in range(x + 1, W + 1)]
    checked = active = 0
    tmpl_395 = tmpl_triplet = 0
    m_pat = {}
    o_pat = {}
    distinct = []
    m_ident_bad = 0
    for r0 in pairs:
        if r0[0] and True:
            pass
        for r1 in pairs:
            for r2 in pairs:
                if r0[0] and r1[0] and r2[0]:
                    continue  # min=0 正規化
                checked += 1
                sums, perU, n_atoms = analyze([r0, r1, r2])
                if perU == [0, 0, 0, 0]:
                    continue
                active += 1
                s0, s1, s2 = sums
                span = max(r0[1], r1[1], r2[1])
                if s0 == s1 == s2:
                    if perU == [196, 162, 36, 1]:
                        tmpl_395 += 1
                    elif perU == [0, 0, 0, 1]:
                        tmpl_triplet += 1
                    else:
                        print("   D-FAIL: 想定外の等和 per-U", r0, r1, r2, perU)
                        ok_all = False
                elif s0 == s2:
                    m_pat[span] = m_pat.get(span, 0) + 1
                    if r0 != r2:
                        m_ident_bad += 1
                    if perU != [0, 1, 0, 0]:
                        print("   D-FAIL: M 型 per-U", r0, r1, r2, perU)
                        ok_all = False
                elif s0 == s1 or s1 == s2:
                    o_pat[span] = o_pat.get(span, 0) + 1
                    if perU != [0, 1, 0, 0]:
                        print("   D-FAIL: O 型 per-U", r0, r1, r2, perU)
                        ok_all = False
                else:
                    distinct.append((r0, r1, r2, perU, span))
    exp_m = {s: c for s, c in PUB_M.items() if s <= W}
    exp_o = {s: c for s, c in PUB_O.items() if s <= W}
    d_ok = (m_pat == exp_m and o_pat == exp_o and m_ident_bad == 0
            and len(distinct) == 2
            and all(x[3] == [1, 0, 0, 0] and x[4] == 2 for x in distinct))
    print("D. span ≤ %d 完全全列挙: %d 配置・活性 %d" % (W, checked, active))
    print("   等和: テンプレート per-U (196,162,36,1) %d 類・弦三重項 (0,0,0,1) %d 類"
          % (tmpl_395, tmpl_triplet))
    print("   Type M: %s (出版表 span≤%d %s)・同一対違反 %d"
          % (m_pat, W, exp_m, m_ident_bad))
    print("   Type O: %s (出版表 span≤%d %s)" % (o_pat, W, exp_o))
    print("   全相異: %d 類 %s" % (len(distinct),
          [(x[0], x[1], x[2], x[3]) for x in distinct]))
    print("   D: %s" % ("PASS" if d_ok else "FAIL"))
    ok_all = ok_all and d_ok

    print()
    print("=== まとめ: %s ===" % ("ALL PASS" if ok_all else "FAILURES PRESENT"))
    print("A-M 27 span / A-O 30 span 表一致・B 240 クラス幾何 0 違反・"
          "C f′ 36 点一致・D 分類完備 (span≤10)")
    return 0 if ok_all else 1

if __name__ == "__main__":
    sys.exit(main())
