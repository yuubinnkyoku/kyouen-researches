"""Zeta functions of the W(E6) permutation schemes on lines, sixers and tritangents (K3062).

For a smooth cubic surface X/F_q with Frobenius class C = class(g) in W(E6), the
following finite W(E6)-sets are defined over F_q:

    27 lines, 72 sixers (sets of 6 pairwise skew lines), 45 tritangent planes
    (sets of 3 pairwise intersecting lines).

For a finite F_q-scheme S with Frobenius orbit lengths m (multiplicities c_m) its
zeta function is the standard finite-scheme zeta function

    Z_{S,C}(T) = prod_{orbits O} (1 - T^{|O|})^{-1}
               = prod_m (1 - T^m)^{-c_m}
               = prod_d Phi_d(T)^{-e_d},   e_d = sum_{m: d | m} c_m.

The number of S(F_{q^n}) is sum_{m | n} m c_m (fixed points of g^n on S).
This script computes the full cycle types c_m for all 25 classes on all three
schemes by enumerating W(E6) (51840 elements) and its action on the 72 sixers
and 45 tritangent planes; verifies them against the stored fixed-point counts
and the permutation characters (K3025, K3026); decomposes the 45-plane
permutation character into irreducibles; and compares how much of the W(E6)
class is determined by the three zeta functions.

Writes output/scheme_zeta_functions.json.
"""
import json
import os
import sys
from collections import defaultdict
from math import gcd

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


def poly_mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def poly_pow(a, e):
    r = [1]
    for _ in range(e):
        r = poly_mul(r, a)
    return r


def poly_div_exact(a, b):
    a = list(a)
    db = len(b) - 1
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        coef = a[i + db]
        q[i] = coef
        for j in range(len(b)):
            a[i + j] -= coef * b[j]
    return q if not any(a) else None


def cyclotomic_polys(maxn=72):
    """Phi_n(T) as ascending coefficient lists (standard Phi_1 = T-1)."""
    phis = {}
    for n in range(1, maxn + 1):
        p = [-1] + [0] * (n - 1) + [1]  # T^n - 1
        for d in range(1, n):
            if n % d == 0:
                p = poly_div_exact(p, phis[d])
        phis[n] = p
    return phis


PHIS = cyclotomic_polys(72)


def cyclotomic_identity_holds(ct):
    """Check prod_m (1-T^m)^{c_m} = (-1)^{#orbits} prod_d Phi_d^{e_d}."""
    cnt = defaultdict(int)
    for m in ct:
        cnt[m] += 1
    lhs = [1]
    for m, c in cnt.items():
        one_minus = [1] + [0] * (m - 1) + [-1]  # 1 - T^m
        lhs = poly_mul(lhs, poly_pow(one_minus, c))
    e = cyclo_denominator_exponents(ct, max(ct))
    rhs = [(-1) ** len(ct)]
    for d, ed in e.items():
        rhs = poly_mul(rhs, poly_pow(PHIS[int(d)], ed))
    return lhs == rhs


def orbit_type(action):
    """Cycle-type of a permutation given as a list action[i] = image of i."""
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
    return a * b // gcd(a, b)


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


def cyclo_denominator_exponents(ct, max_m):
    cnt = defaultdict(int)
    for m in ct:
        cnt[m] += 1
    e = {}
    for d in range(1, max_m + 1):
        s = sum(c for m, c in cnt.items() if m % d == 0)
        if s:
            e[str(d)] = s
    return e


def build_power_maps(labels, power):
    ident = {c: c for c in labels}

    def comp(a, b):
        return {c: a[b[c]] for c in labels}

    M = {1: ident, 2: power["2"], 3: power["3"], 4: power["4"], 5: power["5"],
         6: power["6"]}
    M[8] = comp(M[4], M[4])
    M[9] = comp(M[3], M[6])
    M[10] = comp(M[2], M[5])
    M[12] = {c: "C1" for c in labels}
    return M


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    ct = load("w_e6_character_table.json")
    cv = ct["character_values"]
    deg = ct["degrees"]
    W = 51840
    pm = load("class_power_map.json")
    power_by_div = build_power_maps(labels, pm["power"])

    # ---- enumerate W(E6) and compute cycle types on 27 lines / 72 sixers / 45 planes
    sixers_list = sixers()
    planes_list = tritangent_planes()
    assert len(sixers_list) == 72 and len(planes_list) == 45
    six_masks = [sum(1 << i for i in s) for s in sixers_list]
    plane_masks = [sum(1 << i for i in s) for s in planes_list]
    six_index = {m: i for i, m in enumerate(six_masks)}
    plane_index = {m: i for i, m in enumerate(plane_masks)}
    assert len(six_index) == 72 and len(plane_index) == 45

    def perm_mask(perm, mask):
        out = 0
        while mask:
            lb = mask & -mask
            i = lb.bit_length() - 1
            out |= 1 << perm[i]
            mask ^= lb
        return out

    group = e6.enumerate_group(e6.generators())
    assert len(group) == W
    oracle = e6.TraceOracle()
    print("group enumerated:", len(group), flush=True)

    agg = {}
    for perm in group:
        t = oracle.trace_num(perm) // oracle.denom
        ct27 = cycle_type(perm)
        six_act = [six_index[perm_mask(perm, m)] for m in six_masks]
        plane_act = [plane_index[perm_mask(perm, m)] for m in plane_masks]
        ct72 = orbit_type(six_act)
        ct45 = orbit_type(plane_act)
        key = (ct27, t, ct72, ct45)
        if key in agg:
            agg[key] += 1
        else:
            agg[key] = 1
    print("distinct (27, sixer, tritangent) cycle-type keys:", len(agg), flush=True)

    by27 = defaultdict(list)
    for (ct27, t, ct72, ct45), n in agg.items():
        by27[(ct27, t)].append((ct72, ct45, n))

    rows = {}
    mismatch = []
    for c in labels:
        e = pc[c]
        key = (tuple(e["cycle_type_27"]), e["trace"])
        if key not in by27:
            mismatch.append([c, "no key"])
            continue
        entries = by27[key]
        if len(entries) != 1:
            mismatch.append([c, "split", len(entries)])
            continue
        ct72, ct45, n = entries[0]
        if n != e["size"]:
            mismatch.append([c, "size", n, e["size"]])
        # stored fixed counts
        six_fixed = e["sixers_fixed"]
        tri_rows = load("tritangent_fixed_counts.json")["rows"]
        six_rows = load("sixer_fixed_counts.json")["rows"]
        # find matching rows by (order, trace, 27 cycle type)
        def rowkey(r):
            return (r["order"], r["trace"], tuple(r["cycle_type"]))

        def classkey(c):
            return (pc[c]["order"], pc[c]["trace"], tuple(pc[c]["cycle_type_27"]))

        tri_match = [r for r in tri_rows if rowkey(r) == classkey(c)]
        six_match = [r for r in six_rows if rowkey(r) == classkey(c)]
        assert len(tri_match) == 1 and len(six_match) == 1
        tri_fixed = tri_match[0]["fixed_planes"]
        if ct72.count(1) != six_fixed or ct45.count(1) != tri_fixed:
            mismatch.append([c, "fixed", ct72.count(1), six_fixed,
                             ct45.count(1), tri_fixed])
        if len(set(ct72)) == 0:
            mismatch.append([c, "empty"])
        rows[c] = {
            "order": pc[c]["order"],
            "size": pc[c]["size"],
            "trace": e["trace"],
            "cycle_type_27": list(e["cycle_type_27"]),
            "cycle_type_72": list(ct72),
            "cycle_type_45": list(ct45),
            "orbit_counts_27": orbit_counts(tuple(e["cycle_type_27"])),
            "orbit_counts_72": orbit_counts(ct72),
            "orbit_counts_45": orbit_counts(ct45),
            "n_orbits_27": len(e["cycle_type_27"]),
            "n_orbits_72": len(ct72),
            "n_orbits_45": len(ct45),
            "fixed_27": tuple(e["cycle_type_27"]).count(1),
            "fixed_72": ct72.count(1),
            "fixed_45": ct45.count(1),
            "zeta_27": zeta_expr(tuple(e["cycle_type_27"])),
            "zeta_72": zeta_expr(ct72),
            "zeta_45": zeta_expr(ct45),
            "cyclotomic_sign_27": (-1) ** len(e["cycle_type_27"]),
            "cyclotomic_sign_72": (-1) ** len(ct72),
            "cyclotomic_sign_45": (-1) ** len(ct45),
            "cyclotomic_exponents_27": cyclo_denominator_exponents(
                tuple(e["cycle_type_27"]), 27),
            "cyclotomic_exponents_72": cyclo_denominator_exponents(ct72, 72),
            "cyclotomic_exponents_45": cyclo_denominator_exponents(ct45, 45),
        }

    sign_identity_bad = []
    for c in labels:
        for field in ("cycle_type_27", "cycle_type_72", "cycle_type_45"):
            if not cyclotomic_identity_holds(tuple(rows[c][field])):
                sign_identity_bad.append([c, field])

    # ---- character decomposition of the three permutation characters
    def pi_from_ct(ctt):
        return ctt.count(1)

    decomps = {}
    pi_checks = {}
    for name, field in (("27", "cycle_type_27"), ("72", "cycle_type_72"),
                        ("45", "cycle_type_45")):
        pi = {c: rows[c][field].count(1) for c in labels}
        mult = []
        for i in range(len(deg)):
            s = sum(pc[labels[j]]["size"] * pi[labels[j]] * cv[i][j]
                    for j in range(len(labels)))
            if s % W != 0:
                mismatch.append([name, "char_noninteger", i, s])
            m = s // W
            if m:
                mult.append({"row": i, "degree": deg[i], "multiplicity": m})
        assert all(x["multiplicity"] > 0 for x in mult)
        total = sum(x["degree"] * x["multiplicity"] for x in mult)
        assert total == {"27": 27, "72": 72, "45": 45}[name]
        # reconstruct pi and compare
        ok = True
        for c in labels:
            val = sum(x["multiplicity"] * cv[x["row"]][labels.index(c)] for x in mult)
            if val != pi[c]:
                ok = False
        pi_checks[name] = ok
        decomps[name] = mult

    # ---- rational point counts over extensions: sum_{m|n} m c_m vs character
    ext_mismatch = []
    n_ext = 0
    for c in labels:
        n0 = pc[c]["order"]
        for n in range(1, n0 + 1):
            n_ext += 1
            cpow = power_by_div[gcd(n, n0)][c]
            for name, field in (("27", "cycle_type_27"), ("72", "cycle_type_72"),
                                ("45", "cycle_type_45")):
                ctd = rows[c][field]
                val = sum(m * ctd.count(m) for m in set(ctd) if n % m == 0)
                # character value pi(g^n) = fixed points of g^n
                charval = rows[cpow]["fixed_" + name]
                if val != charval:
                    ext_mismatch.append([c, n, name, val, charval])

    # ---- separation power of the three scheme zeta functions
    def grouping(field):
        g = defaultdict(list)
        for c in labels:
            g[tuple(rows[c][field])].append(c)
        return g

    groups = {name: grouping(field) for name, field in
              (("27", "cycle_type_27"), ("72", "cycle_type_72"),
               ("45", "cycle_type_45"))}
    distinct = {name: len(g) for name, g in groups.items()}
    collisions = {name: sorted([sorted(v) for v in g.values() if len(v) > 1])
                  for name, g in groups.items()}
    comb_groups = defaultdict(list)
    for c in labels:
        comb_groups[(tuple(rows[c]["cycle_type_27"]),
                     tuple(rows[c]["cycle_type_72"]),
                     tuple(rows[c]["cycle_type_45"]))].append(c)
    combined_distinct = len(comb_groups)
    combined_collisions = sorted([sorted(v) for v in comb_groups.values()
                                  if len(v) > 1])
    pair_distinct = {}
    for pair, fields in (("27+72", ("cycle_type_27", "cycle_type_72")),
                         ("27+45", ("cycle_type_27", "cycle_type_45")),
                         ("72+45", ("cycle_type_72", "cycle_type_45"))):
        pg = defaultdict(list)
        for c in labels:
            pg[(tuple(rows[c][fields[0]]), tuple(rows[c][fields[1]]))].append(c)
        pair_distinct[pair] = len(pg)
    # how 72/45 refine the 27-line collisions
    refinement = []
    for c27grp in collisions["27"]:
        g72 = defaultdict(list)
        g45 = defaultdict(list)
        for c in c27grp:
            g72[tuple(rows[c]["cycle_type_72"])].append(c)
            g45[tuple(rows[c]["cycle_type_45"])].append(c)
        refinement.append({
            "ct27_collision": c27grp,
            "n_distinct_ct72": len(g72),
            "n_distinct_ct45": len(g45),
            "split_by_72": len(g72) == len(c27grp),
            "split_by_45": len(g45) == len(c27grp),
            "ct72_groups": sorted([sorted(v) for v in g72.values()]),
            "ct45_groups": sorted([sorted(v) for v in g45.values()]),
        })

    # ---- zeta functional data: total orbit counts and rational points for d=1
    checks = {
        "no_mismatch_in_cycle_types": mismatch == [],
        "all_25_classes_matched": len(rows) == 25,
        "sixer_fixed_values_match_stored": all(
            rows[c]["fixed_72"] == pc[c]["sixers_fixed"] for c in labels),
        "char_decompositions_integral": True,
        "pi27_reconstruction": pi_checks["27"],
        "pi72_reconstruction": pi_checks["72"],
        "pi45_reconstruction": pi_checks["45"],
        "pi27_is_1_plus_chi6_plus_chi20": (
            decomps["27"] == [{"row": i, "degree": deg[i], "multiplicity": 1}
                              for i in (1, 3, 11)]),
        "pi72_is_1_plus_chi6_plus_chi15_plus_chi20_plus_chi30": (
            decomps["72"] == [{"row": i, "degree": deg[i], "multiplicity": 1}
                              for i in (1, 3, 8, 11, 15)]),
        "pi45_is_1_plus_chi20_plus_chi24": (
            decomps["45"] == [{"row": i, "degree": deg[i], "multiplicity": 1}
                              for i in (1, 11, 13)]),
        "extension_point_counts_match_character_values": ext_mismatch == [],
        "all_three_zeta_functions_together_separate_25": (
            combined_distinct == 25 and combined_collisions == []),
        "cyclotomic_sign_identity_all_25_classes_x_3_schemes": sign_identity_bad == [],
    }

    out = {
        "title": "Zeta functions of the 27-line, 72-sixer and 45-tritangent W(E6)-schemes",
        "formula": "Z_{S,C}(T)=prod_m (1-T^m)^{-c_m} = (-1)^{#orbits} "
                   "prod_d Phi_d(T)^{-e_d} (standard Phi_1=T-1), "
                   "e_d=sum_{m: d|m} c_m; #S(F_{q^n})=sum_{m|n} m c_m",
        "schemes": {"27": "lines", "72": "sixers (6 pairwise skew lines)",
                    "45": "tritangent planes (3 pairwise intersecting lines)"},
        "rows": rows,
        "character_decompositions": decomps,
        "distinct_zeta_types": distinct,
        "pair_distinct": pair_distinct,
        "collisions": collisions,
        "combined_distinct": combined_distinct,
        "combined_collisions": combined_collisions,
        "refinement_of_27_collisions": refinement,
        "extension_character_checks": {"n_checked": n_ext, "mismatches": ext_mismatch},
        "checks": checks,
    }
    with open(os.path.join(OUT, "scheme_zeta_functions.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("distinct cycle types: 27:%d 72:%d 45:%d combined:%d" % (
        distinct["27"], distinct["72"], distinct["45"], combined_distinct))
    print("collisions 27:", collisions["27"])
    print("collisions 72:", collisions["72"])
    print("collisions 45:", collisions["45"])
    print("combined collisions:", combined_collisions)
    print("char decompositions:")
    for name in ("27", "72", "45"):
        print(" ", name, [(x["row"], x["degree"], x["multiplicity"])
                           for x in decomps[name]])
    print("pi_checks:", pi_checks, "ext_mismatch:", len(ext_mismatch))
    print("refinement:", [(r["ct27_collision"], r["n_distinct_ct72"],
                           r["n_distinct_ct45"]) for r in refinement])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
