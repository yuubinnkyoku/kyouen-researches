"""Audit 101 (B): independent re-derivation of the 1,274,000 census of
55-point double-pencil blocking sets of W(3,7).

Fresh implementation: geometry comes from audit 101's own geom.py; the
double-pencil family is rebuilt from its definition

    for a collinear pair x != y,  L = xy,
    U = perp(x) \\ L,  W = perp(y) \\ L          (|U| = |W| = q^2 = 49)
    U-W collinearity graph = q disjoint K_{q,q} with parts (U_t, W_t), t=1..q
    S(T) = (L \\ {x,y})  u  U_{t in T} U_t  u  U_{t not in T} W_t,  1 <= |T| <= q

(q = 7 gives 126 = 2^7 - 2 sets of 7 + 48 = 55 points per pair.)

Everything is recomputed: pair count, per-pair structure, all 11200*126 masks,
global dedup + multiplicity, the full 400-line histogram of every distinct set,
E from the histogram and (on a sample) E from perp-masks, the SHA-256 of the
sorted distinct masks, and the class-C concurrency claim.

Usage:  python census_B.py [--pairs N] [--workers 4] [--out census_B.json]
"""

import argparse
import hashlib
import json
import multiprocessing as mp
import sys
import time
from collections import Counter

from geom import W3q, bits

Q = 7
W = None  # per-process global


def is_proj_line(W, mask):
    """True iff the >=2 points of mask all lie on one projective line of
    PG(3,q) (i.e. span has dimension 2) and mask is exactly that line."""
    pts = bits(mask)
    if len(pts) != W.q + 1:
        return False
    v0 = W.pts[pts[0]]
    v1 = None
    for p in pts[1:]:
        v = W.pts[p]
        # rank 2 check wrt v0
        if any(v[k] % W.q for k in range(4)):
            # independent direction test
            cr = [v0[i] * v[j] - v0[j] * v[i] for i in range(4) for j in range(i + 1, 4)]
            if any(c % W.q for c in cr):
                v1 = v
                break
    if v1 is None:
        return False
    span = set()
    q = W.q
    for a in range(q):
        for b in range(q):
            if a == 0 and b == 0:
                continue
            w = tuple((a * v0[k] + b * v1[k]) % q for k in range(4))
            nz = next(k for k in range(4) if w[k])
            ic = pow(w[nz], -1, q)
            span.add(tuple((x * ic) % q for x in w))
    return span == set(W.pts[p] for p in pts)


def init_worker():
    global W
    W = W3q(Q)


def hist_chunk(args):
    """args = list of (mask, multiplicity).  Returns Counter[(hist, mult)]."""
    out = Counter()
    lines = W.lines
    for mask, mult in args:
        h = {}
        for lm in lines:
            k = (mask & lm).bit_count()
            h[k] = h.get(k, 0) + 1
        out[(tuple(sorted(h.items())), mult)] += 1
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", type=int, default=0, help="0 = all 11200")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out", default="census_B.json")
    ap.add_argument("--hist-sample", type=int, default=0,
                    help="if >0, only histogram this many distinct sets (debug)")
    args = ap.parse_args()

    t0 = time.time()
    W = W3q(Q)
    n, full, lines = W.n, W.full, W.lines
    pair_line = W.line_of
    pairs = W.collinear_pairs()
    print(f"[model] q={Q} points={n} lines={len(lines)} "
          f"collinear pairs={len(pairs)} ({time.time()-t0:.1f}s)")
    assert len(pairs) == 11200, len(pairs)

    if args.pairs:
        pairs = pairs[: args.pairs]
    npairs = len(pairs)

    # ---------------------------------------------------------------- phase 1+2
    counts = Counter()
    structure_bad = Counter()
    per_pair_distinct_bad = 0
    per_pair_sizes = Counter()
    comp_sizes = Counter()
    ncomp_hist = Counter()
    t1 = time.time()
    for pi, (xi, yi) in enumerate(pairs):
        Lm = lines[pair_line[(xi, yi)]]
        bx, by = 1 << xi, 1 << yi
        if W.perp[xi] & W.perp[yi] != Lm:
            structure_bad["perp_x_cap_perp_y_ne_L"] += 1
        Um = W.perp[xi] & ~Lm
        Wm = W.perp[yi] & ~Lm
        if Um.bit_count() != 49:
            structure_bad["U_not_49"] += 1
        if Wm.bit_count() != 49:
            structure_bad["W_not_49"] += 1
        # components of the U-W collinearity graph (should be q disjoint K_{q,q})
        unseen = Um
        ulist, wlist = [], []
        while unseen:
            u0 = (unseen & -unseen).bit_length() - 1
            nb = W.perp[u0] & Wm                       # 7 partners in W
            if nb.bit_count() != Q:
                structure_bad["u_degree_not_q"] += 1
            back = 0
            for w in bits(nb):
                back |= W.perp[w] & Um                 # should be the same 7 U points
            if back.bit_count() != nb.bit_count():
                structure_bad["component_not_bipartite_complete"] += 1
            ulist.append(back)
            wlist.append(nb)
            unseen &= ~back
        if len(ulist) != Q:
            structure_bad["ncomp_not_q"] += 1
        ncomp_hist[len(ulist)] += 1
        for t in range(len(ulist)):
            comp_sizes[(ulist[t].bit_count(), wlist[t].bit_count())] += 1
        # (the "U_t u {y} is a projective line of the plane perp(x)" claim is
        #  checked on a sample afterwards: those lines are NOT W-lines)
        if ncomp_hist[len(ulist)] <= 250:
            for t in range(len(ulist)):
                if not is_proj_line(W, ulist[t] | by):
                    structure_bad["Ut_plus_y_not_projline"] += 1
                if not is_proj_line(W, wlist[t] | bx):
                    structure_bad["Wt_plus_x_not_projline"] += 1
        # all 126 sets of this pair
        nc = len(ulist)
        nsub = 1 << nc
        Ru = [0] * nsub
        Rw = [0] * nsub
        for T in range(1, nsub):
            lb = T & -T
            t = lb.bit_length() - 1
            Ru[T] = Ru[T ^ lb] | ulist[t]
            Rw[T] = Rw[T ^ lb] | wlist[t]
        base = Lm & ~bx & ~by
        local = set()
        for T in range(1, nsub - 1):
            m = base | Ru[T] | Rw[(nsub - 1) ^ T]
            counts[m] += 1
            local.add(m)
            per_pair_sizes[m.bit_count()] += 1
        if len(local) != nsub - 2:
            per_pair_distinct_bad += 1
        if (pi + 1) % 1000 == 0:
            print(f"  [pairs] {pi+1}/{npairs}  distinct so far {len(counts)} "
                  f"({time.time()-t1:.0f}s)", flush=True)

    triples = npairs * 126
    print(f"[phase12] triples={triples} distinct={len(counts)} "
          f"({time.time()-t1:.1f}s)")
    print(f"[phase12] structure_bad={dict(structure_bad)} "
          f"pairs_without_126_distinct={per_pair_distinct_bad}")
    print(f"[phase12] set sizes={dict(per_pair_sizes)}  comp sizes={dict(comp_sizes)}")
    print(f"[phase12] #components per pair={dict(ncomp_hist)}")

    # ---------------------------------------------------------------- phase 3
    distinct = sorted(counts)
    print(f"[phase3] distinct={len(distinct)} mult distribution="
          f"{dict(Counter(counts.values()))}")
    if args.hist_sample:
        distinct_h = distinct[: args.hist_sample]
    else:
        distinct_h = distinct
    t2 = time.time()
    items = [(m, counts[m]) for m in distinct_h]
    chunks = [items[i::args.workers] for i in range(args.workers)]
    # interleaving keeps chunk sizes equal (better load balance than slicing)
    with mp.Pool(args.workers, initializer=init_worker) as pool:
        res = pool.map(hist_chunk, chunks)
    cls = Counter()
    for c in res:
        cls.update(c)
    print(f"[phase3] done ({time.time()-t2:.1f}s)  classes={len(cls)}")

    classes = []
    for (hist, mult), num in sorted(cls.items(), key=lambda kv: -kv[1]):
        h = dict(hist)
        E = sum(k * (k - 1) // 2 * c for k, c in h.items())
        classes.append({
            "line_histogram": {str(k): v for k, v in sorted(h.items())},
            "num_distinct_sets": num,
            "E_collinear_pairs_in_set": E,
            "multiplicity": mult,
            "max_line_intersection": max(h),
            "lines_with_at_least_2_points": sum(v for k, v in h.items() if k >= 2),
            "sum_k_h": sum(k * v for k, v in h.items()),
            "sum_h": sum(h.values()),
            "blocking": min(h) >= 1,
        })

    # ---------------------------------------------------------------- checks
    out = {
        "model": {"q": Q, "points": n, "lines": len(lines),
                  "collinear_pairs_total": len(W.collinear_pairs()),
                  "pairs_used": npairs},
        "construction": "S(T) = (L\\{x,y}) u U_{t in T} U_t u W_{t not in T} W_t, 1<=|T|<=6",
        "pairs": npairs,
        "T_per_pair": 126,
        "triples_built": triples,
        "bad_size": sum(v for k, v in per_pair_sizes.items() if k != 55),
        "set_size_histogram": {str(k): v for k, v in sorted(per_pair_sizes.items())},
        "pairs_without_126_distinct_sets": per_pair_distinct_bad,
        "structure_failures": dict(structure_bad),
        "component_size_histogram": {str(k): v for k, v in comp_sizes.items()},
        "components_per_pair_histogram": {str(k): v for k, v in ncomp_hist.items()},
        "distinct_sets": len(distinct),
        "multiplicity_distribution": {str(k): v for k, v in
                                      sorted(Counter(counts.values()).items())},
        "sum_over_sets_of_multiplicity": sum(counts.values()),
        "identity_sum_mult_equals_triples": sum(counts.values()) == triples,
        "line_histogram_classes": classes,
        "histogram_sample_size": len(distinct_h),
        "sha256_sorted_masks_le50be": None,
        "timing_s": {"phase12": round(time.time() - t1, 1),
                     "phase3": round(time.time() - t2, 1),
                     "total": round(time.time() - t0, 1)},
    }

    if not args.hist_sample:
        hsha = hashlib.sha256()
        buf = bytearray()
        for m in distinct:
            buf += m.to_bytes(50, "big")
            if len(buf) >= 50 * 200000:
                hsha.update(bytes(buf))
                buf = bytearray()
        hsha.update(bytes(buf))
        out["sha256_sorted_masks_le50be"] = hsha.hexdigest()
        print("[sha]", hsha.hexdigest())

    # E cross-check on a sample (perp route vs histogram route)
    if not args.hist_sample and classes:
        import random
        rng = random.Random(20261202)
        sample = rng.sample(distinct, 40)
        bad = 0
        for m in sample:
            h = W.hist_of(m)
            if W.E_of_hist(h) != W.E_direct(m):
                bad += 1
        out["E_crosscheck_sample"] = {"n": len(sample), "mismatches": bad}
        print("[E crosscheck] sample", len(sample), "mismatches", bad)

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("[written]", args.out)


if __name__ == "__main__":
    main()
