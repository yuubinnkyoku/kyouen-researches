#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_span3_eq0.py — K2140 アメンド 3: 0-等対 span-3 完全分類の検証器

定理（完全分類・ℤ 上・全称）: 4 行 (2,2,2,2)・span 3・eqpairs 0（全行弦和
相異なる）の整数構成は、平行移動 + 列鏡映 x → (3−x) のもとでちょうど
108 クラスに分類され、次がすべて成り立つ:

  (T1) 分類の構造: 行タイプは {0,1},{0,2},{0,3},{1,2},{1,3},{2,3} の 6 種
       （弦和 1,2,3,3,4,5）。eqpairs=0 ⟺ 4 行の弦和相異なる ⟺ 弦和集合は
       {1,2,3,4,5} から 4 値。構成は 216（= 24 + 4×48）、クラスは 108
       （列鏡映は不動点なし: 不動には全行弦和 3 が必要するが弦和は相異なる）。
       span は常にちょうど 3（値 3 を含まない行タイプは {0,1},{0,2},{1,2}
       の 3 種しかなく 4 行が取れない——値 0 も同様）。
  (T2) 活性は 66 クラス（minK=2 が 12・minK=3 が 54・minK=4 は存在しない）・
       非活性は 42 クラス。弦和の鏡映対 α {1,2,3,4}/{2,3,4,5} が 48 クラス
       （活性 28）・β {1,2,3,5}/{1,3,4,5} が 48 クラス（活性 28）・
       γ {1,2,4,5}（弦和 3 なし・行タイプ一意）が 12 クラス（活性 10）。
  (T3) 完全二分法: 活性 ⟺ 裸点なし（裸点 = どの原子にも乗らない点）。
       活性 66 クラスは全点が少なくとも 1 原子に乗り、非活性 42 クラスは
       すべて裸点を持つ（38 クラスは裸点ちょうど 1・4 クラスは裸点 4 で
       原子は単一 1111 のみ）。よってこの族では非活性の原因は被覆の
       複雑性ではなく原子の不在であり、活性なら常に minK ≤ 3。
       4 裸点クラス（4 つ）は原子をちょうど 1 個しか持たない
       （単一 1111 が 2 クラス・単一 2111 が 2 クラス）。
  (T4) minK=2 の 12 クラスの被覆ペア型: 8 クラスは 2×2111 のみ・
       4 クラスは 2×2111 と 2×1111 の両方（2×1111 の被覆ペアは span 3 に
       既に現れる——ただしクラスの原子構成は純 1111 ではないので
       アメンド 1 の「純 1111 クラスの被覆ペアは span 4 初出」とは矛盾しない）。

本スクリプトの検証:
  (V1) 構造枚挙: 216 構成・108 クラス・span ≡ 3・弦和 4 値相異なる。
  (V2) 独立 det4 全列挙による活性計算と (T2)(T3)(T4) の数値照合。
  (V3) 出版 dump（classes_v2_w4.json の span3・eq0・66 クラス）との
       クラス集合・atypes・perU2/3/4・minK の完全照合。
  (V4) 裸点二分法の検証（活性 ⟺ union=8・非活性の裸点数分布）。

実行: python3 verify_span3_eq0.py   （約 5 秒）
出力: stdout（出版ログは output/verify_span3_eq0.log）
"""
import itertools as _it
import json
import os
from collections import Counter
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))

ROWTYPES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
SUMS = {rt: rt[0] + rt[1] for rt in ROWTYPES}


def det4(pts):
    M = [[x * x + y * y, x, y, 1] for (x, y) in pts]
    d = 0
    for perm in _it.permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
        sgn = -1 if inv % 2 else 1
        d += sgn * M[0][perm[0]] * M[1][perm[1]] * M[2][perm[2]] * M[3][perm[3]]
    return d


def atoms_of(rows):
    """独立 det4 全列挙（共線除外）で原子 frozenset → 型 ('C','2','1')。"""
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


def cover_profile(rows):
    atoms = atoms_of(rows)
    full = frozenset((x, h) for h, (a, b) in enumerate(rows) for x in (a, b))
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
    tc = Counter(atoms.values())
    atypes = [tc.get('C', 0), tc.get('2', 0), tc.get('1', 0)]
    minK = 2 if sum(perU2) else (3 if sum(perU3) else (4 if sum(perU4) else None))
    return atypes, perU2, perU3, perU4, minK, atoms


def canon(rows):
    def mirror(rs):
        return tuple(tuple(sorted((3 - b, 3 - a))) for (a, b) in rs)
    a = tuple(tuple(r) for r in rows)
    return min(a, mirror(a))


def main():
    print("== verify_span3_eq0 (K2140 amend-3 complete classification) ==")
    fails = 0

    # ---- (V1) 構造枚挙 ----
    print("\n[V1] structural enumeration:")
    configs = []
    for rows in _it.product(ROWTYPES, repeat=4):
        s = [SUMS[r] for r in rows]
        if len(set(s)) != 4:
            continue
        xs = [x for r in rows for x in r]
        assert max(xs) - min(xs) == 3, "span must be exactly 3"
        configs.append(rows)
    classes = {}
    for rows in configs:
        classes.setdefault(canon(rows), rows)
    ok = (len(configs) == 216 and len(classes) == 108)
    print("     configs: %d (expect 216)  classes: %d (expect 108) -> %s"
          % (len(configs), len(classes), "PASS" if ok else "FAIL"))
    if not ok:
        fails += 1
    # 鏡映不動点なし（不動には全行が弦和 3 が必要 → 弦和相異なるなら不可）
    nfixed = sum(1 for rows in classes.values()
                 if tuple(tuple(r) for r in rows)
                 == tuple(tuple(sorted((3 - r[1], 3 - r[0]))) for r in rows))
    print("     mirror fixed points: %d (expect 0) -> %s"
          % (nfixed, "PASS" if nfixed == 0 else "FAIL"))
    if nfixed:
        fails += 1

    # ---- (V2) 活性計算 ----
    print("\n[V2] independent det4 activity:")
    active, inactive = {}, {}
    for key, rows in classes.items():
        atypes, perU2, perU3, perU4, minK, atoms = cover_profile(rows)
        rec = dict(rows=[list(r) for r in rows], sums=[SUMS[r] for r in rows],
                   atypes=atypes, perU2=perU2, perU3=perU3, perU4=perU4,
                   minK=minK, atoms=atoms)
        (active if minK is not None else inactive)[key] = rec
    mk = Counter(r["minK"] for r in active.values())
    ok = (len(active) == 66 and len(inactive) == 42
          and mk.get(2) == 12 and mk.get(3) == 54 and mk.get(4) is None)
    print("     active: %d (expect 66)  inactive: %d (expect 42)" % (len(active), len(inactive)))
    print("     minK dist: %s (expect {2:12, 3:54}) -> %s"
          % (dict(sorted(mk.items())), "PASS" if ok else "FAIL"))
    if not ok:
        fails += 1
    # 弦和鏡映対 α/β/γ
    def sumset_type(sums):
        ss = set(sums)
        if ss == {1, 2, 4, 5}:
            return "gamma"
        if 3 in ss:
            return "alpha" if (5 in ss or 1 in ss) and (1 in ss) != (5 in ss) else "alpha"
        return "beta"
    # α: {1,2,3,4}/{2,3,4,5}（1 を含むか 5 を含むか）・β: {1,2,3,5}/{1,3,4,5}・γ: {1,2,4,5}
    def sst(sums):
        ss = frozenset(sums)
        if ss == frozenset({1, 2, 4, 5}):
            return "gamma"
        if ss in (frozenset({1, 2, 3, 4}), frozenset({2, 3, 4, 5})):
            return "alpha"
        return "beta"
    cnt = {"alpha": [0, 0], "beta": [0, 0], "gamma": [0, 0]}
    for r in list(active.values()) + list(inactive.values()):
        t = sst(r["sums"])
        cnt[t][0 if r["minK"] else 1] += 1
    ok = (cnt["alpha"][0] + cnt["alpha"][1] == 48 and cnt["alpha"][0] == 28
          and cnt["beta"][0] + cnt["beta"][1] == 48 and cnt["beta"][0] == 28
          and cnt["gamma"][0] + cnt["gamma"][1] == 12 and cnt["gamma"][0] == 10)
    print("     alpha(48): act %d inact %d  beta(48): act %d inact %d  gamma(12): act %d inact %d"
          % (cnt["alpha"][0], cnt["alpha"][1], cnt["beta"][0], cnt["beta"][1],
             cnt["gamma"][0], cnt["gamma"][1]))
    print("     (expect alpha 28/20, beta 28/20, gamma 10/2) -> %s"
          % ("PASS" if ok else "FAIL"))
    if not ok:
        fails += 1

    # ---- (V3) 出版 dump との照合 ----
    print("\n[V3] cross-check with published dump classes_v2_w4.json:")
    path = os.path.join(HERE, "classes_v2_w4.json")
    if not os.path.exists(path):
        path = "classes_v2_w4.json"
    dump = json.load(open(path))
    ds3 = [c for c in dump if c["span"] == 3 and c["eqpairs"] == 0]
    dump_keys = {canon(c["rows"]) for c in ds3}
    ok_set = (len(ds3) == 66 and dump_keys == set(active))
    print("     dump span3 eq0: %d (expect 66)  set equal: %s -> %s"
          % (len(ds3), dump_keys == set(active), "PASS" if ok_set else "FAIL"))
    if not ok_set:
        fails += 1
    bad = 0
    for c in ds3:
        m = active.get(canon(c["rows"]))
        if m is None or not (m["atypes"] == c["atypes"] and m["perU2"] == c["perU2"]
                             and m["perU3"] == c["perU3"] and m["perU4"] == c["perU4"]
                             and m["minK"] == c["minK"]):
            bad += 1
    print("     per-class mismatches: %d (expect 0) -> %s" % (bad, "PASS" if bad == 0 else "FAIL"))
    if bad:
        fails += 1

    # ---- (V4) 裸点二分法 ----
    print("\n[V4] naked-point dichotomy:")
    bad_act = 0
    for k, r in active.items():
        u = frozenset().union(*r["atoms"].keys())
        if len(u) != 8:
            bad_act += 1
    naked1 = naked4 = other = 0
    for k, r in inactive.items():
        full = frozenset((x, h) for h, (a, b) in enumerate(r["rows"]) for x in (a, b))
        u = frozenset().union(*r["atoms"].keys()) if r["atoms"] else frozenset()
        n = len(full - u)
        if n == 1:
            naked1 += 1
        elif n == 4:
            naked4 += 1
        else:
            other += 1
    ok = (bad_act == 0 and naked1 == 38 and naked4 == 4 and other == 0)
    print("     active with union<8: %d (expect 0)" % bad_act)
    print("     inactive naked points: 1-pt %d (expect 38)  4-pt %d (expect 4)  other %d (expect 0)"
          % (naked1, naked4, other))
    print("     -> active ⟺ no naked point; active ⟹ minK<=3: %s"
          % ("PASS" if ok else "FAIL"))
    if not ok:
        fails += 1
    # 4-裸点クラスは原子ちょうど 1 個（1111 が 2・2111 が 2）
    n1_1 = n1_2 = bad4 = 0
    for k, r in inactive.items():
        full = frozenset((x, h) for h, (a, b) in enumerate(r["rows"]) for x in (a, b))
        u = frozenset().union(*r["atoms"].keys()) if r["atoms"] else frozenset()
        if len(full - u) == 4:
            if len(r["atoms"]) == 1:
                t = list(r["atoms"].values())[0]
                if t == '1':
                    n1_1 += 1
                elif t == '2':
                    n1_2 += 1
                else:
                    bad4 += 1
            else:
                bad4 += 1
    ok4 = (bad4 == 0 and n1_1 == 2 and n1_2 == 2)
    print("     4-naked classes: single 1111 %d (expect 2)  single 2111 %d (expect 2) -> %s"
          % (n1_1, n1_2, "PASS" if ok4 else "FAIL"))
    if not ok4:
        fails += 1

    # ---- (V5) minK=2 ペア型 ----
    print("\n[V5] covering-pair types of the 12 minK=2 classes:")
    n_22only = n_both = 0
    for k, r in active.items():
        if r["minK"] != 2:
            continue
        full = frozenset((x, h) for h, (a, b) in enumerate(r["rows"]) for x in (a, b))
        keys = sorted(r["atoms"], key=lambda f: sorted(f))
        ptypes = set()
        for a, b in combinations(keys, 2):
            if a | b == full:
                ptypes.add(tuple(sorted((r["atoms"][a], r["atoms"][b]))))
        if ptypes == {('2', '2')}:
            n_22only += 1
        elif ptypes == {('1', '1'), ('2', '2')}:
            n_both += 1
    ok = (n_22only == 8 and n_both == 4)
    print("     2x2111 only: %d (expect 8)  2x2111+2x1111: %d (expect 4) -> %s"
          % (n_22only, n_both, "PASS" if ok else "FAIL"))
    if not ok:
        fails += 1

    print("\n== RESULT: %s (0 failures expected) ==" %
          ("ALL MATCH" if fails == 0 else "%d FAILURES" % fails))
    return fails


if __name__ == "__main__":
    raise SystemExit(0 if main() == 0 else 1)
