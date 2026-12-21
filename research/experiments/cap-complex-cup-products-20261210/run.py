"""Driver: compute the cohomology ring of every cap complex, write the artifact.

Usage:  python run.py [--write] [--only NAME]

Gates applied to every complex before it enters the artifact:

  * the Betti numbers computed here over F_2 equal the ones round 66 recorded
    in its artifact, which are round 62's (K1900/K2011);
  * the number of cohomology classes found in each degree equals that Betti
    number, so a product matrix's shape is measured, not asserted;
  * every product of two cocycles is checked to be a cocycle before it is
    reduced modulo coboundaries (see `Complex.product_matrix`).

The verdict is one-directional and the artifact says which direction:

  * a non-zero product proves the complex is *not* a wedge of spheres;
  * all products vanishing proves nothing -- it is consistent with a wedge.
"""

import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cohomology as C  # noqa: E402




def fail(message, *args):
    raise RuntimeError("%s: %r" % (message, args))


def analyse(levels, name, expected):
    t0 = time.time()
    K = C.Complex(levels, name)
    faces = sum(len(level) for level in K.levels)
    betti = K.betti()
    if betti != list(expected):
        fail("Betti numbers disagree with round 62", betti, expected)
    print("  %-16s faces=%-6d betti=%-28s %.1fs"
          % (name, faces, betti, time.time() - t0), flush=True)

    products = []
    for p, q, live, why in C.live_pairs(betti):
        row = {"p": p, "q": q, "target": p + q, "live": live}
        if not live:
            row["reason"] = why
            row["rank"] = 0
            row["nonzero_pairs"] = 0
            row["pairs"] = 0
            row["computed"] = False
        else:
            t1 = time.time()
            basis_p = K.cohomology_basis(p)
            basis_q = K.cohomology_basis(q)
            rows = K.product_matrix(p, q)
            nq = len(basis_q)
            pattern = C.nonzero_pairs(rows, nq)
            row["rank"] = C.rank_of_rows(rows)
            row["nonzero_pairs"] = sum(1 for r in rows if r)
            row["pairs"] = len(basis_p) * nq
            # measured, not transcribed from the Betti vector: one row per
            # pair, one column per class of the target
            row["shape"] = [len(basis_p) * nq, betti[p + q]]
            row["pattern"] = pattern
            row["computed"] = True
            print("    H^%d x H^%d -> H^%d: rank %d of %d pairs, %d non-zero, "
                  "%.0fs" % (p, q, p + q, row["rank"], row["pairs"],
                             row["nonzero_pairs"], time.time() - t1), flush=True)
            if [len(basis_p), len(basis_q)] != [betti[p], betti[q]]:
                fail("cohomology basis has the wrong size", p, q)
            if any(r >> betti[p + q] for r in rows):
                fail("a product left the target basis", p, q)
        products.append(row)

    nonzero = [r for r in products if r["rank"] > 0]
    return {
        "name": name,
        "f_vector": [len(level) for level in K.levels],
        "faces": faces,
        "betti": betti,
        "betti_source": "computed over F_2 in this round",
        "products": products,
        "live_products": len([r for r in products if r["live"]]),
        "nonzero_products": len(nonzero),
        "verdict": ("not a wedge of spheres" if nonzero
                    else "consistent with a wedge of spheres"),
        "verdict_reason": (
            "a non-zero cup product of positive-degree classes rules out a wedge"
            if nonzero else
            "every cup product of positive-degree classes vanishes; this is "
            "necessary for a wedge and does not prove one"),
    }


def stored_betti(name, tag):
    """Round 62's F_2 Betti numbers, read from the round 66 artifact.

    The gate must compare F_2 with F_2.  This used to read the artifact's
    `betti_z` -- the integral Betti numbers -- which happen to agree on all
    eight complexes (there is no torsion, and the Bockstein computation in
    `bockstein.py` is further evidence) but is not what the elimination here
    computes, and would fail spuriously on a complex with 2-torsion.
    """
    path = os.path.join(os.path.dirname(HERE), "cap-complex-morse-compression-20261210",
                        "output", "morse-complex.json")
    with open(path, encoding="utf-8") as fh:
        old = json.load(fh)
    return old["boards"][name][tag]["betti_mod"]["2"]


def main(argv):
    only = None
    if "--only" in argv:
        only = argv[argv.index("--only") + 1]
    boards = {}
    for name in C.BOARD_ORDER:
        if only and name != only:
            continue
        t0 = time.time()
        levels, m_levels = C.board_complexes(name)
        payload = {}
        for tag, lv in (("delta", levels), ("M", m_levels)):
            payload[tag] = analyse(lv, "%s/%s" % (name, tag),
                                   stored_betti(name, tag))
        boards[name] = payload
        print("%-9s done in %.0fs" % (name, time.time() - t0), flush=True)

    artifact = {
        "artifact": "cap-complex-cohomology-ring",
        "round": 67,
        "theorem": ("in a wedge of spheres every cup product of two "
                    "positive-degree classes vanishes, so a non-zero product "
                    "refutes a wedge; vanishing refutes nothing"),
        "product": "Alexander-Whitney cochain product over F_2",
        "rank": ("the rank of the product map H^p (x) H^q -> H^{p+q}: one row "
                 "per pair of basis classes, one column per target class"),
        "nonzero_pairs": "pairs whose product is a non-zero class",
        "boards": boards,
    }
    blob = json.dumps(artifact, sort_keys=True, indent=1) + "\n"
    digest = hashlib.sha256(blob.encode()).hexdigest()
    print("sha256", digest)
    for name in boards:
        for tag in ("delta", "M"):
            r = boards[name][tag]
            print("%-9s %-5s faces=%-7d betti=%-28s live=%d nonzero=%d  %s"
                  % (name, tag, r["faces"], r["betti"], r["live_products"],
                     r["nonzero_products"], r["verdict"]))
    if "--write" in argv:
        out = os.path.join(HERE, "output", "cohomology-ring.json")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(blob)
        print("wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
