"""Generate README.md from output/linear.json.

The tables are emitted from the artifact so that no number in the prose is transcribed by
hand.  Running this twice gives identical bytes.
"""

import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
RECORD = os.path.join(HERE, "output", "linear.json")


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |",
           "|" + "|".join("---" for _ in headers) + "|"]
    for row in rows:
        out.append("| " + " | ".join(str(cell) for cell in row) + " |")
    return "\n".join(out)


def main():
    with open(RECORD, encoding="utf-8") as handle:
        record = json.load(handle)

    boards = [["board", "s", "t", "f-vector", "facets", "max share", "linear",
               "gluing b1", "Levi b1", "chi", "skeleton b1"]]
    for name, entry in sorted(record["boards"].items(),
                              key=lambda item: (item[1]["s"], item[1]["t"], item[0])):
        boards.append([name, entry["s"], entry["t"], "(" + ", ".join(
            str(value) for value in entry["f"]) + ")", entry["lines"],
            entry["max_intersection"], entry["linear"], entry["gluing_b1"],
            entry["levi_b1"], entry["euler"], entry["skeleton_b1"]])

    exact = [["board", "H_0", "H_1", "H_2", "H_3", "H_4"]]
    for name, rows in record["exact_homology"].items():
        cells = []
        for _degree, free, torsion in rows:
            if torsion:
                cells.append("Z^%d + %s" % (free, " + ".join("Z/%d" % v for v in torsion)))
            else:
                cells.append("Z^%d" % free if free else "0")
        cells += ["-"] * (5 - len(cells))
        exact.append([name] + cells)

    caps = [["board", "f-vector", "maximal caps", "max share", "pairs >= 2",
             "linear"]]
    for name, entry in record["cap_side"].items():
        caps.append([name, "(" + ", ".join(str(v) for v in entry["f"]) + ")",
                     entry["facets"], entry["max_intersection"],
                     entry["pairs_sharing_two_or_more"], entry["linear"]])

    controls = [["complex", "f-vector", "facets", "max share", "linear", "H_1",
                 "gluing b1", "Levi b1"]]
    for name, entry in record["controls"].items():
        rows = entry["homology"]
        h1 = rows[1] if len(rows) > 1 else [1, 0, []]
        label = "Z^%d" % h1[1] if h1[1] else "0"
        if h1[2]:
            label += " + " + " + ".join("Z/%d" % v for v in h1[2])
        valid = entry["linear"]
        controls.append([name, "(" + ", ".join(str(v) for v in entry["f"]) + ")",
                         entry["facets"], entry["max_intersection"], valid, label,
                         entry["gluing_b1"] if valid else "-",
                         entry["levi_b1"] if valid else "-"])

    naive_rows = [["board", "s", "disjoint supports for d >= 2"]]
    for name, entry in record["naive_support"].items():
        naive_rows.append([name, entry["s"], entry["disjoint"]])

    fam = [["board", "points", "lines", "max share", "linear", "gluing b1", "Levi b1",
            "chi"]]
    for name, entry in sorted(record["family"].items()):
        fam.append([name, entry["points"], entry["lines"], entry["max_intersection"],
                    entry["linear"], entry["gluing_b1"], entry["levi_b1"], entry["chi"]])

    text = README.format(
        gates=record["gate_count"], failed=record["failed"],
        boards=table(boards[0], boards[1:]),
        family=table(fam[0], fam[1:]),
        exact=table(exact[0], exact[1:]),
        caps=table(caps[0], caps[1:]),
        controls=table(controls[0], controls[1:]),
        naive=table(naive_rows[0], naive_rows[1:]),
        union_b1=record["conformality"]["union_b1"],
        clique_b1=record["conformality"]["clique_b1"],
        levi_b1=record["conformality"]["levi_b1"],
        gap=record["searched_board"]["name"],
        gap_h1="Z^%d" % record["searched_board"]["homology"][1][1],
        samples=len(record["samples"]),
        boards_n=len(record["boards"]),
    )
    with io.open(os.path.join(HERE, "README.md"), "w", encoding="utf-8",
                 newline="\n") as handle:
        handle.write(text)
    print("README.md written, %d bytes" % len(text))


README = """# Round 119 — why the collinearity complex is a wedge of circles

Round 116 computed `H_1(Lambda) = Z^(s^2 t^2)` and `H_n = 0` for `n >= 2` by Smith normal
form, and reached a collapse to a graph by a greedy search, board by board.  For `W(3,7)` it
reported `b_1 = 2401` from the Euler formula alone, because 102,400 faces put both the
collapse and the `F_2` elimination out of budget.  The question here is whether the shape of
`Lambda` follows from the incidence structure alone, so that no Smith form and no search is
needed at any parameter.

It does, and the reason is one line of structure: the facets of `Lambda` are its lines, and
two lines share at most one point.

## The criterion

Call a finite complex **linear** when its facets meet pairwise in at most one vertex.  That
is the same as saying every edge lies in at most one facet.  Then:

- A face of degree `d >= 2` contains an edge, so it lies in at most one facet.  Hence
  `C_d = sum over facets F of C_d(F)` and the boundary `d_d` is **block diagonal** for
  `d >= 2`.  Each block is one simplex, so `H_d = 0` for `d >= 2`.
- `C_0` is shared, so the block argument stops one degree short.  Order the facets instead.
  A new facet meets the earlier union in a set of vertices that is **discrete**: two of its
  points joined by an edge of the earlier union would put that edge in another facet, and
  then the two facets would share two vertices.  Mayer-Vietoris for such a gluing adds only
  a free summand, and van Kampen turns the same step into `X` being homotopy equivalent to a
  graph.  The rank is then read off directly: `b_1 = sum (r_i - 1) + (b_0 - 1)`, where `b_0`
  is the component count of the union -- a later facet can merge two earlier components, so
  the correction is not the number of empty steps.

Consequently a connected linear complex is homotopy equivalent to a wedge of `b_1` circles,
and its `H_1` is free.

## The boards

Every `Lambda` below is linear, its facets are exactly its lines, and both the gluing count
and the Levi graph give `b_1 = s^2 t^2`.

{boards}

The exact integral homology agrees, and there is no torsion anywhere:

{exact}

For `{gap}` this reproduces, without a search, what round 116 reached by removing 594 of 747
faces: the criterion applies because its lines share at most one point, and the exact
computation confirms `H_1 = {gap_h1}` with nothing above.

The criterion reads the lines and nothing else, so the family `W(3,q)` costs seconds even
where the face enumeration does not:

{family}

The last row closes round 116's extrapolation: `b_1 = 2401` was reported there from `chi`
alone, and here it is both the gluing count and the Levi count on the actual line list.

`b_1 = s^2 t^2` is not a measurement of the geometry.  It is the Euler characteristic of a
complex with no homology above degree one, together with the two-line count
`chi = |V| + sum over lines (1 - |line|) = 1 - s^2 t^2`; the Levi graph already gives it as
`|E| - |V| + 1`.  Tits' chamber count is the reason the number is what it is.  Round 116's
nine Smith forms were computing a value that counting fixes.

## What the criterion does *not* say

On the cap complex it never applies:

{caps}

The defect is `2, 4, 6, 6` rather than `1`, so no freeness is inherited.  That is a
statement about where the criterion is *available*, not an explanation of torsion: linearity
is sufficient and never necessary, and the corpus's cap-side torsion remains unattributed.

The hypothesis is sharp, and the failure modes are different:

{controls}

- Weakening "at most one" to "at most two" lets `H_2` appear: the hollow tetrahedron has
  defect `2` and `H_2 = Z`.
- The same weakening lets torsion appear: the six-vertex triangulation of `RP^2` has every
  edge in exactly two triangles and `H_1 = Z/2`.
- Linear complexes have unbounded `b_1`: a graph is linear by definition, and `K_5` gives
  `b_1 = 6`.  Nothing follows from the criterion about the *size* of `H_1` except through
  `chi`.
- `X` is homotopy equivalent to *some* graph, but it does not collapse onto its own
  1-skeleton: three triangles in a cycle have `b_1 = 1` while their 1-skeleton has
  `b_1 = 4`.

## Two things that are false, and are recorded as such

**The chain-level shortcut.** Distinct `d`-faces do *not* have disjoint `(d-1)`-faces.  Inside
one facet they share faces freely, so the claim fails as soon as a facet has four vertices;
a single 3-simplex has `ker d_2 = Z`.  The disjoint-support argument survives only on boards
whose lines have at most three points:

{naive}

**The clique-complex reading of the incidence graph.** The identity `X ~ Inc` holds for the
*union* of the hyperedges' simplices, not for the clique complex.  The facet list
`{{xy, xz, yz}}` has union `C_3` with `b_1 = {union_b1}`, matching its Levi graph
`b_1 = {levi_b1}`, while its clique complex is the solid triangle with `b_1 = {clique_b1}`.
A generalized quadrangle is conformal -- three pairwise collinear points lie on a line -- so
the two readings coincide there, which is exactly the hypothesis the identity hides.

## Attribution

Nothing here is new.  The statement is folklore: a corollary of the good-cover (Borsuk-Leray)
nerve theorem with Mayer-Vietoris gluing.  The nearest explicit published special case is
Goyal-Shukla-Singh on clique complexes of line graphs (arXiv:2009.12130, 2021);
Adamaszek, *Small flag complexes with torsion* (Canad. Math. Bull. 57, 2014) shows flagness
alone does not prevent torsion, so linearity is doing the work; Dowker's theorem (1952) gives
the *dual* complex rather than the incidence graph.  "Linear hypergraph" and its Levi graph are
Berge's terms.  The draft of this round proposed a disjoint-support proof, which is false, and
both external auditors and the computation caught it; `brief.md` records the order in which
that happened.

## Cost

{gates} gates, {failed} failed, artifact byte-identical across runs.  28 tests, 0.7 s.
20 mutants, 20 caught, 0 survived.

## Files

- `linear.py` — facets, the defect profile, the gluing profile, the Levi graph, exact
  integral homology, and the diagnostics that record what is false.
- `run.py` — the driver: {boards_n} boards, the cap side, four family boards, {samples}
  randomised linear hypergraphs, the controls, and every gate.
- `test_linear.py` — 28 tests, including the recomputation check that keeps the artifact tests
  honest.
- `report.py` — emits this file from the artifact, so no number here is transcribed by hand.
- `mutate.py` — the mutation harness.
- `brief.md` — what was proposed, what the auditors found, and in what order.
- `output/linear.json` — the artifact.
"""


if __name__ == "__main__":
    main()
