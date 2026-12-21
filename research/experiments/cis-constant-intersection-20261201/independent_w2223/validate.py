#!/usr/bin/env python3
"""
Independent validation of cis_solve.py.

V1  Random small hypergraphs: brute-force all 2^v subsets vs.
    (a) enumerate_01_simple  (b) solve_system  (c) moment-1 filter.
    Includes rank-deficient hypergraphs (d_t > 0) so the enumeration path is
    exercised with nontrivial solution sets.

V2  GF(p) rank of the two boards' incidence matrices, for several primes,
    compared with the rational rank reported by cis_solve.py.

V3  W_22, t = 3 (the only non-trivial case): FULL exhaustive scan of all
    C(22,11) = 705432 candidate point sets, checking |S^B| == 3 for all 77 blocks.
    Independent of DFS and of linear algebra.

V4  Board sanity: block count, block sizes, point degrees, lambda_i uniformity
    and completeness (every i-subset covered), vs. the claimed parameters.
"""

import json
import os
import random
import sys
import time
from fractions import Fraction
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
BOARD_DIR = os.path.join(REPO, "research", "experiments",
                         "design-kyouen-witt-20261125", "output")

from cis_solve import (read_board, design_params, solve_system, is01,
                       enumerate_01_simple, comb_count, rref)  # noqa: E402

FAILS = []


def check(cond, label, extra=""):
    if cond:
        print("  [ok]   %s" % label)
    else:
        print("  [FAIL] %s %s" % (label, extra))
        FAILS.append(label + " " + str(extra))


def brute_force(v, blocks, t):
    """All 0/1 x with |x^B| == t for all B, by full enumeration."""
    out = []
    aim = t
    for bits in range(1 << v):
        ok = True
        for bl in blocks:
            s = 0
            for p in bl:
                if bits >> p & 1:
                    s += 1
                    if s > aim:
                        break
            if s != aim:
                ok = False
                break
        if ok:
            out.append([(bits >> p) & 1 for p in range(v)])
    return out


def v1_random():
    print("\n=== V1: random hypergraphs, brute force vs DFS vs linear algebra ===")
    rng = random.Random(20261201)
    cases = 0
    for trial in range(40):
        v = rng.choice([6, 7, 8, 9])
        k = rng.choice([2, 3, 4])
        nb = rng.choice([4, 6, 8])
        blocks = []
        for _ in range(nb):
            blocks.append(tuple(sorted(rng.sample(range(v), k))))
        blocks = sorted(set(blocks))
        b = len(blocks)
        if b == 0:
            continue
        A = [[0] * v for _ in range(b)]
        for bi, bl in enumerate(blocks):
            for p in bl:
                A[bi][p] = 1
        r = [0] * v
        for bl in blocks:
            for p in bl:
                r[p] += 1
        case_ok = True
        for t in range(1, k):
            bf = brute_force(v, blocks, t)
            # |S| = t*b/r is a consequence only when all degrees are equal
            if len(set(r)) == 1:
                num = t * b
                s_target = num // r[0] if num % r[0] == 0 else None
                if s_target is not None and not (0 <= s_target <= v):
                    s_target = None
            else:
                s_target = None
            dfs, stats = enumerate_01_simple(v, k, blocks, t, s_target, 3_000_000)
            capped = stats["capped"]
            # (b) linear algebra
            sol = solve_system(A, [t] * b, v)
            la_01 = None
            if sol["consistent"] and sol["d_t"] == 0:
                la_01 = [1 if z == 1 else 0 for z in sol["x"]] if is01(sol["x"]) else []
            if capped:
                print("  (skipped capped case v=%d b=%d k=%d t=%d)" % (v, b, k, t))
                continue
            cases += 1
            if sorted(map(tuple, bf)) != sorted(map(tuple, dfs)):
                case_ok = False
                print("  MISMATCH dfs v=%d b=%d k=%d t=%d bf=%d dfs=%d"
                      % (v, b, k, t, len(bf), len(dfs)))
                FAILS.append("V1 dfs mismatch")
            # (b') linear algebra: when d_t == 0 the solution is unique, so the
            # 0/1-solution set must be exactly {} or {that vector}
            if la_01 is not None:
                if sorted([tuple(z) for z in la_01]) != sorted(map(tuple, bf)):
                    case_ok = False
                    print("  MISMATCH la v=%d b=%d k=%d t=%d bf=%d la=%d"
                          % (v, b, k, t, len(bf), len(la_01)))
                    FAILS.append("V1 la mismatch")
            # (c) moment 1 must never exclude an existing solution
            if bf and len(set(r)) == 1 and s_target is not None:
                if any(sum(x) != s_target for x in bf):
                    case_ok = False
                    FAILS.append("V1 moment1 size wrong")
            if bf and t == 0:
                pass
        if case_ok:
            pass
    print("  compared %d (hypergraph,t) pairs" % cases)
    check(not [f for f in FAILS if f.startswith("V1")], "V1 random-hypergraph agreement")


def gf_rank(rows, v, p):
    m = [[x % p for x in row] for row in rows]
    nr = len(m)
    r = 0
    for c in range(v):
        piv = None
        for i in range(r, nr):
            if m[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = pow(m[r][c], p - 2, p)
        m[r] = [(x * inv) % p for x in m[r]]
        for i in range(nr):
            if i != r and m[i][c] % p:
                f = m[i][c]
                m[i] = [(a - f * bb) % p for a, bb in zip(m[i], m[r])]
        r += 1
        if r == nr:
            break
    return r


def v2_ranks():
    print("\n=== V2: GF(p) rank of incidence matrices vs rational rank ===")
    res = json.load(open(os.path.join(HERE, "result.json")))
    for name, fname in (("W_22", "board_w22.txt"), ("W_23", "board_w23.txt")):
        v, b, k, blocks = read_board(os.path.join(BOARD_DIR, fname))
        A = [[0] * v for _ in range(b)]
        for bi, bl in enumerate(blocks):
            for p in bl:
                A[bi][p] = 1
        ranks = {}
        for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 101):
            ranks[p] = gf_rank(A, v, p)
        print("  %s GF(p) ranks (informational): %s" % (name, ranks))
        # rank over GF(p) <= rank over Q, so the rational rank is the maximum;
        # GF(101) is large enough to see the generic (characteristic-0) rank here.
        check(ranks[101] == res["boards"][name]["rank_A"],
              "%s GF(101) rank == rational rank_A" % name)
        check(v == res["boards"][name]["rank_A"],
              "%s rational rank_A == v (full column rank)" % name)
        check(all(rr <= v for rr in ranks.values()),
              "%s all GF(p) ranks <= v" % name)


def v3_exhaustive_w22_t3():
    print("\n=== V3: W_22, t=3, FULL exhaustive scan of all C(22,11) sets ===")
    v, b, k, blocks = read_board(os.path.join(BOARD_DIR, "board_w22.txt"))
    masks = []
    for bl in blocks:
        m = 0
        for p in bl:
            m |= 1 << p
        masks.append(m)
    t0 = time.time()
    total = 0
    hits = []
    allmask = (1 << v) - 1
    for comb in combinations(range(v), 11):
        S = 0
        for p in comb:
            S |= 1 << p
        total += 1
        ok = True
        for m in masks:
            if (S & m).bit_count() != 3:
                ok = False
                break
        if ok:
            hits.append(S)
    el = time.time() - t0
    print("  scanned %d subsets in %.2fs, hits=%d" % (total, el, len(hits)))
    check(total == comb_count(22, 11), "scan covered C(22,11)=705432 subsets")
    check(len(hits) == 0, "no 11-set meets every W_22 block in exactly 3 points")
    # also: exhaustive confirmation of the two trivial solutions in W_22
    for t, expect_size in ((0, 0), (6, 22)):
        found = []
        if expect_size == 0:
            found = [0]
        elif expect_size == 22:
            found = [allmask]
        ok = all((S & m).bit_count() == t for S in found for m in masks)
        check(ok, "W_22 t=%d trivial solution verified block by block" % t)


def v4_boards():
    print("\n=== V4: board sanity vs claimed parameters ===")
    claims = {"W_22": dict(v=22, b=77, k=6, r=21, lam=5, lam3=1),
              "W_23": dict(v=23, b=253, k=7, r=77, lam=21, lam3=5, lam4=1)}
    for name, fname in (("W_22", "board_w22.txt"), ("W_23", "board_w23.txt")):
        v, b, k, blocks = read_board(os.path.join(BOARD_DIR, fname))
        c = claims[name]
        check((v, b, k) == (c["v"], c["b"], c["k"]), "%s v,b,k" % name)
        check(len(blocks) == b, "%s %d blocks" % (name, b))
        check(all(len(bl) == k for bl in blocks), "%s all blocks size %d" % (name, k))
        r, lam = design_params(v, b, k, blocks)
        check(set(r) == {c["r"]}, "%s every point has degree r=%d" % (name, c["r"]))
        for i in (2, 3, 4):
            if i > k:
                continue
            key = "lam" if i == 2 else "lam%d" % i
            if key not in c:
                continue
            vals = lam[i]
            check(isinstance(vals, list) and len(vals) == 1 and vals[0] == c[key],
                  "%s lambda_%d == %s" % (name, i, c[key]), vals)
            check(lam["_full%d" % i],
                  "%s every %d-subset lies in some block (coverage complete)" % (name, i),
                  (lam["_n%d" % i], comb_count(v, i)))
            check(lam["_n%d" % i] == comb_count(v, i),
                  "%s #%d-subsets seen == C(%d,%d)" % (name, i, v, i))


def main():
    t0 = time.time()
    v1_random()
    v2_ranks()
    v3_exhaustive_w22_t3()
    v4_boards()
    print("\n=== SUMMARY: %d failures, %.2fs ===" % (len(FAILS), time.time() - t0))
    for f in FAILS:
        print("  FAIL:", f)
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
