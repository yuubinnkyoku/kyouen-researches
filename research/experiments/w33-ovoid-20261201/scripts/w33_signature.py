"""Extension-signature census for the W(3,3) s=1 game.

Reports, for every size k, the histogram of E(S) = {sizes of maximal safe
supersets of S} and which sizes have a single Grundy value.
"""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)

P = 3


def B(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


def canon(v):
    for x in v:
        if x % P:
            inv = pow(x, -1, P)
            return tuple((inv * y) % P for y in v)
    raise ValueError


all_vecs = [
    (a, b, c, d)
    for a in range(P)
    for b in range(P)
    for c in range(P)
    for d in range(P)
    if (a, b, c, d) != (0, 0, 0, 0)
]
points = sorted({canon(v) for v in all_vecs})
NP = len(points)
non = [0] * NP
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) != 0:
            non[i] |= 1 << j
            non[j] |= 1 << i

by_size: dict[int, list[int]] = {}
stack = [(0, (1 << NP) - 1, 0)]
while stack:
    cur, cand, size = stack.pop()
    by_size.setdefault(size, []).append(cur)
    while cand:
        low = cand & -cand
        cand ^= low
        v = low.bit_length() - 1
        stack.append((cur | low, cand & non[v], size + 1))

grundy: dict[int, int] = {}
esize: dict[int, frozenset[int]] = {}
for k in range(NP, -1, -1):
    for S in by_size.get(k, []):
        seen = set()
        ext = set()
        is_max = True
        for i in range(NP):
            if not (S >> i) & 1 and (non[i] & S) == S:
                is_max = False
                child = S | (1 << i)
                seen.add(grundy[child])
                ext |= esize[child]
        g = 0
        while g in seen:
            g += 1
        grundy[S] = g
        esize[S] = frozenset({k}) if is_max else frozenset(ext)

hist: dict[int, dict[str, dict[str, int]]] = {}
for k, masks in by_size.items():
    for S in masks:
        sig = "E=" + ",".join(str(v) for v in sorted(esize[S]))
        row = hist.setdefault(k, {}).setdefault(sig, {})
        g = str(grundy[S])
        row[g] = row.get(g, 0) + 1

print("size | signature -> grundy counts")
for k in sorted(hist):
    uniform = all(len(r) == 1 for r in hist[k].values())
    print(f"k={k} (single Grundy per level: {uniform})")
    for sig, row in sorted(hist[k].items()):
        print(f"   {sig:18s} {row}")

result = {
    str(k): {sig: row for sig, row in sorted(v.items())} for k, v in sorted(hist.items())
}
(OUT / "w33_signature.json").write_text(
    json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
)
print("wrote", OUT / "w33_signature.json")
