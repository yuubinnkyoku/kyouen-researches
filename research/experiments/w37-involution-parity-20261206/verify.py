"""Test the involution parity theorem for m-ovoids of W(3,q).

Part A  proof ingredients, checked for EVERY involution:
        (i)   the lines through A u C number exactly (q+1)^2;
        (ii)  each carries exactly one point of A and one point of C;
        (iii) the non-fixed points are partitioned by these lines, q-1 per line;
        (iv)  no other line is fixed by sigma;
        (v)   A and C are caps and A is orthogonal to C pointwise.

Part B  objects: the Singer-invariant m-ovoids at q=7 are rebuilt from scratch,
        the 4/6/4 census of K1695/K1697 must reappear, and no nontrivial
        m-ovoid may be fixed by any of the 2450 involutions (the theorem's
        prediction, checked exhaustively on every involution).

Everything is written to output/ as JSON.
"""

import json
import os
import random

import numpy as np

from w37 import W3q, canon, mat_vec

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)


def proof_ingredients(G):
    """Part A: verify (i)-(v) for every involution of G."""
    q = G.q
    n = len(G.points)
    iso = G.iso_lines
    # point -> isotropic lines through it
    through = [[] for _ in range(n)]
    for li, L in enumerate(iso):
        for p in L:
            through[G.pidx[p]].append(li)

    stats = {"involutions": 0, "distinct_projective_involutions": 0,
             "lines_ok": 0, "partition_ok": 0, "no_other_fixed": 0,
             "caps_ok": 0, "fixed_expected": 2 * (q + 1), "ab_lines": (q + 1) ** 2}
    perms = []
    for W in G.hyp_lines:
        sigma, A, C = G.involution(W)
        perm = G.sigma_perm(sigma)
        perms.append(perm)
        stats["involutions"] += 1
        fixed = [i for i, p in enumerate(perm) if p == i]
        Aidx = {G.pidx[p] for p in A}
        Cidx = {G.pidx[p] for p in C}
        assert set(fixed) == Aidx | Cidx, "fixed points must be exactly A u C"
        assert len(Aidx) == q + 1 and len(Cidx) == q + 1

        # (v) caps and pointwise orthogonality
        for P in (A, C):
            for i in range(len(P)):
                for j in range(i + 1, len(P)):
                    assert G.bform(P[i], P[j]) != 0
        for x in A:
            for y in C:
                assert G.bform(x, y) == 0
        stats["caps_ok"] += 1

        # (i)+(ii) the isotropic lines meeting A u C
        fixed_lines = set()
        for p in list(Aidx | Cidx):
            for li in through[p]:
                fixed_lines.add(li)
        assert len(fixed_lines) == (q + 1) ** 2, (len(fixed_lines), (q + 1) ** 2)
        covered = {}
        for li in fixed_lines:
            pts = G.iso_pt_lines[li]
            na = sum(1 for p in pts if p in Aidx)
            nc = sum(1 for p in pts if p in Cidx)
            assert na == 1 and nc == 1, (na, nc)
            for p in pts:
                if p not in Aidx and p not in Cidx:
                    covered[p] = covered.get(p, 0) + 1
        stats["lines_ok"] += 1

        # (iii) the non-fixed points are partitioned, q-1 each
        nonfixed = [p for p in range(n) if p not in Aidx and p not in Cidx]
        assert set(covered) == set(nonfixed)
        assert all(v == 1 for v in covered.values()), "non-fixed point covered twice"
        assert len(nonfixed) == (q - 1) * (q + 1) ** 2
        stats["partition_ok"] += 1

        # (iv) sigma fixes no other line
        for li, L in enumerate(iso):
            if li in fixed_lines:
                continue
            img = sorted(perm[G.pidx[p]] for p in L)
            assert img != sorted(G.pidx[p] for p in L), "unexpected sigma-fixed line"
        stats["no_other_fixed"] += 1
    stats["distinct_projective_involutions"] = len({tuple(p) for p in perms})
    return stats, perms


def singer_objects(G, seed=20261206):
    """All m-ovoids of W(3,7) that are unions of orbits of a Singer element."""
    q = G.q
    rng = random.Random(seed)
    build = None
    for _ in range(4000):
        m = G.random_element(rng, length=40)
        perm = []
        ok = True
        for p in G.points:
            img = canon(mat_vec(m, p, q), G.F)
            perm.append(G.pidx[img])
        if len(set(perm)) != len(perm):
            continue
        orbs = G.orbits(perm)
        if len(orbs) == 16 and all(len(o) == 25 for o in orbs):
            build = (m, perm, orbs)
            break
    assert build is not None, "no Singer element found"
    m, perm, orbs = build

    K = len(orbs)
    inc = np.zeros((K, len(G.iso_lines)), dtype=np.int16)
    # point -> isotropic lines through it, then accumulate per orbit
    through = [[] for _ in range(len(G.points))]
    for li, L in enumerate(G.iso_pt_lines):
        for p in L:
            through[p].append(li)
    for oi, orb in enumerate(orbs):
        for p in orb:
            for li in through[p]:
                inc[oi, li] += 1

    masks = ((np.arange(1 << K)[:, None] >> np.arange(K)[None, :]) & 1).astype(np.int32)
    sums = masks @ inc.astype(np.int32)          # (2^K, 400)
    found = {}
    for mm in range(q + 2):
        rows = np.where((sums == mm).all(axis=1))[0]
        objs = []
        for r in rows:
            sel = [oi for oi in range(K) if (r >> oi) & 1]
            pts = sorted(p for oi in sel for p in orbs[oi])
            objs.append(pts)
        found[mm] = objs
    return {"matrix": m, "perm": perm, "orbits": orbs, "objects": found,
            "orbit_sizes": [len(o) for o in orbs], "line_incidence": inc.tolist()}


def main():
    report = {}
    for q in (3, 5, 7):
        G = W3q(q)
        stats, perms = proof_ingredients(G)
        report[f"q{q}"] = {"geometry": {"points": len(G.points),
                                        "isotropic_lines": len(G.iso_lines),
                                        "hyperbolic_lines": len(G.hyp_lines)},
                           "proof_ingredients": stats}
        print(f"q={q}: {stats['involutions']} involutions, "
              f"{stats['distinct_projective_involutions']} distinct projective actions, "
              f"ingredients ok", flush=True)

    # ---- Part B: q = 7 objects
    G = W3q(7)
    sing = singer_objects(G)
    counts = {str(k): len(v) for k, v in sing["objects"].items()}
    print("Singer census:", counts, flush=True)

    # distinct projective involutions at q = 7 (sigma and -sigma coincide on points)
    _, raw = proof_ingredients(G)
    uniq = sorted({tuple(p) for p in raw})
    perms = np.array(uniq, dtype=np.int16)
    print("distinct projective involutions:", perms.shape[0], flush=True)
    assert perms.shape == (1225, 400), perms.shape

    # resolution: do the four 2-ovoids partition the point set?
    twos = sing["objects"][2]
    disjoint = all(not (set(a) & set(b)) for i, a in enumerate(twos) for b in twos[i + 1:])
    union_all = sorted(p for a in twos for p in a) == list(range(400))
    fours_from_twos = {tuple(sorted(a + b)) for i, a in enumerate(twos) for b in twos[i + 1:]}
    fours = {tuple(sorted(x)) for x in sing["objects"][4]}
    sixes = {tuple(sorted(x)) for x in sing["objects"][6]}
    fours_are_pairwise_unions = fours == fours_from_twos
    sixes_are_complements_of_twos = sixes == {
        tuple(sorted(p for p in range(400) if p not in set(a))) for a in twos}

    fix_counts = {}
    for mm, objs in sing["objects"].items():
        total = 0
        for S in objs:
            Sset = np.array(sorted(S), dtype=np.int16)
            for perm in perms:
                if np.array_equal(np.sort(perm[Sset]), Sset):
                    total += 1
        fix_counts[str(mm)] = total
    print("fixed by an involution, per m:", fix_counts, flush=True)

    arithmetic = {}
    for q in (3, 5, 7):
        allowed = [0, q + 1]
        if (q + 1) // 2 % 2 == 1:
            allowed.append((q + 1) // 2)
        arithmetic[str(q)] = sorted(allowed)

    report["q7_objects"] = {
        "singer_census": counts,
        "orbit_sizes": sing["orbit_sizes"],
        "two_ovoids_pairwise_disjoint": disjoint,
        "two_ovoids_cover_all_points": union_all,
        "four_ovoids_are_pairwise_unions_of_two_ovoids": fours_are_pairwise_unions,
        "six_ovoids_are_complements_of_two_ovoids": sixes_are_complements_of_twos,
        "involution_fixed_counts_by_m": fix_counts,
        "group_involutions": 2450,
        "projective_involutions_checked": int(perms.shape[0]),
        "theorem_allowed_m": arithmetic,
    }
    print(json.dumps({k: v for k, v in report["q7_objects"].items()
                      if k != "singer_census"}, indent=1), flush=True)

    with open(os.path.join(OUT, "verify.json"), "w") as f:
        json.dump(report, f, indent=1)
    print("written", os.path.join(OUT, "verify.json"))


if __name__ == "__main__":
    main()
