"""Generate README.md from output/model.json.  Never hand-edit the README."""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "output", "model.json")


def load():
    with open(ART, encoding="utf-8") as fh:
        return json.load(fh)


def table(census):
    rows = ["| surface | q | char | lines | #X | covered | uncovered | e | profile |",
            "|---|---|---|---|---|---|---|---|---|"]
    for c in census:
        prof = ", ".join("%d:%d" % (k, v) for k, v in sorted(
            (int(k), v) for k, v in c["multiplicity"].items()))
        rows.append("| %s | %d | %d | %d | %d | %d | %d | %d | %s |" % (
            c["surface"], c["q"], c["char"],
            c["n_lines_on_surface"], c["n_X"], c["covered"], c["uncovered"],
            c["e"], prof))
    return "\n".join(rows)


def main():
    art = load()
    law = art["data"]["law"]
    census = art["data"]["census"]
    totals = art["totals"]
    sandwich = law["sandwich"]

    lines = []
    add = lines.append
    add("# The coverage law of the 27 lines of a cubic surface")
    add("")
    add("For a smooth cubic surface in `PG(3,q)` with all 27 lines rational over")
    add("`F_q`, let `m_P` be the number of those lines through a point `P` of the")
    add("surface and let `e = #{P : m_P = 3}` be its Eckardt number.  This")
    add("experiment measures the whole multiplicity profile `m` and shows that it,")
    add("and with it the question whether the lines cover the surface, is forced by")
    add("`(q, e)` alone.")
    add("")
    add("The identity:")
    add("")
    add("```")
    add("uncovered = #X - (27(q+1) - 135 + e) = (q-10)^2 + 9 - e")
    add("```")
    add("")
    add("so the 27 lines cover the surface exactly when `e = (q-10)^2 + 9`, that is")
    add("`q = 10 +- sqrt(e-9)`.  `K2525` recorded the two factorisations")
    add("`(q-4)(q-16)` and `(q-7)(q-13)` as an unexplained arithmetic fact; they are")
    add("this identity with `e = 45 = 9 + 6^2` and `e = 18 = 9 + 3^2`.")
    add("")
    add("## What was measured")
    add("")
    add(table(census))
    add("")
    add("`profile` lists `m_P = k : #{P}`.  Every row is the result of enumerating")
    add("`PG(3,q)` and intersecting, except the `q = 64` row, which uses the closed")
    add("form for the Fermat lines and takes `#X` from Lefschetz; the gates say which")
    add("is which.")
    add("")
    add("## Why it is forced")
    add("")
    add("Three moments of the profile are fixed without any knowledge of the surface:")
    add("`sum_P m_P = 27(q+1)`, `sum_P C(m_P,2) = 135` (the meeting pairs) and")
    add("`sum_P C(m_P,3) = e`.  A smooth cubic surface has `m_P <= 3`, so the profile")
    add("is triangularly determined:")
    add("")
    add("```")
    add("m_2 = 135 - 3e,   m_1 = 27(q-9) + 3e,   m_0 = (q-10)^2 + 9 - e")
    add("```")
    add("")
    add("With `#X = q^2+7q+1` for such a surface this gives the coverage law.")
    add("")
    add("There is also a lower bound on `e`, from the ten lines that meet a fixed")
    add("line `L`: writing `a_L` for the Eckardt points of `L` and `b_L` for the")
    add("points of `L` on exactly one other line, `2 a_L + b_L = 10` and")
    add("`a_L + b_L <= q+1`, hence `a_L >= 9-q` and `e >= 9(9-q)`.  So every such")
    add("surface satisfies")
    add("")
    add("```")
    add("9(9-q) <= e <= min(45, (q-10)^2 + 9).")
    add("```")
    add("")
    lo_hi = ", ".join("q=%s: [%s, %s]" % (q, v[0], v[1])
                      for q, v in sorted(sandwich.items(), key=lambda kv: int(kv[0]))
                      if int(q) <= 10)
    add("Values: " + lo_hi + ".")
    add("")
    add("At `q = 4` the interval is the single point `[45, 45]` and at `q = 7` it is")
    add("`[18, 18]`: the Eckardt numbers of `K2522` are forced, not observed.  At")
    add("`q = 5` and `q = 6` the interval is empty, so no smooth cubic surface with")
    add("all 27 lines rational exists over those fields.")
    add("")
    add("## The prediction that was made before it was checked")
    add("")
    add("`e = 10` requires `q = 9` or `q = 11`.  The Clebsch cubic")
    add("`sum x_i^3 = (sum x_i)^3` is the classical cubic surface with ten Eckardt")
    add("points, so the law predicts that its 27 lines cover it over `F_11` and miss")
    add("exactly `(q-10)^2+9-10 = 8` points over `F_7` and `F_13`.  Over `F_11` the")
    add("measurement gives 27 lines, `e = 10`, and coverage of all 199 points.  Over")
    add("`F_7` and `F_13`, however, only 15 of the 27 lines are rational, so the")
    add("hypothesis fails and the law is silent -- and the `8` does not appear.")
    add("")
    add("This matters for the wording of `K2525`: \"the 27 lines cover the surface")
    add("only at q = 4, 16, 7, 13\" is a statement about the Fermat pencil.  The")
    add("covering pairs are `(q, e)` pairs, and `q = 11` belongs to them for a")
    add("different surface.")
    add("")
    add("## Gates and tests")
    add("")
    add("%d gates, %d failed; 15 unit tests.  The artifact is byte-reproducible"
        % (totals["gates"], totals["failed"]))
    add("(`output/model.json`, timing kept apart in `output/timing.json`).  The")
    add("gates check, per surface: that the union of the line point sets equals its")
    add("inclusion-exclusion count, that the first moment is `27(q+1)`, that the")
    add("covered and uncovered counts match their closed forms, that the whole")
    add("profile is the one `(q, e)` forces, that `e` respects the combinatorial")
    add("bound and the sandwich, and that coverage happens exactly when `e` equals")
    add("`(q-10)^2 + 9`.")
    add("")
    add("Two defects found by these gates are now regression tests: the diagonal")
    add("cubic was first built as `2 sum x_i^3 - (sum x_i)^3` (the `(sum x_i)^3`")
    add("contribution to the diagonal term was never subtracted), which made it look")
    add("singular; and the multiplicity histogram used to drop `m = 0`, which made")
    add("`m_0` unmeasurable exactly where coverage fails.")
    add("")
    mut = os.path.join(HERE, "output", "mutants.json")
    if os.path.exists(mut):
        with open(mut, encoding="utf-8") as fh:
            mj = json.load(fh)
        add("## Mutation test")
        add("")
        add("The gates were checked for vacuity by applying %d mutations to the"
            % mj["total"])
        add("modules in a throwaway copy; %d were killed:" % mj["killed"])
        add("")
        for row in mj["mutants"]:
            add("- `%s` (%s): %s" % (row["file"], row["verdict"], row["what"]))
        add("")
    add("## What is not established here")
    add("")
    add("- The attainable set of Eckardt numbers")
    add("  (`%s`) is a literature input, used only in the prediction table."
        % list(law["attainable_e_char0"]))
    add("- The law says nothing when fewer than 27 lines are rational; the `F_7` and")
    add("  `F_13` Clebsch rows are recorded for exactly that reason.")
    add("- Whether `q = 9` or `q = 10` can be covered is a prediction: it needs a")
    add("  surface with `e = 10` or `e = 9` there, and none is computed here.")
    add("")
    with open(os.path.join(HERE, "README.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))


if __name__ == "__main__":
    main()
