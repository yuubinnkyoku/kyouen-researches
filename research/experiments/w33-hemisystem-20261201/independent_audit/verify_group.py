"""Independent check of the Sp(4,3) action on the 432 hemisystems.

Builds symplectic transvections tau_v(x) = x + B(x,v) v, closes the generated
permutation group on the 40 points by BFS, and computes the orbit and the
stabiliser of a hemisystem found by this audit's own enumeration.

Writes verify_group_output.json next to this file.
"""

import json
import os
from collections import deque

import verify_w33 as V

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}


def transvection(v, points, index, p=3):
    def B(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % p

    perm = []
    for x in points:
        b = B(x, v) % p
        y = tuple((x[k] + b * v[k]) % p for k in range(4))
        perm.append(index[V.norm(y, p)])
    return tuple(perm)


def closure(gens, n):
    idp = tuple(range(n))
    seen = {idp}
    frontier = [idp]
    while frontier:
        nxt = []
        for e in frontier:
            for g in gens:
                ng = tuple(g[e[i]] for i in range(n))
                if ng not in seen:
                    seen.add(ng)
                    nxt.append(ng)
        frontier = nxt
    return seen


def perm_order(p):
    n = len(p)
    seen = [False] * n
    order = 1
    for i in range(n):
        if seen[i]:
            continue
        L = 0
        j = i
        while not seen[j]:
            seen[j] = True
            j = p[j]
            L += 1
        order = order * L // _gcd(order, L)
    return order


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def profile(elements):
    prof = {}
    for e in elements:
        o = perm_order(e)
        prof[o] = prof.get(o, 0) + 1
    return {str(k): v for k, v in sorted(prof.items())}


def conjugacy_class_sizes(group):
    group = list(group)
    unseen = set(group)
    sizes = []
    n = len(group[0])
    while unseen:
        g = next(iter(unseen))
        cls = set()
        for h in group:
            # inverse permutation of h
            hinv = [0] * n
            for i, hi in enumerate(h):
                hinv[hi] = i
            # h o g o h^-1
            c = tuple(h[g[hinv[i]]] for i in range(n))
            cls.add(c)
        sizes.append(len(cls))
        unseen -= cls
    return sorted(sizes)


def main():
    points, lines, orth = V.build_board(3)
    n = len(points)
    index = {pt: i for i, pt in enumerate(points)}
    gens_all = [transvection(v, points, index) for v in points]

    # the four basis transvections generate only a proper subgroup (order 288),
    # so use every transvection: the group they generate is Sp(4,3), whose image
    # on the 40 one-dimensional subspaces is PSp(4,3) (the kernel {+-I} is trivial
    # on 1-spaces).
    basis = points
    gens = [transvection(v, points, index) for v in basis]
    G = closure(gens, n)
    OUT["generated_group_order"] = len(G)
    OUT["generated_group_is_25920"] = len(G) == 25920
    OUT["num_transvections"] = len(gens)

    hemis, _ = V.enum_exact_t(lines, n, 2)
    hemis = [frozenset(H) for H in hemis]
    hset = set(hemis)
    S = min(hemis, key=lambda H: tuple(sorted(H)))
    Sc = frozenset(range(n)) - S

    orbit = {frozenset(e[p] for p in S) for e in G}
    OUT["orbit"] = {
        "orbit_size": len(orbit),
        "orbit_equals_all_432": orbit == hset,
        "stabiliser_order": sum(1 for e in G if frozenset(e[p] for p in S) == S),
        "orbit_stabiliser_product": len(orbit) * sum(
            1 for e in G if frozenset(e[p] for p in S) == S),
    }

    stab = [e for e in G if frozenset(e[p] for p in S) == S]
    OUT["stabiliser"] = {
        "order": len(stab),
        "element_order_profile": profile(stab),
        "conjugacy_class_sizes": conjugacy_class_sizes(stab),
    }
    # transitivity on S and point stabiliser orbits
    p0 = min(S)
    orb = {e[p0] for e in stab}
    point_stab = [e for e in stab if e[p0] == p0]
    orbits = []
    rem = set(S)
    while rem:
        x = min(rem)
        o = frozenset(e[x] for e in point_stab)
        orbits.append(sorted(o))
        rem -= o
    OUT["stabiliser"].update({
        "transitive_on_S": orb == set(S),
        "point_stabiliser_order": len(point_stab),
        "point_stabiliser_orbits": sorted(orbits),
    })

    pair_stab = [e for e in G
                 if frozenset(e[p] for p in S) in (S, Sc)]
    swap = [e for e in pair_stab if frozenset(e[p] for p in S) == Sc]
    OUT["pair_stabiliser"] = {
        "order": len(pair_stab),
        "element_order_profile": profile(pair_stab),
        "num_swapping_S_and_complement": len(swap),
    }
    OUT["arithmetic"] = {
        "432*60": 432 * 60,
        "432*120": 432 * 120,
        "51840/2": 51840 // 2,
        "432*10/90": 432 * 10 // 90,
        "orbit_stabiliser": 432 * 60,
    }
    with open(os.path.join(HERE, "verify_group_output.json"), "w", encoding="utf-8") as f:
        json.dump(OUT, f, indent=1, sort_keys=True)
    print(json.dumps(OUT, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
