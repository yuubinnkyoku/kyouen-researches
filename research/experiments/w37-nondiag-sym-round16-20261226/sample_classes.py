"""Random transvection-product sampling: tally projective-order 5 and 7 elements by
Jordan type and full line-orbit profile; check for any class/partition outside canonical reps.
"""
from __future__ import annotations

import argparse
import json
import random
import time
from collections import Counter

import numpy as np

from common import (HERE, J, P, SL, mm, mpow, orbit_sizes, perm_and_orbits, rref, write_json)


def build_transvections():
    """All 2400 symplectic transvections T_v,t from orbit_search.py logic."""
    inv7 = [0, 1, 4, 5, 2, 3, 6]
    allreps = []
    for a in range(P):
        for b in range(P):
            for c in range(P):
                for d in range(P):
                    v = (a, b, c, d)
                    if not any(v):
                        continue
                    # canon
                    vv = list(v)
                    for x in vv:
                        if x:
                            ip = inv7[x]
                            cv = tuple((y * ip) % P for y in vv)
                            break
                    if cv == v:
                        allreps.append(v)
    assert len(allreps) == 400
    Ts = []
    for v in allreps:
        for t in range(1, P):
            jv = [v[2], v[3], (-v[0]) % P, (-v[1]) % P]
            M = np.eye(4, dtype=int)
            for i in range(4):
                for j in range(4):
                    M[i, j] = (M[i, j] + t * v[i] * jv[j]) % P
            assert np.array_equal((M.T @ J @ M) % P, J)
            Ts.append(M)
    assert len(Ts) == 2400
    return Ts


def scalar_value(A):
    A = np.asarray(A, dtype=int) % P
    c = int(A[0, 0])
    if c and np.array_equal(A, (c * np.eye(4, dtype=int)) % P):
        return c
    return None


def rank_mod(A):
    return len(rref(np.asarray(A, dtype=int) % P)[1])


def jordan_partition(U):
    N = (U - np.eye(4, dtype=int)) % P
    assert np.array_equal(mpow(N, 7), np.zeros((4, 4), dtype=int))
    d = [0]
    for k in range(1, 5):
        d.append(4 - rank_mod(mpow(N, k)))
    # number of blocks of size >= k is d[k]-d[k-1]
    ge = [0] + [d[k] - d[k - 1] for k in range(1, 5)]
    blocks = []
    for k in range(1, 5):
        nxt = ge[k + 1] if k + 1 <= 4 else 0
        blocks += [k] * (ge[k] - nxt)
    blocks.sort(reverse=True)
    return tuple(blocks), [rank_mod(mpow(N, k)) for k in range(1, 5)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", type=int, default=6000)
    ap.add_argument("--max-len", type=int, default=12)
    ap.add_argument("--min-len", type=int, default=2)
    ap.add_argument("--seed", type=int, default=2026122601)
    ap.add_argument("--tag", default="random_products")
    ap.add_argument("--geo", action="store_true", help="compute orbit partitions (default on for hits)")
    args = ap.parse_args()
    t0 = time.time()
    Ts = build_transvections()
    rng = random.Random(args.seed)
    print("built transvections", round(time.time() - t0, 2), flush=True)
    geo = SL.Geo()
    print("built geo", round(time.time() - t0, 2), flush=True)
    ord5 = Counter()
    ord7 = Counter()
    examples = {}
    matrices5 = []
    order_hist = Counter()
    n5 = 0
    n7 = 0
    for it in range(args.samples):
        k = rng.randint(args.min_len, args.max_len)
        M = np.eye(4, dtype=int)
        for _ in range(k):
            T = Ts[rng.randrange(len(Ts))]
            M = mm(M, T)
        assert np.array_equal((M.T @ J @ M) % P, J)
        if scalar_value(M) is not None:
            order_hist["scalar"] += 1
            continue
        s5 = scalar_value(mpow(M, 5))
        s7 = scalar_value(mpow(M, 7))
        if s5 is not None:
            # projective order 5 (non-scalar M); linear order 5 if s5=1, 10 if s5=-1
            lin = 5 if s5 == 1 else 10
            assert s5 in (1, 6)
            perm, pmap, orbs = perm_and_orbits(geo, M)
            key = (lin, tuple(sorted(Counter(len(o) for o in orbs).items())),
                   sum(1 for o in orbs if len(o) == 1),
                   sum(1 for i, p in enumerate(pmap) if p == i))
            ord5[key] += 1
            n5 += 1
            if key not in examples:
                examples[key] = matrix=int(0)  # placeholder
                examples[key] = M.tolist()
            matrices5.append((lin, M))
            continue
        if s7 is not None:
            assert s7 in (1, 6)
            U = M if s7 == 1 else (-M) % P
            assert np.array_equal(mpow(U, 7), np.eye(4, dtype=int))
            part, ranks = jordan_partition(U)
            assert part != (1, 1, 1, 1)
            perm, pmap, orbs = perm_and_orbits(geo, M)
            key = (part, s7, tuple(sorted(Counter(len(o) for o in orbs).items())),
                   sum(1 for o in orbs if len(o) == 1),
                   sum(1 for i, p in enumerate(pmap) if p == i))
            ord7[key] += 1
            n7 += 1
            if key not in examples:
                examples[key] = M.tolist()
            continue
        # sample of other projective orders for context: test M^k for k up to 120
        order_hist["other"] += 1
        if it < 40 or True:
            pass
    def key_json(k):
        return json.dumps(k)
    out = dict(samples=args.samples, min_len=args.min_len, max_len=args.max_len,
               seed=args.seed, elapsed_s=round(time.time() - t0, 2),
               n_order5=n5, n_order7=n7, order_hist=dict(order_hist),
               order5_classes={key_json(k): v for k, v in ord5.items()},
               order7_classes={key_json(k): v for k, v in ord7.items()},
               order5_example_matrices={key_json(k): v for k, v in examples.items()
                                        if k[0] in (5, 10) and len(k) == 4},
               order7_example_matrices={key_json(k): v for k, v in examples.items()
                                        if isinstance(k[0], (list, tuple))},
               note="key order5=(linear order, orbit-size multiset, fixed lines, fixed points); "
                    "key order7=(Jordan partition of sign-normalized unipotent U, M^7 scalar, "
                    "orbit-size multiset, fixed lines, fixed points)")
    write_json(HERE / f"{args.tag}.json", out)
    print("order5 hits", n5, "classes:")
    for k, v in ord5.items():
        print("  ", v, k)
    print("order7 hits", n7, "classes:")
    for k, v in ord7.items():
        print("  ", v, k)
    print("other", dict(order_hist), "elapsed", out["elapsed_s"])


if __name__ == "__main__":
    main()

