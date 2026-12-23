"""Full exterior / symmetric power schemes (all k up to |S|) (K3104).

Extending K3100/K3101 (which used k=1..12, enough to determine cycle types), we
decompose ALL exterior powers Lambda^k C[S] and symmetric powers Sym^k C[S]
for k=1..|S| across the 10 natural W(E6)-sets (1881 characters each; sizes
27..432):

  * subset (exterior) fixed counts  [t^k] prod(1+t^L), all k=1..|S|;
  * multiset (symmetric) counts      [t^k] prod(1-t^L)^{-1}, all k=1..|S|.

Both families still span the SAME rank-25 index-2 lattice

    L = { v in Z^25 : sum_{i in R} v_i == 0 (mod 2) },   (K3100/K3101/K3102)

with SNF [1^24,2], rank mod2=24 (mod3,5=25); the unique mod2 relation is R.
Thus higher exterior/symmetric powers do NOT kill the 2-torsion.  By contrast,
ordered tensor powers (K3103) span only rank 23, index 90.

Writes output/full_exterior_symmetric_lattice.json.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from incidence_snf import invariant_factors, rank_mod  # noqa: E402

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
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]
    R = [2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 21, 24]

    def decomp(v):
        return [sum(pc[c]["size"] * v[labels.index(c)] * cv[i][labels.index(c)]
                    for c in labels) // W for i in range(25)]

    ext_chars = []
    sym_chars = []
    for S in schemes:
        n = len(ct[S]["C1"])
        pe = {}
        ps = {}
        for c in labels:
            de = [0] * (n + 1)
            de[0] = 1
            for L in ct[S][c]:
                for j in range(n, L - 1, -1):
                    de[j] += de[j - L]
            pe[c] = de
            ds = [0] * (n + 1)
            ds[0] = 1
            for L in ct[S][c]:
                for j in range(L, n + 1):
                    ds[j] += ds[j - L]
            ps[c] = ds
        for k in range(1, n + 1):
            ext_chars.append(decomp([pe[c][k] for c in labels]))
            sym_chars.append(decomp([ps[c][k] for c in labels]))

    def analyze(chars):
        M = [[f[i] for f in chars] for i in range(25)]
        inv = invariant_factors(M)
        r2 = rank_mod(M, 2)
        r3 = rank_mod(M, 3)
        r5 = rank_mod(M, 5)
        # mod2 relation vector from R: verify all F have even R-parity
        parity_ok = all(sum(f[i] for i in R) % 2 == 0 for f in chars)
        return {
            "num_characters": len(chars),
            "rank": len(inv),
            "snf": inv,
            "rank_mod_2_3_5": [r2, r3, r5],
            "R_parity_zero_all": parity_ok,
        }

    ext = analyze(ext_chars)
    sym = analyze(sym_chars)
    checks = {
        "num_1881_each": (ext["num_characters"] == 1881
                          and sym["num_characters"] == 1881),
        "both_rank25_snf_1_24_2": (
            ext["rank"] == 25 and ext["snf"] == [1] * 24 + [2]
            and sym["rank"] == 25 and sym["snf"] == [1] * 24 + [2]),
        "both_ranks_mod_2_24_mod_3_5_25": (
            ext["rank_mod_2_3_5"] == [24, 25, 25]
            and sym["rank_mod_2_3_5"] == [24, 25, 25]),
        "both_satisfy_R_parity": (
            ext["R_parity_zero_all"] and sym["R_parity_zero_all"]),
    }
    out = {
        "title": "Full exterior and symmetric power schemes generate the same index-2 lattice",
        "exterior": ext,
        "symmetric": sym,
        "checks": checks,
    }
    with open(os.path.join(OUT, "full_exterior_symmetric_lattice.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("exterior", ext["rank"], ext["snf"][-3:], ext["rank_mod_2_3_5"])
    print("symmetric", sym["rank"], sym["snf"][-3:], sym["rank_mod_2_3_5"])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
