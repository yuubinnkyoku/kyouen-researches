"""The abcd coefficients of P_C(q) give new irreducible characters; f = 1+chi6+chi15a+chi20+chi30 (K3034).

field_spectrum.json stores for each W(E6) class C the polynomial coefficients
    P_C(q) = q^4 + a q^3 + b q^2 + c q + d
as `abcd` = [a, b, c, d].  These are class functions of W(E6):
    a = coef0 (norm 1, a(1) = -15)  ->  chi_15a := -a is irreducible of degree 15,
    b = coef1 (norm 1, b(1) = 81)   ->  chi_81 := b irreducible of degree 81,
    c = coef2 (norm 3, c(1) = -185),
    d = coef3 (norm 4, d(1) = 150).

Extending the 9 known class functions by a,b,c,d and searching norm-1 integer
combinations (<=4 terms, coefficients +-1,+-2) gives 7 distinct irreducible
functions with degrees 1, 6, 15, 15, 20, 30, 81:
    1, chi_6 (K3022), psi_15 (K3030), chi_15a = -a, chi_20 (K3025),
    chi_30 := f - pi + a,  chi_81 = b.
In particular the sixers permutation character f (K3026) decomposes completely:
    f = 1 + chi_6 + chi_15a + chi_20 + chi_30    (degrees 1+6+15+20+30 = 72).
(So rho = f - pi = chi_15a + chi_30, degree 45, norm 2 -- K3026.)

Writes output/abcd_coefficients_characters.json.
"""
import itertools
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840
NAMES = ["1", "t", "chi6", "pi", "chi20", "f", "chi2", "chi3", "chi4",
         "coef0", "coef1", "coef2", "coef3"]


def main():
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    pc = fs["per_class"]

    def mk(name):
        if name == "1":
            return lambda r: 1
        if name == "t":
            return lambda r: r["trace"]
        if name == "chi6":
            return lambda r: r["trace"] - 1
        if name == "pi":
            return lambda r: r["cycle_type_27"].count(1)
        if name == "chi20":
            return lambda r: r["cycle_type_27"].count(1) - r["trace"]
        if name == "f":
            return lambda r: r["sixers_fixed"]
        if name in ("chi2", "chi3", "chi4"):
            k = int(name[-1])
            return lambda r, k=k: r["t_prefix"][k - 1] - 1
        i = int(name[-1])
        return lambda r, i=i: r["abcd"][i]

    F = {n: mk(n) for n in NAMES}
    Fl = [F[n] for n in NAMES]

    def ip(g, h):
        return Fraction(sum(r["size"] * g(r) * h(r) for r in pc), W)

    chi15a = lambda r: -F["coef0"](r)
    chi81 = F["coef1"]
    chi30 = lambda r: F["f"](r) - F["pi"](r) + F["coef0"](r)

    fvals = [F["f"](r) for r in pc]
    decomp_ok = all(
        F["f"](r) == 1 + F["chi6"](r) + chi15a(r) + F["chi20"](r) + chi30(r)
        for r in pc)

    # norm-1 integer combination search over the 13 functions
    M = [[sum(r["size"] * Fl[i](r) * Fl[j](r) for r in pc) for j in range(13)]
         for i in range(13)]
    deg = [Fl[i](pc[0]) for i in range(13)]
    seen = {}
    for size in range(1, 5):
        for comb in itertools.combinations(range(13), size):
            for coef in itertools.product((1, -1, 2, -2), repeat=size):
                n = 0
                d = 0
                for i, c in zip(comb, coef):
                    n += c * c * M[i][i]
                    d += c * deg[i]
                    for j, c2 in zip(comb, coef):
                        if i < j:
                            n += 2 * c * c2 * M[i][j]
                if n == W and d > 0:
                    vals = tuple(sum(c * Fl[i](r) for i, c in zip(comb, coef))
                                 for r in pc)
                    if (d, vals) not in seen:
                        seen[(d, vals)] = {NAMES[i]: c for i, c in zip(comb, coef)}
    degs = sorted({d for (d, _) in seen})

    checks = {
        "chi15a_norm1_degree15": ip(chi15a, chi15a) == 1 and chi15a(pc[0]) == 15,
        "chi81_norm1_degree81": ip(chi81, chi81) == 1 and chi81(pc[0]) == 81,
        "chi30_norm1_degree30": ip(chi30, chi30) == 1 and chi30(pc[0]) == 30,
        "chi15a_distinct_from_psi15": any(
            chi15a(r) != 1 + F["chi20"](r) - F["chi2"](r) for r in pc),
        "sixers_f_decomposes_fully": decomp_ok,
        "norm1_search_degrees": degs == [1, 6, 15, 20, 30, 81],
        "norm1_search_7_functions": len(seen) == 7,
        "all_integer": all(isinstance(chi30(r), int) for r in pc)
                       and all(isinstance(chi15a(r), int) for r in pc),
    }
    out = {
        "chi15a_values": [chi15a(r) for r in pc],
        "chi81_values": [chi81(r) for r in pc],
        "chi30_values": [chi30(r) for r in pc],
        "sixers_decomposition": "f = 1 + chi6 + chi15a + chi20 + chi30",
        "norm1_search": {
            "degrees": degs,
            "n_functions": len(seen),
            "expressions": {str(d): [expr for (dd, v), expr in seen.items()
                                     if dd == d] for d in degs},
        },
        "checks": checks,
    }
    with open(os.path.join(OUT, "abcd_coefficients_characters.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("chi15a degree", chi15a(pc[0]), "norm", ip(chi15a, chi15a))
    print("chi81 degree", chi81(pc[0]), "norm", ip(chi81, chi81))
    print("chi30 degree", chi30(pc[0]), "norm", ip(chi30, chi30))
    print("sixers decomposition ok:", decomp_ok)
    print("norm1 search degrees:", degs, "n", len(seen))
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
