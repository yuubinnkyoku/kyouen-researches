#!/usr/bin/env python3
"""C_4-invariant 4-ovoids of W(3,7) -- lean version.

Structural facts (verified combinatorially below):
 (L) For a spread line L0 and p not on L0, exactly one point of L0 is collinear
     with p.  Hence for each spread line M the map a -> m_M(a) (unique point of
     M collinear with a) is a bijection L0 -> M, and any collineation fixing
     each spread line setwise is determined by sigma = g|L0 via
         g(m_M(a)) = m_M(sigma(a)).
 (C4) |S cap L| = 4 for all lines and S C_4-invariant => on every spread line
     (= C_4-orbit pair of size 4) S takes exactly one half => m = 4 exactly.
     A C_2-invariant ovoid only needs m even, so m = 2,4,6 all survive:
     C_2 does not force m = 4.
"""
import json
import os
import sys
from itertools import permutations

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
BOARD = os.path.join(REPO, "research", "experiments",
                     "tau-q7-and-w35-census-20261202", "w37_board.txt")
SPREAD = os.path.join(REPO, "research", "experiments", "w37-k53-20261202",
                      "independent_dfs", "spread_w37.txt")

out = []
def say(s=""):
    print(s, flush=True)
    out.append(s)


def load_board():
    with open(BOARD) as f:
        toks = [ln.split() for ln in f if ln.strip()]
    assert toks[0] == ["400", "400"]
    return [tuple(int(x) for x in t) for t in toks[1:]]


def load_spread():
    idx = []
    with open(SPREAD) as f:
        for ln in f:
            ln = ln.strip()
            if ln and not ln.startswith("#"):
                idx += [int(x) for x in ln.replace(",", " ").split()]
    return idx


def main():
    lines = load_board()
    spread = load_spread()
    L0 = lines[spread[0]]
    say("[spread] 50 disjoint lines covering 400 points; L0 = %s" % (L0,))

    adj = {p: set() for p in range(400)}
    for L in lines:
        for p in L:
            adj[p] |= set(L)
        for p in L:
            adj[p].discard(p)
    say("[graph] collinearity degrees %s (8 lines x 7 points)"
        % sorted(set(map(len, adj.values()))))

    L0s = set(L0)
    bad = [p for p in range(400) if p not in L0s and len(adj[p] & L0s) != 1]
    say("[lemma L] points off L0 with |N(p) cap L0| != 1: %d (must be 0)" % len(bad))
    assert not bad

    Mk = [lines[t] for t in spread]
    # rank maps: for each spread line, point -> rank in L0, and rank -> point
    to_rank = {}     # point -> rank r (position in L0)
    for r, a in enumerate(L0):
        to_rank[a] = r
    bi = []          # bi[k][r] = point of Mk that is collinear with L0[r]
    for M in Mk:
        if tuple(M) == tuple(L0):
            bi.append(list(L0))
            continue
        row = [None] * 8
        for a in L0:
            cand = [x for x in M if x in adj[a]]
            assert len(cand) == 1
            row[to_rank[a]] = cand[0]
        assert sorted(row) == sorted(M)
        bi.append(row)
    say("[lemma L] all 50 bijections L0 -> M computed (bijective)")

    line_sets = set(frozenset(L) for L in lines)
    probe = [frozenset(L) for L in lines]

    def build_g(sig):            # sig: tuple of ranks, permutation of 0..7
        g = [0] * 400
        for k in range(50):
            row = bi[k]
            for r in range(8):
                g[row[r]] = row[sig[r]]
        return g

    def is_coll(g, nlines=20):
        for L in probe[:nlines]:
            if frozenset(g[p] for p in L) not in line_sets:
                return False
        for L in probe:
            if frozenset(g[p] for p in L) not in line_sets:
                return False
        return True

    def cycles(g):
        seen, lens = set(), []
        fix = 0
        for p in range(400):
            if p in seen:
                continue
            n, x = 0, p
            while x not in seen:
                seen.add(x)
                x = g[x]
                n += 1
            lens.append(n)
        return sorted(lens)

    say()
    say("[search] all sigma in Sym(L0), 40320 candidates, 8-cycles first")
    good8 = []
    good4 = []
    cnt = 0
    for sig in permutations(range(8)):
        cnt += 1
        g = build_g(sig)
        if not is_coll(g):
            continue
        cyc = cycles(g)
        if cyc == [8] * 50:
            good8.append((sig, g))
        else:
            good4.append((sig, g, cyc))
    say("[search] candidates tested: %d" % cnt)
    say("[search] collineations with sigma an 8-cycle (g = 50 8-cycles): %d" % len(good8))
    say("[search] other spread-preserving collineations found: %d" % len(good4))
    for sig, g, cyc in good4:
        fixed = [p for p in range(400) if g[p] == p]
        # points fixed per spread line
        per = sorted(set(len(set(fixed) & set(lines[t])) for t in spread))
        say("         sigma=%s  g cycle type: %d x1, %d x2, %d x4, %d x8 ; "
            "fixed points %d (per spread line: %s)"
            % (sig, cyc.count(1), cyc.count(2), cyc.count(4), cyc.count(8),
               len(fixed), per))

    results = {"order8": len(good8), "other": len(good4)}

    if good8:
        sig, g = good8[0]
        say("[order8] sigma = %s (rank permutation of L0)" % (sig,))
        say("[order8] g is a permutation: %s ; cycle type %s"
            % (sorted(g) == list(range(400)), "[8]*50"))
        # g^2 has order 4
        h = [g[g[p]] for p in range(400)]
        say("[C4] h = g^2 : cycle type %s" % (cycles(h),))
        results["g_point_image"] = g
        results["h_point_image"] = h
        count_c4(results, h, lines, spread, say)
    else:
        say("[C4] no order-8 spread-preserving collineation found among sigma in Sym(L0)")

    say()
    write_json(results)
    with open(os.path.join(HERE, "c4_invariant.txt"), "w") as f:
        f.write("\n".join(out) + "\n")


def count_c4(results, h, lines, spread, say):
    """Enumerate C_4-invariant 4-ovoids for the order-4 element h."""
    # orbits of h on the 400 points: 100 orbits of size 4
    orb = {}
    oid = 0
    for p in range(400):
        if p in orb:
            continue
        x, members = p, []
        while x not in orb:
            orb[x] = oid
            members.append(x)
            x = h[x]
        oid += 1
    say("[C4] number of h-orbits: %d (each of size 4)" % oid)
    assert oid == 100

    # per spread line: exactly two h-orbits, i.e. 2 halves
    halves = []
    for t in spread:
        L = lines[t]
        ids = sorted(set(orb[p] for p in L))
        assert len(ids) == 2, (t, ids)
        halves.append(ids)
    say("[C4] every spread line = exactly 2 h-orbits of size 4")

    # variables: one bit per spread line (which half is in S)
    # constraints: each non-spread line L (8 points, one per spread line)
    #              sum of matching literals == 4
    line_of_point = {}
    for k, t in enumerate(spread):
        for p in lines[t]:
            line_of_point[p] = k
    cons = []
    for L in lines:
        if len(set(orb[p] for p in L)) == 2:      # a spread line
            continue
        lits = []
        for p in L:
            k = line_of_point[p]
            which = halves[k].index(orb[p])
            lits.append((k, which))
        cons.append(lits)
    say("[C4] non-spread lines giving constraints: %d (each: exactly 4 of the 8 chosen halves)"
        % len(cons))

    # backtracking with propagation
    n = 50
    sols = []
    cap = 5000
    assign = [None] * n

    def propagate(i0):
        for lits in cons:
            ones = sum(1 for (k, w) in lits if assign[k] == w)
            undec = sum(1 for (k, w) in lits if assign[k] is None)
            if ones > 4 or ones + undec < 4:
                return False
        return True

    def dfs(i):
        if len(sols) >= cap:
            return
        if i == n:
            sols.append(list(assign))
            return
        for v in (0, 1):
            assign[i] = v
            if propagate(i):
                dfs(i + 1)
        assign[i] = None

    dfs(0)
    say("[C4] C_4-invariant 4-ovoids: %d%s"
        % (len(sols), " (capped)" if len(sols) >= cap else ""))
    results["c4_count"] = len(sols)
    results["c4_capped"] = len(sols) >= cap
    # store the first two as explicit point sets
    sets = []
    for asg in sols[:2]:
        S = []
        for k, t in enumerate(spread):
            want = halves[k][asg[k]]
            S += [p for p in lines[t] if orb[p] == want]
        sets.append(sorted(S))
    results["c4_examples"] = sets
    if sets:
        say("[C4] example |S| = %d" % len(sets[0]))


def write_json(doc):
    with open(os.path.join(HERE, "c4_group.json"), "w") as f:
        json.dump(doc, f, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
