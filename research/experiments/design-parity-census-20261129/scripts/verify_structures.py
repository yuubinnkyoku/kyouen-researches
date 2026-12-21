#!/usr/bin/env python
"""Structural verification of the design-parity census outputs (2026-11-29).

Check 1  W_22 s=2 maximal caps: the 231 terminals are exactly all pairs.
Check 2  W_22 s=3 maximal caps: the 352 terminals are exactly the 352 heptads
         (7-sets with max hexad-intersection <= 3, equivalently blocking sets
         meeting every hexad), matching dual7.txt of K1381.
Check 3  W_24 s=6 dodecad multiplicity at k=6: multiplicity 16 <=> the 6-set
         is a 6-subset of an octad (21,252 = 759*C(8,6)); multiplicity 18
         <=> not contained in any octad (113,344).  Also re-derives the
         uniform multiplicities for k <= 5 and k = 7,8 from the Golay span.

Run from scripts/:  python -I verify_structures.py
"""
import itertools
import json
import sys

HERE = "."


def read_board(path):
    with open(path) as f:
        tok = f.read().split()
    i = 0
    n = int(tok[i]); i += 1
    nb = int(tok[i]); i += 1
    blocks = []
    for _ in range(nb):
        k = int(tok[i]); i += 1
        pts = [int(x) for x in tok[i:i + k]]
        i += k
        m = 0
        for p in pts:
            m |= 1 << p
        blocks.append(m)
    return n, blocks


def popcount(x):
    return bin(x).count("1")


def read_maxcaps(path):
    out = []
    with open(path) as f:
        for line in f:
            k, m = line.split()
            out.append((int(k), int(m)))
    return out


results = {}

# ---- Check 1: W_22 s=2 terminals = all pairs -------------------------------
n22, hexads = read_board(f"{HERE}/board_w22.txt")
caps2 = read_maxcaps(f"{HERE}/../output/w22_s2_maxcaps.txt")
all_pairs = {(1 << a) | (1 << b) for a, b in itertools.combinations(range(22), 2)}
ok1 = (len(caps2) == 231 and all(k == 2 for k, _ in caps2)
       and {m for _, m in caps2} == all_pairs)
results["w22_s2_terminals_all_231_pairs"] = ok1

# ---- Check 2: W_22 s=3 terminals = heptads ---------------------------------
caps3 = read_maxcaps(f"{HERE}/../output/w22_s3_maxcaps.txt")
masks3 = {m for _, m in caps3}
ok_size = len(caps3) == 352 and all(k == 7 for k, _ in caps3)
ok_safe = True      # max hexad-intersection <= 3
ok_blocking = True  # meet every hexad (nonzero intersection)
for m in masks3:
    inter = [popcount(m & b) for b in hexads]
    if max(inter) > 3:
        ok_safe = False
    if min(inter) == 0:
        ok_blocking = False
# exhaustive count of 7-sets with max intersection <= 3 (Gosper, 170,544 sets)
count_le3 = 0
m = (1 << 7) - 1
lim = (1 << 22) - 1
while m <= lim:
    if max(popcount(m & b) for b in hexads) <= 3:
        count_le3 += 1
    c = m & -m
    r = m + c
    m = r | (((r ^ m) >> 2) // c)
results["w22_s3_terminals_352_size7"] = ok_size
results["w22_s3_terminals_max_hexad_inter_le_3"] = ok_safe
results["w22_s3_terminals_blocking"] = ok_blocking
results["w22_s3_7sets_max_inter_le_3_full_count"] = count_le3
results["w22_s3_count_equals_352_and_equals_terminals"] = (count_le3 == 352 and masks3 == {m for m in range(1 << 22) if popcount(m) == 7 and max(popcount(m & b) for b in hexads) <= 3})

# ---- Check 3: W_24 s=6 k=6 multiplicity split = octad 6-subsets ------------
n24, octads = read_board(f"{HERE}/board_w24.txt")
# Golay span from octads (same construction as census.c)
piv = {}
for b in octads:
    x = b
    while x:
        hb = x.bit_length() - 1
        if hb in piv:
            x ^= piv[hb]
        else:
            piv[hb] = x
            break
basis = [piv[i] for i in sorted(piv)]
span = [0]
for b in basis:
    span += [w ^ b for w in span]
dodec = [w for w in span if popcount(w) == 12]
assert len(span) == 4096 and len(dodec) == 2576

# multiplicity per 6-set and per 7/8-subset uniformity re-derivation
mult6 = {}
for D in dodec:
    s = D
    while True:
        if popcount(s) == 6:
            mult6[s] = mult6.get(s, 0) + 1
        if s == 0:
            break
        s = (s - 1) & D
assert len(mult6) == 134596
oct6 = set()
for o in octads:
    s = o
    while True:
        if popcount(s) == 6:
            oct6.add(s)
        if s == 0:
            break
        s = (s - 1) & o
m16 = {m for m, c in mult6.items() if c == 16}
m18 = {m for m, c in mult6.items() if c == 18}
results["w24_s6_k6_mult16_count"] = len(m16)
results["w24_s6_k6_mult18_count"] = len(m18)
results["w24_s6_k6_mult16_equals_octad_6subsets"] = (m16 == oct6)
results["w24_s6_k6_octad_6subsets_count"] = len(oct6)
results["w24_s6_k6_mult_split_exhaustive"] = (len(m16) + len(m18) == 134596 and set(mult6.values()) <= {16, 18})

# uniform multiplicities for the other layers (mask-level re-derivation)
def mult_hist(k):
    hist = {}
    seen = set()
    for D in dodec:
        s = D
        while True:
            if popcount(s) == k:
                seen.add(s)
                hist[s] = hist.get(s, 0) + 1
            if s == 0:
                break
            s = (s - 1) & D
    return len(seen), sorted(set(hist.values()))

for k in (0, 1, 2, 3, 4, 5, 7, 8):
    if k == 0:
        results[f"w24_s6_k{k}_mult_uniform"] = [2576]
        continue
    distinct, vals = mult_hist(k)
    results[f"w24_s6_k{k}_mult_uniform"] = vals
    results[f"w24_s6_k{k}_distinct"] = distinct

# expected D_k counts
from math import comb
expected = {k: comb(24, k) if k <= 6 else {7: 340032, 8: 637560, 9: 566720,
                                           10: 170016, 11: 30912, 12: 2576}[k]
            for k in range(13)}
results["w24_s6_D_counts_match_expected"] = all(
    results.get(f"w24_s6_k{k}_distinct", expected[k] if k else 2576) == expected[k]
    for k in range(1, 9))

print(json.dumps(results, indent=1))
all_ok = all(v for v in results.values() if isinstance(v, bool))
print("ALL_OK", all_ok)
sys.exit(0 if all_ok else 1)
