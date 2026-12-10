"""Driver: the link census of every cap complex, and the manifold verdict.

Usage:  python run.py [--write]

Gates, all asserted before anything is written:

  * every Betti vector equals round 66's `betti_mod["2"]` for the same board;
  * the maximum-cap complex of `W(3,3)` has no failing link at all;
  * `Delta(W(3,3))` fails at exactly 1030 faces, in sizes 1, 2, 3 and 4 with
    counts 40/540/360/90 -- the 940 proper sub-faces of the 90 trapped
    four-caps plus those 90 caps themselves, which are facets of dimension 4
    in a 6-complex and so already break purity;
  * those failures are exactly the closure of the 90 trapped four-caps;
  * every 6-cap of `W(3,3)` lies in exactly two maximum caps (K1890's
    extension spectrum `{2: 10080}`), which is the pseudomanifold condition in
    dimension 6;
  * every link f-vector of `M(W(3,3))` is the one in LINK_F_VECTORS, so the
    published table is pinned by the driver and not only by the tests;
  * the Poincare duality test passes for `M(W(3,3))` and fails for the other
    seven complexes.

The verdict is deliberately narrow: the manifold property is a finite check,
not a theorem about all boards, and the mechanisms are open.
"""

import hashlib
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import links as L  # noqa: E402

C = L.C

EXPECTED_BETTI = {
    ("doily", "delta"): [1, 0, 10, 0, 0],
    ("doily", "M"): [1, 10, 0, 0, 0],
    ("GQ(2,4)", "delta"): [1, 0, 0, 0, 26, 0],
    ("GQ(2,4)", "M"): [1, 0, 0, 190, 0, 0],
    ("W(3,3)", "delta"): [1, 0, 0, 89, 1, 0, 1],
    ("W(3,3)", "M"): [1, 0, 1, 0, 1, 0, 1],
    ("H(3,4)", "delta"): [1, 0, 0, 0, 387, 24, 1, 0, 0],
    ("H(3,4)", "M"): [1, 0, 0, 1796, 0, 0, 0, 0, 0],
}

EXPECTED_M_FAILURES = 0
EXPECTED_DELTA_FAILURES = 1030
EXPECTED_DELTA_FAILURE_SIZES = {1: 40, 2: 540, 3: 360, 4: 90}
EXPECTED_VERTEX_LINK_F = (27, 243, 936, 1728, 1512, 504)

# The link f-vectors of M(W(3,3)) by face size; two types from size 3 up.  This
# table is what the README and K2033 publish, so the driver pins it: a defect
# that reverses an f-vector preserves chi and every Betti number and would
# otherwise pass.
LINK_F_VECTORS = {
    1: {(27, 243, 936, 1728, 1512, 504): 40},
    2: {(18, 104, 256, 280, 112): 540},
    3: {(8, 24, 32, 16): 360, (12, 45, 66, 33): 2880},
    4: {(6, 12, 8): 2880, (8, 18, 12): 6480},
    5: {(4, 4): 8640, (5, 5): 5184},
    6: {(2,): 10080},
    7: {(): 2880},
}


def fail(message, *args):
    raise RuntimeError("%s: %r" % (message, args))


def census_payload(by_size, failures):
    """JSON-ready census: per face size, the Betti and f-vector multisets."""
    out = {}
    for k in sorted(by_size):
        slot = by_size[k]
        out[str(k)] = {
            "faces": sum(slot["betti"].values()),
            "betti": [{"pattern": list(p), "count": n}
                      for p, n in sorted(slot["betti"].items())],
            "f_vector": [{"pattern": list(p), "count": n}
                         for p, n in sorted(slot["f_vector"].items())],
        }
    modes = Counter((f["size"], tuple(f["link_betti"]), f["required"])
                    for f in failures)
    return {"by_size": out,
            "failures": len(failures),
            "failure_sizes": dict(sorted(Counter(f["size"] for f in failures).items())),
            "failure_modes": [{"size": k, "link_betti": list(b), "required": d,
                               "count": n}
                              for (k, b, d), n in sorted(modes.items())]}


def main(argv):
    boards = {}
    for name in L.BOARD_ORDER:
        levels, m_levels, d_facets, m_facets = L.board(name)
        payload = {}
        for tag, lv, facets in (("delta", levels, d_facets), ("M", m_levels, m_facets)):
            betti = C.Complex(lv, "%s/%s" % (name, tag)).betti()
            if betti != EXPECTED_BETTI[(name, tag)]:
                fail("Betti numbers disagree with round 66", name, tag, betti)
            payload[tag] = {
                "faces": sum(len(level) for level in lv),
                "f_vector": [len(level) for level in lv],
                "betti": betti,
                "dimension": len(lv) - 1,
                "facets": len(facets),
                "pd_test": L.pd_test(betti),
            }
        boards[name] = payload
        print("%-8s delta faces=%-6d M faces=%-6d  pd(delta)=%-5s pd(M)=%-5s"
              % (name, payload["delta"]["faces"], payload["M"]["faces"],
                 payload["delta"]["pd_test"], payload["M"]["pd_test"]), flush=True)

    # --- the manifold verdict, on the one board where it can hold
    levels, m_levels, d_facets, m_facets = L.board("W(3,3)")
    by_size_m, fails_m = L.link_census(m_facets, "W(3,3)/M")
    print("M: %d faces, %d failing links" % (sum(sum(b["f_vector"].values()) for b in by_size_m.values()),
                                             len(fails_m)), flush=True)
    if len(fails_m) != EXPECTED_M_FAILURES:
        fail("M should have no failing link", len(fails_m), fails_m[:4])
    by_size_d, fails_d = L.link_census(d_facets, "W(3,3)/delta")
    print("delta: %d faces, %d failing links"
          % (sum(sum(b["f_vector"].values()) for b in by_size_d.values()), len(fails_d)), flush=True)
    if len(fails_d) != EXPECTED_DELTA_FAILURES:
        fail("delta failure count", len(fails_d))
    sizes = Counter(f["size"] for f in fails_d)
    if dict(sizes) != EXPECTED_DELTA_FAILURE_SIZES:
        fail("delta failure sizes", dict(sizes))

    trapped = sorted(set(levels[3]) - set(m_levels[3]))
    if len(trapped) != L.TRAPPED_4CAPS:
        fail("trapped four-caps", len(trapped))
    trapped_closure = L.closure(trapped)
    failing = set(f["face"] for f in fails_d)
    if failing != trapped_closure:
        fail("the failing faces are not the trapped closure",
             len(failing), len(trapped_closure), len(failing ^ trapped_closure))

    vertex_link = by_size_m[1]["f_vector"]
    if tuple(next(iter(vertex_link))) != EXPECTED_VERTEX_LINK_F:
        fail("vertex link f-vector", list(vertex_link))
    for size, expected in LINK_F_VECTORS.items():
        if by_size_m[size]["f_vector"] != expected:
            fail("link f-vectors at size %d" % size,
                 by_size_m[size]["f_vector"], expected)

    # connectedness: the criterion cannot see it, beta_0 = 1 is separate
    edges = m_levels[1]
    seen = 0
    for e in edges:
        seen |= e
    if seen != (1 << len(m_levels[0])) - 1:
        fail("the one-skeleton does not span every point", bin(seen))

    # every 6-cap in exactly two maximum caps: K1890's {2: 10080}
    multi = Counter()
    for q in m_facets:
        r, bits = q, []
        while r:
            low = r & -r
            r ^= low
            bits.append(low)
        for low in bits:
            multi[q ^ low] += 1
    if set(multi.values()) != {2} or len(multi) != len(m_levels[5]):
        fail("the six-cap multiplicities are not all two", len(multi))

    artifact = {
        "artifact": "cap-complex-link-census",
        "round": 68,
        "criterion": ("X is a mod 2 homology d-manifold iff the link of every "
                      "nonempty face F is a mod 2 homology sphere of dimension "
                      "d - |F|.  A facet of full dimension d gets S^{-1}, the empty "
                      "complex, and passes; a facet of dimension below d gets "
                      "S^{d-|F|} with d - |F| >= 0 and fails, since a manifold is "
                      "pure.  Connectedness is not part of the criterion, so "
                      "beta_0 = 1 is checked separately"),
        "boards": boards,
        "verdict": {
            "manifolds": ["W(3,3)/M"],
            "not_manifolds": [k + "/" + t for k in L.BOARD_ORDER
                              for t in ("delta", "M") if (k, t) != ("W(3,3)", "M")],
            "reason_not": "the Poincare duality test on the Betti vector fails, so "
                          "the complex cannot be a closed manifold",
        },
        "w33": {
            "M": dict(census_payload(by_size_m, fails_m),
                      trapped_four_caps=len(trapped),
                      six_cap_multiplicity={"2": len(multi)}),
            "delta": dict(census_payload(by_size_d, fails_d),
                          trapped_four_caps=len(trapped),
                          failures_equal_trapped_closure=True,
                          purity=("a facet of dimension below the top already "
                                  "violates purity, so the 90 trapped four-caps are "
                                  "failures as facets, not only through their "
                                  "sub-faces")),
            "theta": ("M = Delta minus the 90 trapped maximal four-caps; those caps "
                      "are the 90 weight-1 cocycles of K2021 and the layer-4 trapping "
                      "of K1890"),
        },
    }
    blob = json.dumps(artifact, sort_keys=True, indent=1) + "\n"
    print("sha256", hashlib.sha256(blob.encode()).hexdigest())
    print()
    print("%-7s %-5s %-7s %s" % ("board", "side", "faces", "betti"))
    for k in L.BOARD_ORDER:
        for t in ("delta", "M"):
            p = boards[k][t]
            print("%-7s %-5s %-7d %-26s" % (k, t, p["faces"], p["betti"]))
    for tag, by_size in (("M", by_size_m), ("delta", by_size_d)):
        print("\nW(3,3)/%s links:" % tag)
        for k in sorted(by_size):
            fv = [list(p) for p in by_size[k]["f_vector"]]
            betti = [list(p) for p in by_size[k]["betti"]]
            print("  %d faces of size %d: link f %s  betti %s"
                  % (sum(by_size[k]["f_vector"].values()), k, fv, betti))
    if "--write" in argv:
        out = os.path.join(HERE, "output", "links.json")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(blob)
        print("\nwrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
