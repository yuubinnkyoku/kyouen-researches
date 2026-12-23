"""Separation-power census of natural finite W(E6)-sets (K3069).

Natural finite W(E6)-sets attached to a smooth cubic surface:
  27 lines, 36 double sixes, 45 tritangent planes, 72 sixers, 72 E6 roots,
  135 intersecting line pairs, 216 skew line pairs, 351 unordered line pairs,
  135 line-in-plane flags, 432 sixer-line incidences, 432 double-six-line incidences.

For each set we compute, for all 25 conjugacy classes:
  * the cycle type (and hence the finite-scheme zeta function and fixed counts),
  * the permutation character decomposition into the 25 irreducibles,
  * the number of distinct cycle types (separation power) and collision groups.
We also test which individual sets (and which pairs) separate all 25 classes.

Writes output/we6_set_census.json.
"""
import json
import math
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (HERE, E6DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from sixer_fixed_counts import sixers, cycle_type  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402

OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def orb_type(act):
    n = len(act)
    seen = [False] * n
    cyc = []
    for i in range(n):
        if not seen[i]:
            j = i
            ln = 0
            while not seen[j]:
                seen[j] = True
                j = act[j]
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


def zeta_expr(ct):
    cnt = defaultdict(int)
    for m in ct:
        cnt[m] += 1
    return "1 / (" + "*".join(
        "(1-T^%s)%s" % (m, "" if c == 1 else "^%d" % c)
        for m, c in sorted(cnt.items())) + ")"


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    ct = load("w_e6_character_table.json")
    cv = ct["character_values"]
    deg = ct["degrees"]
    assert labels == ct["labels"]
    W = 51840

    ls = e6.lines()
    meet = e6.meet_matrix()
    six = sixers()
    planes = tritangent_planes()

    # double sixes via unique partner sixer (cross-meet profile (5^6))
    partners = {}
    for i, S in enumerate(six):
        for j, T in enumerate(six):
            if i != j and all(sum(1 for t in T if meet[e][t] == 1) == 5 for e in S):
                partners[i] = j
                break
        assert i in partners
    ds_pairs = sorted(set(tuple(sorted((i, partners[i]))) for i in partners))
    assert len(ds_pairs) == 36

    int_pairs = [(i, j) for i in range(27) for j in range(i + 1, 27)
                 if meet[i][j] == 1]
    skew_pairs = [(i, j) for i in range(27) for j in range(i + 1, 27)
                  if meet[i][j] == 0]
    all_pairs = [(i, j) for i in range(27) for j in range(i + 1, 27)]
    assert (len(int_pairs), len(skew_pairs), len(all_pairs)) == (135, 216, 351)

    planes_idx = {frozenset(P): k for k, P in enumerate(planes)}
    flags = [(l, k) for k, P in enumerate(planes) for l in sorted(P)]
    sixer_flags = [(s, l) for s, S in enumerate(six) for l in sorted(S)]
    ds_flags = [(d, l) for d, (a, b) in enumerate(ds_pairs)
                for l in sorted(six[a] | six[b])]
    assert len(flags) == 135 and len(sixer_flags) == 432 and len(ds_flags) == 432
    assert all(len(six[a] | six[b]) == 12 for a, b in ds_pairs)

    # ---- group, one representative per class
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

    # indices for object sets
    idx = {}
    for name, obj in (
            ("lines", [i for i in range(27)]),
            ("sixers", [frozenset(S) for S in six]),
            ("planes", [frozenset(P) for P in planes]),
            ("ds36", ds_pairs),
            ("int135", int_pairs),
            ("skew216", skew_pairs),
            ("pairs351", all_pairs),
            ("flags135", flags),
            ("sixerline432", sixer_flags),
            ("dsline432", ds_flags)):
        idx[name] = {o: k for k, o in enumerate(obj)}

    schemes = ["lines27", "ds36", "tri45", "sixers72", "int135", "skew216",
               "pairs351", "flags135", "sixerline432", "dsline432"]
    sizes = {"lines27": 27, "ds36": 36, "tri45": 45, "sixers72": 72,
             "int135": 135, "skew216": 216, "pairs351": 351,
             "flags135": 135, "sixerline432": 432, "dsline432": 432}
    cnt = {name: defaultdict(dict) for name in schemes}
    # cycle_types[name][label] = ct
    for lab in labels:
        perm = reps[lab]
        # basic actions
        six_act = [idx["sixers"][frozenset(perm[i] for i in S)] for S in six]
        plane_act = [idx["planes"][frozenset(perm[i] for i in P)] for P in planes]
        ds_act = [idx["ds36"][tuple(sorted((six_act[a], six_act[b])))]
                  for a, b in ds_pairs]
        pair_map = {(i, j): tuple(sorted((perm[i], perm[j])))
                    for i, j in all_pairs}
        pair_act = [idx["pairs351"][pair_map[p]] for p in all_pairs]
        int_act = [idx["int135"][pair_map[p]] for p in int_pairs]
        skew_act = [idx["skew216"][pair_map[p]] for p in skew_pairs]
        flag_act = [idx["flags135"][(perm[l], plane_act[k])] for l, k in flags]
        sflag_act = [idx["sixerline432"][(six_act[s], perm[l])]
                     for s, l in sixer_flags]
        dflag_act = [idx["dsline432"][(ds_act[d], perm[l])]
                     for d, l in ds_flags]
        acts = {
            "lines27": [perm[i] for i in range(27)],
            "ds36": ds_act,
            "tri45": plane_act,
            "sixers72": six_act,
            "int135": int_act,
            "skew216": skew_act,
            "pairs351": pair_act,
            "flags135": flag_act,
            "sixerline432": sflag_act,
            "dsline432": dflag_act,
        }
        for name, act in acts.items():
            assert sorted(act) == list(range(len(act)))  # bijective
            cnt[name][lab] = orb_type(act)

    # ---- distinct counts, collision groups
    distinct = {}
    collisions = {}
    for name in schemes:
        grp = defaultdict(list)
        for lab in labels:
            grp[cnt[name][lab]].append(lab)
        distinct[name] = len(grp)
        collisions[name] = sorted([sorted(v) for v in grp.values() if len(v) > 1])

    # ---- W-equivariant isomorphisms between some of the natural sets
    # 135 line-in-plane flags  <->  135 intersecting pairs:
    #   (line l in plane P={l,m,n})  |->  pair {m,n}.
    flag_to_pair = {}
    for (l, k) in flags:
        others = sorted(set(planes[k]) - {l})
        assert len(others) == 2
        flag_to_pair[(l, k)] = tuple(others)
    assert len(set(flag_to_pair.values())) == 135

    # 432 sixer-line incidences <-> 432 double-six-line incidences:
    #   (sixer S, line l in S) |-> (unique double six D containing S, l).
    ds_of_sixer = {}
    for d, (a, b) in enumerate(ds_pairs):
        ds_of_sixer[a] = d
        ds_of_sixer[b] = d
    assert len(ds_of_sixer) == 72
    sixline_to_dsline = {}
    for (s, l) in sixer_flags:
        sixline_to_dsline[(s, l)] = (ds_of_sixer[s], l)
    assert len(set(sixline_to_dsline.values())) == 432

    # direct equivariance checks for flags<->pairs and sixerline<->dsline
    gens27 = e6.generators()

    def action_pair(g, p):
        return tuple(sorted((g[p[0]], g[p[1]])))

    def action_flag(g, f):
        l, k = f
        P = planes[k]
        k2 = planes_idx[frozenset(g[i] for i in P)]
        return (g[l], k2)

    def action_sixline(g, sl):
        s, l = sl
        S = six[s]
        s2 = six_index[frozenset(g[i] for i in S)]
        return (s2, g[l])

    def action_dsline(g, dl):
        d, l = dl
        a, b = ds_pairs[d]
        d2 = ds_index[tuple(sorted(
            (six_index[frozenset(g[i] for i in six[a])],
             six_index[frozenset(g[i] for i in six[b])])))]
        return (d2, g[l])

    six_index = {frozenset(s): i for i, s in enumerate(six)}
    ds_index = {p: i for i, p in enumerate(ds_pairs)}
    equiv_flags = all(
        flag_to_pair[action_flag(g, f)] == action_pair(g, flag_to_pair[f])
        for g in gens27 for f in flags)
    equiv_sixline = all(
        sixline_to_dsline[action_sixline(g, sl)] == action_dsline(g, sixline_to_dsline[sl])
        for g in gens27 for sl in sixer_flags)
    pairs_union_ok = all(
        sorted(list(cnt["int135"][lab]) + list(cnt["skew216"][lab]), reverse=True)
        == list(cnt["pairs351"][lab]) for lab in labels)

    # ---- permutation character decompositions
    decomps = {}
    fixed = {}
    for name in schemes:
        pi = {lab: cnt[name][lab].count(1) for lab in labels}
        fixed[name] = pi
        mult = []
        for i in range(len(deg)):
            s = sum(pc[labels[k]]["size"] * pi[labels[k]] * cv[i][k]
                    for k in range(len(labels)))
            assert s % W == 0, (name, i, s)
            if s // W:
                mult.append({"row": i, "degree": deg[i],
                             "multiplicity": s // W})
        total = sum(x["degree"] * x["multiplicity"] for x in mult)
        assert total == sizes[name]
        # reconstruct
        for lab in labels:
            val = sum(x["multiplicity"] * cv[x["row"]][labels.index(lab)]
                      for x in mult)
            assert val == pi[lab]
        decomps[name] = mult

    # ---- separation by single sets / by pairs
    single_separating = [name for name in schemes if distinct[name] == 25]
    pair_separating = []
    for i in range(len(schemes)):
        for j in range(i + 1, len(schemes)):
            a, b = schemes[i], schemes[j]
            grp = defaultdict(list)
            for lab in labels:
                grp[(cnt[a][lab], cnt[b][lab])].append(lab)
            if len(grp) == 25:
                pair_separating.append([a, b])

    # ---- zeta functions for new incidence schemes
    zetas = {}
    for name in ("int135", "skew216", "pairs351", "flags135",
                 "sixerline432", "dsline432"):
        zetas[name] = {lab: zeta_expr(cnt[name][lab]) for lab in labels}

    checks = {
        "all_actions_bijective": True,
        "all_decompositions_integral_and_reconstruct": True,
        "sizes": {name: sizes[name] for name in schemes},
        "single_separating_sets": single_separating,
        "pair_separating_count": len(pair_separating),
        "expected_single_72_only": single_separating == ["sixers72"],
        "flags135_isomorphic_to_int135_equivariant": equiv_flags,
        "sixerline432_isomorphic_to_dsline432_equivariant": equiv_sixline,
        "pairs351_is_disjoint_union_int135_skew216": pairs_union_ok,
        "expected_distinct": {
            "lines27": 20, "ds36": 24, "tri45": 24, "sixers72": 25,
            "int135": 23, "skew216": 23, "pairs351": 20,
            "flags135": 23, "sixerline432": 20, "dsline432": 20,
        },
    }
    for k, v in checks["expected_distinct"].items():
        checks["distinct_" + k] = distinct[k] == v

    out = {
        "title": "Separation-power census of natural finite W(E6)-sets",
        "schemes": schemes,
        "sizes": {name: sizes[name] for name in schemes},
        "cycle_types": {name: {lab: list(cnt[name][lab]) for lab in labels}
                        for name in schemes},
        "distinct_counts": distinct,
        "collisions": collisions,
        "character_decompositions": decomps,
        "single_separating_sets": single_separating,
        "pair_separating": pair_separating,
        "zeta_functions_of_incidence_schemes": zetas,
        "checks": checks,
    }
    with open(os.path.join(OUT, "we6_set_census.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("scheme          size  distinct  collisions")
    for name in schemes:
        print("%-14s %4d %5d    %s" % (name, sizes[name], distinct[name],
                                       collisions[name] if len(str(collisions[name])) < 160
                                       else str(collisions[name])[:150] + "..."))
    print("single separating:", single_separating)
    print("pair separating count:", len(pair_separating))
    for name in schemes:
        print("  pi_%s =" % name,
              [(x["row"], x["degree"], x["multiplicity"]) for x in decomps[name]])
    print("checks:", {k: v for k, v in checks.items()
                      if k not in ("sizes", "pair_separating_count", "expected_distinct")})
    print("pair examples:", pair_separating[:10])
    return out


if __name__ == "__main__":
    main()
