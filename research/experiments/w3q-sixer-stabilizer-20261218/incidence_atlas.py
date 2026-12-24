"""Incidence-matrix atlas for the 10 natural W(E6)-sets (K3143).

For each scheme S, let B_S be the 27 x |S| incidence matrix of lines versus
objects of S (columns are objects, rows are the 27 lines).  We compute
rank_Q, rank mod 2,3,5, the Smith normal form, and kernel dims.

Results:
  lines27       identity: rank27, SNF 1^27
  ds36          rank21, SNF [1^6,2^14,4] (index 2^16; mod2 rank6)
  tri45         rank21, SNF [1^21] (K3142)
  sixers72      rank27, SNF [1^21,3^5,18] (cokernel order 2*3^7=4374)
  int135        rank27, SNF [1^26,2]
  skew216       rank27, SNF [1^26,2]
  pairs351      rank27, SNF [1^26,2]
  flags135      rank27, SNF 1^27
  sixerline432  rank27, SNF 1^27
  dsline432     rank27, SNF 1^27

Writes output/incidence_atlas.json.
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
from incidence_snf import invariant_factors, rank_mod  # noqa: E402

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
    # special low-cardinality objects (flags, lines in a set) for the last 3
    special = {
        "flags135": [l for l, _ in flags],
        "sixerline432": [l for _, l in sixer_flags],
        "dsline432": [l for _, l in ds_flags],
    }
    results = {}
    for name, objs in sets.items():
        if name in special:
            M = [[1 if special[name][j] == l else 0
                  for j in range(len(special[name]))] for l in range(27)]
        else:
            M = [[1 if l in set(o) else 0 for o in objs] for l in range(27)]
        rank = rank_mod(M, 101)
        ranks = {str(p): rank_mod(M, p) for p in (2, 3, 5)}
        snf = invariant_factors(M)
        index = 1
        for x in snf:
            index *= x
        results[name] = {
            "size": len(M[0]),
            "rank": rank,
            "ranks_mod": ranks,
            "snf": snf,
            "snf_index": str(index),
            "kernel_dim": len(M[0]) - rank,
            "left_kernel_dim": 27 - rank,
            "torsion_invariant_factors": [x for x in snf if x != 1],
        }
    exp_snf = {
        "lines27": [1] * 27,
        "ds36": [1] * 6 + [2] * 14 + [4],
        "tri45": [1] * 21,
        "sixers72": [1] * 21 + [3] * 5 + [18],
        "int135": [1] * 26 + [2],
        "skew216": [1] * 26 + [2],
        "pairs351": [1] * 26 + [2],
        "flags135": [1] * 27,
        "sixerline432": [1] * 27,
        "dsline432": [1] * 27,
    }
    exp_ranks = {
        "lines27": 27, "ds36": 21, "tri45": 21, "sixers72": 27,
        "int135": 27, "skew216": 27, "pairs351": 27, "flags135": 27,
        "sixerline432": 27, "dsline432": 27,
    }
    exp_mod2 = {"lines27": 27, "ds36": 6, "tri45": 21, "sixers72": 26,
                "int135": 26, "skew216": 26, "pairs351": 26,
                "flags135": 27, "sixerline432": 27, "dsline432": 27}
    exp_mod3 = dict(exp_ranks)
    exp_mod3.update({"ds36": 21, "sixers72": 21})
    exp_mod5 = dict(exp_ranks)
    checks = {
        "Sizes_match_10_sets": (
            [results[n]["size"] for n in exp_ranks]
            == [27, 36, 45, 72, 135, 216, 351, 135, 432, 432]),
        "ranks_match_expected": all(
            results[n]["rank"] == exp_ranks[n] for n in exp_ranks),
        "mod2_ranks_match": all(
            results[n]["ranks_mod"]["2"] == exp_mod2[n]
            and results[n]["ranks_mod"]["3"] == exp_mod3[n]
            and results[n]["ranks_mod"]["5"] == exp_mod5[n]
            for n in exp_ranks),
        "SNF_match_expected_all_10": all(
            results[n]["snf"] == exp_snf[n] for n in exp_snf),
        "destructive_ranks": (
            results["ds36"]["ranks_mod"]["3"] == 21,
        ),
    }
    out = {
        "title": "Incidence-matrix atlas for the 10 natural W(E6)-sets",
        "results": results,
        "checks": checks,
    }
    with open(os.path.join(OUT, "incidence_atlas.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for n in exp_ranks:
        print(n, results[n]["rank"], results[n]["ranks_mod"],
              results[n]["torsion_invariant_factors"])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
