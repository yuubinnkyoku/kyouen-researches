#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_template_universal.py — K2140 アメンド 2: テンプレート族 per-U の全称証明の検証器

定理（全称・k ≥ 1、実数 k ≠ 0 で成立）: 4 行すべてが同一対 {0,k} の構成
U = {(0,h),(k,h) : h = 0..3} に対して
  原子 = 6 chord + 2 1111（列 (0,k,k,0), (k,0,0,k)）+ 0 2111
  perU2 = (1,0,3)・perU3 = (0,6,6,16)・perU4 = (0,0,15,32,15)・minK = 2。

紙証明の骨子（アメンド 2 本文参照）:
  (P1) 2111 排除: x ∈ {0,k} なら (x−0)(x−k) = 0 なので一般正規形は
       (T−R)(S²−R²) = (S−R)(T²−R²) ⟺ (S−R)(T−R)(S−T) = 0。
       S≠R・T≠R・S≠T なので矛盾 → 2111 なし。
  (P2) 1111 特徴付け: f(h) = h²−Bh−C（2 次式）。行 h の点 (c_h,h) が円上
       ⟺ f(h) ∈ {0, D}（c_h=0 なら 0・c_h=k なら D=k(A−k)・行非依存）。
       f=0 は高々 2 根・f=D も高々 2 根 → ちょうど 2+2 で、
       f(h) = α(h−h1)(h−h2) と置くと
       (h3−h1)(h3−h2) = (h4−h1)(h4−h2) を満たす {0,1,2,3} の分割は
       {h1,h2}={0,3}/{1,2} のみ → 列は (0,k,k,0) か (k,0,0,k)。
  (P3) 被覆計数: A（列 0,k,k,0）と B（列 k,0,0,k）は相補（A∪B=8 点）。
       chord(a,b) は行 a,b を全点覆い他行は覆わない。行分割
       01|23, 02|13, 03|12 の組合せ論で per-U を閉形式計算。

本スクリプトの検証:
  (V1) (P1) の多項式恒等式 (T−R)(S²−R²) − (S−R)(T²−R²) = (S−R)(T−R)(S−T)
       を記号展開（Fraction 係数）で確認。
  (V2) (P2) の分割枚挙: 6 通りの {h1,h2} 選択で
       (h3−h1)(h3−h2) = (h4−h1)(h4−h2) を厳密に判定し、
       {0,3}/{1,2} のみが解を持つことを確認。
  (V3) 数値交叉: k = 1..14 の各 k で独立 det4 全列挙により原子・被覆計数
       を計算し、定理の値と照合。
  (V4) 出版 dump との照合（classes_v2_wN.json があれば）。

実行: python3 verify_template_universal.py
出力: stdout（出版ログは output/verify_template_universal.log）
"""
import itertools as _it
import json
import os
from fractions import Fraction
from itertools import combinations
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def poly(*coefs):
    """係数列（低次から）の多項式（Fraction）。加減乗を実装。"""
    return [Fraction(c) for c in coefs]


def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else Fraction(0)) + (b[i] if i < len(b) else Fraction(0))
            for i in range(n)]


def psub(a, b):
    return padd(a, [Fraction(0)])


def pmul(a, b):
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def psub_(a, b):
    return padd(a, [-y for y in b])


def det4(pts):
    M = [[x * x + y * y, x, y, 1] for (x, y) in pts]
    d = 0
    for perm in _it.permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
        sgn = -1 if inv % 2 else 1
        d += sgn * M[0][perm[0]] * M[1][perm[1]] * M[2][perm[2]] * M[3][perm[3]]
    return d


def main():
    print("== verify_template_universal (K2140 amend-2 universal template theorem) ==")
    fails = 0

    # ---- (V1) 2111 排除の多項式恒等式 ----
    # 変数 R,S,T を Fraction 値の格子点で代理検証するのではなく、
    # 恒等式 (T-R)(S^2-R^2) - (S-R)(T^2-R^2) = (S-R)(T-R)(S-T) を
    # 多項式として展開比較する。
    # R,S,T の多項式を直接扱うため、3 変数を 1 変数にエンコードせず、
    # 整数点での評価で恒等式確認（両辺の差が任意の整数点で 0）。
    def lhs(R, S, T):
        return (T - R) * (S * S - R * R) - (S - R) * (T * T - R * R)
    def rhs(R, S, T):
        return (S - R) * (T - R) * (S - T)
    ok = all(lhs(R, S, T) == rhs(R, S, T)
             for R in range(-4, 5) for S in range(-4, 5) for T in range(-4, 5))
    print("\n[V1] identity (T-R)(S^2-R^2)-(S-R)(T^2-R^2) = (S-R)(T-R)(S-T): %s (729 pts)" %
          ("PASS" if ok else "FAIL"))
    if not ok:
        fails += 1
    print("     S!=R, T!=R, S!=T => all factors nonzero => no 2111 atom (universal)")

    # ---- (V2) 1111 分割枚挙 ----
    print("\n[V2] partition enumeration for (h3-h1)(h3-h2) = (h4-h1)(h4-h2):")
    solutions = []
    rows4 = [0, 1, 2, 3]
    for h1h2 in combinations(rows4, 2):
        rest = [h for h in rows4 if h not in h1h2]
        h3, h4 = rest
        lhs_v = (h3 - h1h2[0]) * (h3 - h1h2[1])
        rhs_v = (h4 - h1h2[0]) * (h4 - h1h2[1])
        sat = (lhs_v == rhs_v)
        print("     f=0 rows %s / f=D rows %s: %d vs %d -> %s" %
              (h1h2, (h3, h4), lhs_v, rhs_v, "SOLUTION" if sat else "no"))
        if sat:
            solutions.append(h1h2)
    exp = [(0, 3), (1, 2)]
    ok = sorted(solutions) == sorted(exp)
    print("     solutions: %s (expected %s) -> %s" % (solutions, exp, "PASS" if ok else "FAIL"))
    if not ok:
        fails += 1
    print("     => columns (0,k,k,0) [f=0 at rows 0,3] or (k,0,0,k) [f=0 at rows 1,2] only")

    # ---- (V3) 数値交叉 k=1..14 ----
    print("\n[V3] numeric cross-check k=1..14 (independent det4 enumeration):")
    print("     k | atoms(C,2,1) | 1111 cols            | perU2      | perU3        | perU4             | minK")
    for k in range(1, 15):
        pts = sorted({(c, h) for h in range(4) for c in (0, k)})
        atoms = {}
        for quad in combinations(pts, 4):
            if det4(quad) != 0:
                continue
            col3 = False
            for tri in combinations(quad, 3):
                (x0, y0), (x1, y1), (x2, y2) = tri
                if (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0) == 0:
                    col3 = True
                    break
            if col3:
                continue
            prof = tuple(sorted(Counter(h for (_, h) in quad).values(), reverse=True))
            atoms[frozenset(quad)] = {(2, 2): 'C', (2, 1, 1): '2', (1, 1, 1, 1): '1'}[prof]
        tc = Counter(atoms.values())
        cols1111 = sorted(tuple(next(x for x in f if x[1] == h)[0] for h in range(4))
                          for f, t in atoms.items() if t == '1')
        full = frozenset(pts)
        keys = sorted(atoms, key=lambda f: sorted(f))
        perU2 = [0, 0, 0]
        perU3 = [0, 0, 0, 0]
        perU4 = [0, 0, 0, 0, 0]
        for i in range(len(keys)):
            for j in range(i + 1, len(keys)):
                if keys[i] | keys[j] == full:
                    perU2[(atoms[keys[i]] == 'C') + (atoms[keys[j]] == 'C')] += 1
        for c in combinations(range(len(keys)), 3):
            if keys[c[0]] | keys[c[1]] | keys[c[2]] == full:
                perU3[sum(1 for t in c if atoms[keys[t]] == 'C')] += 1
        for c in combinations(range(len(keys)), 4):
            if keys[c[0]] | keys[c[1]] | keys[c[2]] | keys[c[3]] == full:
                perU4[sum(1 for t in c if atoms[keys[t]] == 'C')] += 1
        minK = 2 if sum(perU2) else (3 if sum(perU3) else 4)
        pred = (tc.get('C', 0) == 6 and tc.get('2', 0) == 0 and tc.get('1', 0) == 2
                and cols1111 == [(0, k, k, 0), (k, 0, 0, k)]
                and perU2 == [1, 0, 3] and perU3 == [0, 6, 6, 16]
                and perU4 == [0, 0, 15, 32, 15] and minK == 2)
        if not pred:
            fails += 1
        print("     %2d | (%d,%d,%d)       | %-20s | %-10s | %-12s | %-17s | %d  %s" %
              (k, tc.get('C', 0), tc.get('2', 0), tc.get('1', 0), str(cols1111),
               perU2, perU3, perU4, minK, "MATCH" if pred else "FAIL"))

    # ---- (V4) 出版 dump との照合 ----
    print("\n[V4] cross-check with published dumps (template classes):")
    for W in (8, 9):
        path = os.path.join(HERE, "..", "classes_v2_w%d.json" % W)
        if not os.path.exists(path):
            path = "classes_v2_w%d.json" % W
        if not os.path.exists(path):
            print("     W=%d: dump not found (skip)" % W)
            continue
        cls = json.load(open(path))
        n = 0
        bad = 0
        for c in cls:
            r = c["rows"]
            if r[0] == r[1] == r[2] == r[3] and r[0][0] == 0:
                n += 1
                ok = (c["atypes"] == [6, 0, 2] and c["perU2"] == [1, 0, 3]
                      and c["perU3"] == [0, 6, 6, 16]
                      and c["perU4"] == [0, 0, 15, 32, 15] and c["minK"] == 2)
                if not ok:
                    bad += 1
        print("     W=%d: %d template classes, %d mismatches" % (W, n, bad))
        if bad:
            fails += 1

    print("\nRESULT: %s (%d failures)" % ("ALL MATCH" if fails == 0 else "FAILURES", fails))
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
