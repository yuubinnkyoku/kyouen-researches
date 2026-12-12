"""Iterated local search for large safe sets on rhombus boards n=9,10.

Goal: improve lower bounds on K_9, K_10 beyond RSA maxima (16 and 18).
State: placed set S (safe), threat counts cnt[p] = #triples T subset S with
{p} u T a forbidden quad (p blocked iff cnt[p] > 0).  Triple completion
lookup: dict from sorted triple -> list of fourth points, built from the
quadruple list.  Perturbation: remove r random placed points, then greedy
random refill to maximal; keep the best.  Fixed seed; timeboxed per board.
Writes output/ils_record.json with best witnesses (verified safe and
maximal-or-not as recorded; safety asserted via both predicates).
"""

import importlib.util
import itertools
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
SIBLING = os.path.join(HERE, "..", "eisenstein-lattice-20261212", "geom.py")


def _load():
    spec = importlib.util.spec_from_file_location("geom_ils", SIBLING)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["geom_ils"] = mod
    spec.loader.exec_module(mod)
    return mod


G = _load()


class Board:
    def __init__(self, n):
        self.n = n
        self.m = n * n
        self.pts = G.board_points(n, "eisenstein")
        self.quads = G.forbidden_quads(n, "eisenstein")
        self.triple_to_fourth = {}
        for q in self.quads:
            for p in q:
                t = tuple(sorted(x for x in q if x != p))
                self.triple_to_fourth.setdefault(t, []).append(p)

    def add_effects(self, S, s, delta, cnt):
        for a, b in itertools.combinations(S, 2):
            key = tuple(sorted((a, b, s)))
            for p in self.triple_to_fourth.get(key, ()):
                if p != s:
                    cnt[p] += delta

    def greedy_fill(self, S, cnt, rng):
        S = list(S)
        inS = [False] * self.m
        for p in S:
            inS[p] = True
        order = list(range(self.m))
        rng.shuffle(order)
        for p in order:
            if not inS[p] and cnt[p] == 0:
                self.add_effects(S, p, +1, cnt)
                S.append(p)
                inS[p] = True
        return S

    def ils(self, seconds, seed):
        rng = random.Random(seed)
        cnt = [0] * self.m
        S = self.greedy_fill([], cnt, rng)
        best = list(S)
        t0 = time.time()
        iters = 0
        while time.time() - t0 < seconds:
            iters += 1
            # perturb: copy best, remove r random points (undo threats)
            S2 = list(best)
            # rebuild counts for S2 from scratch via add_effects sequence
            cnt2 = [0] * self.m
            tmp = []
            for s in S2:
                self.add_effects(tmp, s, +1, cnt2)
                tmp.append(s)
            r = rng.choice([1, 1, 2, 2, 3])
            for s in rng.sample(S2, min(r, len(S2))):
                rest = [x for x in S2 if x != s]
                # remove s: decrement threats from triples involving s and rest pairs
                for a, b in itertools.combinations(rest, 2):
                    key = tuple(sorted((a, b, s)))
                    for p in self.triple_to_fourth.get(key, ()):
                        if p != s:
                            cnt2[p] -= 1
                S2 = rest
            S2 = self.greedy_fill(S2, cnt2, rng)
            if len(S2) > len(best):
                best = list(S2)
                print(f"  n={self.n} iter={iters} new best={len(best)} t={time.time()-t0:.0f}s", flush=True)
        return best, iters

    def verify(self, S):
        sset = set(S)
        for q in itertools.combinations(sorted(S), 4):
            qp = [self.pts[k] for k in q]
            assert not G.primary_forbidden(qp, "eisenstein"), q
            assert not G.independent_forbidden(qp), q
        return True


def main():
    results = {"boards": {}}
    for n, seconds in ((9, 420), (10, 420)):
        bd = Board(n)
        print(f"n={n} quads={len(bd.quads)} ILS {seconds}s ...", flush=True)
        best, iters = bd.ils(seconds, seed=20261212 + n)
        bd.verify(best)
        entry = {
            "n": n,
            "points": bd.m,
            "forbidden": len(bd.quads),
            "best_size": len(best),
            "iters": iters,
            "witness_points": [list(bd.pts[k]) for k in sorted(best)],
            "verified": True,
        }
        results["boards"][f"n{n}"] = entry
        print(f"n={n} best={len(best)} iters={iters} verified", flush=True)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "ils_record.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
