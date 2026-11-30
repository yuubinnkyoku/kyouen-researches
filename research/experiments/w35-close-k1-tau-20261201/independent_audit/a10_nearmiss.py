"""Recompute the near-miss flip-delta minima of K1474 from the saved best-z files.

K1474 claims: single-flip minimum +24, 2-flip minimum +48, 3-flip "+72",
and calls +52 "the value of a greedy pair of consecutive flips".
The artifact result.json and SUMMARY.md claim the exhaustive 2-point minimum is 52.
This script recomputes the single- and two-flip minima for every saved m=3
near-miss in bestz_m3_*.bin.

Read-only.
"""
import glob
import json
import os
import struct

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
BASE = os.path.join(ROOT, "research/experiments/w35-2ovoid-class-20261201/independent_w37_m3")

board = json.load(open(os.path.join(BASE, "board.json"), encoding="utf-8"))
lines = board["lines"]
n = len(board["points"])
line_of_point = [[] for _ in range(n)]
pair_line = {}
for li, L in enumerate(lines):
    for p in L:
        line_of_point[p].append(li)
    for i in range(len(L)):
        for j in range(i + 1, len(L)):
            a, b = L[i], L[j]
            pair_line[(a, b) if a < b else (b, a)] = li

assert len(lines) == 400 and n == 400


def g(c):
    return 4 * (c - 3) * (c - 3)


def read_bins(pattern):
    rows = []
    for fn in sorted(glob.glob(os.path.join(BASE, pattern))):
        data = open(fn, "rb").read()
        pos = 0
        while pos < len(data):
            seed, fval, step, size = struct.unpack_from("<iiqi", data, pos)
            pos += 20
            bits = list(data[pos:pos + 400])
            pos += 400
            rows.append((os.path.basename(fn), seed, fval, size, bits))
    return rows


def one_stats(bits):
    c = [sum(bits[p] for p in L) for L in lines]
    F = sum(g(x) for x in c)
    # single flips
    d1 = []
    for p in range(n):
        dp = -1 if bits[p] else 1
        s = 0
        for li in line_of_point[p]:
            s += g(c[li] + dp) - g(c[li])
        d1.append(s)
    min1 = min(d1)
    # two flips
    min2 = None
    arg2 = None
    for a in range(n):
        da = -1 if bits[a] else 1
        for b in range(a + 1, n):
            db = -1 if bits[b] else 1
            total = d1[a] + d1[b]
            key = (a, b)
            li0 = pair_line.get(key)
            if li0 is not None:
                x = c[li0]
                total += (g(x + da + db) - g(x)) - (g(x + da) - g(x)) - (g(x + db) - g(x))
            if min2 is None or total < min2:
                min2 = total
                arg2 = (a, b)
    return F, sum(bits), min1, min2, arg2


rows = read_bins("bestz_m3_*.bin")
print("m=3 saved configs:", len(rows))
mins1, mins2, sizes, Fs = set(), set(), set(), set()
argmin = None
for fn, seed, fval, size, bits in rows:
    F, s, m1, m2, a2 = one_stats(bits)
    assert F == fval, (fn, seed, F, fval)
    assert s == size, (fn, seed, s, size)
    Fs.add(F)
    sizes.add(s)
    mins1.add(m1)
    mins2.add(m2)
    if argmin is None or m2 < argmin[0]:
        argmin = (m2, fn, seed, a2)
print("F values:", sorted(Fs))
print("sizes:", sorted(sizes))
print("single-flip minima:", sorted(mins1))
print("two-flip minima:", sorted(mins2))
print("global two-flip argmin:", argmin)

rows5 = read_bins("bestz_m5_*.bin")
print("m=5 saved configs:", len(rows5))
m5 = set()
for fn, seed, fval, size, bits in rows5:
    F, s, m1, m2, a2 = one_stats(bits)
    m5.add((fval, s, m1, m2))
print("m=5 (F,size,min1,min2) values:", sorted(m5))
