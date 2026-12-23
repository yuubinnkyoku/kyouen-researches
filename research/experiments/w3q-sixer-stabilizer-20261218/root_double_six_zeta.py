"""E6 roots, double-sixes and the W(E6)-set isomorphisms (K3064).

For a smooth cubic surface X/F_q with Frobenius class C = class(g) in W(E6):

- 72 sixers (6 pairwise skew lines) are, as a W(E6)-set, isomorphic to the
  E6 root system: cycle type of g on the 72 roots == cycle type on the 72
  sixers for all 25 classes (verified by reconstructing the linear action on
  NS = Z^7 from the 27-line permutation and applying it to e6.roots()).
- 36 double sixes (pairs {S,S'} of sixers where every line of S meets exactly
  5 lines of S') correspond to the 36 antipodal root pairs {+alpha,-alpha}:
  their cycle types agree for all 25 classes.
- Double-six permutation character: pi_36 = 1 + chi15' + chi20
  (rows 1, 8, 11), and pi_72 = pi_36 + chi6 + chi30 (rows 3, 15).
- Zeta types: 72-root/sixer 25 distinct (all classes); double-six 24 distinct,
  only collision C5/C18. Pair (36,45) separates all 25 classes.

Writes output/root_double_six_zeta.json.
"""
import json
import math
import os
import sys
from collections import defaultdict
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (HERE, E6DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from sixer_fixed_counts import sixers, cycle_type  # noqa: E402

OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def orb_type(action):
    n = len(action)
    seen = [False] * n
    cyc = []
    for i in range(n):
        if not seen[i]:
            j = i
            ln = 0
            while not seen[j]:
                seen[j] = True
                j = action[j]
                ln += 1
            cyc.append(ln)
    return tuple(sorted(cyc, reverse=True))


def lcm(a, b):
    return a * b // math.gcd(a, b)


def cycle_lcm(ct):
    r = 1
    for x in ct:
        r = lcm(r, x)
    return r


def orbit_counts(ct):
    d = defaultdict(int)
    for m in ct:
        d[m] += 1
    return {str(m): d[m] for m in sorted(d)}


def zeta_expr(ct):
    oc = orbit_counts(ct)
    den = "*".join("(1-T^%s)%s" % (m, "" if c == 1 else "^%d" % c)
                   for m, c in oc.items())
    return "1 / (" + den + ")"


def solve_linear(A, b):
    """Solve A x = b exactly over Q (A list of rows)."""
    n = len(A)
    m = [[Fraction(A[i][j]) for j in range(n)] + [Fraction(b[i])] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if m[r][col] != 0:
                piv = r
                break
        assert piv is not None
        m[col], m[piv] = m[piv], m[col]
        pv = m[col][col]
        m[col] = [x / pv for x in m[col]]
        for r in range(n):
            if r != col and m[r][col] != 0:
                f = m[r][col]
                m[r] = [x - f * y for x, y in zip(m[r], m[col])]
    return [m[i][n] for i in range(n)]


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    ct = load("w_e6_character_table.json")
    cv = ct["character_values"]
    deg = ct["degrees"]
    W = 51840
    assert labels == ct["labels"], "label order mismatch"

    ls = e6.lines()
    roots = e6.roots()
    rset = {r: i for i, r in enumerate(roots)}
    assert len(roots) == 72
    assert all(tuple(-x for x in r) in rset for r in roots)

    def canon(r):
        return r if r < tuple(-x for x in r) else tuple(-x for x in r)

    root_pairs = sorted(set(canon(r) for r in roots))
    rp_index = {p: i for i, p in enumerate(root_pairs)}
    assert len(root_pairs) == 36

    six = sixers()
    assert len(six) == 72
    meet = e6.meet_matrix()

    # double-six partner: the unique sixer T such that every line of S meets
    # exactly 5 lines of T (cross-meet profile (5^6)).
    partners = {}
    partner_profile = {}
    for i, S in enumerate(six):
        cands = []
        for j, T in enumerate(six):
            if i == j:
                continue
            prof = tuple(sum(1 for t in T if meet[e][t] == 1) for e in S)
            if all(d == 5 for d in prof):
                cands.append(j)
                partner_profile[i] = prof
        assert len(cands) == 1, (i, cands)
        partners[i] = cands[0]
    assert all(partners[partners[i]] == i for i in partners)
    ds_pairs = sorted(set(tuple(sorted((i, j))) for i, j in partners.items()))
    ds_index = {p: i for i, p in enumerate(ds_pairs)}
    assert len(ds_pairs) == 36

    # profiles of all disjoint sixer pairs: 36 partners (5^6) vs 720 generic (2,2,2,5,5,5)
    disjoint_profiles = defaultdict(int)
    for i in range(72):
        for j in range(i + 1, 72):
            if set(six[i]).isdisjoint(six[j]):
                prof = tuple(sorted(sum(1 for t in six[j] if meet[e][t] == 1)
                                    for e in six[i]))
                disjoint_profiles[str(prof)] += 1

    # ---- group: one representative per class
    group = e6.enumerate_group(e6.generators())
    oracle = e6.TraceOracle()
    key2lab = {(pc[c]["order"], pc[c]["trace"], tuple(pc[c]["cycle_type_27"])): c
               for c in labels}
    reps = {}
    for perm in group:
        t = oracle.trace_num(perm) // oracle.denom
        ct27 = cycle_type(perm)
        order = cycle_lcm(ct27)
        lab = key2lab.get((order, t, ct27))
        if lab is not None and lab not in reps:
            reps[lab] = perm
    assert len(reps) == 25

    L = [list(v) for v in ls]
    basis = (0, 1, 2, 3, 4, 5, 6)
    Mat = [[Fraction(L[i][b]) for b in range(7)] for i in basis]
    six_index = {frozenset(s): i for i, s in enumerate(six)}

    rows = {}
    root_mismatch = []
    rp_mismatch = []
    for c in labels:
        perm = reps[c]
        # linear map M on NS: M * line_i = line_{perm[i]}
        M = [[0] * 7 for _ in range(7)]
        for a in range(7):
            sol = solve_linear(Mat, [Fraction(L[perm[i]][a]) for i in basis])
            assert all(x.denominator == 1 for x in sol)
            for b in range(7):
                M[a][b] = int(sol[b])
        for i in range(27):
            for a in range(7):
                val = sum(M[a][b] * L[i][b] for b in range(7))
                assert val == L[perm[i]][a]
        # root action
        r_act = []
        for r in roots:
            gv = tuple(sum(M[a][b] * r[b] for b in range(7)) for a in range(7))
            r_act.append(rset[gv])
        ct_root = orb_type(r_act)
        # root-pair action
        rp_act = []
        for p in root_pairs:
            gv = tuple(sum(M[a][b] * p[b] for b in range(7)) for a in range(7))
            rp_act.append(rp_index[canon(gv)])
        ct_rp = orb_type(rp_act)
        # sixer action
        six_act = [six_index[frozenset(perm[i] for i in s)] for s in six]
        ct_six = orb_type(six_act)
        # double-six action induced by the sixer action
        ds_act = [ds_index[tuple(sorted((six_act[i], six_act[j])))]
                  for i, j in ds_pairs]
        ct_ds = orb_type(ds_act)
        if ct_root != ct_six:
            root_mismatch.append(c)
        if ct_rp != ct_ds:
            rp_mismatch.append(c)
        rows[c] = {
            "order": pc[c]["order"],
            "size": pc[c]["size"],
            "trace": pc[c]["trace"],
            "cycle_type_72_roots": list(ct_root),
            "cycle_type_72_sixers": list(ct_six),
            "cycle_type_36_rootpairs": list(ct_rp),
            "cycle_type_36_doublesix": list(ct_ds),
            "orbit_counts_72_roots": orbit_counts(ct_root),
            "orbit_counts_36_doublesix": orbit_counts(ct_ds),
            "zeta_72_roots": zeta_expr(ct_root),
            "zeta_36_doublesix": zeta_expr(ct_ds),
            "n_orbits_72_roots": len(ct_root),
            "n_orbits_36_doublesix": len(ct_ds),
            "fixed_72_roots": ct_root.count(1),
            "fixed_36_doublesix": ct_ds.count(1),
        }

    # ---- character decompositions
    def decompose(pi):
        mult = []
        for i in range(len(deg)):
            s = sum(pc[labels[j]]["size"] * pi[labels[j]] * cv[i][j]
                    for j in range(len(labels)))
            assert s % W == 0
            if s // W:
                mult.append({"row": i, "degree": deg[i],
                             "multiplicity": s // W})
        return mult

    pi36 = {c: rows[c]["fixed_36_doublesix"] for c in labels}
    pi72 = {c: rows[c]["fixed_72_roots"] for c in labels}
    dec36 = decompose(pi36)
    dec72 = decompose(pi72)
    # pi72 = pi36 + chi6 (row 3) + chi30 (row 15)
    pi72_ok = all(pi72[c] == pi36[c] + cv[3][labels.index(c)]
                  + cv[15][labels.index(c)] for c in labels)

    # ---- distinct zeta types and pair separations
    def distinct(groups):
        g = defaultdict(list)
        for c in labels:
            g[groups[c]].append(c)
        return {k: v for k, v in g.items()}

    ds_groups = distinct({c: tuple(rows[c]["cycle_type_36_doublesix"])
                          for c in labels})
    ds_coll = sorted([sorted(v) for v in ds_groups.values() if len(v) > 1])
    # pair (36,45) separation
    scheme = load("scheme_zeta_functions.json")
    pair36_45 = defaultdict(list)
    for c in labels:
        pair36_45[(tuple(rows[c]["cycle_type_36_doublesix"]),
                   tuple(scheme["rows"][c]["cycle_type_45"]))].append(c)
    pair36_45_distinct = len(pair36_45)
    pair_collisions = sorted([sorted(v) for v in pair36_45.values()
                              if len(v) > 1])

    checks = {
        "roots_72_cycle_type_equals_sixers_25": root_mismatch == [],
        "rootpairs_36_cycle_type_equals_doublesix_25": rp_mismatch == [],
        "doublesix_count_36_partner_unique": len(ds_pairs) == 36
                                             and all(partners[partners[i]] == i
                                                     for i in partners),
        "disjoint_pair_profiles_36_partner_720_generic": (
            disjoint_profiles.get("(5, 5, 5, 5, 5, 5)") == 36
            and disjoint_profiles.get("(2, 2, 2, 5, 5, 5)") == 720),
        "pi36_1_plus_chi15prime_plus_chi20": dec36 == [
            {"row": 1, "degree": 1, "multiplicity": 1},
            {"row": 8, "degree": 15, "multiplicity": 1},
            {"row": 11, "degree": 20, "multiplicity": 1}],
        "pi72_equals_pi36_plus_chi6_plus_chi30": pi72_ok is True,
        "doublesix_zeta_24_distinct_collision_C5_C18": (
            len(ds_groups) == 24 and ds_coll == [["C18", "C5"]]),
        "pair_36_45_separates_25": pair36_45_distinct == 25,
        "root_fixed_weighted_51840": sum(
            pc[c]["size"] * rows[c]["fixed_72_roots"] for c in labels) == W,
        "doublesix_fixed_weighted_51840": sum(
            pc[c]["size"] * rows[c]["fixed_36_doublesix"] for c in labels) == W,
    }

    out = {
        "title": "E6 roots, double sixes and the W(E6)-set isomorphisms",
        "objects": {
            "72_roots": "E6 root system from e6.roots() (E6 lattice h^perp)",
            "72_sixers": "sixers = 6 pairwise skew lines",
            "36_doublesix": "36 partner pairs of sixers (cross-meet profile (5^6))",
            "36_rootpairs": "36 antipodal pairs {+alpha,-alpha} of E6 roots",
        },
        "rows": rows,
        "character_decompositions": {"pi36_doublesix": dec36,
                                      "pi72_roots": dec72},
        "pi72_equals_pi36_plus_chi6_plus_chi30": pi72_ok,
        "disjoint_sixer_pair_profiles": dict(disjoint_profiles),
        "distinct_doublesix_zeta_types": len(ds_groups),
        "doublesix_collisions": ds_coll,
        "pair_36_45_distinct": pair36_45_distinct,
        "pair_36_45_collisions": pair_collisions,
        "checks": checks,
    }
    with open(os.path.join(OUT, "root_double_six_zeta.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("root==sixer", root_mismatch == [], "rootpair==doublesix", rp_mismatch == [])
    print("pi36 decomposition", dec36)
    print("pi72 decomposition", dec72, "pi72=pi36+chi6+chi30", pi72_ok)
    print("disjoint profiles", dict(disjoint_profiles))
    print("doublesix distinct", len(ds_groups), "collisions", ds_coll)
    print("pair36+45 distinct", pair36_45_distinct, "collisions", pair_collisions)
    print("checks", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
