"""The sixers_fixed class function is a transitive permutation character of degree 72 (K3026).

field_spectrum.json has `sixers_fixed` for every W(E6) class: values
f = [72, 12, 0, 0, 2, 12, 0, 0, 6, ..., 30, ...].  It is a nonnegative integer
class function with f(C1) = 72, and:

    <f, 1> = 1       (transitive: one orbit on a 72-element set of sixers)
    <f, f> = 5       (5 irreducible constituents, multiplicity total 5)
    <f, chi_6> = 1,  <f, chi_20> = 1       (K3022, K3025)
    <f, pi> = 3      (pi = 1 + chi_6 + chi_20, K3025)

Hence rho := f - pi satisfies rho(1) = 72 - 27 = 45, rho orthogonal to
1, chi_6, chi_20 and <rho, rho> = 2: rho is a sum of two distinct irreducible
characters of total degree 45.  So

    f = 1 + chi_6 + chi_20 + rho,   <rho,rho> = 2,  rho(1) = 45.

Writes output/sixers_perm_character_check.json.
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

    def f(r):
        return r["sixers_fixed"]

    def pi(r):
        return r["cycle_type_27"].count(1)

    def chi6(r):
        return r["trace"] - 1

    def chi20(r):
        return pi(r) - r["trace"]

    def rho(r):
        return f(r) - pi(r)

    def ip(g, h):
        return Fraction(sum(r["size"] * g(r) * h(r) for r in pc), W)

    one = lambda r: 1
    vals_f = [f(r) for r in pc]
    vals_rho = [rho(r) for r in pc]
    checks = {
        "f_degree_72": f(pc[0]) == 72,
        "f_nonnegative_integer": all(isinstance(v, int) and v >= 0 for v in vals_f),
        "f_transitive_inner_1_1": ip(f, one) == 1,
        "f_norm_5": ip(f, f) == 5,
        "f_chi6_1": ip(f, chi6) == 1,
        "f_chi20_1": ip(f, chi20) == 1,
        "f_pi_3": ip(f, pi) == 3,
        "f_t_2": ip(f, lambda r: r["trace"]) == 2,
        "rho_degree_45": rho(pc[0]) == 45,
        "rho_orthogonal_1_chi6_chi20": (ip(rho, one) == 0 and ip(rho, chi6) == 0
                                        and ip(rho, chi20) == 0),
        "rho_norm_2": ip(rho, rho) == 2,
    }
    out = {
        "f": "sixers_fixed (degree 72 permutation character)",
        "inner_products": {
            "f_1": str(ip(f, one)), "f_f": str(ip(f, f)),
            "f_chi6": str(ip(f, chi6)), "f_chi20": str(ip(f, chi20)),
            "f_pi": str(ip(f, pi)),
            "f_t": str(ip(f, lambda r: r["trace"])),
            "rho_rho": str(ip(rho, rho)),
            "rho_1": str(ip(rho, one)),
        },
        "f_values": vals_f,
        "rho_values": vals_rho,
        "rho_degree": rho(pc[0]),
        "checks": checks,
    }
    with open(os.path.join(OUT, "sixers_perm_character_check.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("inner products:", out["inner_products"])
    print("rho degree:", rho(pc[0]), "rho values:", vals_rho)
    print("checks all true:", all(checks.values()))


if __name__ == "__main__":
    main()
