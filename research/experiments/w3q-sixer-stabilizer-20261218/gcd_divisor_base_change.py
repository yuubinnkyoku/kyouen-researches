"""GCD-divisor classification of base-change correlations (K3076).

Because W(E6) has rational classes and exponent 360, the class power map depends
only on g = gcd(d,360): C^d = C^g.  Hence all base-change means M_d(S),
cross moments A_d(S,T), covariances and correlations depend only on the divisor
g of 360.

We compute for all 24 divisors g of 360:
  * the power-map image/fixed classes,
  * the same-scheme base-change correlations (K3073),
  * the cross-scheme base-change correlations (K3074),
  * sign censuses, minimum correlations and which divisors give negative values.
Also verify classpow(C,d)=classpow(C,gcd(d,360)) for all d=1..360, and consistency
with the d=2..12 tables in K3073/K3074.

Writes output/gcd_divisor_base_change.json.
"""
import json
import math
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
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

    # verify dependence only on gcd(d,360)
    dep_ok = True
    for d in range(1, 361):
        g = math.gcd(d, 360)
        for c in labels:
            if classpow(c, d) != classpow(c, g):
                dep_ok = False
    # compare classpow(g) to K3073 per_d fixed counts / K3074 d=2..12
    divs = [d for d in range(1, 361) if 360 % d == 0]
    assert len(divs) == 24

    def pi(name, c):
        return sum(1 for x in ct[name][c] if x == 1)

    def haar(w):
        return Fraction(sum(pc[c]["size"] * w[c] for c in labels), W)

    m1 = {S: haar({c: pi(S, c) for c in labels}) for S in schemes}
    v1 = {S: haar({c: pi(S, c) ** 2 for c in labels}) - m1[S] ** 2
          for S in schemes}

    per_g = {}
    for g in divs:
        pid = {S: {c: sum(m for m in ct[S][c] if g % m == 0) for c in labels}
               for S in schemes}
        md = {S: haar(pid[S]) for S in schemes}
        vd = {S: haar({c: pid[S][c] ** 2 for c in labels}) - md[S] ** 2
              for S in schemes}
        same_neg = []
        same_zero = []
        cross_neg = []
        cross_zero = []
        for S in schemes:
            A = haar({c: pi(S, c) * pid[S][c] for c in labels})
            cov = A - m1[S] * md[S]
            cr = (float(cov) / float(v1[S] * vd[S]) ** 0.5
                  if v1[S] > 0 and vd[S] > 0 else None)
            if cov < 0:
                same_neg.append([S, cr, str(cov)])
            elif cov == 0:
                same_zero.append(S)
        for S in schemes:
            for T in schemes:
                A = haar({c: pi(S, c) * pid[T][c] for c in labels})
                cov = A - m1[S] * md[T]
                cr = (float(cov) / float(v1[S] * vd[T]) ** 0.5
                      if v1[S] > 0 and vd[T] > 0 else None)
                if cov < 0:
                    cross_neg.append([S, T, cr, str(cov)])
                elif cov == 0:
                    cross_zero.append([S, T])
        cross_neg.sort(key=lambda x: x[2])
        same_neg.sort(key=lambda x: x[1])
        per_g[str(g)] = {
            "g": g,
            "image_size": len({classpow(c, g) for c in labels}),
            "same_neg_count": len(same_neg),
            "same_zero_count": len(same_zero),
            "cross_neg_count": len(cross_neg),
            "cross_zero_count": len(cross_zero),
            "same_neg": same_neg,
            "same_zero": same_zero,
            "min_same": same_neg[0] if same_neg else None,
            "min_cross": cross_neg[0] if cross_neg else None,
            "cross_neg": cross_neg,
            "cross_zero_sample": cross_zero[:5],
        }

    # consistency with K3073/K3074 for d=2..12 via g=gcd(d,360)
    cons_ok = True
    for d in range(2, 13):
        g = math.gcd(d, 360)
        pg = per_g[str(g)]
        # same-scheme negative set
        k3 = {S for S in schemes
              if float(k3073["per_d"][str(d)]["schemes"][S]["haar_cov"]) < 0}
        g3 = {x[0] for x in pg["same_neg"]}
        if k3 != g3:
            cons_ok = False
        # cross-scheme negative keys
        k4 = {key2 for key2, val in
              k3074["per_d"][str(d)]["haar_covariance"].items()
              if float(val) < 0}
        g4 = {"%s|%s" % (x[0], x[1]) for x in pg["cross_neg"]}
        if k4 != g4:
            cons_ok = False

    neg_g_same = [int(k) for k, v in per_g.items() if v["same_neg_count"]]
    neg_g_cross = [int(k) for k, v in per_g.items() if v["cross_neg_count"]]
    zero_g_cross = [int(k) for k, v in per_g.items() if v["cross_zero_count"]]
    checks = {
        "classpow_depends_only_on_gcd_d_360": dep_ok,
        "divisor_count_24": len(divs) == 24,
        "same_neg_g_set": neg_g_same == [5, 9, 10, 15, 18, 45, 90],
        "cross_neg_g_set": neg_g_cross == [5, 9, 10, 15, 18, 20, 40, 45, 90],
        "consistency_with_K3073_K3074_d2_to_12": cons_ok,
        "g45_min_same_and_cross": (
            per_g["45"]["min_same"][0] == "tri45"
            and abs(per_g["45"]["min_same"][1] - (-0.250)) < 0.001
            and abs(per_g["45"]["min_cross"][2] - (-0.295)) < 0.001),
        "g360_all_zero_cross": per_g["360"]["cross_zero_count"] == 100
            and per_g["360"]["cross_neg_count"] == 0,
        "g20_40_cross_neg_only": (
            per_g["20"]["same_neg_count"] == 0
            and per_g["40"]["same_neg_count"] == 0
            and per_g["20"]["cross_neg_count"] == 6
            and per_g["40"]["cross_neg_count"] == 6),
    }

    out = {
        "title": "GCD-divisor classification of base-change correlations for 10 natural W(E6)-sets",
        "divisors_of_360": divs,
        "per_g": per_g,
        "neg_g_same": neg_g_same,
        "neg_g_cross": neg_g_cross,
        "zero_g_cross": zero_g_cross,
        "checks": checks,
    }
    with open(os.path.join(OUT, "gcd_divisor_base_change.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")

    print("g  sameNeg crossNeg crossZero minSame minCross")
    for g in divs:
        v = per_g[str(g)]
        ms = "%.4f" % v["min_same"][1] if v["min_same"] else "-"
        mc = "%.4f" % v["min_cross"][2] if v["min_cross"] else "-"
        print("%3d %7d %8d %9d %8s %8s" % (
            g, v["same_neg_count"], v["cross_neg_count"],
            v["cross_zero_count"], ms, mc))
    print("neg g same:", neg_g_same)
    print("neg g cross:", neg_g_cross)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
