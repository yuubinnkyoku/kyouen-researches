#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_equal_sum_family.py — K2140 アメンド 4: 等弦和族の構造定理の検証器

定理（全称・ℝ 上・紙証明）: 4 行がすべて弦和 k（行 h は {c_h, k−c_h}・
c_h ≠ k/2・8 点相異なる）の構成（等弦和族・eqpairs=6）に対し、
P_h = c_h(k−c_h)・D_h = h² − P_h・𝒟 = {(h, D_h) : h=0..3} と置くと:

  (E1) 220 原子はちょうど 6 個（全行対——弦和がすべて等しい）。
  (E2) 2111 原子（複行 R・単点行 S,T）は (R,D_R),(S,D_S),(T,D_T) の
       共線性と同値。成立なら x ∈ 行 S・y ∈ 行 T の 4 通りすべてが
       原子（条件は x,y に依存しない）。よって 2111 計数
       = 12 ×（𝒟 の共線 3 点組の個数）。
       導出: (x−p)(x−q) = x²−kx+P_R（p+q=k）で、x ∈ 行 S では
       x²−kx = −P_S（両点で成立）なので (x−p)(x−q) = P_R−P_S。
       一般正規形は (T−R)(D_S−D_R) = (S−R)(D_T−D_R) となり、
       これはまさに 3 点の共線条件。
  (E3) 全 8 点が 1 円上 ⟺ 𝒟 が共線（4 点）。円は X²+Y² = kX+αY+β
       （D_h = αh+β と読み取る）。このとき各列（2⁴=16 通り）は
       すべてこの円上にあり、共線でない列がちょうど 1111 原子
       （1111 計数 = 16 − 共線列数）。

系（整数全 8 点共円構成の分類・一部）: c_h ∈ ℤ・0 ≤ c_h ≤ k のとき
s_h = k−2c_h（奇数）と置くと E3 は s_h² = −4h²+4αh+C、すなわち
**4 つの格子点 (s_h, 2h−α) が円 x²+y² = C+α² 上にあり y 座標が
公差 2 の等差数列**という整数論問題に帰着する。
  (a) k 偶数は不可能（mod 8/16 論法: s_h = 2t_h とすると
      t_0²+t_2² = 2t_1²−2 かつ t_1²+t_3² = 2t_2²−2 が必要だが、
      t_1 偶なら t_0²+t_2² ≡ 6 (mod 8) となり平方和の和
      {0,1,2,4,5} に矛盾。t_1 奇なら t_0,t_2 偶となり
      t_1²+t_3² ≡ 6 or 14 (mod 16) が必要だが t_1² ∈ {1,9} (mod 16)
      より t_3² ∈ {5,7,13,15} (mod 16) となり平方数 {0,1,4,9} に矛盾）。
  (b) |s| ≤ 301 の解はちょうど 2 つの族: |s| = (1,3,3,1)（任意の奇数
      k ≥ 3 で実現・行は {(m,m+1),(m−1,m+2),(m−1,m+2),(m,m+1)}
      (k=2m+1)——最大対称クラスは m=1）と |s| = (35,51,63,73)・
      その逆順（k ≥ 73 で初めて実現・例 k=73: 行
      {(19,54),(11,62),(5,68),(0,73)}・円 X²+Y² = 73X+345Y−1026）。
      両族とも共線列 0 なので atypes は (6,48,16)。エキゾチック族は
      k ≤ 71 には現れない初の全 8 点共円構成。
  (c) 分類の完备性は |s| ≤ 301 での有限検証（開放問題: より大きな
      |s| に第 3 族が存在するか）。

本スクリプトの検証:
  (V1) 整数掃引 k=1..9: すべての等弦和構成で (E1)(E2)(E3) を独立
       det4 全列挙と照合。
  (V2) 最大対称クラス（m=1..6）の atypes (6,48,16) と出版 dump
       （W=8/9/10）の該当クラスとの照合。
  (V3) エキゾチック族 k=73: 全 8 点共円・atypes (6,48,16) を検証。
  (V4) s-組の全枚挙（|s| ≤ 301）: 解がちょうど 2 族 48 個であること。
       偶数 k ≤ 24 に解がないことも数値確認（(a) の有限照合）。
  (V5) テンプレート族（c ≡ 定数）: 𝒟 は放物線 h²−P 上で共線 3 点組
       なし → 2111 なし（アメンド 2 (P1) の回収）。

実行: python3 verify_equal_sum_family.py   （約 60 秒）
出力: stdout（出版ログは output/verify_equal_sum_family.log）
"""
import itertools as _it
import json
import os
from collections import Counter, defaultdict
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))


def det4(pts):
    M = [[x * x + y * y, x, y, 1] for (x, y) in pts]
    d = 0
    for perm in _it.permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
        sgn = -1 if inv % 2 else 1
        d += sgn * M[0][perm[0]] * M[1][perm[1]] * M[2][perm[2]] * M[3][perm[3]]
    return d


def atoms_of(rows):
    pts = sorted((x, h) for h, (a, b) in enumerate(rows) for x in (a, b))
    atoms = {}
    for quad in combinations(pts, 4):
        if det4(quad) != 0:
            continue
        if any((x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0) == 0
               for (x0, y0), (x1, y1), (x2, y2) in combinations(quad, 3)):
            continue
        prof = tuple(sorted(Counter(h for (_, h) in quad).values(), reverse=True))
        atoms[frozenset(quad)] = {(2, 2): 'C', (2, 1, 1): '2', (1, 1, 1, 1): '1'}[prof]
    return atoms


def collinear_triples(D):
    n = 0
    for tri in combinations(range(4), 3):
        r, s, t = tri
        if (s - r) * (D[t] - D[r]) == (t - r) * (D[s] - D[r]):
            n += 1
    return n


def D_full_collinear(D):
    return (D[1] - D[0]) == (D[2] - D[1]) == (D[3] - D[2])


def collinear_columns(rows):
    n = 0
    for choice in _it.product(*[[(a, h), (b, h)] for h, (a, b) in enumerate(rows)]):
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = choice
        if ((x1 - x0) * (y2 - y0) == (x2 - x0) * (y1 - y0)
                and (x2 - x0) * (y3 - y0) == (x3 - x0) * (y1 - y0)):
            n += 1
    return n


def main():
    print("== verify_equal_sum_family (K2140 amend-4 equal-chord-sum structure) ==")
    fails = 0

    # ---- (V1) 整数掃引 k=1..9 ----
    print("\n[V1] integer sweep k=1..9 (independent det4 cross-check):")
    tested = mism = 0
    for k in list(range(1, 10)):
        if k == 2:
            continue
        for c in _it.product(range(0, k + 1), repeat=4):
            if any(ch * 2 == k for ch in c):
                continue
            rows = [tuple(sorted((ch, k - ch))) for ch in c]
            if any(r[0] == r[1] for r in rows):
                continue
            if len(sorted({(x, h) for h, (a, b) in enumerate(rows) for x in (a, b)})) != 8:
                continue
            tested += 1
            P = [ch * (k - ch) for ch in c]
            D = [h * h - P[h] for h in range(4)]
            atoms = atoms_of(rows)
            tc = Counter(atoms.values())
            nC, n2, n1 = tc.get('C', 0), tc.get('2', 0), tc.get('1', 0)
            ct = collinear_triples(D)
            ok = (nC == 6 and n2 == 12 * ct)
            if D_full_collinear(D):
                cc = collinear_columns(rows)
                if n1 != 16 - cc:
                    ok = False
            if not ok:
                mism += 1
                if mism < 6:
                    print("   MISMATCH k=%d c=%s atoms=(%d,%d,%d) ct=%d D=%s"
                          % (k, c, nC, n2, n1, ct, D))
    print("   tested %d configs, mismatches: %d (expect 0) -> %s"
          % (tested, mism, "PASS" if mism == 0 else "FAIL"))
    if mism:
        fails += 1

    # ---- (V2) 最大対称クラス m=1..6 + dump 照合 ----
    print("\n[V2] max-symmetric family m=1..6 + published dump cross-check:")
    bad = 0
    for m in range(1, 7):
        rows = [(m, m + 1), (m - 1, m + 2), (m - 1, m + 2), (m, m + 1)]
        at = atoms_of(rows)
        t = Counter(at.values())
        got = (t.get('C', 0), t.get('2', 0), t.get('1', 0))
        if got != (6, 48, 16):
            bad += 1
        print("   m=%d rows=%s atypes=%s" % (m, rows, got))
    for W in (8, 9, 10):
        path = os.path.join(HERE, "classes_v2_w%d.json" % W)
        if not os.path.exists(path):
            continue
        cls = json.load(open(path))
        hit = [c for c in cls if c["rows"] == [[1, 2], [0, 3], [0, 3], [1, 2]]]
        ok = len(hit) == 1 and hit[0]["atypes"] == [6, 48, 16] and hit[0]["minK"] == 2
        print("   dump W=%d: max-symmetric class present, atypes/minK ok: %s"
              % (W, "PASS" if ok else "FAIL"))
        if not ok:
            bad += 1
    print("   -> %s" % ("PASS" if bad == 0 else "FAIL"))
    if bad:
        fails += 1

    # ---- (V3) エキゾチック族 k=73 ----
    print("\n[V3] exotic family k=73 (s=(35,51,63,73)):")
    k = 73
    c = (19, 11, 5, 0)
    rows = [tuple(sorted((ch, k - ch))) for ch in c]
    beta = (1225 - k * k) // 4
    on_circle = all(x * x + h * h == k * x + 345 * h + beta
                    for h, (a, b) in enumerate(rows) for x in (a, b))
    at = atoms_of(rows)
    t = Counter(at.values())
    got = (t.get('C', 0), t.get('2', 0), t.get('1', 0))
    cc = collinear_columns(rows)
    ok = on_circle and got == (6, 48, 16) and cc == 0
    print("   rows=%s" % [list(r) for r in rows])
    print("   all 8 on circle X^2+Y^2 = 73X+345Y-1026: %s" % on_circle)
    print("   atypes=%s (expect (6,48,16)), collinear columns=%d -> %s"
          % (got, cc, "PASS" if ok else "FAIL"))
    if not ok:
        fails += 1

    # ---- (V4) s-組全枚挙 + 偶数 k 不可能性の数値照合 ----
    print("\n[V4] s-tuple classification (|s| <= 301) and even-k check:")
    L = 301
    odds = [s for s in range(-L, L + 1) if s % 2 != 0]
    sq = {s: s * s for s in odds}
    tuples = []
    for s2 in odds:
        for s1 in odds:
            v = 2 * sq[s1] - 8 - sq[s2]
            if v <= 0:
                continue
            r = int(v ** 0.5)
            if r * r != v or r % 2 == 0 or r > L:
                continue
            for s0 in (r, -r):
                v3 = 2 * sq[s2] - 8 - sq[s1]
                if v3 <= 0:
                    continue
                r3 = int(v3 ** 0.5)
                if r3 * r3 != v3 or r3 % 2 == 0 or r3 > L:
                    continue
                for s3 in (r3, -r3):
                    tuples.append((s0, s1, s2, s3))
    fam1 = [t for t in tuples if tuple(sorted(abs(x) for x in t)) == (1, 1, 3, 3)]
    fam2 = [t for t in tuples if tuple(sorted(abs(x) for x in t)) == (35, 51, 63, 73)]
    other = [t for t in tuples if t not in fam1 and t not in fam2]
    ok = (len(tuples) == 48 and len(fam1) == 16 and len(fam2) == 32 and not other)
    print("   total s-tuples: %d (expect 48): fam(1,3,3,1)=%d (expect 16), "
          "fam(35,51,63,73)=%d (expect 32), other=%d (expect 0)"
          % (len(tuples), len(fam1), len(fam2), len(other)))
    print("   -> %s" % ("PASS" if ok else "FAIL"))
    if not ok:
        fails += 1
    # 偶数 k: D-共線な整数構成がないことを直接確認（k 偶数 ≤ 24）
    n_even = 0
    for k in range(2, 25):
        if k % 2 != 0:
            continue
        for c in _it.product(range(0, k + 1), repeat=4):
            if any(ch * 2 == k for ch in c):
                continue
            rows = [tuple(sorted((ch, k - ch))) for ch in c]
            if any(r[0] == r[1] for r in rows):
                continue
            P = [ch * (k - ch) for ch in c]
            D = [h * h - P[h] for h in range(4)]
            if D_full_collinear(D):
                n_even += 1
    print("   even k<=24 all-8-circle configs: %d (expect 0) -> %s"
          % (n_even, "PASS" if n_even == 0 else "FAIL"))
    if n_even:
        fails += 1

    # ---- (V5) テンプレート族: 2111 なし ----
    print("\n[V5] template family (c constant) recovers amend-2 (P1):")
    bad = 0
    for k in range(1, 15):
        if k == 2:
            continue
        for cc_ in (0, 1):
            c = (cc_,) * 4
            rows = [tuple(sorted((ch, k - ch))) for ch in c]
            if rows[0][0] == rows[0][1]:
                continue
            P = [ch * (k - ch) for ch in c]
            D = [h * h - P[h] for h in range(4)]
            if collinear_triples(D) != 0:
                bad += 1
            at = atoms_of(rows)
            if Counter(at.values()).get('2', 0) != 0:
                bad += 1
    print("   k=1..14 (c=0/1): collinear triples and 2111 atoms all zero: %s"
          % ("PASS" if bad == 0 else "FAIL"))
    if bad:
        fails += 1

    print("\n== RESULT: %s (0 failures expected) ==" %
          ("ALL MATCH" if fails == 0 else "%d FAILURES" % fails))
    return fails


if __name__ == "__main__":
    raise SystemExit(0 if main() == 0 else 1)
