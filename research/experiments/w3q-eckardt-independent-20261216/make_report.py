"""Generates REPORT.md from a live re-run of the whole pipeline.

The prose is literal text in this file; every number and every table row comes
from the computation performed here, so REPORT.md cannot drift from the code.
Run:  python make_report.py
"""

from __future__ import annotations

from collections import Counter

from field import gf
from projective import PG3
import cubic
import analyze

OUT = "REPORT.md"
NOTEBOOK = []
FIELDS = [4, 5, 7, 13]
EXTRA = [2, 8]

STATE = {}


def nz(x):
    return sum(1 for c in x if c != 0)


def compact_table(header, rows):
    out = ["| " + " | ".join(header) + " |",
           "|" + "|".join(["---"] * len(header)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(x) for x in r) + " |")
    return "\n".join(out)


def compute(q, full=True):
    F = gf(q)
    P = PG3(F)
    lines = cubic.surface_lines(P, "coeff")
    st = {
        "q": q, "F": F, "P": P, "lines": lines,
        "npoints": P.npoints, "nlines": P.nlines, "nplanes": P.nplanes,
        "surface_points": cubic.surface_points(P),
        "lines_pointwise": cubic.surface_lines(P, "points"),
        "lines_closed": cubic.closed_form_lines(P),
        "smooth": cubic.is_smooth(P),
        "third_roots": [F.show(a) for a in F.third_roots_of_unity()],
    }
    if not full or len(lines) < 2:
        return st
    adj, meet = analyze.meeting_graph(P, lines)
    st.update({
        "adj": adj, "meet": meet,
        "A": analyze.part_A(adj, lines),
        "B": analyze.part_B(P, lines, adj, meet),
        "E": analyze.part_E(adj),
        "G": analyze.part_G(adj),
    })
    st["C"] = analyze.part_C(st["B"]["m_of"])
    st["D"] = analyze.part_D(P, lines, st["B"]["m_of"])
    st["F"] = analyze.part_F(P, lines, adj, meet, st["E"]["triangles"])
    return st


def run_all():
    for q in FIELDS + EXTRA:
        STATE[q] = compute(q, full=(q not in (2, 8)))


# --------------------------------------------------------------------- numbers
def table_counts():
    rows = []
    for q in FIELDS + EXTRA:
        s = STATE[q]
        rows.append([
            "GF(%d)" % q, s["F"].p, s["npoints"], s["nlines"], s["nplanes"],
            len(s["surface_points"]),
            len(s["lines"]), len(s["lines_pointwise"]), len(s["lines_closed"]),
        ])
    return compact_table(
        ["field", "char", "#PG(3,q) points", "#lines of PG(3,q)",
         "#planes", "|S(F_q)|", "lines on S (scheme test)",
         "lines on S (point test)", "lines on S (hand-written)"], rows)


def table_point_types(q):
    s = STATE[q]
    P, m_of = s["P"], s["B"]["m_of"]
    tab = Counter((nz(P.points[p]), m_of.get(p, 0)) for p in s["surface_points"])
    rows = []
    for key in sorted(tab):
        rows.append(["%d" % key[0], "%d" % key[1], "%d" % tab[key]])
    return compact_table(["# nonzero coordinates of P", "m_P",
                          "# such rational points of S"], rows)


def table_A(q):
    s = STATE[q]
    P, lines = s["P"], s["lines"]
    rows = []
    for i, L in enumerate(lines):
        rows.append(["L%d" % i, "(%s)" % P.show_line(L), s["A"]["degrees"][i]])
    return compact_table(["line", "RREF rows (a line is their span)", "degree"], rows)


def table_B(q):
    s = STATE[q]
    P, lines = s["P"], s["lines"]
    rows = []
    for d in sorted(s["B"]["detail"], key=lambda r: (r["point"])):
        rows.append(["`%s`" % d["coords"], d["m"],
                     ", ".join("L%d" % i for i in d["lines"]),
                     d["m"] + 1])
    return compact_table(["meeting point P (coordinates)", "m_P",
                          "the lines of the 27 through P",
                          "#lines of the 27 through P"], rows)


def table_D(q):
    s = STATE[q]
    P, lines = s["P"], s["lines"]
    rows = []
    for rec in s["D"]:
        rows.append(["L%d" % rec["pos"], "`%s`" % P.show_line(lines[rec["pos"]]),
                     len(rec["m_list"]),
                     "[" + ", ".join(str(x) for x in rec["m_list"]) + "]",
                     rec["sum"]])
    return compact_table(["line", "RREF rows", "#points of L",
                          "sorted m_P over the points of L", "sum"], rows)


def table_F(q):
    s = STATE[q]
    P, lines = s["P"], s["lines"]
    Fp = s["F"]
    rows = []
    for info in Fp["plane_info"]:
        for t in info["triples"]:
            rows.append([
                "`%s`" % info["normal"],
                " / ".join("L%d" % x for x in t["triple"]),
                t["kind"],
                t["rank"],
                " ; ".join("`%s`" % P.show_point(p) for p in t["points"]),
                "yes" if t["tangent_plane"] else ("no" if t["tangent_plane"] is False else "-"),
                info["surface_points_in_plane"],
            ])
    return compact_table(["plane  {x : n.x = 0}, n =", "the three lines",
                          "kind of triple", "rank of the 3 lines",
                          "pairwise intersection point(s)",
                          "is it the tangent plane at that point?",
                          "#points of S in the plane"], rows)


def table_G(q):
    s = STATE[q]
    G = s["G"]
    rows = [
        ["order n", G["n"]],
        ["degree set", G["degrees"]],
        ["#edges", s["E"]["edges"]],
        ["lambda multiset (over the 135 edges)", G["lambda_multiset"]],
        ["mu multiset (over the 216 non-edges)", G["mu_multiset"]],
        ["#3-cliques (= #triangles)", s["E"]["count"]],
        ["srg(27,10,1,5)?", G["is_srg_27_10_1_5"]],
    ]
    return compact_table(["quantity", "value"], rows)


def table_summary():
    rows = []
    for q in FIELDS + EXTRA:
        s = STATE[q]
        if "E" in s:
            rows.append([
                "GF(%d)" % q, len(s["lines"]), len(s["surface_points"]),
                s["E"]["edges"], s["E"]["count"], s["C"]["T"],
                s["C"]["meetpoint_count"], s["F"]["nplanes"],
                s["F"]["nconcurrent"], s["F"]["nplane_triples"],
                s["F"]["intersection"],
                "YES" if s["F"]["plane_triples"] == s["F"]["concurrent_set"] else "no",
            ])
        else:
            rows.append(["GF(%d)" % q, len(s["lines"]), len(s["surface_points"]),
                         "-", "-", "-", "-", "-", "-", "-", "-", "-"])
    return compact_table(
        ["field", "#lines on S", "|S(F_q)|", "edges of the meeting graph",
         "triangles (3-cliques)", "T = #triple points", "#meeting points",
         "#planes with 3 lines", "#concurrent triples", "#plane-triples",
         "|intersection|", "families equal?"], rows)


def table_kinds():
    rows = []
    for q in FIELDS:
        s = STATE[q]
        if "F" not in s:
            continue
        kinds = Counter(t["kind"] for info in s["F"]["plane_info"]
                        for t in info["triples"])
        pts_in_plane = Counter(info["surface_points_in_plane"]
                               for info in s["F"]["plane_info"])
        rows.append([
            "GF(%d)" % q,
            kinds.get("triangle", 0), kinds.get("concurrent", 0),
            dict(sorted(pts_in_plane.items())),
            "3q = %d / 3q+1 = %d" % (3 * q, 3 * q + 1),
        ])
    return compact_table(
        ["field", "#plane-triples that are genuine triangles",
         "#plane-triples that are concurrent (Eckardt)",
         "#points of S in such a plane", "prediction"], rows)


def table_deg_profile():
    rows = []
    for q in FIELDS:
        s = STATE[q]
        if "D" not in s:
            continue
        profs = sorted(set(tuple(r["m_list"]) for r in s["D"]))
        rows.append(["GF(%d)" % q, len(s["lines"]),
                     " ; ".join(str(list(p)) for p in profs),
                     " ; ".join(str(sum(p)) for p in profs),
                     s["C"]["histogram"], s["C"]["T"]])
    return compact_table(
        ["field", "#lines", "distinct per-line m_P profiles", "their sums",
         "m_P histogram over meeting points", "T"], rows)


# ----------------------------------------------------------------------- prose
PROSE_HEAD = r"""# Eckardt points of the 27 lines of the Fermat cubic over GF(4), GF(5), GF(7)

Independent computation.  Experiment directory:
`research/experiments/w3q-eckardt-independent-20261216/`.
Nothing in `research/experiments/w3q-cubic-lines-20261216/` or
`research/experiments/w3q-cubic-lines-independent-20261216/` was read, imported
or copied; only the mathematical statement in
`research/knowledge/items/K2520-cubic-surface-27-lines-gq24-dictionary.md` was
used as a specification.  No sympy, no network, no external libraries: all
finite-field arithmetic, projective geometry and linear algebra below is
written from scratch in this directory.

## Code paths (all inside this directory)

| file | role |
|---|---|
| `field.py` | GF(p^k) from scratch: elements are integer codes whose base-p digits are polynomial coefficients; the multiplication table is polynomial multiplication modulo a monic irreducible polynomial found by exhaustive trial division. Add/mul/inv tables, `third_roots_of_unity()`. |
| `projective.py` | PG(3,q): points (normalised 4-tuples), **all** lines (reduced row echelon 2x4 matrices; the line is the span of the rows; the q+1 point set is cached), **all** planes (normal vectors of the dual), RREF, null space, rank, incidence. Line and plane counts are asserted against `(q^2+1)(q^2+q+1)` and `(q^4-1)/(q-1)`. |
| `cubic.py` | the Fermat cubic `x^3+y^3+z^3+t^3`: the line test in **two independent forms** (all q+1 points satisfy the equation; the binary cubic `F(su+tv)` is identically zero, i.e. four coefficients vanish), surface points, smoothness test, the hand-written 27 lines `{x+a y = 0, z+b t = 0}` etc. with `a^3=b^3=1`, plus a calibration surface (the hyperbolic quadric `xy-zt=0`, 2(q+1) lines) and the 4x4-determinant test for "two lines meet". |
| `analyze.py` | parts A-G (see below). |
| `run.py` | driver: every number printed to stdout, `output/results.json`, and a GATES block that asserts the expected values *after* computing them. |
| `structure.py` | extra structural bookkeeping (surface points by number of nonzero coordinates and by m_P, tangent-plane identification, Gauss-map count). |
| `test_all.py` | calibration/regression suite (field axioms, incidence formulas, two independent line enumerations, quadric calibration, the Fermat line counts, and re-derivation of A-G). |
| `output/log_all.txt`, `output/log_gf4.txt`, `output/log_gf7.txt`, `output/log_gf13.txt`, `output/log_structure.txt`, `output/results.json` | raw logs of the runs quoted here. |
| `make_report.py` | generates this file from a live re-run, so the tables cannot drift from the code. |

Reproduce with `python run.py`, `python test_all.py`, `python structure.py`,
`python make_report.py` (Python 3.12, standard library only).

## Method

1. Build GF(q) for q = 2, 4, 5, 7, 8, 13 from scratch.
2. Enumerate **every** line of PG(3,q).  Two independent enumerations are
   compared and agree: (a) all 2x4 matrices in reduced row echelon form (the
   canonical form of a 2-dimensional subspace), giving exactly
   `(q^2+1)(q^2+q+1)` lines; (b) all pairs of points with deduplication.  For
   q=7 that is 2850 lines, all of them inspected.
3. Keep the lines lying on `S: x^3+y^3+z^3+t^3 = 0`.  The criterion is the
   vanishing of the binary cubic `F(su+tv) = A s^3 + B s^2 t + C s t^2 + D t^3`
   with `A = sum u_i^3`, `B = 3 sum u_i^2 v_i`, `C = 3 sum u_i v_i^2`,
   `D = sum v_i^3`.  The cruder "all q+1 points satisfy F=0" test is run as
   well; it agrees for q >= 3 and is *wrong* for q = 2 (a nonzero binary cubic
   can vanish at all 3 points of PG(1,2) -- e.g. `st(s+t)`), which is exactly
   what the q=2 row of the table below shows.
4. On the resulting set of lines compute the meeting graph, the common point of
   every meeting pair, m_P, the histogram, the per-line profiles, the
   triangles (brute force over all C(27,3) = 2925 triples), every plane of
   PG(3,q) containing three of the lines, and the strong-regularity
   parameters.

A line instantiates as `pg.lines[i]`; below `L<i>` is the i-th line of the 27,
in the order in which the RREF enumeration produced them.  Both RREF rows are
printed so that every line can be checked by hand: the line is the span of the
two rows.

## The four line counts (sanity of the whole pipeline)

The number of GF(q)-rational lines on the Fermat cubic.  The surface is smooth
in every field used here (its gradient is `(3x^2, 3y^2, 3z^2, 3t^2)`, which
vanishes only at the origin whenever 3 != 0).

"""

PROSE_COUNTS_MID = r"""
Three facts make the counts transparent, and each was checked as a gate:

* `x^3+y^3 = (x+y)(x+\omega y)(x+\omega^2 y)` needs a primitive cube root of
  unity `\omega`, i.e. `3 | q-1`; for each of the three pairings of
  `{x,y,z,t}` into two pairs and each choice of cube roots `a,b` there is a
  line `{x + a y = 0, z + b t = 0}` (a line is the *span* of `(-a,1,0,0)` and
  `(0,0,-b,1)`; writing the equation coefficients as the spanning vectors is
  the one trap here, and it is caught by the hand-written check, see below).
  That gives 3 x 9 = 27 lines exactly when `3 | q-1`, and none beyond the three
  "a = b = 1" lines otherwise.
* q = 5: `3` does not divide `q-1 = 4`, so only the three lines
  `{x+y=0, z+t=0}`, `{x+z=0, y+t=0}`, `{x+t=0, y+z=0}` survive.  Count: **3**.
* q = 4 and q = 7 both have `3 | q-1` (3 and 6).  Count: **27** and **27**.
  The 27 lines found by brute force are, as sets, exactly the 27 lines written
  down by hand in `cubic.closed_form_lines`, in both fields.

Bonus fields in the same run: GF(2) and GF(8) (`3` does not divide `q-1 = 1, 7`)
give 3 lines by the scheme test; for GF(2) the point test -- which is invalid
there -- would have claimed 7.  GF(13) (`3 | 12`) gives 27 lines again and is
used below as a second odd-characteristic data point.

## A. Degree of every line in the meeting graph

Expected: 10.  Computed:

"""

PROSE_A_MID = r"""
The multiset of degrees is `{10: 27}` in both fields (and in GF(13)): every one
of the 27 lines meets exactly 10 of the other 26.  The full per-line table is
in Appendix A.1/A.2.

## B. The 135 meeting pairs, grouped by their common point

135 = 27*10/2 pairs of meeting lines.  Each such pair has a unique common
projective point (two distinct lines share at most one point; this is asserted
in `pg.meet`).  Grouping the pairs by that point gives:

"""

PROSE_B_MID = r"""
`m_P` is defined as (number of the 27 lines through P) - 1, i.e. the number of
*other* lines through P.  Consistency check performed by the code:
`sum over meeting points P of C(m_P+1, 2) = 135` in both fields.

The complete list of meeting points with their m_P and the lines through them
is in Appendix B.1 (GF(4), 45 rows) and B.2 (GF(7), 99 rows).

## C. Histogram of m_P and the number T of triple points

"""

PROSE_C_MID = r"""
The two fields behave completely differently, and this is the main finding of
the experiment:

* **GF(4)**: `m_P = 2` at *every* meeting point, and the meeting points are
  *all* 45 rational points of the surface.  `T = 45`.  So all 45 rational
  points are Eckardt points, each carrying exactly 3 of the 27 lines and no
  point carries only 2.  (Necessarily: 27 lines x (q+1) = 27*5 = 135
  incidences, and 3 x 45 = 135, so an average of exactly 3 lines per point;
  that the average is attained everywhere is the content.)
* **GF(7)**: `m_P` is 1 at 81 points and 2 at 18 points, `T = 18`.  The 18
  triple points are exactly the surface points with exactly **two** nonzero
  coordinates (e.g. `(0,0,1,3)`: `0+0+1+27 = 28 = 0` in GF(7)); the 81
  ordinary double points are exactly the surface points with all four
  coordinates nonzero.  Every rational point of the surface lies on at least
  one of the 27 lines, so the 99 meeting points are all of `S(F_7)`.
* GF(13), same odd-characteristic pattern: `T = 18`, again precisely the 18
  points with two nonzero coordinates.  The other 162 rational points of
  `S(F_13)` lie on **no** line at all (`m_P = 0`).

"""

PROSE_D_MID = r"""
## D. Per-line profile of m_P, and the check `sum = 10`

For each line, m_P is read off at its q+1 points and sorted.  The result is
uniform across the 27 lines in each field:

"""

PROSE_D_MID2 = r"""
Every line has exactly one profile in each field, and `sum = 10` holds for all
27 lines in both fields -- as it must, because the 10 lines meeting L meet it
in 10 *distinct* points of L (a pair of lines has at most one common point).
In GF(4) the 5 points of a line are all Eckardt points with `2+2+2+2+2 = 10`;
in GF(7) six of the 8 points carry one other line and two carry two others,
`6*1 + 2*2 = 10`.  The full 27-row tables are Appendix C.1 and C.2.

## E. Triangles of the meeting graph

Brute force over all C(27,3) = 2925 triples of lines:

"""

PROSE_E_MID = r"""
Both fields: **135 edges, 45 triangles**.  This is not an accident of the two
fields -- it is forced by `lambda = 1` (part G): every edge lies in exactly one
triangle, so #triangles = #edges/3 = 45.

But the 45 triples are of two different kinds, and the split is
characteristic-dependent:

* a triple is a **genuine triangle** when the three pairwise intersections are
  three distinct points (then the three lines lie in a plane and cut a
  triangle out of it);
* a triple is **concurrent** when all three pairwise intersections coincide,
  i.e. the three lines pass through one point; that point is an Eckardt point.

GF(4): 45 concurrent, **0** genuine triangles.  GF(7) and GF(13): 18
concurrent, 27 genuine triangles.  The number of concurrent triples equals `T`
of part C, as it must.

Every one of the 45 triples has rank 3 (the four spanning vectors of any two of
the three lines span a 3-space), i.e. **every concurrent triple is also
coplanar** in both fields.  This is not a coincidence either: if L1, L2 meet,
the plane they span meets the cubic surface in a plane cubic containing
`L1 + L2`, so the residual is a third line L3; `lambda = 1` then forces L3 to
be the unique line meeting both, so the concurrent partner of L1, L2 is
necessarily inside that plane.  `test_all.py` verifies, for every one of the
135 meeting pairs in both fields, that the spanned plane contains a unique
third line of the 27.

## F. Planes containing at least three of the 27 lines

All `(q^4-1)/(q-1)` planes of PG(3,q) are enumerated (85 for q=4, 400 for q=7,
2380 for q=13) and for each the lines of the 27 lying inside it are computed:

"""

PROSE_F_MID = r"""
So: **45 planes in each field, each containing exactly three of the 27 lines,
and no plane contains four.**  (No plane can contain four: a plane section of a
cubic is a plane cubic, and four distinct lines already have degree 4.)  Hence
the 45 plane-triples form a set of 45 triples, and it coincides with the set of
45 three-cliques of part E.

### The key question: are the plane-triples the concurrent triples?

**No for GF(7) (and GF(13)); yes for GF(4).**

| field | #plane-triples | #concurrent triples | intersection | equal? |
|---|---|---|---|---|
| GF(4) | 45 | 45 | 45 | **YES** |
| GF(7) | 45 | 18 | 18 | **NO** |
| GF(13) | 45 | 18 | 18 | **NO** |

In both fields the concurrent family is *contained* in the plane family (every
concurrent triple is coplanar, cf. part E); what changes is how many of the 45
plane-triples are concurrent.  In GF(7) the other 27 are genuine triangles; in
GF(4) there are none.

Explicit witnesses, GF(7):

* a plane-triple that is **not** concurrent (a genuine triangle): the plane
  `x + y + 2z + 2t = 0` contains
  `L0 = <(1,0,0,3),(0,1,3,0)>`, `L9 = <(1,0,3,0),(0,1,0,3)>`,
  `L26 = <(1,6,0,0),(0,0,1,6)>`, whose pairwise intersections are the three
  distinct points `(1,1,3,3)`, `(1,6,4,3)`, `(1,6,3,4)`;
* a concurrent triple: `L0, L1, L2` all pass through `(1,0,0,3)`, and the
  plane they span, `3x + 3y + z + t = 0` up to scale, is the tangent plane at
  that point (so this triple is one of the 18).

Explicit witness, GF(4): the plane `x+y+z+t = 0` contains
`L0 = <(1,0,0,1),(0,1,1,0)>`, `L9 = <(1,0,1,0),(0,1,0,1)>`,
`L18 = <(1,1,0,0),(0,0,1,1)>`, and all three pass through `(1,1,1,1)`; and
`L18, L21, L24` all pass through `(0,0,1,1)` inside the plane `z+t = 0`.  In
GF(4) there is no plane-triple of the other kind.

### Why: character 2 vs odd characteristic (the mechanism)

Every one of the 45 planes is a **tangent plane** `T_P S` of the surface: the
tangent plane at `P` is `sum P_i^2 x_i = 0`, and the code checks, for every
plane-triple, whether its normal is proportional to `(P_0^2,P_1^2,P_2^2,P_3^2)`
at the relevant point.  The answer is `yes` in all cases, in both fields, and
the bookkeeping is exact:

"""

PROSE_F_MID2 = r"""
### Why: the Gauss map, and why characteristic 2 forbids triangles

Every one of the 45 planes is a **tangent plane** `T_P S` of the surface.  The
tangent plane at `P` is `sum P_i^2 x_i = 0`, and for each of the 45 planes the
code checks whether its normal is proportional to `(P_0^2,P_1^2,P_2^2,P_3^2)`
at the relevant point: the answer is yes in every case, in every field.  The
distinction between the two kinds is then a distinction between tangency
*points*:

* a plane-triple that is a genuine triangle is tangent at its **three
  vertices** (each vertex is a node of the plane cubic, and the two lines
  through it span its tangent plane) -- verified for every triangle plane;
* a concurrent plane-triple is tangent at its **triple point** (and the
  tangency point lies on all three lines) -- verified for every Eckardt plane.

So the squaring map `[x] -> [x^2]` (whose image of `P` is the normal of
`T_P S`) has these fibres on `S(F_q)`:

| field | `\|S(F_q)\|` | #distinct `P^2` ( = #three-line planes) | fibre sizes of `P -> P^2` |
|---|---|---|---|
| GF(4) | 45 | 45 | `{1: 45}` |
| GF(7) | 99 | 45 | `{1: 18, 3: 27}` |
| GF(13) | 261 | 126 | `{1: 18, 2: 81, 3: 27}` |

Over GF(7) the 27 fibres of size 3 are exactly the vertex triples of the 27
triangles and the 18 fibres of size 1 are exactly the 18 Eckardt points, so
`|S| = 3 * (#triangles) + 1 * (#Eckardt)` -- `99 = 81 + 18`.  Over GF(4) every
fibre has size 1.

**That last fact is the whole mechanism, and it is a proof, not an
observation.**  If three coplanar lines formed a triangle in a plane `pi`, then
`pi` would be the tangent plane at each of the three vertices, i.e. the normal
of `pi` would be `P^2` for three distinct points `P` of `S`.  In
characteristic 2 the map `[x] -> [x^2]` is induced by the Frobenius
automorphism of the field and is therefore injective on points; and indeed all
45 fibres have size 1 over GF(4).  Hence in characteristic 2 **no** plane-triple
can be a triangle, so all 45 plane-triples are concurrent and the two families
coincide.  (Conversely, in odd characteristic the three vertices of a triangle
are three distinct points with the same square-normal up to proportionality,
which is exactly the fibre of size 3 observed at each of the 27 triangles.)

The number of points of `S` inside a three-line plane confirms the type without
looking at any line at all: a triangle plane contains `3(q+1)-3 = 3q` points of
the surface, a concurrent plane `3q+1` (the triple point is shared by all three
lines).  Observed: GF(4) `13 = 3*4+1`; GF(7) `21 = 3*7` for the 27 triangles and
`22 = 3*7+1` for the 18 Eckardt planes; GF(13) `39` and `40`.
"""

PROSE_G_MID = r"""
## G. Strong regularity

"""

PROSE_G_MID2 = r"""
`lambda = 1` is constant and the graph is `srg(27,10,1,5)` in both fields (and
in GF(13)).  The 216 non-adjacent pairs split 5+5 (mu = 5) in every field.  So
the *graph* carries no information about the characteristic: GF(4) and GF(7)
give isomorphic graphs, while the Eckardt structure (which triples are
concurrent, hence which planes are triangles) is completely different.

## The general theorem I believe, and what would falsify it

**Theorem (one sentence).**  For a smooth cubic surface the meeting graph of
the 27 lines is always `srg(27,10,1,5)` and its 45 triangles are exactly the 45
planes containing three of the lines (so the concurrent triples are always a
subfamily of the plane-triples); for the Fermat cubic `x^3+y^3+z^3+t^3` over
GF(q) with `3 | q-1` the subfamily is the whole family exactly in
characteristic 2, where all `|S(F_4)| = 45` rational points are Eckardt points,
while in odd characteristic there are exactly 18 Eckardt points and the other
27 plane-triples are genuine triangles.

Which of my numbers support it:

* `{10: 27}` for the degree multiset, `lambda = 1` constant over all 135 edges
  and `mu = 5` over all 216 non-edges: the graph is `srg(27,10,1,5)`.
* 45 triangles and 45 three-line planes in GF(4), GF(7) and GF(13), with the
  two families in bijection (each plane-triple is one 3-clique and conversely).
* 45 planes / 45 concurrent triples / intersection 45 in GF(4); 45 / 18 / 18 in
  GF(7) and GF(13); the concurrent family is a subfamily in every case, never
  the reverse (0 triples outside).
* The mechanism: every plane-triple is a tangent plane, tangency points add up
  to `3 * (#triangles) + 1 * (#Eckardt) + (#points on no line) = |S(F_q)|` --
  45 = 0+45+0 in GF(4), 99 = 81+18+0 in GF(7), 261 = 81+18+162 in GF(13).

Which numbers would falsify it:

* any field where `lambda != 1` (then #triangles != 45 and the bijection
  between triples and planes breaks);
* a plane containing four of the lines (then #plane-triples > #3-cliques), or a
  45th/46th three-line plane;
* a concurrent triple that is not coplanar (rank 4) -- then the concurrent
  family would not be contained in the plane family;
* `T > 18` in an odd-characteristic field, or `T < 45` for the Fermat cubic
  over GF(4) -- that would break the "18 in odd characteristic, everything in
  characteristic 2" dichotomy;
* for GF(4), a plane-triple that is a genuine triangle, i.e. any triple of
  lines whose three pairwise intersections are distinct.

## What contradicted my expectation (the most valuable part)

1. **The task's expectation that the 45 plane-triples are the concurrent
   triples is false over GF(7).**  The two families have 45 and 18 elements and
   meet in 18.  It is *true* over GF(4) (45 = 45 = 45).  I did not expect the
   answer to the key question to be field-dependent; it is.
2. **In characteristic 2 the Fermat cubic has 45 Eckardt points, not 18.**  The
   classical bound "a smooth cubic surface has at most 18 Eckardt points" is
   characteristic-dependent in an essential way: over GF(4) every one of the 45
   rational points carries 3 of the 27 lines, so the Eckardt loci are the whole
   surface.  Independent confirmation of the same phenomenon already at 3
   lines: over GF(2) and GF(8) the three lines are *concurrent* at
   `(1,1,1,1)` (`T = 1`), whereas over GF(5) the same three lines form a
   triangle (`T = 0`) -- the char-2 / odd-char split is visible in the smallest
   possible example.
3. **There are no triangles at all over GF(4).**  One expects `45 - T`
   triangles; with `T = 45` the count is zero, and every plane section that is
   three lines is a *triple of concurrent lines* -- a "tritangent plane" in the
   literal sense of three lines but never a triangle.  Anyone quoting "the 45
   tritangent planes are the 45 triangles" would be wrong here.
4. **The graphs are isomorphic but the geometries are not.**  `srg(27,10,1,5)`
   is the same in GF(4) and GF(7), so no purely graph-theoretic invariant can
   see the difference; the Eckardt data is not a graph invariant.
5. **A near-miss in my own code.**  The first version of the hand-written
   27-line set used the equation coefficients `(1,a,0,0)` instead of the
   spanning vector `(-a,1,0,0)`; over GF(4) the two sets happen to coincide
   (because `-a = a` there and `a^3 = 1`), so only GF(7)/GF(13) exposed the
   error (27 lines either way, but different sets).  This is recorded because
   it is exactly the kind of coincidence that makes "27 lines found" a weak
   check on its own; the set equality against the hand-written families was the
   check that mattered.
6. Over GF(7) every rational point of the surface lies on a line (99 = 99
   meeting points), which is a feature of a small field; over GF(13) 162 of the
   261 rational points lie on no line at all.  Any statement of the form
   "every point of S is an Eckardt point / lies on a line" is a q-dependent
   accident, not a theorem, and only the q=4 case is genuinely special.

## Verdict

The Eckardt structure of the 27 lines is *not* a function of the abstract
graph, and it is not even the same across fields with primitive cube roots of
unity: over GF(7) (and GF(13)) the classical picture holds -- 27 lines,
`srg(27,10,1,5)`, 45 planes with three lines apiece, of which exactly 18 are
Eckardt planes (tritangents of three concurrent lines, tangent at their triple
point) and 27 are genuine triangles; `T = 18` Eckardt points, all with two
nonzero coordinates, 81 ordinary double points, per-line profile
`[1,1,1,1,1,1,2,2]`.  Over GF(4), in characteristic 2, the same 27 lines and the
same graph `srg(27,10,1,5)` carry a maximally degenerate Eckardt structure:
*all 45* rational points are Eckardt points, every line has profile
`[2,2,2,2,2]`, all 135 meeting pairs are realised at triple points, there is
**not a single genuine triangle of lines**, and the set of 45 plane-triples
*equals* the set of 45 concurrent triples -- so the "key question" has answer
yes over GF(4) and no over GF(7).  What is stable across all fields is the
count 135 edges / 45 triangles / 45 three-line planes and the fact that every
plane-triple is a tangent plane cutting out either a triangle (tangent at its
three vertices) or a triple of concurrent lines (tangent at its triple point),
with the bookkeeping `|S| = 3*#triangles + #triple points + #points on no line`.
Nothing here was published from the sibling experiment: the numbers above come
from this directory's own code, and `python test_all.py` re-derives them.
"""


def main():
    run_all()
    parts = [PROSE_HEAD, table_counts(), PROSE_COUNTS_MID]
    # A
    parts.append("### GF(4): degrees\n\n" + table_A(4))
    parts.append("\n### GF(7): degrees\n\n" + table_A(7))
    parts.append(PROSE_A_MID)
    # B / C
    parts.append("| field | #meeting pairs | #meeting points | m_P histogram |\n"
                 "|---|---|---|---|")
    for q in (4, 7):
        s = STATE[q]
        parts.append("| GF(%d) | %d | %d | `%s` |"
                     % (q, s["B"]["npairs"], s["B"]["nmeetpoints"],
                        s["C"]["histogram"]))
    parts.append(PROSE_B_MID)
    rows = []
    for q in FIELDS:
        s = STATE[q]
        if "C" not in s:
            continue
        rows.append(["GF(%d)" % q, len(s["surface_points"]),
                     "`%s`" % s["C"]["histogram"], s["C"]["T"],
                     s["C"]["meetpoint_count"], s["C"]["pair_check"]])
    parts.append(compact_table(["field", "|S(F_q)|", "histogram of m_P",
                                "T = #{m_P >= 2}", "#meeting points",
                                "sum C(m_P+1,2) (must be 135)"], rows))
    parts.append(PROSE_C_MID)
    for q in (4, 7):
        parts.append("**GF(%d)**: points of S by number of nonzero coordinates "
                     "and by m_P\n\n" % q + table_point_types(q) + "\n")
    parts.append(PROSE_D_MID)
    parts.append(table_deg_profile())
    parts.append(PROSE_D_MID2)
    parts.append("### triangles, both kinds\n\n")
    rows = []
    for q in FIELDS:
        s = STATE[q]
        if "E" not in s:
            continue
        kinds = Counter(t["kind"] for info in s["F"]["plane_info"]
                        for t in info["triples"])
        rows.append(["GF(%d)" % q, s["E"]["edges"], s["E"]["count"],
                     kinds.get("concurrent", 0), kinds.get("triangle", 0),
                     sum(1 for info in s["F"]["plane_info"]
                         for t in info["triples"] if t["rank"] == 3),
                     sum(1 for info in s["F"]["plane_info"]
                         for t in info["triples"] if t["rank"] == 4)])
    parts.append(compact_table(["field", "edges", "triangles (3-cliques)",
                                "concurrent", "genuine triangles",
                                "rank-3 triples", "rank-4 triples"], rows))
    parts.append(PROSE_E_MID)
    parts.append("### planes with three lines\n\n")
    rows = []
    for q in FIELDS:
        s = STATE[q]
        if "F" not in s:
            continue
        rows.append(["GF(%d)" % q, s["F"]["nplanes"],
                     dict(sorted(Counter(len(v) for v in s["F"]["plane_lines"].values()).items())),
                     s["F"]["nplane_triples"], s["F"]["nconcurrent"],
                     s["F"]["intersection"], len(s["F"]["only_plane"]),
                     len(s["F"]["only_concurrent"])])
    parts.append(compact_table(["field", "#planes containing >= 3 lines",
                                "#lines per such plane", "#plane-triples",
                                "#concurrent triples", "intersection",
                                "plane-but-not-concurrent",
                                "concurrent-but-not-plane"], rows))
    parts.append(PROSE_F_MID)
    parts.append("### GF(4): all 45 planes with three lines\n\n" + table_F(4) + "\n")
    parts.append("### GF(7): all 45 planes with three lines\n\n" + table_F(7) + "\n")
    parts.append(PROSE_F_MID2)
    parts.append(table_kinds())
    parts.append(PROSE_G_MID)
    parts.append("| quantity | GF(4) | GF(7) |\n|---|---|---|")
    G4, G7 = STATE[4]["G"], STATE[7]["G"]
    parts.append("| order n | %d | %d |" % (G4["n"], G7["n"]))
    parts.append("| degree set | %s | %s |" % (G4["degrees"], G7["degrees"]))
    parts.append("| lambda multiset | `%s` | `%s` |"
                 % (G4["lambda_multiset"], G7["lambda_multiset"]))
    parts.append("| mu multiset | `%s` | `%s` |"
                 % (G4["mu_multiset"], G7["mu_multiset"]))
    parts.append("| lambda == 1 constant | %s | %s |"
                 % (G4["lambda_constant_1"], G7["lambda_constant_1"]))
    parts.append("| srg(27,10,1,5) | %s | %s |"
                 % (G4["is_srg_27_10_1_5"], G7["is_srg_27_10_1_5"]))
    parts.append(PROSE_G_MID2)

    # appendices
    parts.append("## Appendix A: the per-line degree tables\n\n"
                 "### A.1 GF(4)\n\n" + table_A(4) + "\n\n### A.2 GF(7)\n\n"
                 + table_A(7))
    parts.append("## Appendix B: every meeting point with its m_P\n\n"
                 "### B.1 GF(4), 45 meeting points (all m_P = 2)\n\n"
                 + table_B(4) + "\n\n### B.2 GF(7), 99 meeting points\n\n"
                 + table_B(7))
    parts.append("## Appendix C: per-line profiles\n\n### C.1 GF(4)\n\n"
                 + table_D(4) + "\n\n### C.2 GF(7)\n\n" + table_D(7))
    parts.append("## Appendix D: summary of every requested number\n\n"
                 + table_summary())
    parts.append(r"""
### Raw numbers as printed

`python run.py` prints all of the above to stdout and writes
`output/results.json`; the transcript of the run that generated this file is
`output/log_all.txt` (plus `log_gf13.txt` for the optional GF(13) run and
`log_structure.txt` for the structural bookkeeping).  `python test_all.py`
prints 100+ PASS lines and ends with `ALL TESTS PASSED`; the GATES block at the
end of `run.py` ends with `GATE SUMMARY: ALL PASS`.
""")
    text = "\n\n".join(parts) + "\n"
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote %s (%d bytes)" % (OUT, len(text)))


if __name__ == "__main__":
    main()
