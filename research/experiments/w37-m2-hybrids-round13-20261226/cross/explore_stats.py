"""First-pass statistics: D-Y0 components; D-known1428 overlap/component counts."""
from __future__ import annotations
import json, sys, time
from collections import Counter
from pathlib import Path
from lib_hybrids import *

lines, pt_lines, recs, masks186, known, y0 = load_population()
known_set = set(known)
m186_set = set(masks186)
print("Y0 in known1428:", y0 in known_set, "Y0 in186:", y0 in m186_set)
print("known1428 &186:", len(known_set & m186_set))
print("Y0 ov with186:", sorted(Counter((y0 & d).bit_count() for d in masks186).items()))

# D vs Y0
stats = []
kcounts = Counter()
examples = {}
for i, D in enumerate(masks186):
    P = D & ~y0
    N = y0 & ~D
    comps, bal = trade_components(P, N, lines, pt_lines)
    assert bal
    assert sum(p.bit_count() for p, n in comps) == P.bit_count() == N.bit_count()
    k = len(comps)
    kcounts[k] += 1
    stats.append(dict(i=i, cid=recs[i]["cid"], ovY0=(D & y0).bit_count(), P=P.bit_count(), k=k,
                      sizes=sorted((p.bit_count(), n.bit_count()) for p, n in comps)))
    if k not in examples:
        examples[k] = stats[-1]
print("D-Y0 component counts:", dict(sorted(kcounts.items())))
print("by profile:", Counter((recs[s["i"]]["profile_label"]) for s in stats))
for k in sorted(examples):
    print(" k=", k, examples[k])
(HERE / "stats_D_Y0.json").write_text(json.dumps(stats, indent=1) + "\n")

# D vs known1428: overlap and component counts for a sample/all
print("computing D-K overlap histogram...", flush=True)
t0 = time.time()
ovhist = Counter()
ov_by_d = []
for D in masks186:
    row = []
    for K in known:
        ov = (D & K).bit_count()
        ovhist[ov] += 1
        row.append(ov)
    ov_by_d.append(row)
print("D-K overlap histogram:", sorted(ovhist.items()), "elapsed", round(time.time() - t0, 2))
(HERE / "DK_overlap_matrix.json").write_text(json.dumps(ov_by_d) + "\n")
