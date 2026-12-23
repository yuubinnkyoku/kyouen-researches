"""Schur functors of the reflection representation V=chi6 for partitions of 2,3,4 (K3117).

V is row 3 (the true reflection representation; reflection_row_index=3).  Row 2
is sign tensor V; odd-|lambda| Schur functors differ by the sign twist.

Using the symmetric-group character formula for Schur functors,

    ch S_lambda(V)(g) = sum_{mu partition of n} chi_lambda(mu)/z_mu * p_mu(g),

with p_mu(g)=prod p_{mu_i}(g), p_d(g)=chi6(g^d), we decompose S_lambda(V)
for all partitions lambda of n=2,3,4 (V=6-dim reflection representation).

Result (rows of irreducibles, multiplicities):
  n=2: (2)=Sym^2 V = 1+chi20(row11); (1,1)=Lambda^2 V = chi15(row6);
  n=3: (3)=chi6(row3)+chi20(row11)+chi30(row15)  [dim56];
       (2,1)=chi6(row3)+chi64(row20)               [dim70];
       (1,1,1)=chi20(row9)                         [dim20];
  n=4: (4)=chi6... Sym^4 (row set as K3112)        [dim126];
       (3,1)=chi15(row6)+chi20(row11)+chi30(row15)+chi64(row20)+chi81(row23) [dim210];
       (2,2)=1+chi20(row11)+chi24(row13)+chi60(row17) [dim105];
       (2,1,1)=chi15(row6)+chi90(row24)            [dim105];
       (1,1,1,1)=chi15(row5)                       [dim15].

Dimensions are cross-checked by the hook-content formula for GL_6.

Writes output/reflection_schur_functors.json.
"""
import json
import math
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


# symmetric group characters chi_lambda(mu) for n=2,3,4
CHARS = {
    (2,): {(2,): 1, (1, 1): 1},
    (1, 1): {(2,): -1, (1, 1): 1},
    (3,): {(3,): 1, (2, 1): 1, (1, 1, 1): 1},
    (2, 1): {(3,): -1, (2, 1): 0, (1, 1, 1): 2},
    (1, 1, 1): {(3,): 1, (2, 1): -1, (1, 1, 1): 1},
    (4,): {(4,): 1, (3, 1): 1, (2, 2): 1, (2, 1, 1): 1,
           (1, 1, 1, 1): 1},
    (3, 1): {(4,): -1, (3, 1): 0, (2, 2): -1, (2, 1, 1): 1,
             (1, 1, 1, 1): 3},
    (2, 2): {(4,): 0, (3, 1): -1, (2, 2): 2, (2, 1, 1): 0,
             (1, 1, 1, 1): 2},
    (2, 1, 1): {(4,): 1, (3, 1): 0, (2, 2): -1, (2, 1, 1): -1,
                (1, 1, 1, 1): 3},
    (1, 1, 1, 1): {(4,): -1, (3, 1): 1, (2, 2): 1, (2, 1, 1): -1,
                   (1, 1, 1, 1): 1},
}


def partitions(n, maxp=None):
    if n == 0:
        yield ()
        return
    if maxp is None or maxp > n:
        maxp = n
    for first in range(maxp, 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def zmu(mu):
    c = {}
    for x in mu:
        c[x] = c.get(x, 0) + 1
    z = 1
    for l, m in c.items():
        z *= (l ** m) * math.factorial(m)
    return z


def hook_content_dim(lam, n=6):
    """dim S_lambda(C^n) by hook-content formula."""
    # conjugate partition
    conj = [sum(1 for x in lam if x > j) for j in range(lam[0])]
    num = 1
    den = 1
    for i, rowlen in enumerate(lam):
        for j in range(rowlen):
            hook = (rowlen - j) + (conj[j] - i) - 1
            num *= (n + j - i)
            den *= hook
    return num // den


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    W = 51840
    ctbl = load("w_e6_character_table.json")
    cv = ctbl["character_values"]
    deg = ctbl["degrees"]
    zeta = load("zeta_weil_polynomials.json")["class_results"]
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

    def decomp(v):
        out = {}
        for i in range(25):
            m = sum(pc[c]["size"] * v[labels.index(c)] * cv[i][labels.index(c)]
                    for c in labels) // W
            if m:
                out[str(i)] = m
        return out

    i0 = 3
    result = {}
    for n in (2, 3, 4):
        for lam in partitions(n):
            val = [Fraction(0)] * 25
            for mu, coef in CHARS[lam].items():
                if coef == 0:
                    continue
                factor = Fraction(coef, zmu(mu))
                for j, c in enumerate(labels):
                    p = Fraction(1)
                    for part in mu:
                        p *= Fraction(cv[i0][labels.index(classpow(c, part))])
                    val[j] += factor * p
            assert all(x.denominator == 1 for x in val)
            dec = decomp([int(x) for x in val])
            dim = sum(deg[int(i)] * m for i, m in dec.items())
            result[str(lam)] = {
                "partition": list(lam),
                "decomposition": dec,
                "dim": dim,
                "hook_content_dim": hook_content_dim(lam, 6),
            }

    exp = {
        "(2,)": {"1": 1, "11": 1},
        "(1, 1)": {"6": 1},
        "(3,)": {"3": 1, "11": 1, "15": 1},
        "(2, 1)": {"3": 1, "20": 1},
        "(1, 1, 1)": {"9": 1},
        "(4,)": {"1": 1, "3": 1, "8": 1, "11": 2, "20": 1},
        "(3, 1)": {"6": 1, "11": 1, "15": 1, "20": 1, "23": 1},
        "(2, 2)": {"1": 1, "11": 1, "13": 1, "17": 1},
        "(2, 1, 1)": {"6": 1, "24": 1},
        "(1, 1, 1, 1)": {"5": 1},
    }
    checks = {
        "all_decompositions_expected": all(
            result[k]["decomposition"] == v for k, v in exp.items()),
        "all_dims_match_hook_content": all(
            result[k]["dim"] == result[k]["hook_content_dim"]
            for k in result),
        "dims_n3_56_70_20": [result[k]["dim"] for k in ("(3,)", "(2, 1)",
                                                         "(1, 1, 1)")]
            == [56, 70, 20],
        "dims_n4_126_210_105_105_15": [
            result[k]["dim"] for k in
            ("(4,)", "(3, 1)", "(2, 2)", "(2, 1, 1)", "(1, 1, 1, 1)")]
            == [126, 210, 105, 105, 15],
        "S21_is_row3_plus_row20": result["(2, 1)"]["decomposition"] == {
            "3": 1, "20": 1},
    }
    out = {
        "title": "Schur functors of the reflection representation of W(E6), partitions of 2,3,4",
        "results": result,
        "checks": checks,
    }
    with open(os.path.join(OUT, "reflection_schur_functors.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for k in result:
        print(k, result[k]["dim"], result[k]["decomposition"])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
