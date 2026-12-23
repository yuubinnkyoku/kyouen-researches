"""Refinement poset of the 24 gcd(d,360)-Frobenius partitions is the divisor lattice of 360 (K3005).

For every divisor e of 360 the tower convention gives a partition P_e of the 36 F2
orbits: two orbits are in the same block iff their class(g^e) targets coincide
(i.e. the W(E6) classes merge under the Frobenius class map of gcd type e;
K3003 showed P depends only on gcd(d,360)).

Claim (checked here for all 24*24 pairs):
    P_d refines P_e   <=>   d | e.
So the 24 Frobenius partition types form a poset isomorphic to the divisor
lattice of 360 = 2^3 * 3^2 * 5:
  - 24 elements, rank = Omega(d) (total number of prime factors), rank sizes
    1,3,5,6,5,3,1;
  - 46 cover relations, all of prime ratio e/d in {2,3,5};
  - d=1 (18 blocks) finest, d=360 (1 block) coarsest.

Writes output/tower_refinement_poset.json.
"""
import json
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def omega(d):
    n, x, p = 0, d, 2
    while x > 1:
        while x % p == 0:
            n += 1
            x //= p
        p += 1
    return n


def main():
    with open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8") as fh:
        fs = json.load(fh)
    pc = {r["short_label"]: r for r in fs["per_class"]}
    with open(os.path.join(OUT, "class_power_map.json"), encoding="utf-8") as fh:
        power = json.load(fh)["power"]
    with open(os.path.join(OUT, "f2_isomorphism_classes.json"), encoding="utf-8") as fh:
        iso = json.load(fh)
    reps = sorted(o["rep"] for o in iso["orbits"])
    cls_f2 = {o["rep"]: o["class"] for o in iso["orbits"]}
    M = {0: {c: "C1" for c in pc}}
    for k in range(1, 7):
        M[k] = power[str(k)]
    M[7] = {c: c for c in pc}
    M[8] = {c: power["2"][power["4"][c]] for c in pc}
    M[9] = {c: power["3"][power["3"][c]] for c in pc}
    M[10] = {c: power["2"][power["5"][c]] for c in pc}
    M[11] = {c: c for c in pc}

    def mapd(d):
        return {c: M[d % pc[c]["order"]][c] for c in pc}

    def partition(d):
        md = mapd(d)
        g = defaultdict(list)
        for r in reps:
            g[md[cls_f2[r]]].append(r)
        return {k: sorted(v) for k, v in g.items()}

    divs = [d for d in range(1, 361) if 360 % d == 0]
    P = {d: partition(d) for d in divs}
    block_count = {d: len(P[d]) for d in divs}

    def refines(d, e):
        md, me = mapd(d), mapd(e)
        fine = defaultdict(set)
        for r in reps:
            fine[md[cls_f2[r]]].add(me[cls_f2[r]])
        return all(len(v) == 1 for v in fine.values())

    pairs = [(d, e) for d in divs for e in divs]
    mismatches = [(d, e) for d, e in pairs if (e % d == 0) != refines(d, e)]
    refl = all(refines(d, d) for d in divs)
    antisym = all(not (refines(d, e) and refines(e, d)) for d, e in pairs if d != e)
    trans = all((not (refines(d, e) and refines(e, f))) or refines(d, f)
                for d in divs for e in divs for f in divs)

    covers = [(d, e) for d, e in pairs if d != e and refines(d, e)
              and not any(d != f and f != e and refines(d, f) and refines(f, e)
                          for f in divs)]
    bad_cover_ratio = [(d, e) for d, e in covers
                       if e // d not in (2, 3, 5) or e % d != 0]

    # poset rank = length of a longest chain from 1 to d (chain of divisors)
    rank_by_chain = {}
    for d in sorted(divs):
        best = 0
        for e in divs:
            if e < d and d % e == 0:
                best = max(best, rank_by_chain[e] + 1)
        rank_by_chain[d] = best
    rank_ok = all(rank_by_chain[d] == omega(d) for d in divs)
    levels = defaultdict(list)
    for d in divs:
        levels[rank_by_chain[d]].append(d)
    level_sizes = [len(levels[k]) for k in sorted(levels)]

    strict = all(block_count[e] < block_count[d] for d, e in pairs
                 if d != e and e % d == 0)
    # ends
    finest = [d for d in divs if block_count[d] == max(block_count.values())]
    coarsest = [d for d in divs if block_count[d] == min(block_count.values())]

    checks = {
        "refinement_equals_divisibility_all_576_pairs": len(mismatches) == 0,
        "reflexive": refl,
        "antisymmetric": antisym,
        "transitive": trans,
        "46_covers": len(covers) == 46,
        "covers_all_prime_ratio_2_3_5": bad_cover_ratio == [],
        "rank_by_longest_chain_equals_omega": rank_ok,
        "level_sizes_1_3_5_6_5_3_1": level_sizes == [1, 3, 5, 6, 5, 3, 1],
        "strictly_coarser_above": strict,
        "unique_finest_d1_18_blocks": finest == [1] and block_count[1] == 18,
        "unique_coarsest_d360_1_block": coarsest == [360] and block_count[360] == 1,
    }

    out = {
        "n_types": 24,
        "divisors_of_360": divs,
        "block_count_by_d": {str(d): block_count[d] for d in divs},
        "rank_by_d": {str(d): rank_by_chain[d] for d in divs},
        "level_sizes": level_sizes,
        "n_covers": len(covers),
        "covers": [[d, e] for d, e in covers],
        "refinement_matrix": {str(d): [e for e in divs if refines(d, e)]
                              for d in divs},
        "checks": checks,
        "claim": "P_d refines P_e <=> d | e for the 24 gcd(d,360) Frobenius partitions; "
                 "the 24 types form a poset isomorphic to the divisor lattice of 360.",
    }
    with open(os.path.join(OUT, "tower_refinement_poset.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("divisors:", len(divs), "blocks:", block_count)
    print("level sizes:", level_sizes, "| covers:", len(covers))
    print("mismatches refinement vs divisibility:", len(mismatches))
    print("covers bad ratio:", bad_cover_ratio[:5])
    print("checks all true:", all(checks.values()))
    return out


if __name__ == "__main__":
    main()
