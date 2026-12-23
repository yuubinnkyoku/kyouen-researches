"""Virtual decomposition of chi_2: chi_2 = 1 + chi_20 - psi_15 (K3030).

K3029: chi_2(g)=chi_refl(g^2) is a virtual class function (not a character).
Here we decompose it in the span of the known class functions.
Define
    psi := 1 + chi_20 - chi_2.
Computed values: psi(1) = 1 + 20 - 6 = 15, <psi,psi> = 1, integer values.
Since the irreducible characters form an orthonormal basis, <psi,psi>=1 with
psi(1)=15>0 forces psi to be an irreducible character of degree 15.
Hence
    chi_2 = 1 + chi_20 - psi_15,   psi_15 irreducible of degree 15.

We also search small integer combinations of the 9 known class functions
{1,t,chi6,pi,chi20,f,chi2,chi3,chi4} (<=4 nonzero terms, coefficients +-1,+-2)
for norm 1: the only functions found are (up to sign/redundant expressions)
1, chi_6, chi_20, psi_15.

Writes output/chi2_virtual_decomposition.json.
"""
import itertools
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
W = 51840
NAMES = ["1", "t", "chi6", "pi", "chi20", "f", "chi2", "chi3", "chi4"]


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
        k = int(name[-1])
        return lambda r, k=k: r["t_prefix"][k - 1] - 1

    F = {n: mk(n) for n in NAMES}
    Fl = [F[n] for n in NAMES]

    def ip(g, h):
        return Fraction(sum(r["size"] * g(r) * h(r) for r in pc), W)

    def psi(r):
        return 1 + F["chi20"](r) - F["chi2"](r)

    pv = [psi(r) for r in pc]
    chi2 = F["chi2"]
    checks = {
        "psi_degree_15": psi(pc[0]) == 15,
        "psi_norm_1": ip(psi, psi) == 1,
        "psi_integer_values": all(isinstance(v, int) for v in pv),
        "chi2_reconstruction": all(chi2(r) == 1 + F["chi20"](r) - psi(r) for r in pc),
    }

    # search norm-1 integer combinations (up to 4 nonzero terms, coeff +-1,+-2)
    M = [[sum(r["size"] * Fl[i](r) * Fl[j](r) for r in pc) for j in range(9)]
         for i in range(9)]
    deg = [Fl[i](pc[0]) for i in range(9)]
    seen = {}
    for size in range(1, 5):
        for comb in itertools.combinations(range(9), size):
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
                    key = (d, vals)
                    seen.setdefault(key, []).append(
                        {NAMES[i]: c for i, c in zip(comb, coef)})
    degs = sorted({d for (d, _) in seen})
    checks["norm1_search_degrees_are_1_6_15_20"] = degs == [1, 6, 15, 20]
    nr = {}
    for (d, vals), ex in seen.items():
        # pick a short representative expression
        ax = min(ex, key=lambda e: sum(abs(v) for v in e.values()))
        nr[str(d)] = {"n_expressions": len(ex), "values": list(vals),
                      "example": ax}
    out = {
        "chi2_decomposition": "chi_2 = 1 + chi_20 - psi_15",
        "psi15_values": pv,
        "psi15_degree": psi(pc[0]),
        "norm1_search": {"n_distinct_functions": len(seen), "degrees": degs,
                         "by_degree": nr},
        "checks": checks,
    }
    with open(os.path.join(OUT, "chi2_virtual_decomposition.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("psi15:", pv)
    print("degree", psi(pc[0]), "norm", ip(psi, psi))
    print("norm1 search degrees:", degs, "distinct", len(seen))
    for d in degs:
        print(" deg", d, "example:", nr[str(d)]["example"])
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
