"""Random Sp(4,q)-conjugates of a spread: how often is a conjugate disjoint?

Spreads are cheap to generate as images g(S) of a known spread S under random
g in Sp(4,q) (products of random symplectic transvections).  This probes the
disjointness structure without any backtracking.

Usage: python conj_spreads.py [n_samples] [tag]
"""
import json
import random
import sys
from collections import Counter

import geom
import util


def transvection(F, A, u):
    """tau_u(x) = x + beta(x,u) u ; returns the 4x4 matrix (over GF(q))"""
    n = 4
    Au = geom.mat_vec(F, A, u)
    M = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            M[i][j] = F.add(M[i][j], F.mul(u[i], Au[j]))
    return M


def random_sp_element(F, A, rng, length=24, norm=False):
    M = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    for _ in range(length):
        u = tuple(rng.randrange(F.q) for _ in range(4))
        if not any(u):
            continue
        T = transvection(F, A, u)
        M = geom.mat_mul(F, T, M)
        if norm and rng.random() < 0.3:
            # multiply by a random scalar (still in Sp)
            s = rng.randrange(1, F.q)
            M = [[F.mul(s, x) for x in row] for row in M]
    return M


def image_spread(W, g, spread):
    F = geom.field(W["q"])
    lk, li = W["line_key"], W["pt_index"]
    lidx = {k: i for i, k in enumerate(lk)}
    out = []
    for li_ in spread:
        k = lk[li_]
        nk = geom.RREF2(F, geom.mat_vec(F, g, k[0]), geom.mat_vec(F, g, k[1]))
        out.append(lidx[nk])
    return out


def singer_spread(W):
    import itertools
    import singer_orbits as so
    F, C = W["F"], W["singer_matrix"]
    line_key = W["line_key"]
    li_index = {k: i for i, k in enumerate(line_key)}

    def lmap(li):
        k = line_key[li]
        return li_index[geom.RREF2(F, geom.mat_vec(F, C, k[0]), geom.mat_vec(F, C, k[1]))]

    lorb = so.orbits(len(line_key), None, lmap)
    for i, j in itertools.combinations(range(len(lorb)), 2):
        lids = lorb[i] + lorb[j]
        if geom.is_spread(W, lids):
            return sorted(lids), (i, j)
    raise SystemExit("no singer spread")


def main(n=2000, tag="singer", seed=1):
    W = util.load_W(9)
    F, A = W["F"], W["A"]
    S, pair = singer_spread(W)
    Sset = set(S)
    rng = random.Random(seed)
    hist = Counter()
    distinct = set()
    zero_examples = []
    for t in range(n):
        g = random_sp_element(F, A, rng, length=20)
        T = image_spread(W, g, S)
        assert geom.is_spread(W, T), "image is not a spread!"
        distinct.add(tuple(sorted(T)))
        inter = len(Sset & set(T))
        hist[inter] += 1
        if inter == 0 and len(zero_examples) < 5:
            zero_examples.append(T)
    out = {
        "q": 9, "tag": tag, "samples": n, "seed": seed,
        "distinct_spreads_seen": len(distinct),
        "intersection_hist": {str(k): v for k, v in sorted(hist.items())},
        "zero_intersection_count": hist.get(0, 0),
    }
    print(json.dumps(out, indent=1))
    fn = f"output/conj_{tag}.json"
    with open(fn, "w", encoding="utf-8") as fh:
        json.dump({**out, "zero_examples": zero_examples}, fh)
    return out, distinct


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    tag = sys.argv[2] if len(sys.argv) > 2 else "singer"
    main(n, tag)
