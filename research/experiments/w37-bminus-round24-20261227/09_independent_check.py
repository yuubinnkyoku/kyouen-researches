#!/usr/bin/env python3
"""Fully independent check of the candidate using only tracked quotient.geometry + orbit_closure.json
(recomputes geometry/B permutation from scratch, does not trust N.npy/M0.npy)."""
import json, sys, time
from pathlib import Path
from collections import Counter
import numpy as np
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "out"
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
import quotient as Q
pts, raw = Q.geometry(7)
lines = [tuple(sorted(L)) for L in raw]
pos = {p: i for i, p in enumerate(pts)}
lindex = {frozenset(L): i for i, L in enumerate(lines)}
B = [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0]
pp, lp = Q.action(B, pts, raw, pos, lindex, 7)
cand = json.load(open(OUT/"CANDIDATE_maxmix_fix2_s1.json"))
L = cand["lines"]
assert len(L) == 100 and len(set(L)) == 100 and all(0 <= i < 400 for i in L)
S = set(L)
res = {"candidate_file": "CANDIDATE_maxmix_fix2_s1.json", "raw_k_CP_SAT": cand["k"], "raw_time": cand["time"]}
# direct load counts from tracked geometry line point sets
loads = [0]*400
for li in L:
    for p in lines[li]:
        loads[p] += 1
res["loads_unique"] = dict(Counter(loads))
res["all_load2"] = all(v == 2 for v in loads)
# direct B permutation recomputed
fixed_lines = [i for i in range(400) if lp[i] == i]
pairs = []
seen = set()
for i in range(400):
    if i in seen or lp[i] == i: continue
    pairs.append((i, lp[i])); seen.add(i); seen.add(lp[i])
assert len(pairs) == 196 and len(fixed_lines) == 8
res["B_fixed_lines"] = fixed_lines
res["selected_fixed_lines"] = sum(1 for i in fixed_lines if i in S)
mixed = [(l, bl) for l, bl in pairs if (l in S) != (bl in S)]
both = [(l, bl) for l, bl in pairs if (l in S) and (bl in S)]
neither = [(l, bl) for l, bl in pairs if (l not in S) and (bl not in S)]
res["mixed_pairs"] = len(mixed)
res["both_selected_pairs"] = len(both)
res["neither_selected_pairs"] = len(neither)
res["size_check"] = res["selected_fixed_lines"] + 2*len(both) + len(mixed)
res["B_fixed"] = (len(mixed) == 0)
res["e_signed_support"] = 2*len(mixed)
# e = s - Bs as map on lines
s = np.zeros(400, dtype=np.int64); s[L] = 1
e = s - s[lp]
res["e_values"] = {str(k): int(v) for k, v in zip(*np.unique(e, return_counts=True))}
assert (e[fixed_lines] == 0).all()
for l, bl in pairs:
    assert e[l] == -e[bl]
res["e_antisymmetric_on_pairs"] = True
# known set membership independently from tracked orbit closure json
oc = json.load(open(ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json"))
known_hex = oc["mask_hex"]
known_set = set(int(h, 16) for h in known_hex)
assert len(known_set) == 10080
candmask = sum(1 << i for i in L)
res["in_known10080"] = candmask in known_set
res["cand_mask_hex"] = format(candmask, "064x")
res["overlap_with_known_first"] = int((candmask & int(known_hex[0], 16)).bit_count())
ov = sorted((int((candmask & int(h, 16)).bit_count()), i) for i, h in enumerate(known_hex))
res["overlap_known_min_max"] = [ov[0], ov[-1]]
res["overlap_known_hist"] = {str(k): int(v) for k, v in sorted(Counter(x[0] for x in ov).items())}
# w=4s-1; w_+=w-2e pattern check
w = 4*s - 1
eB = (w - w[lp]) // 4
assert np.array_equal(eB, e)
wplus = w - 2*e
res["w_entry_counts"] = {str(k): int(v) for k, v in zip(*np.unique(w, return_counts=True))}
res["wplus_entry_counts"] = {str(k): int(v) for k, v in zip(*np.unique(wplus, return_counts=True))}
res["wplus_is_B_invariant"] = bool((wplus == wplus[lp]).all())
res["wplus_1_exactly_on_mixed_lines"] = bool(np.array_equal(np.flatnonzero(wplus == 1), np.array(sorted([x for p in mixed for x in p]))))
res["norm_w_sq"] = int(w @ w)
res["norm_wplus_sq"] = int(wplus @ wplus)
res["e_norm_sq"] = int(e @ e)
res["identity_1200_eq_normwplus_plus_8k"] = bool(res["norm_w_sq"] == res["norm_wplus_sq"] + 8*res["mixed_pairs"])
# Nw=0 direct: per point sum w over lines through point
Nw = [0]*400
for li in range(400):
    if w[li]:
        for p in lines[li]:
            Nw[p] += int(w[li])
res["Nw_zero_direct"] = all(v == 0 for v in Nw)
# H w = -8 w direct: via N^T N w? check line-level per line sum over intersecting w
# For each point p, (Nw)_p=0 => (N^T N w)_l=0 => sum_{q in l}(Nw)_q =0, and N^T N=H+8I => Hw=-8w.
Hw = [0]*400
for li in range(400):
    # lines through points of line li
    ptsum = 0
    for p in lines[li]:
        ptsum += sum(int(w[lj]) for lj in range(400) if False)
    # direct using points: (N^T Nw)_li = sum_{p in line li}(Nw)_p
    Hw[li] = sum(Nw[p] for p in lines[li]) - 8*int(w[li])
res["Hw_eq_minus8w_direct"] = all(Hw[li] == -8*int(w[li]) for li in range(400)) and res["Nw_zero_direct"]
# summary
res["VERDICT"] = "VALID_NON_B_FIXED_2_COVER_KNOWN_ORBIT" if (
    res["all_load2"] and res["size_check"] == 100 and res["mixed_pairs"] == 82 and
    not res["in_known10080"] and not res["B_fixed"] and res["Nw_zero_direct"] and
    res["wplus_is_B_invariant"] and res["wplus_1_exactly_on_mixed_lines"] and
    1200 == res["norm_w_sq"] == res["norm_wplus_sq"] + 8*82) else "FAILED"
json.dump(res, open(OUT/"independent_check.json", "w"), indent=1)
print(json.dumps(res, indent=1))
