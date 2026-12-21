"""Generate README.md from output/capspan.json.  No table is ever transcribed."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "output", "capspan.json")
OUT = os.path.join(HERE, "README.md")

PREAMBLE = """# Round 121 — caps as Gram matrices

A cap of a generalized quadrangle is a set of points no two of which are collinear.
In the rank-2 polar spaces of this corpus, collinearity *is* orthogonality for an
explicit sesquilinear form on a 4-dimensional vector space over `F_q` or `F_{q^2}`:

| board | points | `(s,t)` | model |
|:--|--:|:--|:--|
| doily | 15 | `(2,2)` | `W(3,2)`, symplectic |
| `W(3,3)` | 40 | `(3,3)` | `W(3,3)`, symplectic |
| `H(3,4)` | 45 | `(4,2)` | Hermitian, isotropic points |
| `GQ(2,4)` | 27 | `(2,4)` | the dual of `H(3,4)`: points are its lines |

So a cap is exactly a point set whose Gram matrix `G_S = (<s_i,s_j>)` has all
off-diagonal entries non-zero, and its shape is the shape of the form restricted to
its span `U`.

## Rank Lemma

`S` spans `U`, so `G_S` and the Gram matrix of any basis of `U` represent the same
form on `U`, and both have rank `dim U` minus the dimension of the radical of that
form.  Hence

    rank G_S = dim U - dim rad(U) = dim(U / rad U).

Moreover the reduction `S -> PG(U / rad U)` is injective: if two vectors of `S` have
the same image they differ by an element of the radical, hence are orthogonal to each
other, contradicting the cap condition.

Consequences:

* `rank G_S` is necessarily even for a symplectic form, and can be odd for a Hermitian
  one.  `H(3,4)` realises rank 3; no symplectic board can.
* `|S|` is at most the number of points of `PG(U/rad U)`, which is `q+1` when
  `U/rad U` is 2-dimensional.  Hence a cap with `|S| >= q+2` spans the whole space and
  has `rank G_S = 4` exactly.

The last sentence is already `K1865`'s; it is a **gate** here, not a result.  What is
claimed as new is the lemma itself, the injectivity, and the census below.

## The span census

Every cap on every board, classified by `(dim span, rank of the Gram matrix)`.  The
`dim = 1` rows are the points.  The `2 x 2` rows are caps lying in a non-degenerate
2-space (in which all pairs of points are automatically non-orthogonal, so *every*
subset of size >= 2 is a cap).  The `3 x 2` rows are the degenerate 3-spaces: the
tangent hyperplanes `p^perp`, whose radical is `⟨p⟩` (`K1643` 定理 A(1)).
"""

TORSION = """
## What this round does not claim

* **The facet-intersection defect is not new.**  Round 119 (`K2502`) already measured
  it: the collinearity complex is linear on every board, the cap complex is not.  The
  numbers below are reproduced by an independent rebuild from the forms, which makes
  them external gates rather than results.
* **The corollary is not new.**  `K1865` states that caps of size `>= q+2` span the
  whole space; `K2175` already uses span signatures (on the rank-3 board `W(5,q)`).
* **The cap complex does not carry torsion.**  `K2111` computes `H_4 = Z^387`,
  `H_5 = Z^24`, `H_6 = Z` for `Delta(H(3,4))`: torsion-free.  The torsion in `Z/30`,
  `Z/9`, `Z/6` lives in the **group-fixed** complex `C^G` (`K2115`, `K2468`, `K2126`).
  A note carried into this round said "explain the torsion of the cap complex"; that
  premise was wrong and the question is re-posed on `C^G`, which is where the
  arithmetic mechanism of `K2501` actually acts.  This round does not attempt it.
"""


def table_boards(doc):
    rows = [
        "| board | points | lines | f-vector | total faces |",
        "|:--|--:|--:|:--|--:|",
    ]
    for name in ["doily", "GQ(2,4)", "W(3,3)", "H(3,4)"]:
        b = doc["boards"][name]
        fv = ", ".join(str(x) for x in b["spectrum"])
        rows.append(
            "| %s | %d | %d | (%s) | %d |" % (name, b["points"], b["lines"], fv, b["total_faces"])
        )
    return "\n".join(rows)


def table_census(doc):
    rows = [
        "| board | dim span x rank | caps | by size |",
        "|:--|:--|--:|:--|",
    ]
    for name in ["doily", "W(3,3)", "H(3,4)"]:
        cen = doc["census"][name]
        entries = []
        for key, by in cen.items():
            a, b = key.split("x")
            entries.append((int(a), int(b), by))
        entries.sort()
        for a, b, by in entries:
            total = sum(by.values())
            sizes = ", ".join("%s:%d" % (k, by[k]) for k in sorted(by, key=lambda s: int(s)))
            rows.append("| %s | %d x %d | %d | %s |" % (name, a, b, total, sizes))
    return "\n".join(rows)


def table_fibre(doc):
    rows = [
        "| board | 3-spaces | size k | naive `C(q+1,k) q^k` per 3-space | actual caps spanning it | total naive | total actual |",
        "|:--|--:|--:|--:|--:|--:|--:|",
    ]
    for name in ["doily", "W(3,3)"]:
        f = doc["fibre"][name]
        checks = f["three_spaces_checked"]
        for k in sorted(f["naive_per_three_space"], key=int):
            naive = f["naive_per_three_space"][k]
            actual = f["actual_per_three_space"].get(k, 0)
            rows.append(
                "| %s | %d | %s | %d | %d | %d | %d |"
                % (name, checks, k, naive, actual, naive * checks, actual * checks)
            )
    return "\n".join(rows)


def table_facets(doc):
    rows = [
        "| board | maximal caps | maximum caps | max common points | pairs sharing >= 2 | pairs | lines: max common |",
        "|:--|--:|--:|--:|--:|--:|--:|",
    ]
    for name in ["doily", "GQ(2,4)", "W(3,3)", "H(3,4)"]:
        b = doc["boards"][name]
        rows.append(
            "| %s | %d | %d | %d | %d | %d | %d |"
            % (
                name,
                b["maximal_caps"],
                b["maximum_caps"],
                max(int(k) for k in b["facet_intersection_caps"]),
                b["cap_pairs_meeting_in_two_or_more"],
                b["facet_pairs_caps"],
                max(int(k) for k in b["facet_intersection_lines"]),
            )
        )
    return "\n".join(rows)


def main():
    with open(ART, encoding="utf-8") as fh:
        doc = json.load(fh)
    failed = [g for g in doc["gates"] if not g["ok"]]
    body = [PREAMBLE, "", "## Boards, rebuilt from the forms", "", table_boards(doc), ""]
    body += ["## Census", "", table_census(doc), ""]
    body += [
        "## The fibre trap",
        "",
        "Cutting a tangent hyperplane into `q+1` fibres of `q` affine points each suggests",
        "`C(q+1,k) q^k` caps per hyperplane.  It is wrong, and the measurement says by how",
        "much: a fibre pick need not contain the radical, so its span can be a",
        "2-dimensional complement of `⟨p⟩` inside the hyperplane instead.  At `k = 2` the",
        "formula is not even qualitatively right, since a 2-cap spans a 2-space by",
        "definition.",
        "",
        table_fibre(doc),
        "",
        "## Facet intersections (external gates against `K2502`)",
        "",
        table_facets(doc),
        "",
        TORSION,
        "",
        "## Verification",
        "",
        "* `run.py`: %d gates, %d failed, %.1f s."
        % (len(doc["gates"]), len(failed), doc["seconds"]),
        "* `test_capspan.py`: 18 tests.",
        "* `mutate.py`: 5 mutants, 4 killed, 1 behaviourally **equivalent** "
        "(`len(row) == 2` -> `>= 1` cannot change behaviour, because `find_lines` "
        "iterates `i < j` so the two points are always distinct and the rref always has "
        "rank exactly 2).  An unmutated control passes every test class.",
        "* artifact `output/capspan.json`, digest `%s` over the artifact minus its runtime field; reproduced on two consecutive runs." % doc["artifact"]["sha256"],
        "* Independent rebuild: all four published cap spectra, all four line counts, and",
        "  all of round 119's facet-defect numbers (`26/288/2970/4736`, `2/4/6/6`,",
        "  `60/11520/1438560/3247440`) are reproduced from the forms alone.",
        "* **The generated-files gate is vacuous, and not because of this round.**",
        "  `tools/knowledge/build.py` exits 1 on pre-existing broken local links in",
        "  `research/log/` and aborts before writing, so `research/knowledge/generated/` has",
        "  not been regenerated since 2026-11-20 for *any* item.  `git diff --exit-code --",
        "  README.md research/knowledge/generated` therefore passes by having nothing to",
        "  compare.  The broken links belong to other lanes and are not touched here.  The",
        "  two items were instead checked structurally (required keys, relation vocabulary,",
        "  relation targets exist, artifact roles in vocabulary, artifact paths exist): zero",
        "  problems, 2,273 items scanned.",
        "",
        "## Audit",
        "",
        "* A corpus-ownership subagent scanned `research/knowledge/items/` and found that the",
        "  planned headline (facet defect) was already `K2502`, the corollary already",
        "  `K1865`, and the span-signature method already `K2175`.  The round was re-scoped",
        "  because of that report rather than after publication.",
        "* **No opencode audit this round.**  Both `opencode/deepseek-v4.1-flash-free` and",
        "  `opencode/muse-ember-1.1-free` returned `Free usage limit reached` and exited 1,",
        "  so `brief.md` is an unaudited statement of intent.  Nothing in it should be read",
        "  as externally reviewed.",
    ]
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(body))
    print("wrote", OUT, len("\n".join(body)), "bytes")


if __name__ == "__main__":
    main()
