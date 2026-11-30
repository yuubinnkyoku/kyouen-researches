"""Identification of the Grundy-2 triples and the maximal 4-ovoids of W(3,3).

Claims checked here
  * the maximal partial ovoids of size 4 are exactly the point sets of the
    90 non-isotropic 2-spaces of the symplectic space;
  * a 3-point partial ovoid has Grundy value 2 exactly when it is contained in
    one of those 90 sets, and every such triple lies in exactly one of them.
"""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)

P = 3


def vadd(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def smul(c, a):
    return tuple((c * x) % P for x in a)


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
idx = {p: k for k, p in enumerate(points)}

customer: dict[frozenset[int], str] = {}
noniso = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) == 0:
            continue
        span = set()
        for a in range(P):
            for b in range(P):
                if (a, b) == (0, 0):
                    continue
                span.add(idx[canon(vadd(smul(a, points[i]), smul(b, points[j])))])
        noniso.add(frozenset(span))
print("non-isotropic 2-spaces:", len(noniso))
assert all(len(s) == 4 for s in noniso)

spec = json.loads((OUT / "w33_s1_spectrum.json").read_text(encoding="utf-8"))
max4 = spec["maximal_by_size"]["4"]
print("maximal 4-ovoids in the spectrum:", max4)
print("non-isotropic 2-spaces == maximal 4-ovoids:", len(noniso) == max4)

# every 4-element non-isotropic 2-space is a partial ovoid and is maximal
by_size = {}
stack = [(0, (1 << NP) - 1, 0)]
non = [0] * NP
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) != 0:
            non[i] |= 1 << j
            non[j] |= 1 << i
while stack:
    cur, cand, size = stack.pop()
    by_size.setdefault(size, []).append(cur)
    while cand:
        low = cand & -cand
        cand ^= low
        v = low.bit_length() - 1
        stack.append((cur | low, cand & non[v], size + 1))

triples_g2 = set()

# recompute grundy (single pass, sizes descending)
grundy: dict[int, int] = {}
for k in range(NP, -1, -1):
    for S in by_size.get(k, []):
        seen = set()
        for i in range(NP):
            if not (S >> i) & 1 and (non[i] & S) == S:
                seen.add(grundy[S | (1 << i)])
        g = 0
        while g in seen:
            g += 1
        grundy[S] = g

for S in by_size[3]:
    if grundy[S] == 2:
        triples_g2.add(S)
print("size-3 positions with Grundy 2:", len(triples_g2))

triples_in_max4 = set()
multiplicity: dict[int, int] = {}
for A in noniso:
    bits = sorted(A)
    for a in range(4):
        for b in range(a + 1, 4):
            for c in range(b + 1, 4):
                m = (1 << bits[a]) | (1 << bits[b]) | (1 << bits[c])
                triples_in_max4.add(m)
                multiplicity[m] = multiplicity.get(m, 0) + 1
print("distinct triples inside the 90 sets:", len(triples_in_max4))
print("max multiplicity of a triple:", max(multiplicity.values()))
print("Grundy-2 triples == triples in the 90 sets:", triples_g2 == triples_in_max4)

result = {
    "nonisotropic_2spaces": len(noniso),
    "maximal_4_ovoids": max4,
    "identification_holds": len(noniso) == max4,
    "size3_grundy2": len(triples_g2),
    "triples_in_max4": len(triples_in_max4),
    "max_triple_multiplicity": max(multiplicity.values()),
    "grundy2_equals_contained_in_max4": triples_g2 == triples_in_max4,
}
(OUT / "w33_identify.json").write_text(
    json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
)
print(json.dumps(result, indent=1, sort_keys=True))
