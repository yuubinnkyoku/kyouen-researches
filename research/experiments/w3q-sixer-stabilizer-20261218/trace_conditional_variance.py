"""Variance of configuration point counts explained by the Frobenius trace (K3108).

Using the 25 W(E6) classes with sizes, trace t and fixed-point counts pi_S, we
compute for each S (Haar weights |C|/|W| and q=2 weights |C|P_C(2)/(16|W|)):

  * conditional means E[X_S | t] and trace-bucket weights;
  * the correlation ratio eta^2 = Var(E[X|t]) / Var(X) (nonlinear trace info);
  * the linear R^2 = Cov(X,t)^2/(Var(X) Var(t)) (from K3070 covariances).

Trace explains a large, strongly nonlinear part of Var(X_S):
  Haar eta^2:  lines .7729, ds .3127, tri .3654, sixers .5027, int/flags .6628,
               skew .6737, pairs .7396, sixerline/dsline .8853;
  q=2 eta^2:   lines .8331, ds .4943, tri .4120, sixers .7370, int/flags .6303,
               skew .8719, pairs .8289, sixerline/dsline .9672.
Linear R^2 is often 0 (ds, tri at Haar) or 1/2 (lines) etc, much smaller than eta^2.

Writes output/trace_conditional_variance.json.
"""
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    W = 51840
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]

    def pi(S, c):
        return sum(1 for x in ct[S][c] if x == 1)

    def P(c, q):
        a, b, cc, d = pc[c]["abcd"]
        return q ** 4 + a * q ** 3 + b * q ** 2 + cc * q + d

    weights = {
        "Haar": {c: Fraction(pc[c]["size"], W) for c in labels},
        "q2": {c: Fraction(pc[c]["size"] * P(c, 2), W * 16) for c in labels},
    }
    assert all(sum(w.values()) == 1 for w in weights.values())
    out = {}
    for S in schemes:
        per = {}
        for reg, w in weights.items():
            m = sum(w[c] * pi(S, c) for c in labels)
            m2 = sum(w[c] * pi(S, c) ** 2 for c in labels)
            vx = m2 - m * m
            mt = sum(w[c] * pc[c]["trace"] for c in labels)
            mt2 = sum(w[c] * pc[c]["trace"] ** 2 for c in labels)
            vt = mt2 - mt * mt
            cov = sum(w[c] * pi(S, c) * pc[c]["trace"] for c in labels) - m * mt
            r2 = cov * cov / (vx * vt) if vx and vt else Fraction(0)
            by = {}
            for c in labels:
                if w[c]:
                    by.setdefault(pc[c]["trace"], []).append(c)
            cm = {}
            tw = {}
            for t, cls in sorted(by.items()):
                wt = sum(w[c] for c in cls)
                tw[str(t)] = str(wt)
                cm[str(t)] = str(sum(w[c] * pi(S, c) for c in cls) / wt)
            vm = sum(Fraction(tw[str(t)]) * (Fraction(cm[str(t)]) - m) ** 2
                     for t in cm)
            eta2 = vm / vx if vx else Fraction(0)
            per[reg] = {
                "mean": str(m),
                "var_X": str(vx),
                "var_trace": str(vt),
                "cov_X_trace": str(cov),
                "linear_R2": str(r2),
                "eta2": str(eta2),
                "conditional_mean": cm,
                "trace_bucket_weight": tw,
            }
        out[S] = per

    exp_haar = {
        "lines27": "86984375/112540428", "ds36": "8798102/28135107",
        "tri45": "41123105/112540428", "sixers72": "15874/31577",
        "int135": "130527559/196945749", "skew216": "15509114/23019633",
        "pairs351": "44816215/60598692", "flags135": "130527559/196945749",
        "sixerline432": "2014/2275", "dsline432": "2014/2275",
    }
    exp_q2 = {
        "lines27": "2117862323/2542130640", "ds36": "76793093/155352428",
        "tri45": "35050147/85078000", "sixers72": "10726751/14554415",
        "int135": "712185809/1129835840", "skew216": "136310117/156330825",
        "pairs351": "7021462253/8471246845", "flags135": "712185809/1129835840",
        "sixerline432": "47077/48675", "dsline432": "47077/48675",
    }
    checks = {
        "eta2_Haar_expected": all(out[S]["Haar"]["eta2"] == exp_haar[S]
                                  for S in schemes),
        "eta2_q2_expected": all(out[S]["q2"]["eta2"] == exp_q2[S]
                                for S in schemes),
        "eta2_ge_R2_all": all(
            Fraction(out[S][reg]["eta2"]) >= Fraction(out[S][reg]["linear_R2"])
            for S in schemes for reg in ("Haar", "q2")),
        "flags_eq_int": all(out["flags135"][reg] == out["int135"][reg]
                            for reg in ("Haar", "q2")),
        "sixerline_eq_dsline": all(out["sixerline432"][reg]
                                   == out["dsline432"][reg]
                                   for reg in ("Haar", "q2")),
        "ds_tri_Haar_linear_R2_zero": (
            out["ds36"]["Haar"]["linear_R2"] == "0"
            and out["tri45"]["Haar"]["linear_R2"] == "0"),
    }
    res = {
        "title": "Variance of configuration counts explained by trace (Haar and q=2)",
        "per_scheme": out,
        "checks": checks,
    }
    with open(os.path.join(OUT, "trace_conditional_variance.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for S in schemes:
        print("%-14s Haar eta2 %s q2 eta2 %s" % (
            S, out[S]["Haar"]["eta2"], out[S]["q2"]["eta2"]))
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return res


if __name__ == "__main__":
    main()
