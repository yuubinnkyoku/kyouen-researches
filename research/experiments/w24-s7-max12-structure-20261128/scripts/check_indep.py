#!/usr/bin/env python3
"""check_indep.py — Python 標準ライブラリのみによる独立クロスチェック。

C プログラム群（stage1/stage2）とは独立に:
  - Golay 張・ドデカッドを再導出し output/dodecads.txt と照合、
  - 極大 13-cap 全 30,912 個の安全性（octad 非包含）と終端性を全数検査、
  - 極大 12-cap リストの個数・昇順・popcount 全数検査 + 無作為標本の
    定義による（safe ∧ 合法拡大なし）全検査と交差クラス再計算、
  - 非極大 12-cap リストの同様の標本検査（合法拡大数・一意 d11・一意 cap）、
  - (d11, cap) 対 → d11+外点 12-cap の全単射の標本検査、
  - JSON 数値の主要恒等式の再計算。
"""
import json
import random
import struct
import sys
from itertools import combinations

OUT = sys.argv[1] if len(sys.argv) > 1 else "output"
BOARD = sys.argv[2] if len(sys.argv) > 2 else "../design-kyouen-witt-20261125/output/board_w24.txt"

failures = []
checks = 0


def chk(name, cond):
    global checks
    checks += 1
    if not cond:
        failures.append(name)
        print(f"CHECK FAIL: {name}")


# ---- board ----
with open(BOARD) as f:
    n, nb = map(int, f.readline().split())
    blocks = []
    for _ in range(nb):
        parts = list(map(int, f.readline().split()))
        k, pts = parts[0], parts[1:]
        chk("block_size8", k == 8 and len(pts) == 8)
        chk("block_distinct", len(set(pts)) == 8)
        m = 0
        for p in pts:
            m |= 1 << p
        blocks.append(m)
chk("nblocks", nb == 759)
chk("blocks_distinct", len(set(blocks)) == 759)

blocks_at = [[] for _ in range(n)]
for i, b in enumerate(blocks):
    for p in range(n):
        if b & (1 << p):
            blocks_at[p].append(b)

bc = int.bit_count


def is_safe(m):
    return all((m & b) != b for b in blocks)


def ok_add(m, p):
    return all((m & b).bit_count() <= 6 for b in blocks_at[p])


# ---- Golay span (independent rebuild) ----
piv = {}
for b in blocks:
    x = b
    while x:
        hb = x.bit_length() - 1
        if hb in piv:
            x ^= piv[hb]
        else:
            piv[hb] = x
            break
basis = [piv[h] for h in sorted(piv)]
chk("rank12", len(basis) == 12)
span = [0]
for bas in basis:
    span += [s ^ bas for s in span]
chk("span4096", len(span) == 4096)
wdist = {}
for s in span:
    wdist[bc(s)] = wdist.get(bc(s), 0) + 1
chk("weightdist", wdist == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1})
dodecads = sorted(s for s in span if bc(s) == 12)
chk("ndodecads", len(dodecads) == 2576)

with open(f"{OUT}/dodecads.txt") as f:
    file_dodecads = sorted(int(x) for x in f.read().split())
chk("dodecads_match", file_dodecads == dodecads)

# d11
d11 = set()
for D in dodecads:
    for p in range(n):
        if D & (1 << p):
            d11.add(D ^ (1 << p))
chk("nd11", len(d11) == 30912)
dod_of_d11 = {}
for D in dodecads:
    for p in range(n):
        if D & (1 << p) and (D ^ (1 << p)) in d11:
            dod_of_d11[D ^ (1 << p)] = D
chk("d11_mapped", len(dod_of_d11) == 30912)

# ---- max13caps.txt: full safety + terminality ----
with open(f"{OUT}/max13caps.txt") as f:
    caps = [int(x) for x in f.read().split()]
chk("caps_count", len(caps) == 30912)
chk("caps_sorted", all(caps[i] < caps[i + 1] for i in range(len(caps) - 1)))
chk("caps_popcount", all(bc(c) == 13 for c in caps))
nonmax13 = 0
allmask = (1 << n) - 1
for c in caps:
    blocked = 0
    for b in blocks:
        t = bc(c & b)
        if t == 8:
            nonmax13 += 1
            break
        if t == 7:
            blocked |= b & ~c
    if blocked != allmask & ~c:
        nonmax13 += 1
chk("caps_all_terminal", nonmax13 == 0)

# ---- max12caps.bin ----
with open(f"{OUT}/max12caps.bin", "rb") as f:
    max12 = list(struct.unpack(f"<{1020096}I", f.read()))
chk("max12_count", len(max12) == 1020096)
chk("max12_sorted", all(max12[i] < max12[i + 1] for i in range(len(max12) - 1)))
chk("max12_popcount", all(bc(m) == 12 for m in max12))
chk("max12_distinct", len(set(max12)) == 1020096)

rng = random.Random(20261128)
sample = rng.sample(max12, 2000) + max12[:50] + max12[-50:]
bad = 0
for M in sample:
    if not is_safe(M):
        bad += 1
        continue
    maximal = True
    for p in range(n):
        if M & (1 << p):
            continue
        # p is a legal extension iff every block through p keeps <= 6 points;
        # a block with exactly 7 points of M blocks the addition (M is safe).
        if not any((M & b).bit_count() == 7 for b in blocks_at[p]):
            maximal = False
            break
    if not maximal:
        bad += 1
        continue
    # intersection class recompute
    ints = [bc(M & D) for D in dodecads]
    if max(ints) != 10 or ints.count(10) != 6 or ints.count(9) != 40 or ints.count(8) != 240:
        bad += 1
chk("max12_sample_definitional_and_class", bad == 0)

# ---- nonmax12.bin ----
with open(f"{OUT}/nonmax12.bin", "rb") as f:
    nonmax12 = list(struct.unpack(f"<{373520}I", f.read()))
chk("nonmax_count", len(nonmax12) == 373520)
chk("nonmax_sorted", all(nonmax12[i] < nonmax12[i + 1] for i in range(len(nonmax12) - 1)))
chk("nonmax_popcount", all(bc(m) == 12 for m in nonmax12))
nonmax_set = set(nonmax12)
chk("nonmax_disjoint_max", not (nonmax_set & set(max12)))
dod_set = set(dodecads)
chk("nonmax_contains_dodecads", dod_set <= nonmax_set)

bad = 0
sample = rng.sample(nonmax12, 2000) + nonmax12[:50] + nonmax12[-50:]
for M in sample:
    if not is_safe(M):
        bad += 1
        continue
    exts = [p for p in range(n) if not (M & (1 << p)) and ok_add(M, p)]
    d11here = [M ^ (1 << p) for p in range(n) if (M & (1 << p)) and (M ^ (1 << p)) in d11]
    if M in dod_set:
        if len(exts) != 12 or len(d11here) != 12 or not all((M ^ (1 << p)) in d11 for p in range(n) if M & (1 << p)):
            bad += 1
    else:
        if len(exts) != 1 or len(d11here) != 1:
            bad += 1
chk("nonmax_sample_ext_and_d11", bad == 0)

# ---- bijection spot check: (d11, cap) -> d11 + outer point ----
bad = 0
for _ in range(500):
    cap = rng.choice(caps)
    d11s = []
    pts = [p for p in range(n) if cap & (1 << p)]
    for a, b in combinations(pts, 2):
        s11 = cap ^ (1 << a) ^ (1 << b)
        if s11 in d11:
            d11s.append(s11)
    if len(d11s) != 12:
        bad += 1
        continue
    D = dod_of_d11[d11s[0]]
    if any(dod_of_d11[s] != D for s in d11s):
        bad += 1
        continue
    extra = cap & ~D
    if bc(extra) != 1:
        bad += 1
        continue
    pbit = extra
    for s11 in d11s:
        M = s11 | pbit
        if M not in nonmax_set or M in dod_set or bc(M) != 12:
            bad += 1
        exts = [p for p in range(n) if not (M & (1 << p)) and ok_add(M, p)]
        if len(exts) != 1 or (M | (1 << exts[0])) != cap:
            bad += 1
chk("bijection_spotcheck", bad == 0)

# ---- JSON identities (independent recompute of the main sums) ----
s1 = json.load(open(f"{OUT}/stage1_summary.json"))
final = json.load(open(f"{OUT}/final_summary.json"))
chk("final_all_pass", final["all_checks_pass"] is True)

prof = {(int(k.split("|")[0]), k.split("|")[1]): v for k, v in final["profiles"].items()}
tot12 = {k: 0 for k in (9, 10, 11)}
tot13 = {k: 0 for k in (9, 10, 11)}
Cm = [[0] * 25 for _ in range(25)]
for i in range(25):
    Cm[i][0] = 1
    for j in range(1, i + 1):
        Cm[i][j] = Cm[i - 1][j - 1] + Cm[i - 1][j]
for (k, cls), e in prof.items():
    if k in tot12:
        tot12[k] += sum(int(pk.split(",")[0]) * cnt for pk, cnt in e["pairs"].items())
        tot13[k] += sum(int(pk.split(",")[1]) * cnt for pk, cnt in e["pairs"].items())
chk("py_identity12_k9", tot12[9] == 1020096 * Cm[12][9])
chk("py_identity13_k9", tot13[9] == 30912 * Cm[13][9])
chk("py_identity12_k10", tot12[10] == 1020096 * Cm[12][10])
chk("py_identity13_k10", tot13[10] == 30912 * Cm[13][10])
chk("py_identity12_k11", tot12[11] == 1020096 * Cm[12][11])
chk("py_identity13_k11", tot13[11] == 30912 * Cm[13][11])

t4 = final["task4"]
chk("py_task4_class", t4["single_class"] == {"imax": 10, "nmax": 6, "n10": 6, "n9": 40, "n8": 240, "count": 1020096})
percap = t4["percap_intersection_hist"]
chk("py_task4_symmetry", all(percap.get(str(c), percap.get(c, 0)) == percap.get(str(12 - c), percap.get(12 - c, 0)) for c in range(2, 11)))
chk("py_task4_total", sum(percap.values()) == 2576)
chk("py_task4_maxpt", sum(s1["crosscheck"]["maxpt"]) == 1020096 * 12)

print(f"check_indep: {checks} checks, {len(failures)} failures")
if failures:
    print("failures:", failures)
sys.exit(0 if not failures else 1)
