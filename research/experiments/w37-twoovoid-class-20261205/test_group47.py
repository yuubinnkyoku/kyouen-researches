"""Validation of the permutation-group code on groups whose order is known
independently (and against brute force where the group is small).

Run:  python test_group47.py
"""
import itertools
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import group47 as G
from geom37 import Design37

OUT = os.path.join(HERE, "output", "test_group47.json")


def mk(perm_list):
    return [tuple(p) for p in perm_list]


def test_symmetric():
    out = []
    n = 5
    gens = mk([[*range(1, n), 0], [1, 0] + list(range(2, n))])   # 5-cycle, transposition
    bs = G.BSGS(n)
    for g in gens:
        bs.add_generator(g)
    ok, bad = bs.verify()
    out.append({"group": "S5 on 5 points", "order": bs.order(), "expected": 120,
                "verified": ok, "levels": [len(o) for o in bs.orbits]})
    assert bs.order() == 120 and ok

    n = 8
    gens = mk([[*range(1, n), 0], [1, 0] + list(range(2, n))])
    bs = G.BSGS(n)
    for g in gens:
        bs.add_generator(g)
    ok, bad = bs.verify()
    out.append({"group": "S8 on 8 points", "order": bs.order(), "expected": 40320,
                "verified": ok, "levels": [len(o) for o in bs.orbits]})
    assert bs.order() == 40320 and ok

    # AGL(1,7) on 7 points, order 42
    n = 7
    add = [(x + 1) % 7 for x in range(n)]
    mul = [(3 * x) % 7 for x in range(n)]   # 3 generates F_7^*
    bs = G.BSGS(n)
    for g in (add, mul):
        bs.add_generator(g)
    ok, _ = bs.verify()
    out.append({"group": "AGL(1,7) on 7 points", "order": bs.order(), "expected": 42,
                "verified": ok, "levels": [len(o) for o in bs.orbits]})
    assert bs.order() == 42 and ok
    return out


def test_bruteforce_agreement():
    """Random small permutation groups: BSGS order vs. explicit closure."""
    rng = random.Random(12345)
    out = []
    for trial in range(25):
        n = rng.choice([5, 6, 7])
        gens = []
        for _ in range(rng.choice([2, 3])):
            p = list(range(n))
            rng.shuffle(p)
            while p == list(range(n)):
                rng.shuffle(p)
            gens.append(tuple(p))
        # explicit closure
        elts = {tuple(range(n))}
        frontier = [tuple(range(n))]
        while frontier:
            new = []
            for x in frontier:
                for g in gens:
                    y = G.comp(x, g)
                    if y not in elts:
                        elts.add(y)
                        new.append(y)
            frontier = new
        bs = G.BSGS(n)
        for g in gens:
            bs.add_generator(g)
        ok, _ = bs.verify()
        assert bs.order() == len(elts), (n, gens, bs.order(), len(elts))
        assert ok
        # set stabilizer of a random subset, compared with brute force
        m = rng.randrange(1, n)
        S = frozenset(rng.sample(range(n), m))
        cnt = len(G.stabilizer_elements(bs, S))
        brute = sum(1 for e in elts if frozenset(e[x] for x in S) == S)
        assert cnt == brute, (n, S, cnt, brute)
        # conjugacy test: is S^e for some e in the group?
        e = rng.choice(sorted(elts))
        T = frozenset(e[x] for x in S)
        w, nodes = G.find_element_mapping(bs, S, T)
        assert w is not None, (n, S, T)
        assert frozenset(w[x] for x in S) == T
        out.append({"n": n, "generators": [list(g) for g in gens], "order": bs.order(),
                    "subset": sorted(S), "stabilizer": cnt, "brute_stabilizer": brute,
                    "found_witness": True})
    return out


def test_w37():
    """Sp(4,7) on the 400 points of W(3,7)."""
    D = Design37()
    pts = D.points
    e1, f1, e2, f2 = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
    vecs = [e1, f1, e2, f2, (1, 0, 1, 0), (0, 1, 0, 1), (1, 0, 0, 1), (0, 1, 1, 0)]
    mats = [G.transvection(v) for v in vecs]
    mats.append(G.diag_sympl(2, 3))
    mats.append(G.diag_sympl(3, 2))
    mats.append(G.swap_blocks())
    for M in mats:
        assert G.is_symplectic(M), M
    perms = [G.matrix_perm(M, pts) for M in mats]
    # every permutation must preserve the line set
    lineset = {frozenset(L) for L in D.lines}
    for p in perms:
        for L in D.lines:
            assert frozenset(p[x] for x in L) in lineset
    bs = G.BSGS(len(pts))
    for p in perms:
        bs.add_generator(p)
    ok, bad = bs.verify()
    expected = 7**4 * (7**2 - 1) * (7**4 - 1)
    res = {
        "group": "Sp(4,7) on 400 points of W(3,7)",
        "generators": len(perms),
        "order": bs.order(),
        "expected_order_formula": expected,
        "order_matches": bs.order() == expected,
        "verified_complete": ok,
        "base": bs.base,
        "level_orbit_sizes": [len(o) for o in bs.orbits],
    }
    assert ok and bs.order() == expected, res
    # point transitivity and line transitivity
    orb_pt = G.orbit_of_points(0, perms, 400)
    res["point_orbit_size"] = len(orb_pt)
    line_perms = []
    for p in perms:
        # induced action on lines
        lp = [0] * len(D.lines)
        for li, L in enumerate(D.lines):
            key = frozenset(p[x] for x in L)
            lp[li] = lineset_index[key]
        line_perms.append(tuple(lp))
    orb_line = G.orbit_of_points(0, line_perms, 400)
    res["line_orbit_size"] = len(orb_line)
    assert len(orb_pt) == 400 and len(orb_line) == 400
    return res, bs, perms


lineset_index = {}


def main():
    D = Design37()
    for i, L in enumerate(D.lines):
        lineset_index[frozenset(L)] = i
    out = {}
    out["symmetric"] = test_symmetric()
    out["bruteforce_checks"] = test_bruteforce_agreement()
    w37res, bs, perms = test_w37()
    out["w37"] = w37res
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "bruteforce_checks"}, indent=1))
    print("bruteforce_checks:", len(out["bruteforce_checks"]), "all passed")


if __name__ == "__main__":
    main()
