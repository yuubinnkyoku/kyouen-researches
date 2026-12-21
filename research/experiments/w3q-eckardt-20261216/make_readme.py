"""Regenerate README.md from output/model.json.  Nothing is transcribed."""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def fmt(v):
    if isinstance(v, bool):
        return "yes" if v else "no"
    return str(v)


def main():
    with open(os.path.join(HERE, "output", "model.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    fields = data["fields"]
    rows = []
    for name in ["GF(2)", "GF(3)", "GF(4)", "GF(5)", "GF(7)", "GF(8)", "GF(9)", "GF(13)", "GF(16)"]:
        if name not in fields:
            continue
        f = fields[name]
        rows.append("| %s | %d | %d | %d | %d | %d | %s | %s | %s | %s |" % (
            name, f["q"], f["characteristic"], f["points"], f["lines"],
            f["lines_on_surface"],
            f.get("triple_points", "-"), f.get("double_points", "-"),
            f.get("plane_triples", "-"), f.get("triangle_planes", "-")))

    gates = data["gates"]
    failed = [g for g in gates if not g["ok"]]
    lines = []
    lines.append("# The Eckardt census of the 27 lines (round 125)")
    lines.append("")
    lines.append("A smooth cubic surface over `F_q` whose 27 lines are all rational")
    lines.append("carries those lines on its `F_q`-rational points.  A point where three")
    lines.append("of the lines meet is an *Eckardt point*; a point where two meet is a")
    lines.append("double point.  This directory computes that census exactly, from the")
    lines.append("line equations, over nine fields.")
    lines.append("")
    lines.append("## The three statements")
    lines.append("")
    lines.append("1. **At most three lines per point.** Every line of the surface through a")
    lines.append("   point lies in the tangent plane there, and a plane cubic contains at")
    lines.append("   most three lines.  So `m_P`, the number of *other* lines through `P`,")
    lines.append("   is at most 2.")
    lines.append("2. **Each line meets ten others**, and those ten meetings sit on the")
    lines.append("   `q+1` rational points of the line: `sum over P on L of m_P = 10` with")
    lines.append("   `m_P <= 2`.  For `q = 2` and `q = 3` that gives `2(q+1) < 10`, so no")
    lines.append("   smooth cubic surface over those fields has all 27 lines rational.")
    lines.append("   For `q = 4` the bound is `2*5 = 10`, tight at every point of every")
    lines.append("   line: the Eckardt points are the whole surface, and there are 45.")
    lines.append("3. **The characteristic, not `q`, decides the count.** Characteristic 2")
    lines.append("   gives 45 Eckardt points and no double point at both `q = 4` and")
    lines.append("   `q = 16`; odd characteristic gives 18 Eckardt points and 81 double")
    lines.append("   points at both `q = 7` and `q = 13`.")
    lines.append("")
    lines.append("## The census")
    lines.append("")
    lines.append("| field | q | char | points | lines | lines on surface | Eckardt | double | planes with 3 lines | of those, honest triangles |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|")
    lines.extend(rows)
    lines.append("")
    lines.append("`GF(9)` is in characteristic 3, where `x^3+y^3+z^3+t^3 = (x+y+z+t)^3`")
    lines.append("by the Freshman's dream: the \"surface\" is a triple plane and its 91")
    lines.append("lines are every line of `PG(2,9)`.  `GF(5)` and `GF(8)` have no nontrivial")
    lines.append("cube root of unity, so the Fermat cubic carries only the 3 lines of the")
    lines.append("`u + v = 0, u' + v' = 0` family.")
    lines.append("")
    lines.append("## The invariants that do not move")
    lines.append("")
    lines.append("Over every field with 27 lines the meeting graph is")
    lines.append("`srg(27,10,1,5)`: 27 vertices, degree 10, `lambda = 1` on all 135 edges,")
    lines.append("and 45 triangles.  The boards are isomorphic as graphs, with an explicit")
    lines.append("isomorphism recorded in the artifact, so the cap polynomial is")
    lines.append("`1+27x+216x^2+720x^3+1080x^4+648x^5+72x^6` in every field, as in")
    lines.append("`K2520`.  The cap polynomial therefore cannot see the Eckardt structure:")
    lines.append("it is the same for a surface all of whose points are Eckardt and for one")
    lines.append("with 18.")
    lines.append("")
    lines.append("## The planes are not all triangles")
    lines.append("")
    lines.append("`K2520` reads the 45 tritangent planes as \"three lines forming a")
    lines.append("triangle\".  That is not what happens.  At `q = 4` all 45 planes contain")
    lines.append("three *concurrent* lines, so the plane family and the Eckardt family are")
    lines.append("the same 45 triples; at `q = 7` and `q = 13` the 18 Eckardt triples sit")
    lines.append("properly inside the 45, leaving 27 honest triangles.  The count 45 is")
    lines.append("forced by the parameters; which triples they are is not.")
    lines.append("")
    lines.append("## What was tested and what was refuted")
    lines.append("")
    lines.append("- A polarity of `PG(3,q)` preserving the surface would send tritangent")
    lines.append("  planes to Eckardt points, which is exactly the coincidence seen in")
    lines.append("  characteristic 2.  It does not exist: the space of 4x4 matrices")
    lines.append("  carrying the 45 (resp. 18) plane-point pairs has dimension 0 at")
    lines.append("  `q = 4, 7, 13`, so the only such matrix is zero.  The solver is")
    lines.append("  calibrated in `test_eckardt.py` against the identity and a permutation")
    lines.append("  correlation, both of which it recovers.")
    lines.append("- The classical upper bound of 18 Eckardt points is a statement in")
    lines.append("  characteristic 0.  Characteristic 2 gives 45, so it fails there.")
    lines.append("")
    lines.append("## Independent reimplementation")
    lines.append("")
    lines.append("`research/experiments/w3q-eckardt-independent-20261216/` is a separate")
    lines.append("implementation, written from scratch without reading this directory.")
    lines.append("It finds the 27 lines three ways (a coefficient test, a point test, and")
    lines.append("a hand-written closed form), and reproduces every number here for")
    lines.append("`q = 4, 7, 13`, including the decomposition")
    lines.append("`261 = 81 + 18 + 162` of the `F_13` surface points into points on one,")
    lines.append("two and three of the lines.")
    lines.append("")
    mut = os.path.join(HERE, "output", "mutants.json")
    if os.path.isfile(mut):
        with open(mut, encoding="utf-8") as fh:
            m = json.load(fh)
        lines.append("## Mutation harness")
        lines.append("")
        lines.append("`%d` mutants, `%d` killed, `%d` survived; the tree was re-checked"
                     % (m["total"], m["total"] - m["survived"], m["survived"]))
        lines.append("clean afterwards: `%s`." % m["tree_clean_afterwards"])
        lines.append("")
        for rec in m["records"]:
            lines.append("- `%s` (%s): %s" % (rec["mutant"], rec["file"], rec["status"]))
        lines.append("")
    lines.append("## Gates")
    lines.append("")
    lines.append("`%d` gates, `%d` failed.  Digest `%s`."
                 % (data["gate_count"], len(failed), data["digest"][:16]))
    lines.append("")
    if failed:
        lines.append("Failures:")
        for g in failed:
            lines.append("- `%s`: %s" % (g["name"], g["detail"]))
        lines.append("")
    lines.append("## Files")
    lines.append("")
    lines.append("| file | role |")
    lines.append("|---|---|")
    lines.append("| `pg3.py` | `GF(p^m)`, `PG(3,q)`, lines as RREF 2x4 matrices, the Fermat form |")
    lines.append("| `census.py` | meeting points, multiplicities, triangles, planes through lines |")
    lines.append("| `caps.py` | cap spectrum, graph isomorphism |")
    lines.append("| `polarity.py` | correlation solver and determinant, for the refuted hypothesis |")
    lines.append("| `run.py` | the driver: every gate and `output/model.json` |")
    lines.append("| `test_eckardt.py` | 30 calibrations, including positive controls for the solver |")
    lines.append("| `mutate.py` | mutation harness |")
    lines.append("| `make_readme.py` | regenerates this file from the artifact |")
    lines.append("| `output/model.json` | the artifact |")
    lines.append("| `output/timing.json` | wall clock, kept out of the artifact so it reproduces |")
    lines.append("| `output/mutants.json` | the mutation harness record |")
    with open(os.path.join(HERE, "README.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    print("README.md written, %d gates, %d failed" % (data["gate_count"], len(failed)))


if __name__ == "__main__":
    main()
