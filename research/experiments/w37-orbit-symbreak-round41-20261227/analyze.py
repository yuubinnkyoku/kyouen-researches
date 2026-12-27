"""Validate H, baseline/known orbits, and inspect lex-leader statistics (vectorized)."""
import json, os, sys, time
import numpy as np
from common import *

out = {}
t0 = time.time()
# --- H group/table checks ---
assert H.shape == (144, 372)
assert np.array_equal(np.sort(H, axis=1), np.tile(np.arange(372), (144, 1))), "rows not permutations"
assert np.array_equal(H[0], np.arange(372)), "row0 not identity"
rowindex = {tuple(H[r]): r for r in range(H_ORDER)}
assert len(rowindex) == 144
for a in range(H_ORDER):
    for b in range(H_ORDER):
        comp = H[a, H[b]]
        assert tuple(comp.tolist()) in rowindex, ("not closed", a, b)
for r in range(H_ORDER):
    assert np.array_equal(H[r, H_INV[r]], np.arange(372))
    assert np.array_equal(H_INV[r, H[r]], np.arange(372))
seen = set(); hcand_orbits = []
for v in range(NV):
    if v in seen: continue
    orb = sorted(set(int(H[r, v]) for r in range(H_ORDER)))
    seen.update(orb); hcand_orbits.append(orb)
assert sorted(len(o) for o in hcand_orbits) == [12, 36, 36, 72, 72, 72, 72]
out["H"] = {"shape": list(H.shape), "rows_permutations": True, "row0_identity": True,
            "closed_under_composition": True, "inverses_verified": True,
            "candidate_orbit_sizes": sorted(len(o) for o in hcand_orbits),
            "sha256": hashlib.sha256(H.astype(np.uint16).tobytes()).hexdigest()}
print("H checks OK", out["H"]["sha256"][:16], flush=True)

# --- baseline + known91 orbits ---
orbits, labels, new_info = known_orbits()
borbs, _ = baseline_orbits()
size_hist_base = {}
for v in borbs.values(): size_hist_base[len(v["members"])] = size_hist_base.get(len(v["members"]), 0) + 1
size_hist_all = {}
for v in orbits.values(): size_hist_all[len(v["members"])] = size_hist_all.get(len(v["members"]), 0) + 1
out["baseline"] = {"raw118": len(labels), "distinct_orbits": len(borbs), "raw_union": sum(len(v["members"]) for v in borbs.values()),
                   "orbit_size_hist": size_hist_base}
out["known91"] = {"distinct_orbits": len(orbits), "raw_union": sum(len(v["members"]) for v in orbits.values()),
                  "orbit_size_hist": size_hist_all, "new_info": new_info}
print("baseline", out["baseline"], flush=True)
print("known91", out["known91"], flush=True)

# --- CNF check against all known orbit members (vectorized) ---
clauses = load_cnf()
assert len(clauses) == META["nclauses"] == 20712
all_masks = set()
for v in orbits.values(): all_masks.update(v["masks"])
masks_sorted = sorted(all_masks)
nm = len(masks_sorted)
X = np.zeros((nm, NV), dtype=bool)
for i, mask in enumerate(masks_sorted):
    X[i, mask_to_sel0(mask)] = True
bad_total = 0
for c in clauses:
    pos = [abs(l) - 1 for l in c if l > 0]
    neg = [abs(l) - 1 for l in c if l < 0]
    sat = X[:, pos].any(axis=1)
    if neg: sat |= (~X[:, neg]).any(axis=1)
    bad_total += int((~sat).sum())
assert bad_total == 0
out["cnf"] = {"nvars": NV, "nclauses": len(clauses), "sha256": hashlib.sha256(open(os.path.join(R40, "residual.cnf"), "rb").read()).hexdigest(),
              "known_raw_models": nm, "all_known_models_satisfy": True}
print("CNF checks OK known raw models", nm, "bad", bad_total, flush=True)

# --- direct lex-min statistics vectorized ---
def row_image_matrix(Xm, r):
    # y_i = x_{H_INV[r,i]}, i.e. image of assignment under row r
    return Xm[:, H_INV[r]]

def first_diff_stats(Xm, order):
    """For each row assignment x, return arrays (violated_count, earliest_viol_position or -1)
    over all 143 nonidentity rows, lex bits read in `order`."""
    Xo = Xm[:, order]
    n = Xm.shape[0]
    nviol = np.zeros(n, dtype=np.int16)
    earliest = np.full(n, -1, dtype=np.int16)
    for r in range(1, H_ORDER):
        Yo = row_image_matrix(Xm, r)[:, order]
        diff = Xo ^ Yo
        has = diff.any(axis=1)
        fd = np.argmax(diff, axis=1)
        viol = has & Xo[np.arange(n), fd]
        nviol += viol
        cur = np.where(viol, fd, NV)
        earliest = np.where((earliest == -1) | (cur < np.where(earliest == -1, NV, earliest)), cur, earliest).astype(np.int16)
    earliest = np.where(earliest >= NV, -1, earliest)
    return nviol, earliest

def canonical_from_members(members):
    """Lex-min indicator vector in natural candidate index order (0<1).
    For equal-cardinality sets, lex-min indicator = lex-MAX sorted tuple
    (the set containing the first differing index has bit 1 and is lex larger)."""
    return max(members)

natural = np.arange(NV)
stats = {}
for name, orbs in [("baseline87", borbs), ("known91", orbits)]:
    canon_members = []; noncanon_members = []
    for v in orbs.values():
        c = canonical_from_members(v["members"])
        assert c in v["members"]
        for m in v["members"]:
            (canon_members if m == c else noncanon_members).append(m)
    def tomat(ms):
        M = np.zeros((len(ms), NV), dtype=bool)
        for i, m in enumerate(ms): M[i, list(m)] = True
        return M
    C = tomat(canon_members); N = tomat(noncanon_members)
    cv, ce = first_diff_stats(C, natural)
    nv, ne = first_diff_stats(N, natural)
    st = {"canonical_count": len(canon_members), "canonical_satisfy_all_H_lex": int((cv == 0).sum()),
          "noncanonical_count": len(noncanon_members), "noncanonical_with_zero_violations": int((nv == 0).sum())}
    stats[name] = st
    print(name, st, flush=True)
    if name == "known91":
        hist_v = {int(k): int(v) for k, v in zip(*np.unique(nv, return_counts=True))}
        hist_e = {int(k): int(v) for k, v in zip(*np.unique(ne, return_counts=True))}
        stats[name]["violated_constraints_hist_noncanon"] = hist_v
        stats[name]["earliest_violation_position_hist_noncanon"] = hist_e
        print("violated constraints hist:", hist_v, flush=True)
        print("earliest violation positions:", hist_e, flush=True)
out["direct_lex_natural_order"] = stats
json.dump(out, open(os.path.join(HERE, "analyze.json"), "w"), indent=1)
print("done in %.2fs" % (time.time() - t0), flush=True)
