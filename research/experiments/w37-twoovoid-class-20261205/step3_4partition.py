"""Step 3: construct a 4-partition of W(3,7) into pairwise disjoint 2-ovoids,
from scratch, and locate it relative to the stored 2-ovoid's orbit.

Method (independent of every other lane):
  * pick an element A of order 25 in PSp(4,7) (random search),
  * its orbits on the 400 points are 16 blocks of 25 points,
  * every A-invariant 100-point set is a union of 4 blocks: C(16,4) = 1820 of them,
  * test all 1820 exhaustively against the 400 isotropic lines.
"""
import itertools
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import group47 as G
import sp47
from geom37 import Design37

OUT = os.path.join(HERE, "output", "step3_4partition.json")


def order_of(p, limit=10**6):
    n = len(p)
    cur = tuple(range(n))
    for k in range(1, limit):
        cur = G.comp(cur, p)
        if all(i == x for i, x in enumerate(cur)):
            return k
    return None


def find_element_of_order(perms, want, rng, tries=200000):
    for t in range(tries):
        g = tuple(range(400))
        for _ in range(rng.randrange(2, 10)):
            g = G.comp(g, perms[rng.randrange(len(perms))])
        if order_of(g) == want:
            return g, t + 1
    return None, tries


def main():
    t0 = time.time()
    D, bs, perms = sp47.build()
    lines = D.lines
    rng = random.Random(20261205)

    result = {"group_order": bs.order(),
              "sp_order": sp47.SP_ORDER,
              "note": "PSp(4,7) acts on the 400 points; -I is trivial on points"}

    # ---- 1. an element of order 25 --------------------------------------
    A, tries = find_element_of_order(perms, 25, rng)
    assert A is not None, "no element of order 25 found"
    result["element_order_25"] = {"random_products_needed": tries,
                                  "permutation": list(A)}

    # ---- 2. its orbits ---------------------------------------------------
    blocks = []
    seen = set()
    for x in range(400):
        if x in seen:
            continue
        orb = {x}
        y = A[x]
        while y != x:
            orb.add(y)
            y = A[y]
        seen |= orb
        blocks.append(sorted(orb))
    assert len(blocks) == 16 and all(len(b) == 25 for b in blocks), [len(b) for b in blocks]
    result["blocks"] = {"count": len(blocks), "sizes": sorted({len(b) for b in blocks})}

    # ---- 3. exhaustive search over unions of 4 blocks --------------------
    block_masks = [sum(1 << p for p in b) for b in blocks]
    line_masks = [sum(1 << p for p in L) for L in lines]

    def ok2_mask(m):
        for lm in line_masks:
            if bin(lm & m).count("1") != 2:
                return False
        return True

    found = []
    for combo in itertools.combinations(range(16), 4):
        m = block_masks[combo[0]] | block_masks[combo[1]] | block_masks[combo[2]] | block_masks[combo[3]]
        if ok2_mask(m):
            found.append(combo)
    result["unions_of_4_blocks"] = {"tested": 1820, "two_ovoids_found": len(found),
                                    "combinations": [list(c) for c in found]}
    assert len(found) == 4, len(found)

    parts = []
    for combo in found:
        S = set()
        for b in combo:
            S.update(blocks[b])
        assert len(S) == 100 and D.line_histogram(S) == {2: 400}, "not a 2-ovoid"
        parts.append(frozenset(S))

    # pairwise disjoint and covering
    for i in range(4):
        for j in range(i + 1, 4):
            assert not (parts[i] & parts[j]), (i, j)
    assert len(set().union(*parts)) == 400
    result["partition"] = {
        "parts_sizes": [len(P) for P in parts],
        "pairwise_disjoint": True,
        "union_is_all_400": True,
        "each_part_is_2ovoid": True,
        "parts": [sorted(P) for P in parts],
    }

    # ---- 4. orbit data for the parts ------------------------------------
    infos = []
    for P in parts:
        inf = sp47.orbit_info(bs, P)
        infos.append(inf)
    result["part_orbit_info"] = infos

    # are the four parts all conjugate?
    conj = []
    for i in range(4):
        row = []
        for j in range(4):
            if i == j:
                row.append(True)
                continue
            same, w, nodes = sp47.same_orbit(bs, parts[i], parts[j])
            row.append(same)
        conj.append(row)
    result["parts_mutually_conjugate"] = conj

    # ---- 5. relation to the stored 2-ovoid ------------------------------
    with open(os.path.join(HERE, "output", "step1_control.json")) as f:
        stored = frozenset(json.load(f)["stored_2ovoid"]["point_list"])
    stored_info = sp47.orbit_info(bs, stored)
    result["stored_2ovoid_orbit_info"] = stored_info
    rel = []
    for i, P in enumerate(parts):
        same, w, nodes = sp47.same_orbit(bs, stored, P)
        # random element: does some group element map stored -> part?
        rel.append({"part": i, "same_orbit_as_stored": same, "nodes": nodes,
                    "size_of_intersection_with_stored": len(stored & P)})
    result["relation_to_stored"] = rel
    result["orbit_sizes"] = {"stored_orbit": stored_info["orbit_size"],
                             "part_orbit": infos[0]["orbit_size"],
                             "equal": stored_info["orbit_size"] == infos[0]["orbit_size"]}
    result["wall_seconds"] = round(time.time() - t0, 1)

    with open(OUT, "w") as f:
        json.dump(result, f, indent=1)
    print(json.dumps({k: v for k, v in result.items()
                      if k not in ("partition", "blocks")}, indent=1))
    print("partition parts (first 12 points of each):",
          [sorted(P)[:12] for P in parts])


if __name__ == "__main__":
    main()
