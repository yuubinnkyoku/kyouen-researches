"""Driver: compress every complex, compute exact integral homology, write the artifact.

Usage:  python run.py [--write] [--only NAME]

Without --write it prints the table and the artifact hash; with --write it also
writes output/morse-complex.json.  The artifact is canonical JSON with no
timings and the construction is seeded, so two runs are byte-identical.

Gates applied to every complex before it is allowed into the artifact:

  * the critical vector is the one round 65 recorded, and where round 65 also
    stored the pair list (the two perfect doily matchings) the pairs are
    compared one for one;
  * the compressed differential squares to zero;
  * the F_2 Betti numbers are round 62's, which is an independent computation;
  * beta(F_p) = beta_Z for every tested prime;
  * Euler characteristics agree: sum (-1)^i f_i = sum (-1)^i beta_i.

Support of the compressed differential on critical cells is *not* in this list:
it holds by construction of the recurrence, so it is recorded as an invariant
rather than checked as if it could fail.  Nor is round 65's own module free of
`assert` -- `certificate` uses them -- so only this file's gates are `-O`-proof.
"""

import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import compression as X  # noqa: E402

EXP65 = os.path.join(os.path.dirname(HERE), "cap-complex-morse-20261210")

# The rows where round 65 stored its matching pair by pair (it wrote them only
# for perfect matchings).
CERTIFIED_ROWS = {"doily": ("delta", "M")}

PRIMES = (2, 3, 5, 7, 11)


def fail(message, *args):
    """Every gate raises.  `assert` disappears under `python -O`, and a gate
    that can be switched off by a command-line flag is not a gate."""
    raise RuntimeError("%s: %r" % (message, args))


def analyse(lv, betti_f2, expected_critical, certificate=None, primes=PRIMES):
    """Compress one complex and read every invariant off the small model."""
    # Round 65's own gate needs a Betti vector; passing the F_2 one is what it
    # was given in round 65, so the matching is reproduced.
    budget = X.M65.budget_for(sum(len(level) for level in lv))
    report, low = X.M65.certificate(lv, betti_f2, augment_budget=budget["augment"])
    if report["critical"] != expected_critical:
        fail("critical vector differs from round 65", report["critical"], expected_critical)
    # The counts are shared by many matchings, so where round 65 stored the
    # pairs themselves, compare the pairs.
    if certificate is not None:
        again = ["%x:%x" % (a, b) for a, b in sorted(low.items())]
        if again != certificate:
            fail("matching differs from round 65's stored certificate")

    t0 = time.time()
    boundary, crit = X.boundary_matrices(lv, low)
    seconds = time.time() - t0
    print("  boundary sweep %.1fs" % seconds, flush=True)

    counts = [len(c) for c in crit]
    if counts != expected_critical:
        fail("critical vector", counts, expected_critical)

    d2 = X.check_d_squared_zero(boundary, crit)
    if d2 != 0:
        fail("compressed differential does not square to zero", d2)

    # Support on critical cells holds by construction of the recurrence, so it
    # is recorded as an invariant, not as evidence about the sign.
    crit_sets = [set(c) for c in crit]
    off = sum(sum(abs(v) for b, v in boundary[p][x].items() if b not in crit_sets[p - 1])
              for p in range(1, len(crit)) for x in crit[p])
    if off != 0:
        fail("support invariant broken", off)
    # nnz[0] is 0 by convention: there is no d_0.
    nnz = [sum(len(row) for row in boundary[p].values()) for p in range(len(crit))]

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

    torsion = {}
    for p in primes:
        if betti[p] != betti_z:
            fail("torsion at a tested prime", p, betti[p], betti_z)
        torsion[str(p)] = X.torsion_ranks([a - b for a, b in zip(betti[p], betti_z)])

    if betti_z != betti_f2:
        fail("round 62 disagreement: torsion or a bug", betti_z, betti_f2)

    euler_faces = sum((-1) ** i * len(level) for i, level in enumerate(lv))
    euler_betti = sum((-1) ** i * b for i, b in enumerate(betti_z))
    if euler_faces != euler_betti:
        fail("Euler characteristic", euler_faces, euler_betti)

    return {
        "f_vector": [len(level) for level in lv],
        "pairs": len(low),
        "critical": counts,
        "d_squared": d2,
        "nnz": nnz,
        "support_on_critical": "by construction",
        "rank_method": "exact rational elimination (fractions), all degrees",
        "ranks_mod": {str(p): ranks[p] for p in primes},
        "betti_mod": {str(p): betti[p] for p in primes},
        "ranks_z": rq,
        "betti_z": betti_z,
        "torsion_ranks": torsion,
        "torsion_free_at": [p for p in primes if not any(torsion[str(p)])],
        "euler_faces": euler_faces,
        "euler_betti": euler_betti,
        "faces": sum(len(level) for level in lv),
        "cells": sum(counts),
    }


def stored_certificates(name, tag):
    """Round 65's stored pair list, for the rows where it stored one.

    Round 65 wrote certificates only for perfect matchings, i.e. the two doily
    rows, so this is only called for those.  A missing file or missing entry
    raises: degrading to the count gate would silently reopen the hole this
    gate exists to close.
    """
    path = os.path.join(EXP65, "output", "morse.json")
    with open(path, encoding="utf-8") as fh:
        old = json.load(fh)
    cert = old.get("certificates", {}).get(name, {}).get(tag)
    if cert is None:
        raise RuntimeError("round 65 stored no certificate for %s/%s" % (name, tag))
    return cert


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
            cert = (stored_certificates(name, tag)
                    if tag in CERTIFIED_ROWS.get(name, ()) else None)
            payload[tag] = analyse(lv, X.EXPECTED_BETTI_F2[(name, tag)],
                                   X.EXPECTED_CRITICAL[(name, tag)],
                                   certificate=cert)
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
