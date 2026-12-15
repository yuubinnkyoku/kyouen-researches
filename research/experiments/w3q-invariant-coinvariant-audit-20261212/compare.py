"""Compare the published invariant table (round 85, K2113) with the published
coinvariant type table (round 97, K2142) on the global rows.

K2118 states C_H = L (+) D with D an elementary 2-group complex, and C^H = L.
So on the global row the *odd* part of H_*(C_H) must equal the odd part of
H_*(C^H) degree by degree.  This script only reports; it decides nothing.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))

INV = os.path.join(
    ROOT, "research", "experiments", "w3q-invariant-lattice-20261211",
    "output", "invariant.json")
TYP = os.path.join(
    ROOT, "research", "experiments", "w3q-torsion-type-20261211",
    "output", "types.json")


def odd_part(factors):
    """Odd part of the listed invariant factors (>1), as a list of factors."""
    out = []
    for f in factors:
        f = int(f)
        while f % 2 == 0:
            f //= 2
        if f > 1:
            out.append(f)
    return out


def norm_factors(factors):
    """Normalise a list of invariant factors: drop 1s, enforce divisibility."""
    vals = [int(f) for f in factors if int(f) > 1]
    if not vals:
        return []
    # invariant factors must satisfy f_1 | f_2 | ...; rebuild via SNF of the
    # diagonal matrix, i.e. sort and merge so that divisibility holds.
    vals.sort()
    out = []
    for v in vals:
        if out and v % out[-1] != 0:
            return vals  # already not in divisibility form; leave as is
        out.append(v)
    return out


def main():
    inv = json.load(open(INV, encoding="utf-8"))
    typ = json.load(open(TYP, encoding="utf-8"))

    # index the coinvariant rows by (board, side, subgroup)
    cov = {}
    for row in typ["rows"]:
        cov[(row["board"], row["side"], row["subgroup"])] = row

    subgroups = sorted({k[2] for k in cov})
    print("coinvariant subgroups:", subgroups)

    disagreements = []
    compared = 0
    for board, bv in inv["boards"].items():
        for side, sv in bv["sides"].items():
            key = (board, side, "G")
            if key not in cov:
                print("SKIP (no coinvariant row):", key)
                continue
            row = cov[key]
            inv_h = {d[0]: (d[1], d[2]) for d in sv["homology"]}
            print("\n== %s / %s / G ==" % (board, side))
            for deg in row["degrees"]:
                k = deg["degree"]
                cv_rank = deg["free"]
                cv_tor = norm_factors(deg["factors"])
                iv_rank, iv_tor = inv_h.get(k, (0, []))
                iv_tor = norm_factors(iv_tor)
                compared += 1
                cv_odd = odd_part(cv_tor)
                iv_odd = odd_part(iv_tor)
                flag = "OK" if cv_odd == iv_odd else "MISMATCH"
                if cv_odd != iv_odd:
                    disagreements.append(
                        (board, side, k, cv_rank, cv_tor, iv_rank, iv_tor))
                if cv_rank or cv_tor or iv_rank or iv_tor or flag == "MISMATCH":
                    print("  k=%d  cov: rank %d tor %-10s | inv: rank %d tor %-10s  odd %s"
                          % (k, cv_rank, cv_tor, iv_rank, iv_tor, flag))

    print("\ncompared %d degrees; odd-part mismatches: %d" % (compared, len(disagreements)))
    for d in disagreements:
        print("  MISMATCH", d)
    return 0 if not disagreements else 1


if __name__ == "__main__":
    sys.exit(main())
