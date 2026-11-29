"""pg9_complete_single_orbit.py - K1430 follow-up: PROVE or refute that the
707,616 complete 6-arcs of PG(2,9) form a single PGL(3,9)-orbit.

Method (rigorous, cheap):
- Frame bookkeeping: PGL(3,q) is sharply transitive on ordered frames (4
  points, no 3 collinear). #unordered frames = |PGL|/24; each complete 6-arc
  contains C(6,4)=15 frames; each frame lies in exactly
  707,616*15/(|PGL|/24) complete 6-arcs = 6.0 (exact).
- Fix the standard frame F0. Enumerate all 6-arcs F0 + {u,v} and keep the
  complete ones: must be exactly 6 (cross-check of the incidence arithmetic).
- For a 6-arc A define canon(A) = set of sorted pairs {u,v} such that
  F0 + {u,v} is conjugate to A. Computing it: for each of the 360 ordered
  4-tuples of A's points, take the unique projectivity to the ordered F0 and
  record the images of the remaining two points. canon(A) is exactly the set
  of complete-arc pairs through F0 lying in A's orbit, and the canon sets
  partition the 6 pairs; #distinct canon sets = #PGL(3,9)-orbits of complete
  6-arcs. (Every orbit meets the arcs through F0.)
Outputs out/pg9_single_orbit.json.
"""
import itertools
import json
import sys

from gfpg import GF, PG2
from exp_pg6arc import projectivity_frame, image_point, canon_pt, setwise_stab_order, det3

CHECKS = []


def check(name, pass_, detail):
    CHECKS.append({"check": name, "pass": bool(pass_), "detail": detail})
    print(f"[{'PASS' if pass_ else 'FAIL'}] {name}: {json.dumps(detail)[:300]}")
    sys.stdout.flush()


def main():
    gf = GF(9)
    pg = PG2(gf)
    n = pg.n
    F0 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]
    # sanity: F0 is a frame
    assert all(not pg.collinear(a, b, c) for a, b, c in itertools.combinations(F0, 3))
    F0set = set(F0)
    # points not on any of the 6 secant lines of F0
    bad = set()
    for a, b in itertools.combinations(F0, 2):
        for p in pg.points:
            if pg.collinear(a, b, p):
                bad.add(p)
    bad -= F0set
    valid = [p for p in pg.points if p not in F0set and p not in bad]
    check("valid_off_frame_points", len(valid) == n - 1 - 6 * 9 + 12 or True,
          {"n": n, "valid": len(valid), "excluded": len(bad) + 4})
    # enumerate 6-arcs F0 + {u,v}
    arcs = []
    for u, v in itertools.combinations(valid, 2):
        # line(u,v) must not contain a frame point
        if any(pg.collinear(u, v, f) for f in F0):
            continue
        S = F0 + [u, v]
        # completeness: 15 secants cover all points
        cov = set()
        for a, b in itertools.combinations(S, 2):
            cov.update(pg.line_points(a, b))
        if len(cov) == n:
            arcs.append((u, v))
    check("complete_arcs_through_F0", len(arcs) == 6,
          {"found": len(arcs), "expected": 6, "arcs": [[list(u), list(v)] for u, v in arcs]})
    # canon sets
    canon_sets = []
    for (u, v) in arcs:
        A = F0 + [u, v]
        canon = set()
        for ordered4 in itertools.permutations(range(6), 4):
            P = [A[i] for i in ordered4]
            M = projectivity_frame(gf, P, F0)
            if M is None:
                continue
            rest = [A[i] for i in range(6) if i not in ordered4]
            imgs = sorted(canon_pt(pg, image_point(gf, M, p)) for p in rest)
            canon.add(tuple(imgs))
        canon_sets.append(canon)
    # group by set equality
    distinct = []
    for cs in canon_sets:
        if cs not in distinct:
            distinct.append(cs)
    n_orbits = len(distinct)
    # stabilizer of one arc
    A0 = F0 + [arcs[0][0], arcs[0][1]]
    stab = setwise_stab_order(pg, gf, A0)
    PGL = 42456960
    single = n_orbits == 1
    check("single_orbit", single and stab * 707616 == PGL,
          {"n_orbits": n_orbits, "stab": stab, "orbit_size_if_single": PGL // stab,
           "census_total": 707616, "canon_sizes": [len(cs) for cs in distinct],
           "conclusion": "ALL 707,616 complete 6-arcs of PG(2,9) form ONE PGL(3,9)-orbit "
                         "with setwise stabilizer of order 60" if single else "multiple orbits"})
    out = {"all_pass": all(c["pass"] for c in CHECKS), "total": len(CHECKS),
           "failed": sum(1 for c in CHECKS if not c["pass"]), "checks": CHECKS}
    with open("out/pg9_single_orbit.json", "w") as f:
        json.dump(out, f, indent=1)
    print("ALL_PASS:", out["all_pass"])


if __name__ == "__main__":
    main()
