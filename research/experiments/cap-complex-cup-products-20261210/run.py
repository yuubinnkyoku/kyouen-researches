"""Driver: compute the cohomology ring of every cap complex, write the artifact.

Usage:  python run.py [--write] [--only NAME] [--betti-limit N]

Gates applied to every complex before it enters the artifact:

  * the Betti numbers computed here over F_2 equal round 62's (K1900), except
    where the F_2 elimination is out of budget, in which case they are taken
    from round 66 (K2011) and the row says so;
  * every product matrix is a matrix over a basis of H^p and H^q whose sizes
    are the Betti numbers, so a size mismatch is caught by construction.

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

BETTI_LIMIT = 200000


def fail(message, *args):
    raise RuntimeError("%s: %r" % (message, args))


def analyse(levels, name, expected, betti_limit=BETTI_LIMIT):
    t0 = time.time()
    K = C.Complex(levels, name)
    faces = sum(len(level) for level in K.levels)
    if faces <= betti_limit:
        betti = K.betti()
        source = "computed over F_2 in this round"
        if betti != list(expected):
            fail("Betti numbers disagree with round 62", betti, expected)
    else:
        betti = list(expected)
        source = ("taken from K1900/K2011; the F_2 elimination is out of budget "
                  "at this size in this round")
    print("  %-16s faces=%-6d betti=%-28s %.1fs"
          % (name, faces, betti, time.time() - t0), flush=True)

    products = []
    for p, q, live, why in C.live_pairs(betti):
        row = {"p": p, "q": q, "target": p + q, "live": live}
        if not live:
            row["reason"] = why
            row["rank"] = 0
            row["nnz"] = 0
            row["computed"] = False
        else:
            t1 = time.time()
            rows = K.product_matrix(p, q)
            row["rank"] = C.rank_of_rows(rows)
            row["nnz"] = sum(bin(r).count("1") for r in rows)
            row["shape"] = [len(rows), betti[q]]
            row["computed"] = True
            print("    H^%d x H^%d -> H^%d: rank %d, %d non-zero entries, %.0fs"
                  % (p, q, p + q, row["rank"], row["nnz"], time.time() - t1),
                  flush=True)
            if len(rows) != betti[p]:
                fail("product matrix has the wrong number of rows", p, q)
        products.append(row)

    nonzero = [r for r in products if r["rank"] > 0]
    return {
        "name": name,
        "f_vector": [len(level) for level in K.levels],
        "faces": faces,
        "betti": betti,
        "betti_source": source,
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
    """Round 62's Betti numbers, read from the round 66 artifact."""
    path = os.path.join(os.path.dirname(HERE), "cap-complex-morse-compression-20261210",
                        "output", "morse-complex.json")
    with open(path, encoding="utf-8") as fh:
        old = json.load(fh)
    return old["boards"][name][tag]["betti_z"]


def main(argv):
    only = None
    if "--only" in argv:
        only = argv[argv.index("--only") + 1]
    limit = BETTI_LIMIT
    if "--betti-limit" in argv:
        limit = int(argv[argv.index("--betti-limit") + 1])

    boards = {}
    for name in C.BOARD_ORDER:
        if only and name != only:
            continue
        t0 = time.time()
        levels, m_levels = C.board_complexes(name)
        payload = {}
        for tag, lv in (("delta", levels), ("M", m_levels)):
            payload[tag] = analyse(lv, "%s/%s" % (name, tag),
                                   C.EXPECTED_BETTI[(name, tag)], betti_limit=limit)
        boards[name] = payload
        print("%-9s done in %.0fs" % (name, time.time() - t0), flush=True)

    artifact = {
        "artifact": "cap-complex-cohomology-ring",
        "round": 67,
        "theorem": ("in a wedge of spheres every cup product of two "
                    "positive-degree classes vanishes, so a non-zero product "
                    "refutes a wedge; vanishing refutes nothing"),
        "product": "Alexander-Whitney cochain product over F_2",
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
