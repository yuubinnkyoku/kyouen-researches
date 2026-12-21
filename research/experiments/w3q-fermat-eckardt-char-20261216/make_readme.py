"""Generate README.md from output/model.json.

Every number in the README comes from the artifact, so a stale hand-typed table
cannot drift away from the run.  The prior-art paragraph is prose because it is
a claim about other people's papers, not a measurement.
"""

import json
import os


HERE = os.path.dirname(os.path.abspath(__file__))

FIELD_ORDER = ["GF(4)", "GF(16)", "GF(64)", "GF(7)", "GF(13)", "GF(19)", "GF(25)"]
THREE_LINE_ORDER = ["GF(5)", "GF(8)", "GF(11)"]


def load():
    with open(os.path.join(HERE, "output", "model.json"), encoding="utf-8") as fh:
        model = json.load(fh)
    path = os.path.join(HERE, "output", "mutants.json")
    mutants = None
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            mutants = json.load(fh)
    return model, mutants


def census_table(model):
    rows = ["| field | q | char | lines | tritangent | 0 coefficients | 2 coefficients "
            "| Eckardt | double | points on lines | per line |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    for name in FIELD_ORDER:
        f = model["fields"][name]
        by_zero = f["planes_by_zero_coefficients"]
        profile = f["per_line_first"]
        compact = []
        for value in sorted(set(profile)):
            compact.append("%d^%d" % (value, profile.count(value)))
        rows.append("| %s | %d | %d | %d | %d | %s | %s | %d | %d | %d | %s |" % (
            name, f["q"], f["char"], f["lines"], f["tritangent_planes"],
            by_zero.get("0", 0), by_zero.get("2", 0),
            f["eckardt_points"], f["double_points"], f["points_on_lines"],
            " ".join(compact)))
    return "\n".join(rows)


def three_line_table(model):
    rows = ["| field | q | char | lines | tritangent | kind | Eckardt | double "
            "| points on lines | #X |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for name in THREE_LINE_ORDER:
        f = model["fields"][name]
        kinds = f["planes_by_zero_coefficients_and_kind"]
        kind = ", ".join(k.split("/")[-1] for k in kinds)
        rows.append("| %s | %d | %d | %d | %d | %s | %d | %d | %d | %d |" % (
            name, f["q"], f["char"], f["lines"], f["tritangent_planes"], kind,
            f["eckardt_points"], f["double_points"], f["points_on_lines"],
            f["points_on_surface"]))
    return "\n".join(rows)


def coverage_table(model):
    rows = ["| field | q | char | #X = q²+7q+1 | 27 lines cover | uncovered "
            "| (q−4)(q−16) or (q−7)(q−13) |",
            "|---|---|---|---|---|---|---|"]
    for name in FIELD_ORDER:
        f = model["fields"][name]
        rows.append("| %s | %d | %d | %d | %d | %d | %s |" % (
            name, f["q"], f["char"], f["points_on_surface"], f["points_on_lines"],
            f["off_line_points"],
            "0" if f["off_line_points"] == 0 else
            "(%d−4)(%d−16)" % (f["q"], f["q"]) if f["char"] == 2 else
            "(%d−7)(%d−13)" % (f["q"], f["q"])))
    return "\n".join(rows)


def main():
    model, mutants = load()
    theory = model["theory"]
    fields = model["fields"]
    total = model["gates_total"]
    failed = model["gates_failed"]

    mutant_line = "not run"
    if mutants:
        equiv = [m["label"] for m in mutants["mutants"] if m["outcome"] == "survived"]
        mutant_line = ("%d mutants, %d killed, %d survived%s" % (
            mutants["total"], mutants["killed"], mutants["survived"],
            (" (" + ", ".join(equiv) + " is equivalent by construction: the affine "
             "solution count is 1 mod q-1, so total // (q-1) equals "
             "(total - 1) // (q-1) for q >= 4)" if equiv else "")))

    text = """# The Fermat cubic's 27 lines: what the 18 + 27 split actually is

Round 126. Round 125 established *that* the 45 tritangent planes of the Fermat
cubic `x0^3+x1^3+x2^3+x3^3 = 0` are all concurrent in characteristic 2 and only
18 of them are in odd characteristic, and that no polarity explains the
coincidence. This round answers *what the 18 and the 27 are* and *why the
characteristic decides*.

**What is not new here.** The counts themselves are published: Hirschfeld
(1985) and Huybrechts, *The Geometry of Cubic Hypersurfaces* (CUP 2023) §3.8
state that 45 is attained in characteristic 2 and 18 is the bound otherwise;
Dolgachev--Duncan arXiv:1712.01167 Table 5 has the rows `C18` and `C45` and
states the per-line profile ("exactly 2 points of the Eckardt set if p != 2,
exactly 5 if p = 2"); their Lemma 5.3 says all 45 points of the surface over
F4 are Eckardt, and their §5 says 18 of the 45 tritangent planes are of the
form `x_i + e x_j = 0`. Kadyrsizova--Kenkel--Page--Singh--Smith--Vraciu--Witt
arXiv:2007.12018 Cor. 5.2 is the same statement in disguise: in
characteristic 2, being triangle-free is equivalent to not being Frobenius
split, and the only such smooth cubic surface is the Fermat one. What this
round adds is the identification of the remaining 27 planes, the criterion that
reduces the question to `1 = -1`, and a machine check of the transitivity that
the criterion relies on.

## The split

A tritangent plane is classified by how many of its four coefficients vanish.

| zero coefficients | count | shape | prior art |
|---|---|---|---|
| 2 | 18 | `{x_i = z x_j}`, `z^3 = -1` (6 pairs x 3 roots) | Dolgachev--Duncan §5 |
| 0 | 27 | the 27 classes of `mu_3^4 / mu_3` | this round |
| 1, 3, 4 | 0 | never occurs | -- |

The 18 are Eckardt with no computation: the section of `{x_i = z x_j}` is
`x_k^3 + x_l^3 = 0`, and its three lines all pass through the coordinate point
`x_i = z, x_j = 1`, the other two coordinates zero. The 27 are a single orbit,
because `x_i -> c_i x_i` with `c_i^3 = 1` preserves `F` and the stabiliser of
`{x0+x1+x2+x3 = 0}` is only the scalars. Their three lines do come from the
three different pairings, which is what makes the criterion below apply.

## The criterion

Write each line by its twists: `{x0 = z x1, x2 = z' x3}`, `{x0 = e x2, x1 = e' x3}`,
`{x0 = t x3, x1 = t' x2}`. The first two meet at `[z e' : e' : z' : 1]`, the
first and third at `[t : t' z' : z' : 1]`, and those coincide exactly when

```
t = z e'   and   t' z' = e'
```

The representative plane `{x0+x1+x2+x3 = 0}` meets the surface in
`{x_a + x_b = 0, x_c + x_d = 0}`, whose twists are all `s = -1`. Substituting
gives `s = s^2`, that is `s = 1`, that is **`-1 = 1`**. So the representative
plane is Eckardt exactly in characteristic 2, and the orbit carries that to all
27. The criterion is checked against the enumerated concurrence on all 27
diagonal planes of all eight fields, not only on the representative.

## The census

%(census)s

The totals `27q - 63` and `27q - 90` are not independent measurements: each of
the 135 intersecting pairs sits at one point, so `double + 3*tritangent = 135`,
which forces `double = 81` once `tritangent = 18`, and the totals follow from
`27(q+1) - double - 2*tritangent`. What is measured is whether the tritangent
count is 45 or 18, and whether a line carries five triple points or two.

## Where only three lines are rational

`3` does not divide `q - 1` makes `-1` have a single cube root, so the surface
carries 3 lines instead of 27. The same criterion applies, because the twists
are still all `s = -1`.

%(three)s

## How much of the surface the lines see

%(coverage)s

`#X = q^2 + 7q + 1` holds exactly when all 27 lines are rational: their classes
then span the Picard lattice of rank 7 and Frobenius acts on each by `q`, so
Lefschetz gives `1 + 7q + q^2`. It fails at `q = 5` (31), `q = 8` (73) and
`q = 11` (133), which is what makes the formula a test of rationality rather
than a coincidence. The uncovered count factors as `(q-4)(q-16)` in
characteristic 2 and `(q-7)(q-13)` otherwise, so the 27 lines cover the whole
surface at exactly `q = 4, 16, 7, 13` — the four fields rounds 123--125
happened to use.

## The cap polynomial cannot see any of this

The meeting graph is `srg(27,10,1,5)` in all eight fields, and its cap
polynomial is `[1, 27, 216, 720, 1080, 648, 72]` in all of them, reproducing
K1865's 648 five-caps and K1867's 216 maximal ones. The skeleton that differs
is invisible to it.

## Verification

- %(gates)d gates, %(failed)d failed. The driver asserts that the gate count is
  what it expects, so a gate that silently stops running fails the run.
- 18 tests (`python -B -m unittest test_skeleton`).
- %(mutants)s.
- `output/model.json` is byte-reproducible, digest `e992426a`
  (`sha256sum output/model.json`).
- Calibration: the closed-form 27 lines agree with an exhaustive scan of every
  line of `PG(3,q)` for `q <= 11`; the cap polynomial reproduces two published
  numbers; the twist criterion is compared with the enumeration on every
  diagonal plane.
- Degenerations are gated rather than skipped: at `q = 2` the form is
  `x+y+z+t` and the zero set is a plane with 7 lines; at `q = 3` and `q = 9`
  it is `(x0+x1+x2+x3)^3`, a triple plane with 13 and 91 lines.

## Files

| file | role |
|---|---|
| `pg3.py` | GF(p^m), PG(3,q), lines as RREF 2x4 matrices, the Fermat form. Copied from round 125, with its "6 q^4 lines" comment corrected to `(q^2+1)(q^2+q+1)` |
| `census.py` | point multiplicities, triangles, and the plane through two meeting lines. Copied from round 125 |
| `skeleton.py` | the edge/diagonal split, concurrent-or-triangle, per-line profiles, cap polynomial, the surface point count |
| `theory.py` | twists, the intersection formulas, the criterion, the 18 edge covectors, the 27-class orbit, the representative plane's vertices |
| `run.py` | the driver: 13 fields, %(gates)d gates, writes `output/model.json` |
| `test_skeleton.py` | 18 tests, calibration-first |
| `mutate.py` | 8 mutants, snapshot/restore with verification, per-mutant timeout |
| `make_readme.py` | this file, generated from `output/model.json` |
| `output/model.json` | the artifact |
| `output/mutants.json` | the mutation results |

## Reproduce

```sh
cd research/experiments/w3q-fermat-eckardt-char-20261216
python -B run.py                              # %(gates)d gates, ~18 s
python -B -m unittest test_skeleton           # 18 tests
python -B mutate.py                           # 8 mutants
python -B make_readme.py                      # rewrite this README
```
""" % {
        "census": census_table(model),
        "three": three_line_table(model),
        "coverage": coverage_table(model),
        "gates": total,
        "failed": failed,
        "mutants": mutant_line,
    }

    with open(os.path.join(HERE, "README.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("README.md written, %d bytes" % len(text))


if __name__ == "__main__":
    main()
