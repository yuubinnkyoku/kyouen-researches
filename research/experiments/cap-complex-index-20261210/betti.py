"""Betti numbers of M = M(W(3,3)) over F_p, for every prime p <= 97.

Round 74 pins `<a^3,[M]> = -1` with `a` a generator of `H^2(M;Z)`, hence a
degree-1 map `M -> CP^3`.  Whether that map is a homotopy equivalence depends
on `M` having no other cohomology: `H^*(M;R) = R[a]/(a^4)` for the coefficient
ring `R`.  `R = F_2` is round 67, `R = Q` is round 66's exact Morse ranks, and
this module settles `R = F_p` for the odd primes up to 97.

The computation is a rank of each coboundary matrix, so

    beta_k(F_p) = dim C_k - rank(delta_{k-1}) - rank(delta_k).

A CP^3 pattern is `(1, 0, 1, 0, 1, 0, 1)`; anything else is a p-torsion
contribution (or a wrong rank), and the run refuses rather than reporting.

Run: python betti.py [max_prime]
"""

from __future__ import annotations

import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import lattice as L  # noqa: E402
import run as R  # noqa: E402

OUT = os.path.join(HERE, "output")
CP3 = [1, 0, 1, 0, 1, 0, 1]


def primes_upto(n):
    sieve = [True] * (n + 1)
    out = []
    for i in range(2, n + 1):
        if sieve[i]:
            out.append(i)
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return out


def betti_mod_p(faces, p):
    """Betti numbers of a simplicial complex over F_p, with the ranks."""
    dims = [len(level) for level in faces]
    ranks = []
    for k in range(1, len(faces)):
        rows = L.delta_rows(faces[k], faces[k - 1], k - 1)
        pivots, _ = L.eliminate(rows, p)
        ranks.append(len([c for c in pivots if c != -1]))
    ranks = [0] + ranks + [0]
    return {
        "ranks": ranks[1:-1],
        "betti": [dims[k] - ranks[k] - ranks[k + 1] for k in range(len(faces))],
    }


def main(max_prime=97):
    os.makedirs(OUT, exist_ok=True)
    built = R.build_cocycle()
    faces = built["faces"]
    report = {"max_prime": max_prime, "f_vector": [len(x) for x in faces],
              "results": {}}
    bad = []
    for p in primes_upto(max_prime):
        res = betti_mod_p(faces, p)
        report["results"][str(p)] = res
        ok = res["betti"] == CP3
        if not ok:
            bad.append(p)
        print("p=%2d  betti=%s  %s" % (p, res["betti"], "ok" if ok else "MISMATCH"),
              flush=True)
    report["primes_checked"] = len(report["results"])
    report["all_cp3"] = not bad
    report["mismatches"] = bad
    assert not bad, ("non-CP^3 Betti numbers", bad)
    with open(os.path.join(OUT, "betti.json"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(report, sort_keys=True, indent=2) + "\n")
    print("all %d primes give the CP^3 pattern" % len(report["results"]))
    return report


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 97)
