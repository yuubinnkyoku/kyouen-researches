#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_pair_types.py — K2140 アメンド 1 の検証器（エラッタム + W=9）

背景: 初版の主張 7「ペアのみ活性クラスはすべて 2 chord 分割」と
主張 8「純 1111 被覆は W ≤ 7 で 0」は、解析フィルタの過剰絞り込み
（analyze_v2.py セクション [3] が 1111 原子数 ≥ 3 だけを表示し、
被覆ペア（原子ちょうど 2 個）の純 1111 クラスを数えていなかった）
による取り違えだった。本スクリプトは以下を独立に検証する:

  (1) ペアのみ活性クラスの 3 分類（2 chord / 2×2111 / 2×1111）と
      span 別計数（W=4..9 の dump・窓非依存性）。
  (2) span-4 純 1111 被覆ペア 4 クラスの独立 det4 検証
      （原子はすべて det4 全列挙 C(8,4)=70・非共線のみで抽出し、
      被覆ペアがちょうど 1 つであることを確認）。
  (3) span-4 の 2111+2111 被覆ペアの独立検証。
  (4) W=9 span-9 の純 1111 三重項 2 クラス（被覆ペアと被覆三重項を
      両方持つ = minK 2）の独立検証。

実行: python3 verify_pair_types.py [W_max]
出力: stdout（出版ログとして output/verify_pair_types.log に保存）
"""
import json
import itertools as _it
from itertools import combinations
from collections import Counter
import os
import sys

WS = [4, 6, 7, 8, 9]
HERE = os.path.dirname(os.path.abspath(__file__))


def det4(pts):
    """4 点の共円性行列式（全順序展開・独立実装）。"""
    M = [[x * x + y * y, x, y, 1] for (x, y) in pts]
    d = 0
    for perm in _it.permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
        sgn = -1 if inv % 2 else 1
        d += sgn * M[0][perm[0]] * M[1][perm[1]] * M[2][perm[2]] * M[3][perm[3]]
    return d


def atoms_indep(rows):
    """独立 det4 全列挙による原子抽出（正規形辞書・事前計算集合に非依存）。"""
    pts = sorted({(c, h) for h, (a, b) in enumerate(rows) for c in (a, b)})
    assert len(pts) == 8
    out = {}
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
        out[frozenset(quad)] = {(2, 2): 'C', (2, 1, 1): '2', (1, 1, 1, 1): '1'}[prof]
    return pts, out


def cover_stats(rows):
    pts, atoms = atoms_indep(rows)
    full = frozenset(pts)
    keys = sorted(atoms, key=lambda f: sorted(f))
    npair = [0, 0, 0]
    ntri = [0, 0, 0, 0]
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            if keys[i] | keys[j] == full:
                npair[(atoms[keys[i]] == 'C') + (atoms[keys[j]] == 'C')] += 1
    for c in combinations(range(len(keys)), 3):
        if keys[c[0]] | keys[c[1]] | keys[c[2]] == full:
            ntri[sum(1 for t in c if atoms[keys[t]] == 'C')] += 1
    return pts, atoms, npair, ntri


def load(W):
    path = os.path.join(HERE, "..", "classes_v2_w%d.json" % W)
    if not os.path.exists(path):
        # 実行ディレクトリ直下（kit 外）も試す
        path = "classes_v2_w%d.json" % W
    return json.load(open(path))


def main():
    print("== verify_pair_types (K2140 amend-1 erratum verification) ==")
    fails = 0

    # ---- (1) ペアのみ活性クラスの 3 分類と span 別計数 ----
    print("\n[1] pair-only classes by atom-type kind (window-independent span counts)")
    for W in WS:
        cls = load(W)
        po = [c for c in cls if sum(c["perU2"]) > 0 and sum(c["perU3"]) == 0
              and sum(c["perU4"]) == 0]
        kinds = {
            "2chord": [c for c in po if c["atypes"][0] == 2],
            "2111x2": [c for c in po if c["atypes"][0] == 0 and c["atypes"][1] == 2],
            "1111x2": [c for c in po if c["atypes"][0] == 0 and c["atypes"][1] == 0],
        }
        assert sum(len(v) for v in kinds.values()) == len(po), "kind split incomplete"
        print("W=%d pair-only=%d" % (W, len(po)))
        for name, lst in kinds.items():
            sp = dict(sorted(Counter(c["span"] for c in lst).items()))
            print("   %-7s %5d  spans %s" % (name, len(lst), sp))

    # ---- (2) span-4 純 1111 被覆ペアの独立検証 ----
    print("\n[2] span-4 pure-1111 covering pairs (independent det4 verification)")
    cls9 = load(9)
    sp4 = [c for c in cls9 if c["atypes"][0] == 0 and c["atypes"][1] == 0
           and c["atypes"][2] == 2 and c["span"] == 4]
    print("span-4 pure-1111 pair classes: %d" % len(sp4))
    for c in sp4:
        pts, atoms, npair, ntri = cover_stats(c["rows"])
        ok = (Counter(atoms.values()) == Counter({'1': 2})
              and npair == [1, 0, 0] and sum(ntri) == 0)
        if not ok:
            fails += 1
        a, b = sorted(atoms, key=lambda f: sorted(f))
        print("  rows=%s -> atoms %s pair=%s tri=%s  %s" %
              (c["rows"], dict(Counter(atoms.values())), npair, ntri,
               "MATCH" if ok else "FAIL"))
        print("     circle1=%s" % (sorted(a),))
        print("     circle2=%s" % (sorted(b),))

    # ---- (3) span-4 の 2111+2111 被覆ペア ----
    print("\n[3] span-4 2111+2111 covering pair (example, independent verification)")
    p2 = [c for c in cls9 if c["atypes"][0] == 0 and c["atypes"][1] == 2
          and c["atypes"][2] == 0 and c["span"] == 4
          and sum(c["perU2"]) > 0 and sum(c["perU3"]) == 0]
    print("span-4 2111x2 pair-only classes: %d" % len(p2))
    for c in p2[:2]:
        pts, atoms, npair, ntri = cover_stats(c["rows"])
        ok = (Counter(atoms.values()) == Counter({'2': 2})
              and npair == [1, 0, 0] and sum(ntri) == 0)
        if not ok:
            fails += 1
        print("  rows=%s -> atoms %s pair=%s tri=%s  %s" %
              (c["rows"], dict(Counter(atoms.values())), npair, ntri,
               "MATCH" if ok else "FAIL"))

    # ---- (4) span-9 純 1111 三重項（被覆ペア込み・minK 2） ----
    print("\n[4] span-9 pure-1111 triple classes (pair+triple, minK=2)")
    sp9t = [c for c in cls9 if c["atypes"][0] == 0 and c["atypes"][1] == 0
            and c["atypes"][2] == 3 and c["span"] == 9]
    for c in sp9t:
        pts, atoms, npair, ntri = cover_stats(c["rows"])
        ok = (Counter(atoms.values()) == Counter({'1': 3})
              and npair == [1, 0, 0] and ntri == [1, 0, 0, 0])
        if not ok:
            fails += 1
        print("  rows=%s sums=%s -> atoms %s pair=%s tri=%s  %s" %
              (c["rows"], c["sums"], dict(Counter(atoms.values())), npair, ntri,
               "MATCH" if ok else "FAIL"))

    # ---- (5) 純 1111 被覆の全体像（ペアと三重項）----
    print("\n[5] all pure-1111 (chordless+2111less) classes by atom count and span")
    for W in WS:
        cls = load(W)
        p = [c for c in cls if c["atypes"][0] == 0 and c["atypes"][1] == 0]
        byn = {}
        for c in p:
            byn.setdefault(c["atypes"][2], []).append(c)
        line = "W=%d total=%d" % (W, len(p))
        for n in sorted(byn):
            sp = dict(sorted(Counter(c["span"] for c in byn[n]).items()))
            np_ = sum(1 for c in byn[n] if sum(c["perU2"]) > 0)
            nt_ = sum(1 for c in byn[n] if sum(c["perU3"]) > 0)
            line += " | #1111=%d: %d (pair %d, triple %d) spans %s" % (n, len(byn[n]), np_, nt_, sp)
        print(line)

    print("\nRESULT: %s (%d failures)" % ("ALL MATCH" if fails == 0 else "FAILURES", fails))
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
