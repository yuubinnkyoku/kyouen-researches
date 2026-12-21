"""Driver: bind the collapse certificates into the statement "M(W(3,3)) is PL".

Run:  uv run --locked python run.py [--write]

The artifact is canonical JSON with no timings, so two runs are byte-identical.
Every gate raises: nothing is written unless the multiplicities agree with
K2090, every link is certified, and every Euler characteristic is the one a
sphere of that dimension has (which K2090 already knew by homology -- here it
is an independent check on the *complex*, not on the collapse).
"""

import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import pl as P  # noqa: E402

THEOREM = {
    "statement": (
        "Every nonempty link of M(W(3,3)) is a PL sphere of its dimension, and "
        "therefore M(W(3,3)) is a combinatorial, hence PL, 6-manifold."
    ),
    "lemmas": [
        "Whitehead: a compact PL manifold with boundary that collapses to a "
        "point is a PL ball.  Only this direction is used; the converse fails "
        "(Bing's house is a non-collapsible 3-ball), so a failed search would "
        "have proved nothing.",
        "If K is a PL d-manifold and K minus the interior of a facet sigma "
        "collapses to a point, then K is sigma glued to a PL d-ball along its "
        "boundary, i.e. a PL d-sphere.",
        "If every link of a finite simplicial complex is a PL sphere of the "
        "right dimension, the stars are PL balls and give PL charts, so the "
        "complex is a PL manifold.",
    ],
    "hypotheses_verified": [
        "dim 0 links: exactly 2 points.",
        "dim 1 links: connected and 2-regular, so a single cycle.",
        "dim >= 2 links: pure, connected, every vertex link is a PL sphere of "
        "one dimension lower (this is the induction the pass performs), and "
        "deleting one facet leaves a collapsible complex.",
    ],
    "not_claimed": [
        "PL homeomorphism with CP^3.  K2095 gives a homotopy equivalence; "
        "upgrading it to a PL homeomorphism is a surgery structure-set "
        "question, not a finite computation.",
        "Smoothability, or any statement about a smooth CP^3.",
        "Minimality of the triangulation: 40 vertices and 2,880 facets are "
        "what the cap complex has, not a lower bound.",
    ],
}


def fail(message, *args):
    raise RuntimeError("%s: %r" % (message, args))


def collect():
    levels, m_levels = P.M65.board_complexes(P.BOARD)
    if tuple(len(l) for l in m_levels) != P.EXPECTED_M_F:
        fail("M f-vector is not K2033's", [len(l) for l in m_levels])
    # `morse.py` gates the maximum-cap enumeration with `assert info["exhausted"]`,
    # which vanishes under `python -O`; a truncated enumeration would still give a
    # closed complex, just a different one.  Count the caps and raise here.
    recorded = P.M65.C.EXPECTED_MAXCAPS[P.BOARD]
    if len(m_levels[6]) != recorded:
        fail("maximum-cap census is not the recorded one", len(m_levels[6]), recorded)
    facets = [frozenset(P.bits(mask)) for mask in m_levels[6]]
    if len(set(facets)) != len(facets):
        fail("duplicate facet")
    idx = P.link_index(facets)
    return facets, idx


def classify(idx):
    """One pass from dim 5 down to dim 0, so lower links are already known."""
    verdict = {}
    rows = []
    for d in range(5, -1, -1):
        faces_d = sorted((f for f in idx if len(f) == d + 1), key=P.key)
        for sigma in faces_d:
            dim = 5 - d
            gens = P.link_of(idx, sigma)
            L = P.faces_of(gens)
            row = {
                "dim": dim,
                "vertices": sum(1 for f in L if len(f) == 1),
                "f_vector": P.f_vector(L),
                "euler": P.euler(L),
                "connected": P.is_connected(L),
                "pure": P.is_pure(gens, L, dim),
            }
            if dim == 0:
                row["kind"] = "points"
                row["ok"] = len(L) == 2
                row["tried"] = 0
                row["steps"] = 0
            elif dim == 1:
                row["kind"] = "cycle"
                row["ok"] = P.cycle_check(L)
                row["tried"] = 0
                row["steps"] = 0
            else:
                row["kind"] = "collapsible"
                vertex_ok = True
                for w in sorted({next(iter(x)) for x in L if len(x) == 1}):
                    tau = frozenset(sigma) | frozenset((w,))
                    rec = verdict.get(tau)
                    if rec is None:
                        fail("link of a larger face was not classified", tau)
                    if not rec["ok"] or rec["dim"] != dim - 1:
                        vertex_ok = False
                ok, tried, steps, left = P.sphere_by_deletion(L)
                row["vertex_links_spheres"] = vertex_ok
                row["tried"] = tried
                row["steps"] = steps
                row["ok"] = vertex_ok and row["pure"] and row["connected"] and ok
                if not ok:
                    row["stuck_with"] = left
            verdict[sigma] = row
            rows.append((sigma, row))
    return verdict, rows


def gates(rows, facets):
    if len(rows) != 37084:
        fail("wrong number of links", len(rows))
    if len(rows) + len(facets) != 39964:
        fail("links + facets is not the face count")
    by_type = {}
    for sigma, row in rows:
        t = (row["dim"], row["vertices"])
        by_type.setdefault(t, []).append((sigma, row))
    if {t: len(v) for t, v in by_type.items()} != P.EXPECTED_TYPES:
        fail("multiplicities are not K2090's", {t: len(v) for t, v in by_type.items()})
    for t, group in sorted(by_type.items()):
        if len({tuple(r["f_vector"]) for _, r in group}) != 1:
            fail("two links of one type have different f-vectors", t)
        if len({r["euler"] for _, r in group}) != 1:
            fail("two links of one type have different Euler characteristic", t)
        want = 1 + (-1) ** t[0]
        if group[0][1]["euler"] != want:
            fail("link Euler characteristic is not that of a sphere", t, group[0][1]["euler"], want)
        for _sigma, r in group:
            if not r["ok"]:
                fail("link not certified", t, r)
            if t[0] >= 1 and not r["connected"]:
                fail("link not connected", t)
            if t[0] >= 2 and not r["pure"]:
                fail("link not pure", t)
    return by_type


def type_rows(by_type):
    out = []
    for t in sorted(by_type):
        group = by_type[t]
        digest = hashlib.sha256()
        for sigma, r in sorted(group, key=lambda gr: P.key(gr[0])):
            digest.update(("%s|%d|%d|%d|" % (P.key(sigma), r["tried"], r["steps"], int(r["ok"]))).encode())
        tried = sorted({r["tried"] for _, r in group})
        steps = sorted({r["steps"] for _, r in group})
        out.append({
            "dim": t[0],
            "vertices": t[1],
            "f_vector": group[0][1]["f_vector"],
            "euler": group[0][1]["euler"],
            "multiplicity": len(group),
            "verdict": "PL sphere",
            "facets_tried": tried,
            "first_choice_worked": sum(1 for _, r in group if r["tried"] == 1),
            "steps": steps,
            "digest": digest.hexdigest(),
        })
    return out


def main():
    write = "--write" in sys.argv
    facets, idx = collect()
    verdict, rows = classify(idx)
    by_type = gates(rows, facets)
    table = type_rows(by_type)

    payload = {
        "board": P.BOARD,
        "side": "M",
        "f_vector": list(P.EXPECTED_M_F),
        "faces": sum(P.EXPECTED_M_F),
        "facets": len(facets),
        "links_classified": len(rows),
        "types": table,
        "total_collapse_steps": sum(r["steps"] for _, r in rows),
        "max_facets_tried": max(r["tried"] for _, r in rows),
        "theorem": THEOREM,
    }
    # The digest is taken over the exact bytes that are written, so
    # `sha256sum output/pl.json` and the printed value agree.  Nothing about the
    # digest is stored in the payload: a self-referential field cannot be checked
    # by hashing the file.
    text = json.dumps(payload, sort_keys=True, indent=1) + chr(10)
    digest = hashlib.sha256(text.encode()).hexdigest()

    for row in table:
        effort = ("first %d/%d" % (row["first_choice_worked"], row["multiplicity"])
                  if row["dim"] >= 2 else "direct")
        print("%2d/%2d  x%-6d f %-34s chi=%2d  %-14s %s"
              % (row["dim"], row["vertices"], row["multiplicity"],
                 row["f_vector"], row["euler"], effort, row["verdict"]))
    print("links %d, facets %d, collapse steps %d, max facets tried %d"
          % (payload["links_classified"], payload["facets"],
             payload["total_collapse_steps"], payload["max_facets_tried"]))
    print("sha256", digest)

    if write:
        out = os.path.join(HERE, "output")
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "pl.json"), "w", newline=chr(10)) as fh:
            fh.write(text)
        print("wrote", os.path.join(out, "pl.json"))


if __name__ == "__main__":
    main()
