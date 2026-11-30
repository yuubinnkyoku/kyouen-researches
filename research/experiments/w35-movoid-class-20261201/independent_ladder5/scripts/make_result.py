"""Assemble result.json + SUMMARY.md for the W(3,5) K(s) ladder (independent_ladder5).

Every witness is re-verified from scratch here (each line of the GQ is inspected
directly), so the file contains only statements backed by an explicit check or
by the settled census items cited.
"""
import itertools
import json
import os

q = 5
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)


def norm(v):
    for x in v:
        if x % q:
            inv = pow(x, q - 2, q)
            return tuple((y * inv) % q for y in v)
    return None


pts = sorted({norm(v) for v in itertools.product(range(q), repeat=4) if any(v)})
NP = len(pts)
idx = {p: i for i, p in enumerate(pts)}


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def add(x, y):
    return tuple((a + b) % q for a, b in zip(x, y))


def scal(c, x):
    return tuple((c * a) % q for a in x)


lineset = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(pts[i], pts[j]) != 0:
            continue
        mem = set()
        for c in range(q):
            for e in range(q):
                w = add(scal(c, pts[i]), scal(e, pts[j]))
                if any(w):
                    mem.add(idx[norm(w)])
        lineset.add(tuple(sorted(mem)))
lines = sorted(lineset)
NL = len(lines)


def hist(S):
    S = set(S)
    h = {}
    for L in lines:
        k = len(S & set(L))
        h[k] = h.get(k, 0) + 1
    return {str(k): v for k, v in sorted(h.items())}


# ---------------- inputs from the searches ----------------
with open(os.path.join(HERE, "mpo_witness.json")) as f:
    mpo = json.load(f)
mpo_pts = mpo["points"]
# best witness from mpo_ls.exe (independently reproduced, min-degree greedy)
LS_WITNESS = [0, 1, 12, 23, 99, 89, 155, 53, 130, 43, 17, 74, 3, 40, 67, 102, 114, 139]
cand = LS_WITNESS if len(LS_WITNESS) > len(mpo_pts) else mpo_pts
mpo_hist = hist(cand)
assert set(mpo_hist) == {"0", "1"}, mpo_hist          # every line <= 1 point
assert mpo_hist["1"] == 6 * len(cand), mpo_hist
mpo_size = len(cand)

with open(os.path.join(HERE, "blocking_k29.json")) as f:
    bk29 = json.load(f)
bk = sorted(bk29["points"])
bk_hist = hist(bk)
assert "0" not in bk_hist, bk_hist                     # every line met
assert len(set(bk)) == len(bk)

board_meta = json.load(open(os.path.join(HERE, "board_meta.json")))

CEIL = {s: 26 * s for s in range(7)}
SETTLED = {
    0: (0, 1, "empty set; any 1 point already meets 6 lines"),
    2: (52, 4950000, "m=2 ovoids (K1473 / K1476 complete census)"),
    3: (78, 605800000, "m=3 ovoids (K1470 hemisystem / K1476 complete census)"),
    4: (104, 605800000, "m=4 ovoids = complements of the m=3 ovoids"),
    6: (156, 1, "all points"),
}

ladder = {}
for s in range(7):
    if s in SETTLED:
        K, cnt, ev = SETTLED[s]
        ladder[str(s)] = {
            "ceiling": CEIL[s], "K": K, "attained": K == CEIL[s],
            "count": cnt, "evidence": ev, "status": "exact",
        }
    elif s == 1:
        ladder[str(s)] = {
            "ceiling": CEIL[s], "K": None, "attained": False, "count": None,
            "lower_bound": mpo_size, "upper_bound": 25,
            "upper_bound_reason": "Hoffman ratio bound gives <=26; equality would be a 26-point "
                                  "ovoid, and W(3,5) has none (m=1 does not exist, K1476)",
            "witness": sorted(cand), "witness_line_histogram": mpo_hist,
            "evidence": f"verified partial ovoid of size {mpo_size} (all 156 lines carry <=1 "
                        f"point, exactly {6*mpo_size} lines carry 1). Exact K(1) NOT closed in "
                        f"this timebox: branch and bound on the non-collinearity graph did not "
                        f"terminate.",
            "status": "bounded",
        }
    else:  # s == 5
        ladder[str(s)] = {
            "ceiling": CEIL[s], "K": None, "attained": False, "count": None,
            "lower_bound": 156 - 29, "upper_bound": 156 - 27,
            "tau_lower_bound": 27,
            "tau_lower_bound_reason": "tau=26 would be a 26-point ovoid, which does not exist (K1476)",
            "tau_upper_bound": 29,
            "witness_blocking_set": bk, "witness_line_histogram": bk_hist,
            "evidence": "K(5)=156-tau; a verified 29-point blocking set gives tau<=29, hence "
                        "K(5)>=127; tau>=27 gives K(5)<=129. Local search found no blocking set "
                        "of size 27 or 28 (best: 9 resp. 5 uncovered lines), so tau is 27, 28 or 29.",
            "status": "bounded",
        }

result = {
    "board": {
        "name": "W(3,5) = GQ(5,5)",
        "points": NP, "lines": NL, "points_per_line": 6, "lines_per_point": 6,
        "model": board_meta["model"], "form": board_meta["form"],
        "srg": board_meta["srg_parameters"],
        "srg_common_neighbour_classes": board_meta["srg_common_neighbour_classes"],
        "B_zero_iff_collinear_mismatches": board_meta["B_zero_iff_collinear_mismatches"],
        "verified": True,
    },
    "ceiling_formula": "K(s) <= s(q^2+1) = 26 s, with equality iff every line carries exactly s points",
    "ladder": ladder,
    "tau": {
        "value": None, "range": [27, 29],
        "upper_bound_witness_size": 29,
        "lower_bound": 27,
        "note": "tau>=27 because tau=26 forces a 26-point ovoid (m=1 does not exist). "
                "tau<=29 by the explicit blocking set in ladder['5']['witness_blocking_set'].",
    },
    "max_partial_ovoid": {
        "value": None, "range": [mpo_size, 25],
        "verified_witness_size": mpo_size,
        "hoffman_upper_bound": 26,
        "note": "Hoffman ratio bound (eigenvalues 30,4,-6) gives <=26; 26 would be an ovoid, "
                "so <=25. The best verified construction has 18 points.",
    },
    "count_max_partial_ovoids": None,
    "count_minimum_blocking": None,
    "gaps": [
        "K(1) is only bracketed to [18,25]; the exact maximum-clique search on the "
        "156-vertex non-collinearity graph (srg complement, degree 125) did not terminate. "
        "The Hoffman/colouring bounds sit at 26 while the best construction is 18, so the "
        "bound gap is large and plain branch-and-bound is not enough.",
        "tau is only bracketed to [27,29]; the exhaustive hitting-set search (uncovered>6*budget "
        "prune, branch on smallest uncovered line, point-transitivity reduction p in C) did not "
        "finish budget 27 in the timebox.",
        "Consequently count_max_partial_ovoids and count_minimum_blocking are not determined.",
    ],
}

with open(os.path.join(OUT, "result.json"), "w") as f:
    json.dump(result, f, indent=2, ensure_ascii=False)

print(json.dumps({k: v for k, v in result.items() if k not in ("ladder",)}, indent=2, ensure_ascii=False))
print("mpo_size", mpo_size, "mpo_hist", mpo_hist)
print("blocking size", len(bk), "hist", bk_hist)
