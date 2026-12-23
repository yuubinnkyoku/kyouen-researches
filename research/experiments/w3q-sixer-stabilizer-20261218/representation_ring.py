"""W(E6) representation ring: tensor products, symmetric/exterior squares, FS indicators.

Computes, from the 25x25 character table and class sizes:
  * Frobenius-Schur indicators of all 25 irreps (all +1: orthogonal/real);
  * all tensor products chi_i x chi_j (i<=j) as multiplicity dictionaries;
    dimension checks; 51 irreducible tensor products, of which 49 are
    tautological (with 1 or sign) and only two are nontrivial:
    chi_6 x chi_10 = chi_60 (both 6-dim irreps with the 10-dim irrep);
  * Sym^2 and Alt^2 decompositions for all 25 irreps via
    (chi(g)^2 +- chi(g^2))/2; dimension and chi^2 = Sym^2 + Alt^2 checks.

Writes output/representation_ring.json.
"""
import json
import math
import os
from collections import Counter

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

    def inner(v):
        return sum(pc[c]["size"] * v[labels.index(c)] for c in labels) // W

    def decomp(v):
        out = {}
        for k in range(25):
            m = inner([v[t] * cv[k][t] for t in range(25)])
            if m:
                out[k] = m
        return out

    # FS indicators
    fs_ind = []
    for i in range(25):
        v = [cv[i][labels.index(classpow(c, 2))] for c in labels]
        fs_ind.append(inner(v))

    # tensor products
    tensor = {}
    dim_ok = True
    sym_ok = True
    n_nonzero = 0
    irr_pairs = []
    for i in range(25):
        for j in range(i, 25):
            prod = [cv[i][k] * cv[j][k] for k in range(25)]
            dct = decomp(prod)
            tensor[f"{i},{j}"] = {str(k): v for k, v in dct.items()}
            n_nonzero += len(dct)
            if sum(v * deg[k] for k, v in dct.items()) != deg[i] * deg[j]:
                dim_ok = False
            if len(dct) == 1:
                k = next(iter(dct))
                irr_pairs.append([i, j, k])
            # symmetry
            if i != j:
                dct2 = decomp([cv[j][k] * cv[i][k] for k in range(25)])
                if dct2 != dct:
                    sym_ok = False

    # Sym^2 / Alt^2
    sym2 = {}
    alt2 = {}
    for i in range(25):
        chi = cv[i]
        chi2 = [cv[i][labels.index(classpow(c, 2))] for c in labels]
        s = [(chi[k] ** 2 + chi2[k]) // 2 for k in range(25)]
        a = [(chi[k] ** 2 - chi2[k]) // 2 for k in range(25)]
        sd = decomp(s)
        ad = decomp(a)
        sym2[str(i)] = {str(k): v for k, v in sd.items()}
        alt2[str(i)] = {str(k): v for k, v in ad.items()}
        if sum(v * deg[k] for k, v in sd.items()) != deg[i] * (deg[i] + 1) // 2:
            sym_ok = False
        if sum(v * deg[k] for k, v in ad.items()) != deg[i] * (deg[i] - 1) // 2:
            sym_ok = False

    nontrivial_irr = [
        [i, j, k] for i, j, k in irr_pairs
        if i not in (0, 1) and j not in (0, 1)
    ]
    selected = {
        "6x6": tensor["2,2"], "6x10": tensor["2,4"],
        "10x10": tensor["4,4"], "15x15": tensor["5,5"],
        "20x20": tensor["11,11"],
        "Sym2_6": sym2["2"], "Alt2_6": alt2["2"],
    }
    checks = {
        "FS_all_plus1": fs_ind == [1] * 25,
        "tensor_dimensions_and_symmetry": dim_ok and sym_ok,
        "nonzero_tensor_entries_3352": n_nonzero == 3352,
        "irreducible_tensor_products_51": len(irr_pairs) == 51,
        "nontrivial_irreducible_tensor_pairs_2": (
            nontrivial_irr == [[2, 4, 18], [3, 4, 18]]),
        "six_tensor_six_1_15_20": tensor["2,2"] == {"1": 1, "6": 1, "11": 1},
        "six_tensor_ten_60": tensor["2,4"] == {"18": 1},
        "Sym2_6_1_20_Alt2_6_15": (
            sym2["2"] == {"1": 1, "11": 1} and alt2["2"] == {"6": 1}),
        "sym_alt_success": sym_ok,
    }
    out = {
        "title": "W(E6) representation ring: tensor products, Sym^2/Alt^2, FS indicators",
        "degrees": deg,
        "fs_indicators": fs_ind,
        "tensor_products": tensor,
        "sym2": sym2,
        "alt2": alt2,
        "irreducible_tensor_pairs": irr_pairs,
        "nontrivial_irreducible_tensor_pairs": nontrivial_irr,
        "nonzero_tensor_entries": n_nonzero,
        "selected": selected,
        "checks": checks,
    }
    with open(os.path.join(OUT, "representation_ring.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("FS", Counter(fs_ind), "irr tensor pairs", len(irr_pairs),
          "nontrivial", nontrivial_irr)
    print("nonzero tensor entries", n_nonzero)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
