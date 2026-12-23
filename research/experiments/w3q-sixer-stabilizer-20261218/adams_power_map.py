"""Adams / power-map operators on W(E6) class functions and the origin of negative
base-change correlations (K3075).

For d>=1 define T_d on class functions by (T_d f)(C) = f(C^d).  T_d is the
d-th Adams operation on the representation ring (evaluated on classes); T_d T_e =
T_{de}.  We compute:

  * the class power map C -> C^d for d=2..12 (via order, trace_word, 27-line cycle
    type); image size (=rank of T_d) and fixed classes;
  * the 25x25 integer matrix A_d on irreducible characters:
        T_d chi_i = sum_j A_d[i][j] chi_j,
    and verify A_e A_d = A_{de} for de <= 12 and rank(A_d)=image size;
  * for each natural W(E6)-set S, the decomposition of the lag-d permutation
        character  pi_S(C^d) = sum_j n_d(S)[j] chi_j
    (coefficients may be NEGATIVE; e.g. for d=5 the sixer image has chi24 mult -10);
  * the exact identity for the base-change covariance (K3074):
        Cov_d(S,T) = sum_{j != trivial} m_1(S)[j] * n_d(T)[j],
    checking all 1100 pairs, and the contribution breakdown for the worst cell
    d=5 tri45 -> sixers72: chi20 (+1) and chi24 (-10) give -9.

Writes output/adams_power_map.json.
"""
import json
import math
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840
DS = list(range(2, 13))
TRIV = 1  # row 0 = sign (det), row 1 = trivial


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    ctbl = load("w_e6_character_table.json")
    cv = ctbl["character_values"]
    deg = ctbl["degrees"]
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]
    zeta = load("zeta_weil_polynomials.json")["class_results"]
    k3073 = load("base_change_correlation.json")
    k3074 = load("base_change_cross_correlation.json")

    key = {(pc[c]["order"], pc[c]["trace"], tuple(pc[c]["cycle_type_27"])): c
           for c in labels}

    def pow_ct(ctd, d):
        out = []
        for L in ctd:
            g = math.gcd(L, d)
            out += [L // g] * g
        return tuple(sorted(out, reverse=True))

    def classpow(c, d):
        e = pc[c]
        tr = zeta[c]["trace_word"]
        td = tr[(d - 1) % len(tr)]
        order = e["order"] // math.gcd(e["order"], d)
        return key[(order, td, pow_ct(e["cycle_type_27"], d))]

    cp = {(c, d): classpow(c, d) for c in labels for d in DS}

    def pi(name, c):
        return sum(1 for x in ct[name][c] if x == 1)

    # m1[S] = decomposition of pi_S (from census character_decompositions)
    m1 = {}
    for S in schemes:
        v = [0] * 25
        for item in cen["character_decompositions"][S]:
            v[item["row"]] = item["multiplicity"]
        m1[S] = v

    # inner product of class functions (values by class)
    def inner(f, g):
        return sum(pc[c]["size"] * f[c] * g[c] for c in labels)

    def decomp(f):
        out = []
        for i in range(25):
            vals = {c: cv[i][labels.index(c)] for c in labels}
            s = inner(f, vals)
            assert s % W == 0
            out.append(s // W)
        return out

    # A_d matrices on irreducibles: T_d chi_i = sum_j A_d[i][j] chi_j
    A = {}
    for d in DS:
        mat = []
        for i in range(25):
            f = {c: cv[i][labels.index(c)] for c in labels}
            g = {c: f[cp[(c, d)]] for c in labels}
            mat.append(decomp(g))
        A[d] = mat

    # n_d(S) = decomposition of pi_S(C^d)
    n = {}
    for d in DS:
        for S in schemes:
            f = {c: pi(S, cp[(c, d)]) for c in labels}
            nd = decomp(f)
            # direct check: n_d(S) = m1(S) @ A_d
            via_m = [sum(m1[S][i] * A[d][i][j] for i in range(25))
                     for j in range(25)]
            assert nd == via_m, (d, S)
            n[(d, S)] = nd

    # ranks of A_d (Fraction Gaussian elimination)
    def rank(mat):
        rows = [[Fraction(x) for x in row] for row in mat]
        r = 0
        for col in range(25):
            piv = None
            for i in range(r, 25):
                if rows[i][col] != 0:
                    piv = i
                    break
            if piv is None:
                continue
            rows[r], rows[piv] = rows[piv], rows[r]
            pv = rows[r][col]
            rows[r] = [x / pv for x in rows[r]]
            for i in range(25):
                if i != r and rows[i][col] != 0:
                    fac = rows[i][col]
                    rows[i] = [rows[i][j] - fac * rows[r][j] for j in range(25)]
            r += 1
        return r

    image_size = {d: len({cp[(c, d)] for c in labels}) for d in DS}
    rank_A = {d: rank(A[d]) for d in DS}
    fixed = {d: sum(1 for c in labels if cp[(c, d)] == c) for d in DS}

    # composition A_e A_d = A_{de}
    def mm(X, Y):
        return [[sum(X[i][k] * Y[k][j] for k in range(25)) for j in range(25)]
                for i in range(25)]

    comp_ok = True
    for d in DS:
        for e in DS:
            if d * e <= 12:
                if mm(A[e], A[d]) != A[d * e]:
                    comp_ok = False

    # covariance dot formula vs K3074
    dot_bad = 0
    for d in DS:
        for S in schemes:
            for T in schemes:
                pred = sum(m1[S][j] * n[(d, T)][j] for j in range(25) if j != TRIV)
                target = Fraction(k3074["per_d"][str(d)]["haar_covariance"][
                    "%s|%s" % (S, T)])
                if pred != target:
                    dot_bad += 1

    # trivial multiplicity vs K3073 mean
    mean_bad = 0
    for d in DS:
        for S in schemes:
            target = Fraction(k3073["per_d"][str(d)]["schemes"][S]["haar_mean_d"])
            if n[(d, S)][TRIV] != target:
                mean_bad += 1

    # negative coefficients
    neg_counts = {d: {S: sum(1 for x in n[(d, S)] if x < 0) for S in schemes}
                  for d in DS}
    neg_entries_A = {d: sum(1 for row in A[d] for x in row if x < 0) for d in DS}
    neg_carriers = {}
    for d in DS:
        cc = []
        for j in range(25):
            vals = [n[(d, S)][j] for S in schemes]
            if any(x < 0 for x in vals):
                cc.append({"row": j, "degree": deg[j],
                           "min": min(vals), "max": max(vals),
                           "n_negative": sum(1 for x in vals if x < 0)})
        neg_carriers[str(d)] = cc

    # contributions for worst K3074 cell (and a few others)
    contrib_cases = []
    for d, S, T in [(5, "tri45", "sixers72"), (5, "tri45", "skew216"),
                    (5, "int135", "sixers72"), (9, "lines27", "skew216"),
                    (10, "tri45", "sixers72")]:
        terms = []
        for j in range(25):
            prod = m1[S][j] * n[(d, T)][j]
            if prod:
                terms.append({"row": j, "degree": deg[j], "m1_S": m1[S][j],
                              "n_d_T": n[(d, T)][j], "product": prod})
        cov = Fraction(k3074["per_d"][str(d)]["haar_covariance"][
            "%s|%s" % (S, T)])
        contrib_cases.append({"d": d, "S": S, "T": T, "cov": str(cov),
                              "terms": terms})

    checks = {
        "image_sizes": image_size == {2: 11, 3: 13, 4: 7, 5: 23, 6: 6, 7: 25,
                                      8: 6, 9: 12, 10: 10, 11: 25, 12: 4},
        "rank_A_equals_image_size": rank_A == image_size,
        "composition_Ae_Ad_eq_A_de": comp_ok,
        "cov_dot_formula_all_1100": dot_bad == 0,
        "trivial_mult_equals_K3073_mean": mean_bad == 0,
        "d7_d11_A_identity_neg0": all(
            neg_entries_A[d] == 0 and A[d] == [[1 if i == j else 0 for j in range(25)]
                                                for i in range(25)]
            for d in (7, 11)),
        "worst_case_contrib_tri_sixers_d5": (
            contrib_cases[0]["cov"] == "-9"
            and any(t["row"] == 11 and t["product"] == 1
                    for t in contrib_cases[0]["terms"])
            and any(t["row"] == 13 and t["product"] == -10
                    for t in contrib_cases[0]["terms"])),
    }

    out = {
        "title": "Adams/power-map operators on W(E6) class functions and negative base-change correlations",
        "d_values": DS,
        "character_rows": {"row0": "sign/det", "row1": "trivial"},
        "image_size": image_size,
        "rank_A": rank_A,
        "fixed_classes": fixed,
        "A_d": {str(d): A[d] for d in DS},
        "n_d_decompositions": {str(d): {S: n[(d, S)] for S in schemes}
                                for d in DS},
        "m1_decompositions": {S: m1[S] for S in schemes},
        "negative_counts_n_d": neg_counts,
        "negative_entries_A": neg_entries_A,
        "negative_carriers": neg_carriers,
        "top_case_contributions": contrib_cases,
        "checks": checks,
    }
    with open(os.path.join(OUT, "adams_power_map.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("image_size", image_size)
    print("rank_A", rank_A, "fixed", fixed)
    print("negative entries in A_d:", neg_entries_A)
    print("negative counts n_d (sum over schemes):",
          {d: sum(neg_counts[d].values()) for d in DS})
    for c in contrib_cases[:3]:
        print("case", c["d"], c["S"], "->", c["T"], "cov", c["cov"],
              "terms", [(t["row"], t["degree"], t["product"]) for t in c["terms"]])
    print("dot_bad", dot_bad, "mean_bad", mean_bad)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
