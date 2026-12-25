"""Compare recorded 2-covers of W(3,7) with the fixed Y0 and sample PSp(4,7)
images of the OTHER 2-covers, looking for a disjoint image from Y0.

Read-only on the repo; writes only scratch/opencode-muse-novel/pilot_other_2covers.json.
Run: python -B scratch/opencode-muse-novel/pilot_other_2covers.py --trials 20000
"""
import argparse
import json
import os
import random
import sys
import time
from collections import Counter

import numpy as np

ROOT = os.getcwd()
EXP = os.path.join(ROOT, "research", "experiments", "w37-3ovoid-satcl-20261205")
sys.path.insert(0, EXP)
sys.path.insert(0, os.path.join(ROOT, "research", "experiments", "w37-3ovoid-plane-20261205"))
sys.path.insert(0, os.path.join(ROOT, "research", "experiments", "w3q-both-sides-spectrum-20261206"))
import wplane  # noqa: E402
import spectrum_mip  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--trials", type=int, default=20000)
ap.add_argument("--seed", type=int, default=1)
ap.add_argument("--length", type=int, default=12)
args = ap.parse_args()

q = 7
geo = wplane.build(q)
n = geo["n"]
lines = [frozenset(L) for L in geo["iso_lines"]]
line_of_fs = {L: i for i, L in enumerate(lines)}
pts = geo["pts"]
idx = {p: i for i, p in enumerate(pts)}

def load_cover(path, key="solution"):
    obj = json.load(open(os.path.join(ROOT, path)))
    if key is None:
        return [int(x) for x in obj]
    return [int(x) for x in obj[key]]

Y0 = load_cover("research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json")
_y1 = json.load(open(os.path.join(ROOT, "research/experiments/w3q-both-sides-spectrum-20261206/output/spectrum_q7_line_m2.json")))
# The K1717 MIP witness uses spectrum_mip's coordinate model (bilinear form
# x0*y1-x1*y0+x2*y3-x3*y2), whose line indices are NOT the wplane indices.
# Map via the isomorphism (s0,s1,s2,s3) -> wplane (s0,s2,s1,s3), re-canonicalised.
_pts_s, _lines_s, _ = spectrum_mip.build(7)
_idxw = {tuple(p): i for i, p in enumerate(pts)}
def _canon_w(v):
    for x in v:
        if x % q:
            inv = pow(int(x), q - 2, q)
            return tuple((y * inv) % q for y in v)
    raise ValueError
_pmap = [_idxw[_canon_w((s[0], s[2], s[1], s[3]))] for s in _pts_s]
assert len(set(_pmap)) == 400
_wfiles = {lines[i]: i for i in range(400)}
_lmap = [_wfiles[frozenset(_pmap[p] for p in L)] for L in _lines_s]
assert len(set(_lmap)) == 400
covers = {
    "Y0_dual_q7_m2": Y0,
    "Y1_MIP_spectrum_q7_line_m2": [_lmap[int(x)] for x in _y1["results"]["line_m2"]["witness"]],
    "seed1": load_cover("research/experiments/w37-3ovoid-satcl-20261205/output/q7_m2_seed1.json"),
    "seed2": load_cover("research/experiments/w37-3ovoid-satcl-20261205/output/q7_m2_seed2.json"),
}
Y0set = set(Y0)

def check_cover(Y):
    Y = [int(x) for x in Y]
    assert len(Y) == len(set(Y)) == 100 and all(0 <= x < 400 for x in Y)
    load = [0] * n
    for L in Y:
        for p in lines[L]:
            load[p] += 1
    assert set(load) == {2}, Counter(load)
    return load

def graph_data(Y):
    Y = [int(x) for x in Y]
    A = np.zeros((n, 100), dtype=np.int64)
    for j, L in enumerate(Y):
        for p in lines[L]:
            A[p, j] = 1
    B = (A.T @ A).astype(np.int64) - 8 * np.eye(100, dtype=np.int64)
    deg = sorted(set(map(int, B.sum(axis=1))))
    tri = int(np.trace(B @ B @ B) // 6)
    ev = np.round(np.linalg.eigvalsh(B.astype(float)), 6)
    vals, counts = np.unique(ev, return_counts=True)
    # connectivity
    seen = {0}; stack = [0]
    while stack:
        v = stack.pop()
        for u in np.flatnonzero(B[v]):
            u = int(u)
            if u not in seen:
                seen.add(u); stack.append(u)
    return {"degrees": deg, "triangles": tri, "connected": len(seen) == 100,
            "bipartite": bool(abs(float(ev.min()) + 8.0) < 1e-6),
            "min_eig": round(float(ev.min()), 6), "max_abs_rounding_err": float(np.abs(ev).max()),
            "spectrum": {str(float(v)): int(c) for v, c in zip(vals, counts)},
            "spectrum_sorted": [float(x) for x in ev]}

rec = {"covers": {}, "overlap_matrix": {}, "psp_sampling": {}}
for name, Y in covers.items():
    check_cover(Y)
    gd = graph_data(Y)
    rec["covers"][name] = {k: v for k, v in gd.items() if k != "spectrum_sorted"}
    rec["overlap_matrix"][name] = {}
names = list(covers)
for a in names:
    for b in names:
        rec["overlap_matrix"][a][b] = len(set(covers[a]) & set(covers[b]))

# group generators exactly as in random_automorphism_search.py
def form(x, y):
    return (x[0]*y[2] - x[2]*y[0] + x[1]*y[3] - x[3]*y[1]) % q

def apply(M, v):
    out = [sum(M[i][j]*v[j] for j in range(4)) % q for i in range(4)]
    return wplane.canon(out, q)

def matmul(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(4)) % q for j in range(4)] for i in range(4)]

def rand_transvection(rng):
    v = [rng.randrange(q) for _ in range(4)]
    if all(x == 0 for x in v):
        v[0] = 1
    c = [v[2] % q, v[3] % q, (-v[0]) % q, (-v[1]) % q]
    M = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for i in range(4):
        for j in range(4):
            M[i][j] = (M[i][j] + v[i]*c[j]) % q
    return M

def rand_torus(rng):
    a = rng.randrange(1, q); b = rng.randrange(1, q)
    ai = pow(a, -1, q); bi = pow(b, -1, q)
    return [[a,0,0,0],[0,b,0,0],[0,0,ai,0],[0,0,0,bi]]

def rand_symplectic(rng, length):
    M = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for _ in range(length):
        T = rand_transvection(rng) if rng.random() < 0.7 else rand_torus(rng)
        M = matmul(T, M)
    return M

def line_perm(M):
    # permute points then recover line indices via frozenset of mapped points
    pperm = [0] * n
    for i, p in enumerate(pts):
        qv = apply(M, list(p))
        pperm[i] = idx[qv]
    lperm = [0] * 400
    for li, L in enumerate(lines):
        lperm[li] = line_of_fs[frozenset(pperm[p] for p in L)]
    return lperm

def mapped_set(lperm, Y):
    return {lperm[int(L)] for L in Y}

ZERO = None
if args.trials > 0:
    all_sets = {k: set(int(x) for x in v) for k, v in covers.items() if k != "Y0_dual_q7_m2"}
    # Track per-target overlap with Y0. Include Y0-vs-Y0 as calibration.
    targets = ["Y0_dual_q7_m2"] + list(all_sets)
    rng = random.Random(args.seed)
    t0 = time.time()
    stats = {t: {"best": 100, "hist": Counter(), "zero_at_trial": None} for t in targets}
    for t in range(args.trials):
        M = rand_symplectic(rng, args.length)
        lperm = line_perm(M)
        for name in targets:
            Yset = set(int(x) for x in covers[name])
            mapped = {lperm[int(L)] for L in Yset}
            inter = len(mapped & Y0set)
            st = stats[name]
            st["hist"][inter] += 1
            if inter < st["best"]:
                st["best"] = inter
                if inter == 0 and ZERO is None:
                    ZERO = {"target": name, "trial": t, "M": M, "Z": sorted(mapped)}
        if t % 2000 == 0:
            print("trial", t, {k: v["best"] for k, v in stats.items()}, flush=True)
    elapsed = round(time.time() - t0, 2)
    for name, st in stats.items():
        rec["psp_sampling"][name] = {
            "trials_with_valid_image": args.trials, "seed": args.seed, "group_word_length": args.length,
            "best_overlap_with_Y0": st["best"],
            "histogram_overlap_with_Y0": {str(k): int(v) for k, v in sorted(st["hist"].items())},
            "zero_at_trial": st["zero_at_trial"],
        }
    rec["psp_sampling"]["elapsed_s"] = elapsed
    rec["psp_sampling"]["found_disjoint"] = ZERO is not None
    if ZERO is not None:
        rec["psp_sampling"]["solution"] = ZERO
        # verify Z is a 2-cover disjoint from Y0, and Y0 union Z 4-cover
        check_cover(ZERO["Z"])
        assert not (set(ZERO["Z"]) & Y0set)
        full = list(Y0set | set(ZERO["Z"]))
        assert len(full) == 200
        load = [0] * n
        for L in full:
            for p in lines[L]:
                load[p] += 1
        assert set(load) == {4}
        rec["psp_sampling"]["verified_union_point_load"] = {str(k): load.count(k) for k in set(load)}
        print("FOUND DISJOINT Z", ZERO["target"], "trial", ZERO["trial"], "Z size", len(ZERO["Z"]))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pilot_other_2covers.json")
with open(out, "w", encoding="utf-8") as fh:
    json.dump(rec, fh, indent=1, ensure_ascii=False)
print("overlap matrix:", json.dumps(rec["overlap_matrix"]))
for name in names:
    gd = rec["covers"][name]
    print(name, "deg", gd["degrees"], "tri", gd["triangles"], "conn", gd["connected"],
          "bip", gd["bipartite"], "min_eig", gd["min_eig"])
spec_names = ["Y0_dual_q7_m2", "Y1_MIP_spectrum_q7_line_m2", "seed1", "seed2"]
def rounded_set(name):
    return set(rec["covers"][name]["spectrum"].keys())
for a in spec_names[1:]:
    print("spectrum key overlap", a, "vs Y0:", len(rounded_set(a) & rounded_set("Y0_dual_q7_m2")),
          "only_other:", len(rounded_set(a) - rounded_set("Y0_dual_q7_m2")))
if args.trials > 0:
    print("PSp sampling elapsed", rec["psp_sampling"]["elapsed_s"], "found", rec["psp_sampling"]["found_disjoint"])
    for name in ["Y0_dual_q7_m2"] + list(all_sets):
        st = rec["psp_sampling"][name]
        print(" ", name, "best", st["best_overlap_with_Y0"], "hist", st["histogram_overlap_with_Y0"])
