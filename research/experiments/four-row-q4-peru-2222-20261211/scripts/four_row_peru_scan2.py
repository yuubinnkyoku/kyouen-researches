#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
four_row_peru_scan2.py — 修正版 4 行 (2,2,2,2) per-U 有限完全列挙
v1 からの修正:
  (1) 2111 原子の二重カウント修正（(S,T) 両順 → S<T 片順のみ。正規形は S,T 対称）。
  (2) 1111 原子の共線（等差数列・垂直線）除外。det4=0 は「共円∨共線」を判定する
      ため、行毎 1 点の 4 点組が等差数列なら共線であり円ではない。
  (3) 原子リストの重複排除（frozenset → type の dict）。
  (4) 被覆ペア（2 原子で 8 点分割）を perU2 として計数に追加。
      （≥3 原子なら被覆ペアは必ず被覆三重項に拡張されるので、
        perU3=perU4=0 ∧ perU2>0 ⟺ 原子数ちょうど 2 の分割。）
  (5) coverable（全原子の和集合 = 8 点）と minK（最小被覆サイズ、bitmask DP）
      を追加。k≥5 しか被覆がない構成を検出する。
  (6) 每 997 構成の独立交叉検証内蔵: det4 全列挙（C(8,4)=70）による原子集合の
      独立導出と一致確認（型ラベル含む・共線除外込み）。
活性 := 被覆ペア/三重項/四重項のいずれかが存在（最小被覆サイズ ≤ 4）。
クラス = 平行移動正規化（最小列 0）+ 列鏡映の lex-min（行高は固定・行置換は対称性としない）。
"""
import sys, json, datetime
from itertools import combinations
from collections import Counter
import itertools as _it

W = int(sys.argv[1]) if len(sys.argv) > 1 else 6
COLS = list(range(W + 1))
ROWS = [0, 1, 2, 3]

# ---------- 前計算 1: 2111 原子辞書（順序つきキー・照会は S<T 片順） ----------
nf2111 = set()
for R in ROWS:
    for S in ROWS:
        if S == R: continue
        for T in ROWS:
            if T == R or T == S: continue
            for p in COLS:
                for q in COLS:
                    if q <= p: continue
                    for x in COLS:
                        P = (x - p) * (x - q) + S * S - R * R
                        for y in COLS:
                            Q = (y - p) * (y - q) + T * T - R * R
                            if (T - R) * P == (S - R) * Q:
                                nf2111.add((R, S, T, p, q, x, y))

# ---------- 前計算 2: 1111 原子（det4=0 ∧ 非共線） ----------
def det4_int(c0, c1, c2, c3):
    h = [0, 1, 2, 3]
    M = [[c * c + hh * hh, c, hh, 1] for (c, hh) in zip((c0, c1, c2, c3), h)]
    d = 0
    for perm in _it.permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
        sgn = -1 if inv % 2 else 1
        d += sgn * M[0][perm[0]] * M[1][perm[1]] * M[2][perm[2]] * M[3][perm[3]]
    return d

nf1111 = set()
ncollinear = 0
for c0 in COLS:
    for c1 in COLS:
        for c2 in COLS:
            for c3 in COLS:
                if det4_int(c0, c1, c2, c3) != 0:
                    continue
                if (c1 - c0) == (c2 - c1) == (c3 - c2):
                    ncollinear += 1
                    continue
                nf1111.add((c0, c1, c2, c3))

# ---------- 独立検証器（det4 全列挙・共線除外） ----------
def extract_atoms_indep(rows):
    pts = sorted({(c, h) for h, (a, b) in enumerate(rows) for c in (a, b)})
    out = {}
    for quad in combinations(pts, 4):
        M = [[x * x + y * y, x, y, 1] for (x, y) in quad]
        d = 0
        for perm in _it.permutations(range(4)):
            inv = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
            sgn = -1 if inv % 2 else 1
            d += sgn * M[0][perm[0]] * M[1][perm[1]] * M[2][perm[2]] * M[3][perm[3]]
        if d != 0:
            continue
        col3 = False
        for tri in combinations(range(4), 3):
            m = [[quad[i][0], quad[i][1], 1] for i in tri]
            dd = (m[0][0] * (m[1][1] * m[2][2] - m[2][1] * m[1][2])
                  - m[0][1] * (m[1][0] * m[2][2] - m[2][0] * m[1][2])
                  + m[0][2] * (m[1][0] * m[2][1] - m[2][0] * m[1][1]))
            if dd == 0:
                col3 = True
                break
        if col3:
            continue
        cnt = Counter(h for (c, h) in quad)
        prof = tuple(sorted(cnt.values(), reverse=True))
        out[frozenset(quad)] = {(2, 2): 'C', (2, 1, 1): '2', (1, 1, 1, 1): '1'}[prof]
    return out

# ---------- 列挙 ----------
pairs = [(a, b) for a in COLS for b in COLS if b > a]

def canon(rows):
    mn = min(min(r) for r in rows)
    t = tuple(tuple(sorted((r[0] - mn, r[1] - mn))) for r in rows)
    sp = max(max(r) for r in t)
    ref = tuple(tuple(sorted((sp - r[1], sp - r[0]))) for r in t)
    return min(t, ref)

def span_of(rows):
    return max(max(r) for r in rows) - min(min(r) for r in rows)

def eqpairs_of(s):
    return sum(1 for i in range(4) for j in range(i + 1, 4) if s[i] == s[j])

n_configs = 0
n_active = 0
n_coverable = 0
n_deep = 0
classes = {}
deep_classes = {}
deep_examples = []
xcheck_n = 0
xcheck_fail = 0

t0 = datetime.datetime.now()

for r0 in pairs:
    for r1 in pairs:
        for r2 in pairs:
            for r3 in pairs:
                rows = [r0, r1, r2, r3]
                n_configs += 1
                s = [r[0] + r[1] for r in rows]
                pts = [[(rows[h][0], h), (rows[h][1], h)] for h in range(4)]
                atoms = {}
                for i in range(4):
                    for j in range(i + 1, 4):
                        if s[i] == s[j]:
                            atoms[frozenset(pts[i] + pts[j])] = 'C'
                for R in range(4):
                    p, q = rows[R]
                    for S in range(4):
                        if S == R: continue
                        for T in range(S + 1, 4):
                            if T == R: continue
                            for x in rows[S]:
                                for y in rows[T]:
                                    if (R, S, T, p, q, x, y) in nf2111:
                                        atoms[frozenset(pts[R] + [(x, S), (y, T)])] = '2'
                for c0 in rows[0]:
                    for c1 in rows[1]:
                        for c2 in rows[2]:
                            for c3 in rows[3]:
                                if (c0, c1, c2, c3) in nf1111:
                                    atoms[frozenset([(c0, 0), (c1, 1), (c2, 2), (c3, 3)])] = '1'
                if n_configs % 997 == 0:
                    xcheck_n += 1
                    indep = extract_atoms_indep(rows)
                    if indep != atoms:
                        xcheck_fail += 1
                        print("XCHECK FAIL", rows)
                if len(atoms) < 2:
                    continue
                # FULL は U の 8 点全体のマスク（原子の和集合ではない——
                # 原子に現れない点はどの被覆でも覆えないことを正しく扱う）
                allpts = sorted({(c, h) for h in range(4) for c in rows[h]})
                idx = {pt: i for i, pt in enumerate(allpts)}
                FULL = (1 << len(allpts)) - 1
                assert len(allpts) == 8
                masks = []
                ischord = []
                for f, typ in atoms.items():
                    m = 0
                    for pt in f: m |= 1 << idx[pt]
                    masks.append(m)
                    ischord.append(typ == 'C')
                union_all = 0
                for m in masks: union_all |= m
                coverable = (union_all == FULL)
                perU2 = [0, 0, 0]
                perU3 = [0, 0, 0, 0]
                perU4 = [0, 0, 0, 0, 0]
                n_at = len(masks)
                for i in range(n_at):
                    mi = masks[i]
                    for j in range(i + 1, n_at):
                        if mi | masks[j] == FULL:
                            perU2[ischord[i] + ischord[j]] += 1
                for i in range(n_at):
                    mi = masks[i]
                    for j in range(i + 1, n_at):
                        mij = mi | masks[j]
                        for k in range(j + 1, n_at):
                            if mij | masks[k] == FULL:
                                perU3[ischord[i] + ischord[j] + ischord[k]] += 1
                for quad in combinations(range(n_at), 4):
                    if (masks[quad[0]] | masks[quad[1]] | masks[quad[2]] | masks[quad[3]]) == FULL:
                        perU4[sum(1 for q in quad if ischord[q])] += 1
                eqpairs = eqpairs_of(s)
                span = span_of(rows)
                has_cover = (sum(perU2) + sum(perU3) + sum(perU4)) > 0
                minK = None
                if coverable:
                    n_coverable += 1
                    if has_cover:
                        minK = 2 if sum(perU2) else (3 if sum(perU3) else 4)
                    else:
                        INF = 99
                        dp = [INF] * (FULL + 1)
                        dp[0] = 0
                        for m in masks:
                            for st in range(FULL + 1):
                                if dp[st] < INF and dp[st] + 1 < dp[st | m]:
                                    dp[st | m] = dp[st] + 1
                        minK = dp[FULL]
                        n_deep += 1
                if not has_cover:
                    if coverable:
                        dkey = canon(rows)
                        if dkey not in deep_classes:
                            deep_classes[dkey] = (span, eqpairs)
                            if len(deep_examples) < 20:
                                deep_examples.append((rows, minK))
                    continue
                n_active += 1
                sums_sorted = tuple(sorted(s))
                atypes = (sum(1 for t in atoms.values() if t == 'C'),
                          sum(1 for t in atoms.values() if t == '2'),
                          sum(1 for t in atoms.values() if t == '1'))
                key = canon(rows)
                info = (span, eqpairs, sums_sorted, atypes,
                        tuple(perU2), tuple(perU3), tuple(perU4), minK)
                if key not in classes:
                    classes[key] = info
                else:
                    prev = classes[key]
                    if (prev[4], prev[5], prev[6], prev[7]) != (tuple(perU2), tuple(perU3), tuple(perU4), minK):
                        print("INCONSISTENT CLASS", key, prev, info)

t1 = datetime.datetime.now()
elapsed = (t1 - t0).total_seconds()

print("== 4-row (2,2,2,2) per-U scan v2 (W=%d) ==" % W)
print("configs: %d, active: %d, coverable: %d, deep(minK>=5): %d, classes: %d, elapsed: %.1fs"
      % (n_configs, n_active, n_coverable, n_deep, len(classes), elapsed))
print("precomputed: 2111 atoms=%d, 1111 atoms=%d (collinear excluded: %d)" % (len(nf2111), len(nf1111), ncollinear))
print("xcheck: %d configs verified independently, %d failures" % (xcheck_n, xcheck_fail))
print("deep classes (coverable, minK>=5, inactive): %d" % len(deep_classes))
for dk, info in list(deep_classes.items())[:10]:
    print("   deep class:", dk, info)
for ex, mk in deep_examples[:5]:
    print("   deep example:", ex, "minK =", mk)

by_span = Counter(); by_eq = Counter(); by_types = Counter()
by_minK = Counter(); by_perU3 = Counter()
for key, (span, eqpairs, sums_sorted, atypes, p2, p3, p4, minK) in classes.items():
    by_span[span] += 1; by_eq[eqpairs] += 1; by_types[atypes] += 1
    by_minK[minK] += 1; by_perU3[p3] += 1
print("classes by span:", dict(sorted(by_span.items())))
print("classes by equal-sum-pairs:", dict(sorted(by_eq.items())))
print("classes by minK:", dict(sorted(by_minK.items(), key=lambda x: (x[0] is None, x[0]))))
print("distinct perU3 vectors:", len(by_perU3))
print("classes by atom types (C,2111,1111): %d distinct" % len(by_types))

dump = []
for key, (span, eqpairs, sums_sorted, atypes, p2, p3, p4, minK) in classes.items():
    dump.append({"rows": [list(r) for r in key], "span": span, "eqpairs": eqpairs,
                 "sums": list(sums_sorted), "atypes": list(atypes),
                 "perU2": list(p2), "perU3": list(p3), "perU4": list(p4), "minK": minK})
with open("classes_v2_w%d.json" % W, "w") as f:
    json.dump(dump, f)
print("dumped %d classes to classes_v2_w%d.json" % (len(dump), W))
