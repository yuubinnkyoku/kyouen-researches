#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Classify all members of the 25 published no-V chains by
solvability against the published family forms RS / LD / XR /
HD (exact parametrizations, relation NOT imposed -- shape only).
Output: per-chain member-level table + summary."""
import json
from fractions import Fraction

chains = json.load(open("nov-chains.json"))


def solve_rs(st, m):
    """RS(g,w,f)(m) shape solve (no relation imposed beyond the
    block-form identities that define e)."""
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b4[1] != 4 * m + 1:
        return None
    f = 4 * m + 2 - b4[0]
    if f < 1:
        return None
    if b3[1] != 4 * m - f:
        return None
    w = b2[0]
    if w < 0:
        return None
    e = b2[1] - w - f + 1
    if b3[0] != w + e + f + 2:
        return None
    g = -b1[0] - 1
    if g < 1:
        return None
    if w == 0:
        if b1[1] != b1[0]:
            return None
    else:
        if b1[1] != -g + w - 1:
            return None
    if e != (m - 2 - g - w * (g + 2) - f) / 2:
        return None
    if e != int(e) or e < max(1 - f, -1):
        return None
    if e == -1 and (w != 0 or f < 2):
        return None
    return (g, w, f)


def solve_ld(st, m):
    """LD(a,c,s,t)(m) shape solve."""
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b1[0] != b1[1]:
        return None
    a = -b1[0] - 1
    if a <= 2:
        return None
    c = -b2[0]
    if c < 2 or a <= c:
        return None
    s = b3[0]
    if s not in (0, 1):
        return None
    if b2[1] != -c + s:
        return None
    t = b3[1] - s
    if t < 0:
        return None
    if b4[0] != 4 + s + t or b4[1] != 4 * m:
        return None
    return (a, c, s, t)


def solve_xr(st, m):
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b1[0] != b1[1] or b2[0] > b2[1]:
        return None
    p = -b1[0] - 1
    if p < 2:
        return None
    if b2[0] != -1:
        return None
    r = b2[1] + 1
    if r < 0:
        return None
    if b3[0] != r + 3 or b3[1] != 4 * m - 1:
        return None
    if b4 != (4 * m + 1, 4 * m + 1):
        return None
    return (p, r)


def solve_hd(st, m):
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b1[0] != b1[1] or b2[0] != b2[1]:
        return None
    a = -b1[0] - 1
    k = 2 - b2[0]
    if a < 1 or k < 2 or a < k - 1:
        return None
    if b3 != (3, 4 * m - 1) or b4 != (4 * m + 1, 4 * m + 1):
        return None
    return (a, k)


print("idx | ms | per-member: m:RS/LD/XR/HD")
summary = {}
for ch in chains:
    idx = ch["idx"]
    row = []
    counts = {"RS": 0, "LD": 0, "XR": 0, "HD": 0, "-": 0}
    for ms, st in ch["states"].items():
        m = int(ms)
        st = [tuple(b) for b in st]
        tags = []
        for name, fn in [("RS", solve_rs), ("LD", solve_ld),
                         ("XR", solve_xr), ("HD", solve_hd)]:
            sol = fn(st, m)
            if sol is not None:
                tags.append(f"{name}{sol}")
                counts[name] += 1
        if not tags:
            counts["-"] += 1
        row.append(f"{m}:{'/'.join(tags) if tags else '-'}")
    summary[idx] = counts
    print(f"{idx:3d} | {ch['ms']} |")
    print("      " + "  ".join(row))

print()
print("idx | RS LD XR HD none | total")
for idx in sorted(summary):
    c = summary[idx]
    tot = sum(v for k, v in c.items() if k != "-") + c["-"]
    print(f"{idx:3d} | {c['RS']:2d} {c['LD']:2d} {c['XR']:2d} "
          f"{c['HD']:2d} {c['-']:3d}  | {tot}")
