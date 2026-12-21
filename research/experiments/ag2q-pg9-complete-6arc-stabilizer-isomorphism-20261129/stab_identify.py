"""stab_identify.py - K1431: identify the isomorphism type of the setwise
stabilizer of a complete 6-arc of PG(2,9) (order 60, K1430 addendum) and,
as a bonus, of a complete 6-arc of PG(2,8) (order 24, K1430).

Method (rigorous):
- Re-derive the complete 6-arcs through the standard frame
  F0 = {(1,0,0),(0,1,0),(0,0,1),(1,1,1)}; calibrate against the published
  K1430 out/pg9_single_orbit.json list (q=9) and against frame-incidence
  arithmetic (each frame lies in exactly
  #complete * 15 * 24 / |PGL| complete 6-arcs; 6 for q=9, 45 for q=8).
- For a 6-arc A, enumerate the setwise stabilizer's action on the 6 points:
  for each permutation sigma of S6, the projectivity taking the first four
  points of A (a frame) to their sigma-images is unique if it exists; check
  the last two images. Since a projectivity fixing 3 non-collinear points is
  a scalar and a 4th general-position point forces the scalar to 1, the map
  element -> induced permutation is injective, so the collected permutations
  ARE the stabilizer (as a permutation group on the arc).
- Verify group axioms directly (identity, closure under composition, inverses)
  and cross-check the count with the published matrix-counting routine
  setwise_stab_order (K1430 kit exp_pg6arc.py).
- Compute: element order census, transitivity, point stabilizer structure,
  cycle types, all subgroups, normal subgroups. Conclusion: q=9 stabilizer is
  simple of order 60 -> A5 (standard theorem: A5 is the unique simple group
  of order 60); q=8 stabilizer has the S4 order profile
  {1:1, 2:9, 3:8, 4:6} with normal V4 and quotient S3 -> S4.
- q=8 extra: canon-set classification of the 45 complete 6-arcs through F0
  must give exactly 3 classes of 15 (frame-level cross-check of K1430's
  3 complete orbits).

Uses the published K1430 kit modules gfpg.py / exp_pg6arc.py verbatim
(copies with provenance in this kit dir).
Outputs out/stab_identify.json.
"""
import itertools
import json
import sys

from gfpg import GF, PG2
from exp_pg6arc import projectivity_frame, image_point, canon_pt, det3, setwise_stab_order

CHECKS = []


def check(name, pass_, detail):
    CHECKS.append({"check": name, "pass": bool(pass_), "detail": detail})
    print(f"[{'PASS' if pass_ else 'FAIL'}] {name}: {json.dumps(detail, default=str)[:300]}")
    sys.stdout.flush()


def perm_compose(a, b):
    """(a*b)(i) = a(b(i))"""
    return tuple(a[b[i]] for i in range(len(a)))


def perm_order(p):
    n = len(p)
    seen = [False] * n
    order = 1
    for i in range(n):
        if seen[i]:
            continue
        j, ln = i, 0
        while not seen[j]:
            seen[j] = True
            j = p[j]
            ln += 1
        # lcm of cycle lengths
        g = order
        while g % ln:
            g += order
        order = g
    return order


def cycle_type(p):
    n = len(p)
    seen = [False] * n
    lens = []
    for i in range(n):
        if seen[i]:
            continue
        j, ln = i, 0
        while not seen[j]:
            seen[j] = True
            j = p[j]
            ln += 1
        lens.append(ln)
    return tuple(sorted(lens, reverse=True))


def valid_off_frame(pg, F0):
    F0set = set(F0)
    bad = set()
    for a, b in itertools.combinations(F0, 2):
        for p in pg.points:
            if pg.collinear(a, b, p):
                bad.add(p)
    bad -= F0set
    return [p for p in pg.points if p not in F0set and p not in bad]


def complete_arcs_through_frame(pg, gf, F0):
    valid = valid_off_frame(pg, F0)
    arcs = []
    for u, v in itertools.combinations(valid, 2):
        if any(pg.collinear(u, v, f) for f in F0):
            continue
        S = F0 + [u, v]
        cov = set()
        for a, b in itertools.combinations(S, 2):
            cov.update(pg.line_points(a, b))
        if len(cov) == pg.n:
            arcs.append((u, v))
    return arcs


def stabilizer_perms(pg, gf, A):
    """All permutations sigma of the 6 points of A induced by projectivities
    that map A to itself setwise. Enumerated by the unique frame projectivity
    determined by sigma restricted to the first four points of A."""
    n = len(A)
    Aset = set(A)
    perms = []
    P = A[:4]  # a frame (A is an arc)
    for sigma in itertools.permutations(range(n)):
        Q = [A[sigma[i]] for i in range(4)]
        M = projectivity_frame(gf, P, Q)
        if M is None:
            continue
        ok = True
        for i in range(n):
            img = canon_pt(pg, image_point(gf, M, A[i]))
            if img != A[sigma[i]]:
                ok = False
                break
        if ok:
            perms.append(sigma)
    return perms


def group_axioms_ok(perms):
    n = len(perms[0])
    ident = tuple(range(n))
    S = set(perms)
    if ident not in S:
        return False, "missing identity"
    for a in perms:
        for b in perms:
            if perm_compose(a, b) not in S:
                return False, "not closed"
    for a in perms:
        inv = tuple(a.index(i) for i in range(n))
        if inv not in S:
            return False, "missing inverse"
    return True, "closure/inverses/identity OK"


def subgroups(perms):
    """All subgroups of the permutation group generated by perms (= perms,
    already closed). Enumerate by closure from generating subsets."""
    S = list(perms)
    n = len(S[0])
    ident = tuple(range(n))
    subs = set()
    # cyclic subgroups
    def closure(gens):
        G = {ident}
        frontier = [ident]
        while frontier:
            new = []
            for a in frontier:
                for b in gens:
                    c = perm_compose(a, b)
                    if c not in G:
                        G.add(c)
                        new.append(c)
            frontier = new
        return frozenset(G)
    for g in S:
        subs.add(closure([g]))
    # pairwise closures iterated to fixpoint
    changed = True
    while changed:
        changed = False
        cur = list(subs)
        for H in cur:
            for K in cur:
                L = closure(sorted(H) + sorted(K))
                if L not in subs:
                    subs.add(L)
                    changed = True
    return subs


def analyze(perms, label):
    n = len(perms[0])
    ident = tuple(range(n))
    census = {}
    for g in perms:
        o = perm_order(g)
        census[o] = census.get(o, 0) + 1
    # orbits of the action on points
    seen = [False] * n
    orbits = 0
    for i in range(n):
        if seen[i]:
            continue
        orbits += 1
        frontier = [i]
        while frontier:
            j = frontier.pop()
            if seen[j]:
                continue
            seen[j] = True
            for g in perms:
                k = g[j]
                if not seen[k]:
                    frontier.append(k)
    stab0 = [g for g in perms if g[0] == 0]
    inv0 = sum(1 for g in stab0 if perm_order(g) == 2)
    cyc5 = sorted(cycle_type(g) for g in perms if perm_order(g) == 5)
    subs = subgroups(perms)
    normals = []
    for H in subs:
        if all(
            frozenset(perm_compose(perm_compose(g, h), tuple(g.index(i) for i in range(n))) for h in H) == H
            for g in perms
        ):
            normals.append(len(H))
    normals = sorted(normals)
    return {
        "label": label, "order": len(perms), "order_census": {str(k): v for k, v in sorted(census.items())},
        "transitive": orbits == 1, "n_orbits_on_points": orbits,
        "point_stab_order": len(stab0), "point_stab_involutions": inv0,
        "cycle_types_order5": [list(t) for t in cyc5],
        "n_subgroups": len(subs), "normal_subgroup_orders": normals,
    }


def main():
    # ---------------- q = 9 ----------------
    gf9 = GF(9)
    pg9 = PG2(gf9)
    F0 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]
    assert all(not pg9.collinear(a, b, c) for a, b, c in itertools.combinations(F0, 3))
    arcs9 = complete_arcs_through_frame(pg9, gf9, F0)
    PGL9 = 42456960
    CENSUS_TOTAL_9 = 707616
    check("q9_arcs_through_frame", len(arcs9) == CENSUS_TOTAL_9 * 15 * 24 // PGL9 == 6,
          {"found": len(arcs9), "expected": CENSUS_TOTAL_9 * 15 * 24 // PGL9})
    # calibration against the published K1430 list
    with open("pg9_single_orbit.json") as f:
        pub = json.load(f)
    pub_arcs = [tuple(map(tuple, pr)) for pr in pub["checks"][1]["detail"]["arcs"]]
    mine = {tuple(sorted((u, v))) for u, v in arcs9}
    pubs = {tuple(sorted(pr)) for pr in pub_arcs}
    check("q9_calibration_published_list", mine == pubs, {"n": len(mine)})
    A0 = F0 + list(arcs9[0])
    perms9 = stabilizer_perms(pg9, gf9, A0)
    ok9, why9 = group_axioms_ok(perms9)
    check("q9_group_axioms", ok9, why9)
    matrix_count = setwise_stab_order(pg9, gf9, A0)
    check("q9_stab_order_60", len(perms9) == 60 and matrix_count == 60
          and PGL9 == CENSUS_TOTAL_9 * 60,
          {"perm_enum": len(perms9), "matrix_count": matrix_count,
           "orbit_stabilizer": f"{PGL9} == {CENSUS_TOTAL_9}*60"})
    a9 = analyze(perms9, "q9")
    pred = {"1": 1, "2": 15, "3": 20, "5": 24}
    check("q9_order_census_A5", a9["order_census"] == pred and a9["transitive"],
          {"census": a9["order_census"], "predicted": pred, "transitive": a9["transitive"],
           "point_stab_order": a9["point_stab_order"], "point_stab_involutions": a9["point_stab_involutions"]})
    check("q9_point_stab_D5", a9["point_stab_order"] == 10 and a9["point_stab_involutions"] == 5,
          {"order": a9["point_stab_order"], "involutions": a9["point_stab_involutions"],
           "note": "order 10, 5 involutions -> dihedral D5 (nonabelian); C10 would be abelian with 1 involution"})
    check("q9_order5_cycle_type", all(t == [5, 1] for t in a9["cycle_types_order5"]),
          {"cycle_types": a9["cycle_types_order5"][:3], "n": len(a9["cycle_types_order5"]),
           "note": "every order-5 element is a 5-cycle with exactly one fixed point"})
    check("q9_simple", a9["normal_subgroup_orders"] == [1, 60],
          {"normal_subgroup_orders": a9["normal_subgroup_orders"], "n_subgroups": a9["n_subgroups"],
           "conclusion": "no proper nontrivial normal subgroup -> simple of order 60 -> A5 "
                          "(standard theorem: A5 is the unique simple group of order 60)"})
    # all 6 witness arcs: conjugate stabilizers, same census
    censuses = set()
    for (u, v) in arcs9:
        A = F0 + [u, v]
        p = stabilizer_perms(pg9, gf9, A)
        ok, _ = group_axioms_ok(p)
        assert ok and len(p) == 60
        censuses.add(json.dumps(analyze(p, "x")["order_census"], sort_keys=True))
    check("q9_all_witness_arcs_conjugate", len(censuses) == 1,
          {"distinct_censuses": len(censuses), "n_arcs": len(arcs9)})

    # ---------------- q = 8 ----------------
    gf8 = GF(8)
    pg8 = PG2(gf8)
    F08 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]
    assert all(not pg8.collinear(a, b, c) for a, b, c in itertools.combinations(F08, 3))
    arcs8 = complete_arcs_through_frame(pg8, gf8, F08)
    PGL8 = 16482816
    COMP8 = 2060352
    check("q8_arcs_through_frame_45", len(arcs8) == COMP8 * 15 * 24 // PGL8 == 45,
          {"found": len(arcs8), "expected": COMP8 * 15 * 24 // PGL8})
    B0 = F08 + list(arcs8[0])
    perms8 = stabilizer_perms(pg8, gf8, B0)
    ok8, why8 = group_axioms_ok(perms8)
    check("q8_group_axioms", ok8, why8)
    check("q8_stab_order_24", len(perms8) == 24 and setwise_stab_order(pg8, gf8, B0) == 24,
          {"perm_enum": len(perms8)})
    a8 = analyze(perms8, "q8")
    pred8 = {"1": 1, "2": 9, "3": 8, "4": 6}
    check("q8_order_census_S4", a8["order_census"] == pred8 and a8["transitive"],
          {"census": a8["order_census"], "predicted": pred8, "transitive": a8["transitive"],
           "normal_subgroup_orders": a8["normal_subgroup_orders"],
           "note": "normal subgroups include orders 1,4,12 (V4 and A4); quotient S3 -> S4"})
    # canon-set classification of the 45 arcs -> 3 classes of 15
    def canon_set(pg, gf, A, F0t):
        cs = set()
        for ordered4 in itertools.permutations(range(6), 4):
            P = [A[i] for i in ordered4]
            if not all(not pg.collinear(P[i], P[j], P[k])
                       for i, j, k in itertools.combinations(range(4), 3)):
                continue
            M = projectivity_frame(gf, P, F0t)
            if M is None:
                continue
            rest = [A[i] for i in range(6) if i not in ordered4]
            imgs = sorted(canon_pt(pg, image_point(gf, M, p)) for p in rest)
            cs.add(tuple(imgs))
        return cs
    classes = []
    for (u, v) in arcs8:
        A = F08 + [u, v]
        cs = canon_set(pg8, gf8, A, F08)
        for i, (ccs, members) in enumerate(classes):
            if cs == ccs:
                members.append((u, v))
                break
        else:
            classes.append((cs, [(u, v)]))
    check("q8_three_orbits_via_frame", len(classes) == 3 and all(len(m) == 15 for _, m in classes),
          {"n_classes": len(classes), "sizes": [len(m) for _, m in classes],
           "note": "frame-level cross-check of K1430: 3 complete orbits x 15 arcs through a frame"})

    out = {"all_pass": all(c["pass"] for c in CHECKS), "total": len(CHECKS),
           "failed": sum(1 for c in CHECKS if not c["pass"]),
           "checks": CHECKS,
           "q9_analysis": a9, "q8_analysis": a8}
    with open("out/stab_identify.json", "w") as f:
        json.dump(out, f, indent=1)
    print("ALL_PASS:", out["all_pass"])


if __name__ == "__main__":
    main()
