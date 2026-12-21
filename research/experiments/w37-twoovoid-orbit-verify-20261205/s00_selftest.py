"""Self-test of permgroup.py: known orders + brute-force agreement on small groups.

Run:  python s00_selftest.py
Writes output/s00_selftest.json
"""
import itertools
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import permgroup as P

OUT = os.path.join(HERE, "output", "s00_selftest.json")


def closure(gens, n):
    elts = {P.identity(n)}
    frontier = [P.identity(n)]
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = P.compose(x, g)
                if y not in elts:
                    elts.add(y)
                    new.append(y)
        frontier = new
    return elts


def check(cond, msg, out, key):
    out[key] = bool(cond)
    if not cond:
        raise AssertionError(msg)


def main():
    out = {}
    rng = random.Random(4242)

    # ---- 1. groups of known order --------------------------------------
    known = []
    n = 5
    gens = [tuple(list(range(1, n)) + [0]), tuple([1, 0] + list(range(2, n)))]
    ch = P.Chain(n).build(gens, rng)
    known.append({"group": "S5", "order": ch.order(), "expected": 120,
                  "verified": ch.verify()[0], "levels": ch.level_sizes()})

    n = 8
    gens = [tuple(list(range(1, n)) + [0]), tuple([1, 0] + list(range(2, n)))]
    ch = P.Chain(n).build(gens, rng)
    known.append({"group": "S8", "order": ch.order(), "expected": 40320,
                  "verified": ch.verify()[0], "levels": ch.level_sizes()})

    n = 7
    gens = [tuple((x + 1) % 7 for x in range(7)), tuple((3 * x) % 7 for x in range(7))]
    ch = P.Chain(n).build(gens, rng)
    known.append({"group": "AGL(1,7)", "order": ch.order(), "expected": 42,
                  "verified": ch.verify()[0], "levels": ch.level_sizes()})

    # GL(3,2) = PSL(2,7) on the 7 points of PG(2,2), order 168
    pts = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]
    idx = {p: i for i, p in enumerate(pts)}

    def mat_perm3(M):
        out = []
        for p in pts:
            v = tuple(sum(M[r][c] * p[c] for c in range(3)) % 2 for r in range(3))
            out.append(idx[v])
        return tuple(out)

    gens = [mat_perm3([[0, 1, 0], [1, 0, 0], [0, 0, 1]]),
            mat_perm3([[1, 1, 0], [0, 1, 0], [0, 0, 1]]),
            mat_perm3([[1, 0, 0], [0, 0, 1], [0, 1, 0]])]
    ch = P.Chain(7).build(gens, rng)
    known.append({"group": "GL(3,2) on 7 points", "order": ch.order(), "expected": 168,
                  "verified": ch.verify()[0], "levels": ch.level_sizes()})

    for r in known:
        check(r["order"] == r["expected"] and r["verified"], "known order " + r["group"], out, "order_" + r["group"])
    out["known_groups"] = known

    # ---- 2. random small groups vs brute force --------------------------
    trials = []
    for trial in range(40):
        n = rng.choice([5, 6, 7, 9])
        gens = []
        for _ in range(rng.choice([2, 3])):
            p = list(range(n))
            rng.shuffle(p)
            if p != list(range(n)):
                gens.append(tuple(p))
        if not gens:
            continue
        elts = closure(gens, n)
        ch = P.Chain(n).build(gens, rng)
        ok, _ = ch.verify()
        assert ch.order() == len(elts), (n, gens, ch.order(), len(elts))
        assert ch.verify()[0]
        # setwise stabiliser vs brute force, for several random subsets
        for _ in range(3):
            size = rng.randrange(0, n + 1)
            S = tuple(sorted(rng.sample(range(n), size)))
            brute = sum(1 for e in elts if set(map(e.__getitem__, S)) == set(S))
            cnt, nodes = P.stabiliser(ch, S)
            assert cnt == brute, (n, gens, S, cnt, brute)
            # conjugacy witness search vs brute force
            e = rng.choice(sorted(elts))
            T = tuple(sorted(set(map(e.__getitem__, S))))
            w, nodes = P.find_mapping(ch, S, T)
            assert w is not None, (n, S, T)
            assert set(map(w.__getitem__, S)) == set(T)
            # a deliberately non-conjugate pair: two subsets of different size
            if size + 1 <= n:
                T2 = tuple(sorted(rng.sample(range(n), size + 1)))
                w2, _ = P.find_mapping(ch, S, T2)
                brute2 = any(set(map(f.__getitem__, S)) == set(T2) for f in elts)
                assert (w2 is not None) == brute2, (n, S, T2)
        trials.append({"n": n, "order": ch.order(), "closure_order": len(elts), "ok": True})
    out["random_trials"] = len(trials)
    out["random_all_passed"] = True

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out["known_groups"], indent=1))
    print("random small-group trials passed:", len(trials))


if __name__ == "__main__":
    main()
