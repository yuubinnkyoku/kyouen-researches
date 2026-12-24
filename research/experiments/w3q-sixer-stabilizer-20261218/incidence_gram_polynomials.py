"""Gram matrices B_S B_S^T are polynomials in I, J, A_Schlafli (K3145).

For the 27 x |S| line-incidence matrices B_S of the 10 natural sets, the
27x27 Gram matrices BB^T all have the form cI + dJ + eA, where A is the
adjacency matrix of the Schlafli graph SRG(27,10,1,5):

  S           (c,d,e)             eigenvalues (mult)             rank
  lines27     (1,0,0)             1^27                           27
  ds36        (10,6,2)            192^1, 12^20, 0^6              21
  tri45       (5,0,1)             15^1, 6^20, 0^6                21
  sixers72    (11,5,-5)           96^1, 36^6, 6^20               27
  int135      (10,0,1)            20^1, 11^20, 5^6               27
  skew216     (15,1,-1)           32^1, 14^20, 20^6              27
  pairs351    (25,1,0)            52^1, 25^26                    27
  flags135    (5,0,0)             5^27                           27
  sixerline432 (16,0,0)           16^27                          27
  dsline432   (16,0,0)            16^27                          27

(Schlafli spectrum: 10^1, 1^20, (-5)^6.)  The zero eigenspaces for ds36/tri45
are the cokernel reflection chi6(row3) (dim6).

Writes output/incidence_gram_polynomials.json.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402
from sixer_fixed_counts import sixers  # noqa: E402

OUT = os.path.join(HERE, "output")


def main():
    meet = e6.meet_matrix()
    planes = [frozenset(p) for p in tritangent_planes()]
    six = [frozenset(s) for s in sixers()]
    partners = {}
    for i, S in enumerate(six):
        for j, T in enumerate(six):
            if i != j and all(sum(1 for t in T if meet[e][t] == 1) == 5
                              for e in S):
                partners[i] = j
                break
    ds_pairs = sorted(set(tuple(sorted((i, partners[i])))
                          for i in partners))
    int_pairs = [(i, j) for i in range(27) for j in range(i + 1, 27)
                 if meet[i][j] == 1]
    skew_pairs = [(i, j) for i in range(27) for j in range(i + 1, 27)
                  if meet[i][j] == 0]
    all_pairs = [(i, j) for i in range(27) for j in range(i + 1, 27)]
    flags = [(l, k) for k, P in enumerate(planes) for l in sorted(P)]
    sixer_flags = [(s, l) for s, S in enumerate(six) for l in sorted(S)]
    ds_flags = [(d, l) for d, (a, b) in enumerate(ds_pairs)
                for l in sorted(six[a] | six[b])]
    sets = {
        "lines27": [(i,) for i in range(27)],
        "ds36": [tuple(sorted(six[a] | six[b])) for a, b in ds_pairs],
        "tri45": [tuple(sorted(P)) for P in planes],
        "sixers72": [tuple(sorted(S)) for S in six],
        "int135": [tuple(p) for p in int_pairs],
        "skew216": [tuple(p) for p in skew_pairs],
        "pairs351": [tuple(p) for p in all_pairs],
        "flags135": None,
        "sixerline432": None,
        "dsline432": None,
    }
    special = {
        "flags135": [l for l, _ in flags],
        "sixerline432": [l for _, l in sixer_flags],
        "dsline432": [l for _, l in ds_flags],
    }
    formulas = {
        "lines27": (1, 0, 0),
        "ds36": (10, 6, 2),
        "tri45": (5, 0, 1),
        "sixers72": (11, 5, -5),
        "int135": (10, 0, 1),
        "skew216": (15, 1, -1),
        "pairs351": (25, 1, 0),
        "flags135": (5, 0, 0),
        "sixerline432": (16, 0, 0),
        "dsline432": (16, 0, 0),
    }
    atlas = json.load(open(os.path.join(OUT, "incidence_atlas.json"),
                           encoding="utf-8"))["results"]
    res = {}
    all_ok = True
    for name in sets:
        if name in special:
            seq = special[name]
            M = [[1 if seq[j] == l else 0 for j in range(len(seq))]
                 for l in range(27)]
        else:
            objs = [set(o) for o in sets[name]]
            M = [[1 if l in o else 0 for o in objs] for l in range(27)]
        BB = [[sum(M[i][k] * M[j][k] for k in range(len(M[0])))
               for j in range(27)] for i in range(27)]
        c, d, e = formulas[name]
        ok = True
        for i in range(27):
            for j in range(27):
                target = (c if i == j else 0) + d
                target += e * (1 if i != j and meet[i][j] == 1 else 0)
                if BB[i][j] != target:
                    ok = False
        # spectrum from Schlafli: eigen10 mult1, 1 mult20, -5 mult6
        eig = {
            "col": c + d * 27 + e * 10,
            "nonconstant_1": c + e * 1,
            "nonconstant_-5": c - 5 * e,
        }
        mult = {"col": 1, "nonconstant_1": 20, "nonconstant_-5": 6}
        # merge equal eigenvalues
        spec = {}
        for k in eig:
            v = eig[k]
            spec[str(v)] = spec.get(str(v), 0) + mult[k]
        rank = sum(m for v, m in spec.items() if int(v) != 0)
        tr = sum(int(v) * m for v, m in spec.items())
        res[name] = {
            "formula": {"cI": c, "dJ": d, "eA": e},
            "gram_formula_ok": ok,
            "eigenvalues": spec,
            "rank": rank,
            "trace": tr,
            "rank_matches_atlas": rank == atlas[name]["rank"],
        }
        all_ok &= ok and rank == atlas[name]["rank"]
    checks = {
        "all_10_gram_formulas_exact": all(r["gram_formula_ok"]
                                          for r in res.values()),
        "all_ranks_match_atlas": all(r["rank_matches_atlas"]
                                     for r in res.values()),
        "ranks_27_21_21_27_27_27_27_27_27_27": (
            [res[n]["rank"] for n in sets]
            == [27, 21, 21, 27, 27, 27, 27, 27, 27, 27]),
        "ds36_spec_192_12_0_tri_spec_15_6_0": (
            res["ds36"]["eigenvalues"] == {"192": 1, "12": 20, "0": 6}
            and res["tri45"]["eigenvalues"] == {"15": 1, "6": 20, "0": 6}),
        "sixers_spec_96_36_6_int_20_11_5_skew_32_14_20": (
            res["sixers72"]["eigenvalues"] == {"96": 1, "36": 6, "6": 20}
            and res["int135"]["eigenvalues"] == {"20": 1, "11": 20, "5": 6}
            and res["skew216"]["eigenvalues"] == {"32": 1, "14": 20,
                                                   "20": 6}),
        "pairs_spec_52_25_flags_5_sixerline_16": (
            res["pairs351"]["eigenvalues"] == {"52": 1, "25": 26}
            and res["flags135"]["eigenvalues"] == {"5": 27}
            and res["sixerline432"]["eigenvalues"] == {"16": 27}
            and res["dsline432"]["eigenvalues"] == {"16": 27}),
    }
    out = {
        "title": "Gram matrices of line-incidence maps are polynomials in I,J,A_Schlafli",
        "results": res,
        "schlafli_spectrum": {"10": 1, "1": 20, "-5": 6},
        "checks": checks,
    }
    with open(os.path.join(OUT, "incidence_gram_polynomials.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for n in sets:
        print(n, res[n]["formula"], res[n]["eigenvalues"], "rank",
              res[n]["rank"])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
