"""Explicit non-S-invariant m=4 covers by transporting Singer covers with GSp(4,7).

Fact used: every projective similarity g with g^T J g = lambda J (lambda in F7*)
preserves isotropic lines and incidence, hence maps a line-side m=4 cover to a
line-side m=4 cover.  The 12 Singer-invariant covers are invariant under one
fixed order-25 subgroup S=<g_w>; a generic g does not normalise S, so g(C) is
not S-invariant and is not one of the 12.

Random elements of Sp(4,7) are sampled as products of symplectic transvections
    tau_{v,t}(x) = x + t <x,v> v,   v in F7^4 nonzero, t in F7*.
Outer GSp coset elements are D * g with D = diag(1,1,3,3) (D^T J D = 3 J).
Every sampled matrix is checked exactly (g^T J g = lambda J, lambda in F7*).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter, defaultdict

import common as C

P = 7
J0 = [[0, 0, 1, 0], [0, 0, 0, 1], [6, 0, 0, 0], [0, 6, 0, 0]]
I4 = [[int(i == j) for j in range(4)] for i in range(4)]
D_OUTER = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 3, 0], [0, 0, 0, 3]]


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) % P for j in range(4)] for i in range(4)]


def mv(A, v):
    return [sum(A[i][k] * v[k] for k in range(4)) % P for i in range(4)]


def trans(A):
    return [[A[j][i] for j in range(4)] for i in range(4)]


def canon(v):
    for c in v:
        c %= P
        if c:
            inv = pow(c, -1, P)
            return tuple((x * inv) % P for x in v)
    raise ValueError("zero vector")


def check_similitude(g):
    G = mm(trans(g), mm(J0, g))
    lam = G[0][2] % P
    assert lam in (1, 2, 3, 4, 5, 6)
    assert G == [[(lam * J0[i][j]) % P for j in range(4)] for i in range(4)], (g, G)
    return lam


def transvection_matrix(v, t):
    # I + t * v * (J0 v)^T
    Jv = mv(J0, v)
    return [[(int(i == j) + t * v[i] * Jv[j]) % P for j in range(4)] for i in range(4)]


def random_gsp(rng, outer=False, steps_lo=8, steps_hi=32):
    """Random product of transvections (and possibly outer coset times it)."""
    g = [row[:] for row in I4]
    steps = int(rng.integers(steps_lo, steps_hi + 1))
    for _ in range(steps):
        while True:
            v = [int(rng.integers(0, P)) for _ in range(4)]
            if any(v):
                break
        t = int(rng.integers(1, P))
        g = mm(transvection_matrix(v, t), g)
    lam = check_similitude(g)
    assert lam == 1, lam
    if outer:
        g = mm(D_OUTER, g)
        lam = check_similitude(g)
        assert lam == 3, lam
    return g


def action_on_lines(g, G):
    pts = G["pts"]
    pt_idx = {p: i for i, p in enumerate(pts)}
    pperm = [pt_idx[canon(mv(g, p))] for p in pts]
    assert sorted(pperm) == list(range(400))
    line_by_set = {frozenset(L): i for i, L in enumerate(G["iso_lines"])}
    lperm = [line_by_set[frozenset(pperm[p] for p in L)] for L in G["iso_lines"]]
    assert sorted(lperm) == list(range(400))
    return pperm, lperm


def image_lines(lperm, lines):
    return sorted(lperm[L] for L in lines)


def is_s_invariant(lines, S):
    s = set(lines)
    return all((o <= s) or not (o & s) for o in S["orbit_sets"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="orbit_sample")
    ap.add_argument("--seed", type=int, default=20261226)
    ap.add_argument("--target", type=int, default=36, help="target number of distinct non-Singer covers to emit")
    ap.add_argument("--max-g", type=int, default=240, help="max random group elements to sample")
    ap.add_argument("--per-source", type=int, default=3, help="prefer up to this many distinct images per source cover")
    ap.add_argument("--outer-fraction", type=float, default=0.5)
    ap.add_argument("--search-y0-overlap", action="store_true", help="also track sampled min/max overlap with Y0")
    args = ap.parse_args()

    import numpy as np

    t0 = time.time()
    G = C.build()
    S = C.load_singer(G)
    known = C.load_known_2covers(G)
    known_hashes = {C.cover_hash(c["lines"]): c["id"] for c in S["covers"]}
    known_keys = {tuple(c["lines"]): c["id"] for c in S["covers"]}
    all_lines = list(range(400))
    rng = np.random.default_rng(args.seed)

    emitted = {}  # hash -> record
    per_source = defaultdict(int)
    stats = {"g_tested": 0, "images": 0, "in_known12": 0, "S_invariant": 0, "new_distinct": 0,
             "new_invalid": 0, "duplicate_images_among_new": 0}
    attempts = []
    y0_overlaps = Counter()
    min_overlap_record = None
    max_overlap_record = None
    g_list = []
    for gi in range(args.max_g):
        outer = rng.random() < args.outer_fraction
        g = random_gsp(rng, outer=outer)
        pperm, lperm = action_on_lines(g, G)
        g_list.append({"gi": gi, "outer": outer, "g": g})
        stats["g_tested"] += 1
        for cov in S["covers"]:
            src = cov["lines"]
            img = image_lines(lperm, src)
            stats["images"] += 1
            ok, info = C.verify_lines_load(G, img, 4, 200)
            h = C.cover_hash(img)
            s_inv = is_s_invariant(img, S)
            if h in known_hashes:
                stats["in_known12"] += 1
            else:
                if s_inv:
                    stats["S_invariant"] += 1
                if not ok:
                    stats["new_invalid"] += 1
                if h in emitted:
                    stats["duplicate_images_among_new"] += 1
                elif ok and not s_inv and len(emitted) < args.target and per_source[cov["id"]] < args.per_source:
                    emitted[h] = {
                        "index": len(emitted),
                        "hash": h,
                        "lines": img,
                        "source_singer_id": cov["id"],
                        "transport_g": g,
                        "transport_outer_coset": bool(outer),
                        "overlap_source": len(set(img) & set(src)),
                        "s_invariant": False,
                        "overlaps_known12": {c2["id"]: len(set(img) & set(c2["lines"])) for c2 in S["covers"]},
                        "overlap_known2": {k: len(set(img) & set(known[k])) for k in known},
                        "load_hist": info["load_hist"],
                    }
                    per_source[cov["id"]] += 1
                    ov12 = emitted[h]["overlaps_known12"]
                    print(f"[orbit] NEW #{len(emitted)} src={cov['id']} outer={outer} hash={h} ov_src={emitted[h]['overlap_source']} Y0={emitted[h]['overlap_known2']['Y0']} ov12={sorted(ov12.values())}", flush=True)
            # track Y0 overlap distribution over ALL valid images (new or known)
            ov0 = len(set(img) & set(known["Y0"]))
            y0_overlaps[ov0] += 1
            if min_overlap_record is None or ov0 < min_overlap_record[0]:
                min_overlap_record = (ov0, gi, cov["id"], h)
            if max_overlap_record is None or ov0 > max_overlap_record[0]:
                max_overlap_record = (ov0, gi, cov["id"], h)
            if args.search_y0_overlap and emitted:
                pass
        if len(emitted) >= args.target or (gi + 1) >= args.max_g:
            break
    stats["new_distinct"] = len(emitted)
    stats["emitted"] = len(emitted)
    # per-source emitted counts
    stats["per_source"] = dict(per_source)
    out = {
        "experiment": "w37-nonsinger-m4-20261226",
        "tag": args.tag,
        "method": "GSp(4,7) transport of the 12 Singer-invariant covers",
        "params": vars(args),
        "wall_s": round(time.time() - t0, 3),
        "stats": stats,
        "sample_y0_overlap_histogram": dict(sorted(y0_overlaps.items())),
        "sample_y0_min": None if min_overlap_record is None else {"overlap": min_overlap_record[0], "g_index": min_overlap_record[1], "source": min_overlap_record[2], "hash": min_overlap_record[3]},
        "sample_y0_max": None if max_overlap_record is None else {"overlap": max_overlap_record[0], "g_index": max_overlap_record[1], "source": max_overlap_record[2], "hash": max_overlap_record[3]},
        "known12_wplane": [{"id": c["id"], "hash": C.cover_hash(c["lines"]), "lines": c["lines"], "orbits_w": c["orbit_ids_w"]} for c in S["covers"]],
        "known2_wplane": {k: {"hash": C.cover_hash(v), "lines": v} for k, v in known.items()},
        "sampled_group_elements": g_list,
        "emitted_new_covers": list(emitted.values()),
    }
    C.OUT.mkdir(exist_ok=True)
    with open(C.OUT / f"orbit_{args.tag}.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print(f"[orbit] DONE stats={stats} y0hist={dict(sorted(y0_overlaps.items()))} wall={time.time()-t0:.2f}s", flush=True)


if __name__ == "__main__":
    main()
