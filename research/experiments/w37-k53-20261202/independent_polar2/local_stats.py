"""Local (point-level) second-order statistics of the non-isotropic line distribution.

For p in S define   v_p = sum_{L non-isotropic, p in L} (|S cap L| - 1)^2
                          = #{(y,z) : y,z in S\\{p}, p,y,z collinear, py non-isotropic}.

Identity (PROVED in PROOF6, verified here):
    sum_{p in S} v_p = sum_L j_L (j_L - 1)^2 = 6 T3 + 2 P2 ,
which is a polynomial in (q,m).  The individual v_p are NOT determined: this script
measures their spread on the explicit witnesses (a genuinely set-dependent local
invariant, the first place where freedom appears).
"""
from __future__ import annotations

import json
import os

from board import Board, extract_pointsets, _binom

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))

CAND = [
    ("research/experiments/w37-k53-20261202/independent_theory4/m2_q3.json", 3),
    ("research/experiments/w37-k53-20261202/independent_segre/w35_m2_q3.json", 3),
    ("research/experiments/w37-k53-20261202/independent_theory4/m3_q5.json", 5),
    ("research/experiments/w37-k53-20261202/independent_ladder37/calib_q5_m2.json", 5),
    ("research/experiments/w37-k53-20261202/independent_m3_partitions/partition_2ovoids.json", 7),
    ("research/experiments/w37-k53-20261202/independent_m3/m2_32.json", 7),
    ("research/experiments/w37-k53-20261202/independent_m3/m4_41.json", 7),
    ("research/experiments/w37-k53-20261202/independent_m3/m4_42.json", 7),
    ("research/experiments/w37-k53-20261202/m4_from_2ovoids.json", 7),
]

boards = {}
rows = []
for rel, qq in CAND:
    path = os.path.join(ROOT, rel)
    if not os.path.exists(path):
        continue
    for (_qh, S, label) in extract_pointsets(path):
        if qq not in boards:
            boards[qq] = Board(qq)
        B = boards[qq]
        if max(S) >= B.np:
            continue
        ms = {len(set(S) & set(L)) for L in B.lines}
        if len(ms) != 1:
            continue
        mm = ms.pop()
        jl = {li: len(set(S) & set(L)) for li, L in enumerate(B.noniso_lines) if set(S) & set(L)}
        # per-point value
        v = {p: 0 for p in S}
        for L in B.noniso_lines:
            j = len(set(S) & set(L))
            if j >= 2:
                for p in set(S) & set(L):
                    v[p] += (j - 1) ** 2
        vals = sorted(v.values())
        total = sum(vals)
        T3 = sum(_binom(len(set(S) & set(L)), 3) for L in B.noniso_lines)
        P2 = sum(_binom(len(set(S) & set(L)), 2) for L in B.noniso_lines)
        ok = (total == 6 * T3 + 2 * P2)
        rows.append(dict(source=rel, label=label, q=qq, m=mm, size=len(S),
                         mean=total / len(S), vmin=vals[0], vmax=vals[-1],
                         distinct=len(set(vals)), total=total, predicted=6 * T3 + 2 * P2, ok=ok))
        print(f"{rel.split('/')[-1]:28s} {label:10s} q={qq} m={mm} |S|={len(S):4d} "
              f"v_p in [{vals[0]},{vals[-1]}] mean={total/len(S):8.2f} distinct={len(set(vals)):4d} "
              f"identity_ok={ok}")

with open(os.path.join(HERE, "local_stats.json"), "w", encoding="utf-8") as f:
    json.dump(rows, f, indent=1)
print("\nwrote local_stats.json")
