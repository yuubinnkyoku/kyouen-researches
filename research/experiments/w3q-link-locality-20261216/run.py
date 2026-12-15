"""Round 110 driver: the link census, the external gates, and the sphere-link locus.

Writes ``output/links.json``.  Everything is exact except where a link is marked
``method: mod2``, which is a genuinely weaker verdict and is counted separately.
"""

import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import links as K  # noqa: E402


def gates():
    """Every number this round is checked against something it did not produce."""
    out = {"clique_is_delta": {}, "spectrum": {}, "M_fvector": {},
           "euler": {}, "doily_dense": {}}
    for name in K.BOARDS:
        b = K.board_faces(name)
        clique = K.clique_complex((1 << b["n"]) - 1, b["nbr"])
        out["clique_is_delta"][name] = (
            K.level_faces(clique) == K.level_faces(b["delta"]))
        out["spectrum"][name] = (
            [len(level) for level in b["delta"]] == K.C.EXPECTED_SPECTRUM[name])
        out["M_fvector"][name] = (
            [len(level) for level in b["M"]] == K.C.EXPECTED_M_FVECTOR[name])
        rows = {}
        for side in K.SIDES:
            f = [len(level) for level in b[side]]
            published = K.C.EXPECTED_BETTI[name][{"delta": "delta", "M": "maxcap"}[side]]
            chi_f = sum((-1) ** i * value for i, value in enumerate(f))
            chi_b = sum((-1) ** i * value for i, value in enumerate(published))
            rows[side] = {"chi_f": chi_f, "chi_published_betti": chi_b,
                          "agree": chi_f == chi_b}
        out["euler"][name] = rows
    # Dense global homology, affordable only on the doily's 191 and 171 faces.
    b = K.board_faces("doily")
    for side in K.SIDES:
        rows = K.homology(b[side], what=("doily", side))
        got = [row[1] for row in rows]
        want = K.C.EXPECTED_BETTI["doily"][{"delta": "delta", "M": "maxcap"}[side]]
        out["doily_dense"][side] = {"free_ranks": got, "torsion": [row[2] for row in rows],
                                    "published": want,
                                    "agree": got == want and not any(row[2] for row in rows)}
    return out


def sphere_locus(record):
    """Per degree: orbits with a sphere link, split by membership in ``M``.

    Sphere-ness is orbit-invariant, because ``H`` acts by automorphisms and so carries
    ``lk(sigma)`` isomorphically to ``lk(h sigma)``.  The counts below are therefore face
    counts, not orbit counts, and ``R = M`` reduces to the two orbit sets agreeing.
    """
    out = []
    degrees = sorted({row["degree"] for row in record["sides"]["delta"]})
    for degree in degrees:
        rows = [r for r in record["sides"]["delta"] if r["degree"] == degree]
        inside = [r for r in rows if r["in_M"]]
        outside = [r for r in rows if not r["in_M"]]
        out.append({
            "degree": degree,
            "faces": sum(r["orbit_size"] for r in rows),
            "faces_in_M": sum(r["orbit_size"] for r in inside),
            "faces_outside_M": sum(r["orbit_size"] for r in outside),
            "sphere_in_M": sum(r["orbit_size"] for r in inside if r["defect"] is None),
            "sphere_outside_M": sum(r["orbit_size"] for r in outside if r["defect"] is None),
            "orbits_outside_M": len(outside),
            "orbits_outside_sphere": sum(1 for r in outside if r["defect"] is None),
        })
    return out


def summarise(record):
    """Totals that let a reader see at once how much of the census is exact."""
    counts = {}
    for side in K.SIDES:
        for method in ("exact", "mod2", "trivial", "dimension"):
            counts["%s/%s" % (side, method)] = sum(
                1 for row in record["sides"][side] if row["method"] == method)
        counts["%s/defect" % side] = sum(
            1 for row in record["sides"][side] if row["defect"] is not None)
        counts["%s/sphere" % side] = sum(
            1 for row in record["sides"][side] if row["defect"] is None)
        counts["%s/faces" % side] = sum(
            row["orbit_size"] for row in record["sides"][side])
    return counts


def main():
    started = time.time()
    out = {"round": 110, "core_limit": K.CORE_LIMIT, "boards": {}, "gates": None}
    for name in K.BOARDS:
        t0 = time.time()
        record = K.census(name)
        record["summary"] = summarise(record)
        record["sphere_locus"] = sphere_locus(record)
        out["boards"][name] = record
        print("%-8s %6.1fs  %s" % (name, time.time() - t0, record["summary"]),
              flush=True)
    out["gates"] = gates()
    # No wall-clock in the artifact: the JSON must be byte-reproducible.
    print("gates done after %.1fs" % (time.time() - started), flush=True)
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    path = os.path.join(HERE, "output", "links.json")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(out, handle, indent=1, sort_keys=True)
        handle.write("\n")
    print("gates", json.dumps(out["gates"], indent=1, sort_keys=True))
    print("elapsed %.1fs" % (time.time() - started))


if __name__ == "__main__":
    main()
