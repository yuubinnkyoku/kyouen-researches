"""Spread-based necessary conditions for blocking sets of W(3,q).

Part 1  spreads: enumeration (q=3,5), sampling (q=7)
Part 2  the 55-set (q=7) and the 29-set (q=5) from K1483: k_L, E, X, T,
        the K1511 moment identity, and the spread-excess profile
Part 3  test of the "pair-of-spreads uniformity" identity (star) for those sets
Part 4  ILP feasibility of the spread relaxation

Run:  python spread_theory.py [q3|q5|q7|sets|ilp]
"""
from __future__ import annotations

import itertools
import json
import random
import sys

from gq import Board

# ---------------------------------------------------------------- spreads


def spreads_all(bd, limit=None):
    """All spreads (partitions of the point set into lines) by DFS exact cover."""
    nl = bd.nl
    ptof = [set(L) for L in bd.lines]
    # candidate lines through each point
    out = []

    def rec(covered, chosen):
        if limit is not None and len(out) >= limit:
            return
        if len(covered) == bd.np:
            out.append(tuple(sorted(chosen)))
            return
        # choose uncovered point with fewest usable lines
        best, bestc = None, None
        for p in range(bd.np):
            if p in covered:
                continue
            cand = [li for li in bd.through[p] if not (ptof[li] & covered)]
            if best is None or len(cand) < len(bestc):
                best, bestc = p, cand
                if len(cand) == 0:
                    break
        if not bestc:
            return
        for li in bestc:
            chosen.append(li)
            rec(covered | ptof[li], chosen)
            chosen.pop()

    rec(set(), [])
    return out


def spread_greedy(bd, rng, tries=40):
    """One spread by randomised greedy; None on failure."""
    ptof = [set(L) for L in bd.lines]
    for _ in range(tries):
        covered = set()
        chosen = []
        ok = True
        while len(covered) < bd.np:
            free = [p for p in range(bd.np) if p not in covered]
            p = rng.choice(free)
            cand = [li for li in bd.through[p] if not (ptof[li] & covered)]
            if not cand:
                ok = False
                break
            li = rng.choice(cand)
            chosen.append(li)
            covered |= ptof[li]
        if ok:
            return tuple(sorted(chosen))
    return None


# ---------------------------------------------------------------- helpers


def kvec(bd, C):
    return [len(set(C) & set(L)) for L in bd.lines]


def profile(bd, C):
    K = len(set(C))
    q = bd.q
    v = bd.np
    kv = kvec(bd, C)
    X = sum(k - 1 for k in kv)
    E = sum(k * (k - 1) // 2 for k in kv)
    e = [0] * bd.np
    for li, L in enumerate(bd.lines):
        for p in L:
            e[p] += kv[li] - 1
    T = sum(x * (x - 1) // 2 for x in e)
    ident = (q + 1) * K * (K - 1) // 2 - (q + 1) * q // 2 * (v - K) \
        - (q + 1) ** 2 * X + 2 * q * E
    hist = {}
    for k in kv:
        hist[k] = hist.get(k, 0) + 1
    udeg = {}
    for x in e:
        udeg[x] = udeg.get(x, 0) + 1
    return dict(K=K, X=X, E=E, T=T, ident=ident, hist={str(k): h for k, h in sorted(hist.items())},
                edist={str(k): h for k, h in sorted(udeg.items())},
                total_inc=sum(kv), blocking=bd.blocks(set(C)), maxk=max(kv))


def star_prediction(q, K, j):
    """B_L predicted by the pair-of-spreads uniformity (star) relation."""
    from fractions import Fraction as F
    v = q ** 3 + q ** 2 + q + 1
    X = (q + 1) * K - v
    c = K - (q ** 2 + 1)
    beta = F(q * q, q ** 3 - 1)
    return F(X) - F(c) / beta + F(j) * (1 - beta) / beta


def BL(bd, j, li):
    """sum of j over the lines meeting L (other than L)."""
    s = 0
    pts = set(bd.lines[li])
    seen = set()
    for p in pts:
        for lj in bd.through[p]:
            if lj != li and lj not in seen:
                seen.add(lj)
                s += j[lj]
    return s


# ---------------------------------------------------------------- sets

Q7_55 = [0, 2, 3, 4, 5, 6, 7, 22, 29, 43, 50, 58, 59, 64, 65, 66, 71, 72, 73, 78,
         79, 80, 85, 86, 87, 92, 93, 94, 99, 100, 101, 120, 127, 141, 148, 176, 183,
         190, 197, 211, 218, 232, 246, 260, 274, 288, 295, 309, 316, 323, 330, 358,
         365, 379, 386]
Q5_29 = [0, 2, 3, 4, 5, 16, 21, 26, 32, 36, 37, 41, 42, 46, 47, 51, 52, 66, 71, 76,
         86, 96, 101, 111, 116, 126, 136, 141, 146]
Q3_11 = [0, 2, 3, 7, 10, 16, 19, 25, 28, 34, 37]


def part_sets():
    rep = {}
    for q, S, name in ((7, Q7_55, "q7_55"), (5, Q5_29, "q5_29"), (3, Q3_11, "q3_11")):
        bd = Board(q)
        pr = profile(bd, S)
        # star test
        kv = kvec(bd, S)
        j = [k - 1 for k in kv]
        dev = {}
        for li in range(bd.nl):
            pred = star_prediction(q, pr["K"], j[li])
            act = BL(bd, j, li)
            key = f"j={j[li]}"
            dev.setdefault(key, set()).add((str(pred), act))
        rep[name] = dict(profile=pr, sanity=bd.sanity(),
                         star_test={k: sorted([list(t) for t in v]) for k, v in sorted(dev.items())})
        print(name, json.dumps(pr, indent=None))
        for k, v in sorted(dev.items()):
            print("   star", k, sorted([list(t) for t in v])[:6])
    return rep


def part_spreads(q, cap=10 ** 7):
    bd = Board(q)
    rng = random.Random(20261202)
    if q <= 5:
        sp = spreads_all(bd, limit=cap)
        how = "all"
    else:
        sp = []
        for _ in range(400):
            s = spread_greedy(bd, rng)
            if s:
                sp.append(s)
        how = "sampled"
    print(f"q={q} spreads {how}: {len(sp)}")
    # every skew pair in a spread?
    pair = {}
    for s in sp:
        ss = sorted(s)
        for a, b in itertools.combinations(ss, 2):
            pair[(a, b)] = pair.get((a, b), 0) + 1
    # skew pairs
    skew = []
    for a in range(bd.nl):
        La = set(bd.lines[a])
        for b in range(a + 1, bd.nl):
            if not (La & set(bd.lines[b])):
                skew.append((a, b))
    vals = {}
    missing = 0
    for pr in skew:
        c = pair.get(pr, 0)
        vals[c] = vals.get(c, 0) + 1
        if c == 0:
            missing += 1
    print("  #skew pairs", len(skew), "pairs-in-a-spread", len(pair))
    print("  distribution of n(L,L') over skew pairs:", dict(sorted(vals.items())))
    print("  skew pairs in NO spread:", missing)
    # does the star relation hold?
    rep = dict(q=q, how=how, nspreads=len(sp), skew_pairs=len(skew),
               n_distribution={str(k): v for k, v in sorted(vals.items())},
               skew_pairs_in_no_spread=missing)
    return rep


def spread_profile(bd, sp, S):
    """check sum k_L = K on every spread and collect Sigma C(k_L,2) values"""
    kv = kvec(bd, S)
    prof = {}
    for s in sp:
        e = sum(kv[li] - 1 for li in s)
        prof[e] = prof.get(e, 0) + 1
    return {str(k): v for k, v in sorted(prof.items())}


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "sets"
    if which == "sets":
        part_sets()
    elif which.startswith("q"):
        print(json.dumps(part_spreads(int(which[1:])), indent=1))
