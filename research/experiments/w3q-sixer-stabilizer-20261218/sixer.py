"""Sixer and double-six stabilisers in W(E6), and the character identity behind K2530.

Model and group enumeration are reused from the round-131 experiment (e6.py): NS = Z^7 with
form diag(1, -1^6), h = 3H - sum e_i (h.h = 3), 27 line classes, W(E6) of order 51840 acting
faithfully by permutations of the 27 lines.

Everything here is integer arithmetic on those permutations.
"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for path in (R131, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import e6  # noqa: E402


def skew(i, j, meet):
    return meet[i][j] == 0


def sixers(meet=None):
    """All 6-subsets of the 27 lines that are pairwise skew, as sorted tuples."""
    ls = e6.lines()
    if meet is None:
        meet = e6.meet_matrix()
    found = []

    def extend(chosen, start):
        if len(chosen) == 6:
            found.append(tuple(chosen))
            return
        for k in range(start, 27):
            if all(skew(k, c, meet) for c in chosen):
                chosen.append(k)
                extend(chosen, k + 1)
                chosen.pop()

    extend([], 0)
    return found


def double_sixes(sixes=None, meet=None):
    """All unordered pairs {A, B} of disjoint sixers with a_i meeting exactly b_i."""
    if sixes is None:
        sixes = sixers(meet)
    if meet is None:
        meet = e6.meet_matrix()
    index = {s: k for k, s in enumerate(sixes)}
    out = []
    for a in sixes:
        for b in sixes:
            if a >= b:
                continue
            if set(a) & set(b):
                continue
            # Classical convention: a_i meets b_j iff i != j, i.e. each line of A meets
            # exactly 5 lines of B and the one it misses gives a perfect matching.
            missed = {}
            ok = True
            for x in a:
                hits = [y for y in b if meet[x][y] == 1]
                if len(hits) != 5:
                    ok = False
                    break
                missed[x] = [y for y in b if meet[x][y] == 0]
                if len(missed[x]) != 1:
                    ok = False
                    break
            if ok and len(set(missed[x][0] for x in a)) == 6:
                out.append((a, b))
    return out


def image(perm, subset):
    return frozenset(perm[i] for i in subset)


def fixes(perm, subset):
    return image(perm, subset) == frozenset(subset)


def orbit(perm_list, subset):
    """Orbit of a subset under the (explicitly enumerated) group: one pass, O(|G|)."""
    return {frozenset(g[i] for i in subset) for g in perm_list}


def orbit_size(perm_list, subset):
    return len(orbit(perm_list, subset))


def stabiliser(perm_list, subset):
    return [g for g in perm_list if fixes(g, subset)]


def cycle_type(perm):
    seen = set()
    parts = []
    for i in range(len(perm)):
        if i in seen:
            continue
        j = i
        length = 0
        while j not in seen:
            seen.add(j)
            j = perm[j]
            length += 1
        parts.append(length)
    return tuple(sorted(parts, reverse=True))


def element_order(perm):
    from math import gcd
    total = 1
    for x in cycle_type(perm):
        total = total * x // gcd(total, x)
    return total


def conjugate_classes(perms, oracle):
    """(order, cycle type, trace) keyed classes: round 131 verified this equals the真 classes."""
    groups = {}
    for g in perms:
        key = (element_order(g), cycle_type(g), oracle.trace(g))
        groups.setdefault(key, []).append(g)
    return groups
