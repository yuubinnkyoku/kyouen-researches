"""Order vs trace as conditioning invariants for configuration counts (K3114).

K3110 computed eta^2(X_S; trace) = Var(E[X_S|trace])/Var(X_S) at Haar and q=2.
Here we compare with conditioning on the element order, and on the joint
(trace, order):

  * order explains MORE than trace for ds36 and tri45;
  * trace explains MORE than order for lines27, sixers72, int135/flags135,
    skew216, pairs351, sixerline432/dsline432;
  * q=2 order improves strongly (e.g. tri45 .678 -> .790; sixerline .319 -> .649)
    but trace is still larger for most schemes;
  * joint (trace,order) has 21 buckets (25 classes; collisions C4/C18,
    C7/C12/C21, C10/C22); eta^2_joint >= max(eta^2_trace, eta^2_order).

Writes output/trace_order_conditional_variance.json.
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

    def eta(S, w, keyfn):
        m = sum(w[c] * pi(S, c) for c in labels)
        m2 = sum(w[c] * pi(S, c) ** 2 for c in labels)
        vx = m2 - m * m
        by = {}
        for c in labels:
            if w[c]:
                k = keyfn(c)
                by.setdefault(k, []).append(c)
        vm = Fraction(0)
        for k, cls in by.items():
            wt = sum(w[c] for c in cls)
            cm = sum(w[c] * pi(S, c) for c in cls) / wt
            vm += wt * (cm - m) ** 2
        return vm / vx if vx else Fraction(0)

    res = {}
    for S in schemes:
        res[S] = {}
        for reg, w in weights.items():
            et = eta(S, w, lambda c: pc[c]["trace"])
            eo = eta(S, w, lambda c: pc[c]["order"])
            ej = eta(S, w, lambda c: (pc[c]["trace"], pc[c]["order"]))
            res[S][reg] = {
                "eta2_trace": str(et),
                "eta2_order": str(eo),
                "eta2_joint": str(ej),
            }
    buckets = {}
    for c in labels:
        k = str((pc[c]["trace"], pc[c]["order"]))
        buckets.setdefault(k, []).append(c)
    collisions = sorted([sorted(v) for v in buckets.values() if len(v) > 1])

    tr_better = [S for S in schemes
                 if Fraction(res[S]["Haar"]["eta2_trace"])
                 > Fraction(res[S]["Haar"]["eta2_order"])]
    ord_better = [S for S in schemes
                  if Fraction(res[S]["Haar"]["eta2_order"])
                  > Fraction(res[S]["Haar"]["eta2_trace"])]
    checks = {
        "joint_ge_both_all": all(
            Fraction(res[S][reg]["eta2_joint"]) >= max(
                Fraction(res[S][reg]["eta2_trace"]),
                Fraction(res[S][reg]["eta2_order"]))
            for S in schemes for reg in ("Haar", "q2")),
        "21_joint_buckets_collisions": (
            len(buckets) == 21
            and collisions == [["C10", "C22"], ["C4", "C18"],
                               ["C7", "C12", "C21"]]
            or (len(buckets) == 21
                and [sorted(v) for v in collisions]
                == [["C10", "C22"], ["C12", "C21", "C7"],
                    ["C18", "C4"]])),
        "Haar_order_better_only_ds36_tri45": (
            ord_better == ["ds36", "tri45"]
            and len(tr_better) == 8),
        "q2_order_better_only_ds_tri_int_flags": (
            [S for S in schemes
             if Fraction(res[S]["q2"]["eta2_order"])
             > Fraction(res[S]["q2"]["eta2_trace"])]
            == ["ds36", "tri45", "int135", "flags135"]),
        "flags_eq_int_all": all(res["flags135"][reg] == res["int135"][reg]
                                for reg in ("Haar", "q2")),
        "sixerline_eq_dsline_all": all(
            res["sixerline432"][reg] == res["dsline432"][reg]
            for reg in ("Haar", "q2")),
    }
    out = {
        "title": "Order vs trace as conditioning invariants for configuration counts",
        "per_scheme": res,
        "trace_better_Haar": tr_better,
        "order_better_Haar": ord_better,
        "joint_buckets": buckets,
        "joint_collisions": collisions,
        "checks": checks,
    }
    with open(os.path.join(OUT, "trace_order_conditional_variance.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for S in schemes:
        print("%-14s Haar trace %s order %s joint %s" % (
            S, res[S]["Haar"]["eta2_trace"], res[S]["Haar"]["eta2_order"],
            res[S]["Haar"]["eta2_joint"]))
    print("order better Haar", ord_better, "trace better Haar", tr_better)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
