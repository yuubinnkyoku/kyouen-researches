"""Driver: compress every complex, compute exact integral homology, write the artifact.

Usage:  python run.py [--write] [--only NAME]

Without --write it prints the table and the artifact hash; with --write it also
writes output/morse-complex.json.  The artifact is canonical JSON (sorted keys)
so two runs are byte-identical.

Gates applied to every complex before it is allowed into the artifact:

  * the critical vector is the one round 65 recorded (same matching);
  * the compressed differential squares to zero;
  * the compressed differential is supported on critical cells only;
  * the F_2 Betti numbers are round 62's, which is an independent computation;
  * Euler characteristics agree: sum (-1)^i f_i = sum (-1)^i beta_i.
"""

import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import compression as X  # noqa: E402

PRIMES = (2, 3, 5, 7, 11)


def analyse(lv, betti_f2, expected_critical, primes=PRIMES):
    """Compress one complex and read every invariant off the small model."""
    # Round 65's own gate needs a Betti vector; passing the F_2 one is what it
    # was given in round 65, so the matching is reproduced exactly.
    budget = X.M65.budget_for(sum(len(level) for level in lv))
    report, low = X.M65.certificate(lv, betti_f2, augment_budget=budget["augment"])
    assert report["critical"] == expected_critical, (report["critical"], expected_critical)

    t0 = time.time()
    boundary, crit = X.boundary_matrices(lv, low)
    seconds = time.time() - t0
    print("  boundary sweep %.1fs" % seconds, flush=True)

    counts = [len(c) for c in crit]
    assert counts == expected_critical

    d2 = X.check_d_squared_zero(boundary, crit)
    assert d2 == 0, ("compressed differential does not square to zero", d2)

    crit_sets = [set(c) for c in crit]
    off = sum(sum(abs(v) for b, v in boundary[p][x].items() if b not in crit_sets[p - 1])
              for p in range(1, len(crit)) for x in crit[p])
    assert off == 0, ("compressed differential leaves the critical cells", off)

    idx = [{b: i for i, b in enumerate(crit[p])} for p in range(len(crit))]
    columns = {}
    for p in range(1, len(crit)):
        columns[p] = [{idx[p - 1][b]: v for b, v in boundary[p][x].items()}
                      for x in crit[p]]

    betti = {}
    ranks = {}
    for p in primes:
        rr = [0] + [X.rank_mod_p(columns[d], p) for d in range(1, len(crit))]
        ranks[p] = rr
        betti[p] = X.betti_from_ranks(counts, rr)

    # Exact integral ranks: this is the only step that is not modular, and it
    # is what makes the Betti numbers unconditional rather than "the common
    # value over the tested primes".
    rq = [0] + [X.rank_over_q(columns[d]) for d in range(1, len(crit))]
    betti_z = X.betti_from_ranks(counts, rq)

    for p in primes:
        assert betti[p] == betti_z, ("torsion at a tested prime", p, betti[p], betti_z)

    assert betti_z == betti_f2, ("round 62 disagreement: torsion or a bug",
                                 betti_z, betti_f2)

    euler_faces = sum((-1) ** i * len(level) for i, level in enumerate(lv))
    euler_betti = sum((-1) ** i * b for i, b in enumerate(betti_z))
    assert euler_faces == euler_betti, (euler_faces, euler_betti)

    return {
        "f_vector": [len(level) for level in lv],
        "pairs": len(low),
        "critical": counts,
        "d_squared": d2,
        "off_critical": off,
        "ranks_mod": {str(p): ranks[p] for p in primes},
        "betti_mod": {str(p): betti[p] for p in primes},
        "ranks_z": rq,
        "betti_z": betti_z,
        "integral_exact": True,
        "torsion_free_at": list(primes),
        "euler_faces": euler_faces,
        "euler_betti": euler_betti,
        "faces": sum(len(level) for level in lv),
        "cells": sum(counts),
    }


def main(argv):
    only = None
    if "--only" in argv:
        only = argv[argv.index("--only") + 1]
    boards = {}
    for name in X.BOARD_ORDER:
        if only and name != only:
            continue
        t0 = time.time()
        levels, m_levels = X.M65.board_complexes(name)
        payload = {}
        for tag, lv in (("delta", levels), ("M", m_levels)):
            payload[tag] = analyse(lv, X.EXPECTED_BETTI_F2[(name, tag)],
                                   X.EXPECTED_CRITICAL[(name, tag)])
        boards[name] = payload
        print("%-9s done in %.0fs" % (name, time.time() - t0), flush=True)

    artifact = {
        "artifact": "cap-complex-morse-compression",
        "round": 66,
        "theorem": ("an acyclic matching compresses a finite simplicial complex "
                    "to the Morse complex on its critical cells; acyclicity makes "
                    "the V-path digraph a DAG, so the differential is a "
                    "reverse-topological sweep, not a path sum"),
        "sign": ("-incidence(f, x) * incidence(f, pair(f)) per Schur step; the "
                 "naive product of downward incidences fails d^2 = 0"),
        "primes": list(PRIMES),
        "boards": boards,
    }
    blob = json.dumps(artifact, sort_keys=True, indent=1) + "\n"
    digest = hashlib.sha256(blob.encode()).hexdigest()
    print("sha256", digest)
    for name in boards:
        for tag in ("delta", "M"):
            r = boards[name][tag]
            print("%-9s %-5s faces=%-7d cells=%-5d crit=%s betti=%s"
                  % (name, tag, r["faces"], r["cells"], r["critical"], r["betti_z"]))
    if "--write" in argv:
        out = os.path.join(HERE, "output", "morse-complex.json")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(blob)
        print("wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
