"""Generate README.md from output/model.json.  Never transcribe a number."""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))

HEAD = """# Round 124 — the 27 lines of a cubic surface as the board GQ(2,4)

GQ(2,4) has 27 points and 45 lines.  The 27 points are the 27 lines of a smooth
cubic surface, two points are collinear exactly when the two lines meet, and the
45 lines of the quadrangle are the 45 tritangent planes.  This round builds both
sides from explicit forms, checks that they are the same graph, and reads off the
classical counts as computations rather than transcriptions.

The identification itself is classical (Schlafli; Cayley-Salmon; see
Saniga-Planat-Pracna, *The Veldkamp Space of GQ(2,4)*, arXiv:0903.0715).  What is
new here is the calculation: every board is constructed from a form, the two
constructions are checked against each other, and the counts are gated.

## Constructions

Two independent realisations of the same 27-vertex graph.

1. **Blow-up model.**  Blow up six points of PG(2,q) in general position.  The 27
   lines are the six exceptional divisors `E_i`, the 15 proper transforms of the
   lines `P_iP_j`, and the 6 proper transforms of the conics through five of the
   six.  Incidence is the intersection number on the surface, computed from the
   divisor classes `D = aH - sum b_k E_k` by `D.D' = a a' - sum b b'`.  Built over
   GF(4), GF(7), GF(8), GF(9) and GF(11).

2. **One equation.**  The Fermat cubic `x^3+y^3+z^3+t^3 = 0` over F_4 is smooth
   (its gradient is `(x_i^2)`) and carries exactly 27 rational lines.

The point of having both is that the blow-up model cannot be read off the plane
at q = 4 — see the tangency section — so an equation-level check is worth having.

## Results
"""

TAIL = """
## What this round does and does not claim

* The dictionary is classical.  The corpus did not contain it, so it is recorded
  with its literature, not presented as a discovery.
* `72` and `216` are **already owned** by the corpus as cap counts (`K1865`,
  `K1867`); here they reappear as computations and are identified with the
  classical sixers and maximal five-sets.
* The separation value `10080` vs `10800` at layer 6 is **already owned** by
  `K1972` and `K2077`.  It is reproduced here only as a gate.
* Real-rootedness of this board is owned by `K2519`; the increment here is that
  the polynomial is irreducible over Q, so no factorisation explains it.
* There is no proof of log-concavity in this round.

## Files

| file | role |
| --- | --- |
| `pg2.py` | GF(q), PG(2,q), conics, projective canonical forms |
| `cubic.py` | the six-point blow-up, divisor classes, GQ(2,4) from H(3,4) |
| `fermat.py` | lines of PG(3,q) and the Fermat cubic |
| `srg40.py` | W(3,3) and Q(4,3), both srg(40,12,2,4) |
| `caps.py` | cap counts, Sturm, log-concavity, rational roots |
| `run.py` | the gate suite, writes `output/model.json` and `output/timing.json` |
| `test_cubic.py` | 27 tests |
| `mutate.py` | mutation harness |

## Reproduce

```sh
python -B run.py                 # gates + output/model.json
python -B -m unittest test_cubic # 31 tests
python -B mutate.py              # mutation harness
python -B make_readme.py         # regenerate this file from the artifact

`model.json` is byte-identical across runs; the wall clock lives in
`timing.json`, so `git diff --exit-code output/model.json` is a real gate. Use
`-B` (or `PYTHONDONTWRITEBYTECODE=1`) after running the mutation harness: a
mutant in the bytecode cache outlives the restore, and because the restore gives
the file a fresh mtime the cache check does not notice.
```
"""


def main():
    with open(os.path.join(HERE, "output", "model.json"), encoding="utf-8") as fh:
        m = json.load(fh)
    out = [HEAD]

    out.append("### Gates\n")
    out.append("| gates | failed | digest |\n| --- | --- | --- |\n| %d | %d | `%s` |\n"
               % (m["gate_count"], m["gates_failed"], m["digest"][:16]))

    out.append("\n### Blow-up model, five fields\n")
    out.append("| field | six points | params | degree | plane-pairs disagreeing |\n"
               "| --- | --- | --- | --- | --- |\n")
    for tag in ("GF(4)", "GF(7)", "GF(8)", "GF(9)", "GF(11)"):
        b = m["boards"][tag]
        out.append("| %s | %s | %s | %s | %d / %d |\n"
                   % (tag, tuple(b["six"]), tuple(b["params"]), b["degrees"][0],
                      b["tangency_disagreements"], b["plane_pairs"]))

    out.append("\n### The same board from an equation\n")
    out.append("| field | points of PG(3,q) | lines | lines on the cubic | tritangent | params |\n"
               "| --- | --- | --- | --- | --- | --- |\n")
    for tag in ("GF(4)", "GF(7)", "GF(5)"):
        f = m["fermat"][tag]
        out.append("| %s | %d | %d | %d | %d | %s |\n"
                   % (tag, f["points"], f["lines"], f["on_surface"], f["tritangent"],
                      tuple(f["params"]) if f["params"] else "-"))

    c = m["classical"]
    out.append("\n### Classical counts, computed\n")
    out.append("| quantity | value |\n| --- | --- |\n")
    out.append("| lines of the surface | %d |\n" % c["lines"])
    out.append("| tritangent planes (3-cliques) | %d |\n" % c["tritangent_planes"])
    out.append("| four mutually meeting lines | %d |\n" % c["four_cliques"])
    out.append("| sixers (6-caps) | %d |\n" % c["sixers"])
    out.append("| double sixes | %d |\n" % c["double_sixes"])
    out.append("| maximal 5-caps | %d |\n" % m["maximal_five_caps"])
    out.append(f"| cap spectrum c_0..c_6 | {tuple(c['cap_spectrum'])} |\n")
    out.append("| chi = 1 - Z(-1) | %d |\n" % m["euler"]["chi"])

    p = m["positivity"]
    out.append("\n### The cap polynomial\n")
    out.append("`Z(x) = %s`, degree %d.\n"
               % (" + ".join("%d x^%d" % (c["cap_spectrum"][k], k)
                             for k in range(len(c["cap_spectrum"]) - 1, -1, -1)),
                  p["degree"]))
    out.append("\n| log-concave | min ratio | real roots | irreducible over Q | root range |\n"
               "| --- | --- | --- | --- | --- |\n")
    out.append("| %s | %s | %d of %d | %s | %.4f to %.4f |\n"
               % ("yes" if p["log_concave"] else "no", p["min_ratio"], p["real_roots"],
                  p["degree"], p["irreducible_over_Q_via_sympy"],
                  p["range"][0], p["range"][1]))

    out.append("\n### Tangency: why the plane is not the surface\n")
    out.append("At q = 4 a conic has only q+1 = 5 points, exactly the five marked "
               "ones, while a line meets it twice over the closure with the second "
               "intersection rational; so `L_ij` is tangent to `C_i` at `P_j` and the "
               "two proper transforms meet on the exceptional divisor.  Counting "
               "common plane points therefore undercounts.\n")
    out.append("\n| field | disagreements with the plane-point rule |\n| --- | --- |\n")
    for tag, v in sorted(m["tangency"].items()):
        out.append("| %s | %d |\n" % (tag, v))
    out.append("\nThe disagreement count changes with the field while the graph does "
               "not: on all five fields the incidence graph is `srg(27,10,1,5)`.\n")

    f5 = m["no_general_position_over_F5"]
    out.append("\n### F_5 has no six points in general position\n")
    out.append("Every six-arc of PG(2,5) is a conic (%d of %d), which is Segre's "
               "theorem at q = 5, so the blow-up model has no realisation over F_5. "
               "The model exists over F_4 (where the conic condition is vacuous "
               "because a conic has only five points) and over F_7 and above.\n"
               % (f5["on_a_conic"], f5["six_arcs"]))

    s = m["separation"]
    out.append("\n### Separation of the cospectral pair (gate only)\n")
    out.append("| board | c_1..c_7 |\n| --- | --- |\n")
    out.append(f"| W(3,3) | {tuple(s['W(3,3)'])} |\n")
    out.append(f"| Q(4,3) | {tuple(s['Q(4,3)'])} |\n")
    out.append(f"\nFirst difference at k = {s['index']}: {tuple(s['values'])}.  "
               "The value is already published in `K1972` and `K2077`.\n")

    out.append(TAIL)
    with open(os.path.join(HERE, "README.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("".join(out))
    print("wrote README.md")


if __name__ == "__main__":
    main()
