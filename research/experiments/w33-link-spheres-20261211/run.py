"""Round 77 driver: exact integral homology of every link of M(W(3,3)).

Run: uv run --locked python run.py      (writes output/link-spheres.json)

The point of the round is that no prime is scanned.  Round 76 left the
dimension-5 vertex link open because its integral H_2 needed a Smith normal form
larger than exact arithmetic there would take, and the scan behind it stopped at
p = 97.  Compressing the complex with an acyclic discrete Morse matching makes
the matrices small, and the invariant factors of the compressed differential
then settle the integral homology outright.

Every one of the 37 084 nonempty links is put through the pipeline on its own.
Grouping by f-vector would not be enough: round 71 has an explicit pair of
complexes with the same f-vector that are not isomorphic, and an f-vector does
not determine homology.
"""

import hashlib
import itertools
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(EXP, "cap-complex-morse-compression-20261210"))
sys.path.insert(0, os.path.join(EXP, "cap-complex-morse-20261210"))
sys.path.insert(0, os.path.join(EXP, "w33-link-join-primes-20261211"))

import compression as C  # noqa: E402
import morse as M65  # noqa: E402
import exact as E  # noqa: E402
import sphere as S  # noqa: E402


# --------------------------------------------------------------- the pipeline

def to_masks(by_dim):
    verts = sorted({v for cells in by_dim.values() for c in cells for v in c})
    idx = {v: i for i, v in enumerate(verts)}
    levels = []
    for d in range(max(by_dim) + 1):
        lev = set()
        for c in by_dim.get(d, ()):
            m = 0
            for v in c:
                m |= 1 << idx[v]
            lev.add(m)
        levels.append(sorted(lev))
    return levels, idx


def exact_homology(by_dim, seed=0):
    """Compress with a greedy acyclic matching, then read the invariant factors."""
    levels, idx = to_masks(by_dim)
    partner = S.greedy_matching(by_dim, random.Random(seed))

    def mask(cell):
        m = 0
        for v in cell:
            m |= 1 << idx[v]
        return m

    low = {mask(a): mask(b) for a, b in partner.items() if len(b) == len(a) + 1}
    drops = 0
    while True:
        cyc = M65.find_cycle(low)
        if cyc is None:
            break
        del low[cyc[0]]
        drops += 1
    diff, crit = C.boundary_matrices(levels, low)
    counts = [len(c) for c in crit]
    return {
        "f_vector": S.f_vector(by_dim),
        "faces": sum(len(v) for v in by_dim.values()),
        "pairs": len(low),
        "drops": drops,
        "critical": counts,
        "homology": E.homology(counts, diff),
    }


def describe(hom):
    out = []
    for dim, beta, tors in hom:
        if not beta and not tors:
            continue
        piece = "Z" + ("^%d" % beta if beta != 1 else "")
        for d in tors:
            piece += " + Z/%d" % d
        out.append("H%d = %s" % (dim, piece))
    return ", ".join(out)


def nonzero(hom):
    return [tuple(h) for h in hom if h[1] or h[2]]


def is_sphere(hom, dim):
    """H_* of S^dim: two points when dim = 0, else Z in 0 and dim."""
    if dim == 0:
        return nonzero(hom) == [(0, 2, [])]
    want = {0: 1, dim: 1}
    for p, beta, tors in hom:
        if beta != want.get(p, 0):
            return False
        if tors:
            return False
    return True


# ------------------------------------------------------------------ complexes

def small_complexes():
    """Controls whose integral homology is known by hand or by classical result."""
    c16 = [[a, b, c, d] for a in (0, 1) for b in (2, 3) for c in (4, 5) for d in (6, 7)]
    return [
        ("C4", [[0, 1], [1, 2], [2, 3], [3, 0]], [(0, 1, []), (1, 1, [])]),
        ("C5", [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0]], [(0, 1, []), (1, 1, [])]),
        ("tet-boundary", [[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]],
         [(0, 1, []), (2, 1, [])]),
        ("octahedron", [[a, b, c] for a in (0, 1) for b in (2, 3) for c in (4, 5)],
         [(0, 1, []), (2, 1, [])]),
        ("16-cell", c16, [(0, 1, []), (3, 1, [])]),
        ("torus", [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 6], [0, 6, 1],
                   [1, 2, 5], [2, 3, 6], [3, 4, 1], [4, 5, 2], [5, 6, 3], [6, 1, 4],
                   [2, 5, 4], [5, 4, 3]], [(0, 1, []), (1, 2, [])]),
        ("RP2", [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 1],
                 [1, 2, 4], [2, 3, 5], [3, 4, 1], [4, 5, 2], [5, 1, 3]],
         [(0, 1, []), (1, 0, [2])]),
        ("RP2-wedge-circle",
         [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 1],
          [1, 2, 4], [2, 3, 5], [3, 4, 1], [4, 5, 2], [5, 1, 3],
          [0, 6], [6, 7], [7, 0]],
         [(0, 1, []), (1, 1, [2])]),
    ]


def build_links(facets):
    """face -> the facets of its link, in one pass over the facets.

    The link of a face s is {f - s : f a facet containing s}, so this is a sum
    over facets of 2^|f| insertions -- 365 760 here -- rather than one scan of
    the whole 39 964-face complex per link, which would be 1.5e9 steps.
    """
    out = {}
    for f in facets:
        ft = tuple(sorted(f))
        for m in range(1, len(ft)):
            for s in itertools.combinations(ft, m):
                out.setdefault(s, []).append(tuple(x for x in ft if x not in s))
    return out


# ----------------------------------------------------------------------- main

def main(argv):
    t0 = time.time()
    artifact = {
        "round": 77,
        "title": "exact integral homology of every link of M(W(3,3))",
        "controls": {},
        "link_types": {},
    }

    ok_all = True
    for name, facets, want in small_complexes():
        by = S.faces_from_facets(facets)
        rec = exact_homology(by)
        rec["expected"] = [list(w) for w in want]
        rec["matches_expected"] = nonzero(rec["homology"]) == [tuple(w) for w in want]
        ok_all = ok_all and rec["matches_expected"]
        artifact["controls"][name] = rec
        print("%-16s f=%-22s %s  %s" % (name, rec["f_vector"], describe(rec["homology"]),
                                        "ok" if rec["matches_expected"] else "MISMATCH"))

    import joinprime
    faces, facets, _trapped = joinprime.w33_M()
    links = build_links(facets)
    total = len(links)
    print("")
    print("links to certify individually: %d  (M has %d faces, %d facets)"
          % (total, len(faces), len(facets)))
    print("")

    per_type = {}
    failures = []
    digest_lines = []
    for i, key in enumerate(sorted(links, key=lambda k: (len(k), k))):
        by = S.faces_from_facets(links[key])
        rec = exact_homology(by, seed=len(key))
        dim = len(rec["f_vector"]) - 1
        sphere = is_sphere(rec["homology"], dim)
        fv = tuple(rec["f_vector"])
        slot = per_type.setdefault(fv, {"dim": dim, "multiplicity": 0, "spheres": 0,
                                        "faces": rec["faces"], "critical": rec["critical"],
                                        "pairs": rec["pairs"], "drops": rec["drops"]})
        slot["multiplicity"] += 1
        if sphere:
            slot["spheres"] += 1
        # the face itself, not just its size: a digest over (size, f-vector,
        # verdict) would be a function of the histogram alone and could not tell
        # "37 084 links computed" from "9 representatives times a multiplicity"
        digest_lines.append("%s:%s" % (",".join(map(str, key)), sphere))
        if not sphere:
            failures.append([list(key), list(fv), [list(h) for h in rec["homology"]]])
        if (i + 1) % 5000 == 0:
            print("  %d/%d  %.0fs" % (i + 1, total, time.time() - t0), flush=True)

    for fv in sorted(per_type, key=lambda t: (len(t), t)):
        rec = per_type[fv]
        rec["all_spheres"] = rec["spheres"] == rec["multiplicity"]
        artifact["link_types"]["%d/%d" % (rec["dim"], fv[0])] = rec
        print("%-6s dim=%d mult=%-6d faces=%-5d crit=%-24s %s"
              % ("%d/%d" % (rec["dim"], fv[0]), rec["dim"], rec["multiplicity"],
                 rec["faces"], rec["critical"],
                 "sphere x%d" % rec["spheres"] if rec["all_spheres"] else "FAILURES"))

    artifact["links_total"] = total
    artifact["types_by_f_vector"] = len(per_type)
    artifact["links_certified"] = sum(r["spheres"] for r in per_type.values())
    artifact["failures"] = failures
    artifact["per_link_sha256"] = hashlib.sha256(
        "\n".join(digest_lines).encode()).hexdigest()
    artifact["all_controls_ok"] = all(v["matches_expected"]
                                      for v in artifact["controls"].values())
    artifact["all_links_spheres"] = not failures
    # no timing in the artifact: it must be a function of the mathematics,
    # not of the machine, or the digest is not reproducible

    blob = json.dumps(artifact, indent=1, sort_keys=True)
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    with open(os.path.join(HERE, "output", "link-spheres.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        fh.write(blob + "\n")
    print("")
    print("sha256 %s" % hashlib.sha256((blob + "\n").encode()).hexdigest())
    print("controls ok: %s   links spheres: %d/%d   %.1fs"
          % (artifact["all_controls_ok"], artifact["links_certified"], total,
             time.time() - t0))
    return 0 if (ok_all and not failures) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
