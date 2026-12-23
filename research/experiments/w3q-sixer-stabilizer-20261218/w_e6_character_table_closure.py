"""Complete W(E6) irreducible character table recovered by character-ring closure (K3036).

Starting set (14 irreducible characters):
    the 7 from K3022/K3030/K3034: 1, chi6, psi15, chi15a, chi20, chi30, chi81
    and their 7 sign twists (K3035).

Closure: for every pair (a,b) of known irreducible characters take the pointwise
product (tensor product character), expand in the current orthonormal set by inner
products, and inspect the residual.  Residuals with norm 1 and positive degree are
new irreducible characters.  Iterating:

    iter 1: new degrees 60, 64
    iter 2: new degrees 20, 24, 60, 64, 80, 90
    iter 3: new degrees 10, 24, 60
    -> closed: 25 irreducible characters.

Final degree multiset (25):
    1,1, 6,6, 10, 15,15,15,15, 20,20,20, 24,24, 30,30,
    60,60,60, 64,64, 80, 81,81, 90
  sum of squares = 51840 = |W(E6)|,  sum of degrees = 892 = #involutions (K3033).
The 25 characters are orthonormal (by construction and checked).

Writes output/w_e6_character_table.json (degrees, character values 25x25, checks).
"""
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840


def main():
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    pc = fs["per_class"]
    labels = [r["short_label"] for r in pc]
    sign = json.load(open(os.path.join(OUT, "sign_character_and_twists.json"),
                           encoding="utf-8"))["sign"]

    one = [1] * 25
    chi6 = [r["trace"] - 1 for r in pc]
    psi15 = [1 + (r["cycle_type_27"].count(1) - r["trace"]) - (r["t_prefix"][1] - 1)
             for r in pc]
    chi15a = [-r["abcd"][0] for r in pc]
    chi20 = [r["cycle_type_27"].count(1) - r["trace"] for r in pc]
    chi30 = [r["sixers_fixed"] - r["cycle_type_27"].count(1) + r["abcd"][0]
             for r in pc]
    chi81 = [r["abcd"][1] for r in pc]
    base = {"1": one, "chi6": chi6, "psi15": psi15, "chi15a": chi15a,
            "chi20": chi20, "chi30": chi30, "chi81": chi81}
    S = dict(base)
    for k, v in base.items():
        S[k + "_s"] = [sign[l] * x for l, x in zip(labels, v)]

    def ip(a, b):
        return Fraction(sum(r["size"] * x * y for r, x, y in zip(pc, a, b)), W)

    iter_new = []
    while True:
        names = list(S)
        new = []
        for i in range(len(names)):
            for j in range(i, len(names)):
                P = [a * b for a, b in zip(S[names[i]], S[names[j]])]
                res = P[:]
                for n in names:
                    m = ip(P, S[n])
                    if m:
                        for k in range(25):
                            res[k] -= int(m) * S[n][k]
                if ip(res, res) == 1:
                    deg = res[0]
                    if deg < 0:
                        res = [-x for x in res]
                        deg = -deg
                    if not any(S[n] == res for n in names) \
                            and not any(v == res for _, v in new):
                        new.append((deg, res))
        if not new:
            break
        iter_new.append(sorted(deg for deg, _ in new))
        for deg, v in new:
            if not any(S[n] == v for n in S):
                S["deg%d_%d" % (deg, len(S))] = v

    chars = sorted(S.values(), key=lambda v: (v[0], v))
    degrees = [v[0] for v in chars]
    orthonormal = all(ip(chars[i], chars[j]) == (1 if i == j else 0)
                      for i in range(len(chars)) for j in range(len(chars)))
    checks = {
        "closed_at_25_irreducibles": len(chars) == 25,
        "degrees_expected": degrees == [1, 1, 6, 6, 10, 15, 15, 15, 15, 20, 20, 20,
                                         24, 24, 30, 30, 60, 60, 60, 64, 64, 80,
                                         81, 81, 90],
        "sum_of_squares_51840": sum(d * d for d in degrees) == 51840,
        "sum_of_degrees_892_involutions": sum(degrees) == 892,
        "orthonormal": orthonormal,
        "25_columns_25_rows": len(chars) == 25 and all(len(c) == 25 for c in chars),
    }
    out = {
        "labels": labels,
        "degrees": degrees,
        "n_irreducibles": len(chars),
        "iterations_new_degrees": iter_new,
        "character_values": [[int(x) for x in v] for v in chars],
        "checks": checks,
    }
    with open(os.path.join(OUT, "w_e6_character_table.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("irreducibles", len(chars), "degrees", degrees)
    print("sum", sum(degrees), "sumsq", sum(d * d for d in degrees))
    print("iterations", iter_new)
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
