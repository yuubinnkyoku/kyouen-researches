"""Independently confirm that four pairwise disjoint 2-ovoids of W(3,7) cover
all 400 points (a fact quoted in the brief and used elsewhere in the repo).

Method: take one cyclic subgroup of Sp(4,7) (a random element, order 25 in the
run that is recorded), split the 400 points into its 16 orbits of size 25, find
every union of 4 orbits that is a 2-ovoid (exact check on all 400 lines), then
solve the tiny exact-cover problem of choosing 4 such unions that are disjoint
and cover everything.
"""

import itertools
import json
import random
import sys

import geom_from_scratch as G
import symmetry_hunt as SH


def main():
    pts, lines, idx, spread, block_of, nblocks = SH.setup()
    rng = random.Random(20261204)
    M = SH.random_symplectic(rng)
    perm = SH.induced_permutation(M, pts, idx)
    orbs = SH.orbits_of(perm)
    print("element order %s, %d orbits of sizes %s"
          % (SH.order_of(perm), len(orbs), sorted(set(len(o) for o in orbs))))

    good = []
    for comb in itertools.combinations(range(len(orbs)), 4):
        sel = sorted(p for i in comb for p in orbs[i])
        val = G.validate_ovoid(sel, lines, 2, SH.Q)
        if val["is_m_ovoid"]:
            good.append(comb)
    print("unions of 4 orbits that are 2-ovoids: %d of C(%d,4)=%d"
          % (len(good), len(orbs), len(list(itertools.combinations(range(len(orbs)), 4)))))

    cover = []
    used = set()

    def rec(start):
        if len(cover) == 4:
            return len(used) == 400
        for t in range(start, len(good)):
            comb = good[t]
            s = set(p for i in comb for p in orbs[i])
            if s & used:
                continue
            cover.append(comb)
            used.update(s)
            if rec(t + 1):
                return True
            used.difference_update(s)
            cover.pop()
        return False

    ok = rec(0)
    print("four disjoint 2-ovoids covering all 400 points:", ok)
    if ok:
        classes = [sorted(p for i in comb for p in orbs[i]) for comb in cover]
        allp = [p for c in classes for p in c]
        assert len(set(allp)) == 400 == len(allp)
        for c in classes:
            v = G.validate_ovoid(c, lines, 2, SH.Q)
            assert v["is_m_ovoid"], "not a 2-ovoid"
        print("all four classes verified: size 2*(7^2+1)=100, every line has "
              "exactly 2 points of each class, union = 400 points")
        with open("runs/four_2ovoid_partition_verified.json", "w",
                  encoding="utf-8") as f:
            json.dump(classes, f)
    with open("runs/four_partition_check.json", "w", encoding="utf-8") as f:
        json.dump({"element_order": SH.order_of(perm),
                   "n_orbits": len(orbs),
                   "num_2ovoid_orbit_unions": len(good),
                   "partition_found": ok}, f, indent=1)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
