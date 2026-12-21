"""Round 116 driver: the line complex of every board, its dual, and the family.

Deterministic: no timestamps, no paths, sorted keys, so two runs write byte-identical
JSON.  Every number that can be predicted from ``(s,t)`` alone is compared against its
prediction and the comparison is recorded next to the value, never instead of it.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import collinearity as LC  # noqa: E402

OUT = os.path.join(HERE, "output")
# The four boards the cap-complex rounds use, plus W(3,4): the board whose cap
# complex (2,493,484 faces) is out of budget, and whose line complex is 2,720 faces.
CORPUS = (("doily", True), ("GQ(2,4)", True), ("W(3,3)", True), ("H(3,4)", True),
          ("W(3,4)", False))
# W(3,q) rebuilt from the symplectic form, so the family does not depend on the
# corpus board builder.  q = 4 is not prime and is covered by the corpus board.
FAMILY = ((2, True, True), (3, True, True), (5, False, True), (7, False, False))


def corpus_rows():
    rows = []
    for name, borders in CORPUS:
        rows.append(LC.analyse(name, borders=borders))
    return rows


def family_rows():
    rows = []
    for q, exact, betti in FAMILY:
        rows.append(LC.analyse_symplectic(q, exact=exact, betti=betti))
    return rows


def gates(corpus, family):
    """Every check the round claims, one row each: (name, ok, measured, predicted)."""
    out = []

    def add(name, ok, measured=None, predicted=None):
        out.append({"gate": name, "ok": bool(ok), "measured": measured,
                    "predicted": predicted})

    for row in corpus:
        tag = row["board"]
        add("%s: points = (s+1)(st+1)" % tag, row["points_ok"], row["points"], row["point_formula"])
        add("%s: lines = (t+1)(st+1)" % tag, row["lines_ok"], row["line_count"], row["line_formula"])
        add("%s: every line has s+1 points" % tag, row["line_size"] == [row["order"][0] + 1],
            row["line_size"], [row["order"][0] + 1])
        add("%s: no clique larger than a line" % tag, row["no_clique_above_a_line"],
            row["clique_sizes"], row["order"][0] + 1)
        add("%s: Lambda is pure" % tag, row["pure"])
        add("%s: f_k = L*C(s+1,k+1)" % tag, row["f_formula_ok"], row["lambda_f"])
        add("%s: chi = (st+1)(1-st)" % tag, row["chi"] == row["chi_formula"],
            row["chi"], row["chi_formula"])
        add("%s: vertex links = t+1 copies of the (s-1)-simplex" % tag,
            row["links_match_prediction"], row["link_predicted"])
        add("%s: nerve == line complex of the dual" % tag, row["nerve_equals_dual_line_complex"],
            row["nerve_f"], row["dual_f"])
        add("%s: dual board is GQ(s,t) transposed" % tag,
            row["dual_srg"]["degree_uniform"] and not row["dual_srg"]["bad_lambda"]
            and not row["dual_srg"]["bad_mu"], row["dual_srg"])
        add("%s: dual chi equals the same formula" % tag,
            row["dual_chi"] == row["dual_chi_formula"], row["dual_chi"], row["dual_chi_formula"])
        add("%s: b1 = s^2 t^2" % tag,
            row["b1_from_chi"] == row["b1_formula"]
            and (row.get("b1_exact") is None or row["b1_exact"] == row["b1_formula"])
            and (row.get("b1_f2") is None or row["b1_f2"] == row["b1_formula"]),
            row["b1_from_chi"], row["b1_formula"])
        if "homology_agrees" in row:
            add("%s: H_* of Lambda = H_* of the dual's" % tag, row["homology_agrees"])
            add("%s: no torsion" % tag, row.get("torsion_absent", False), row["lambda_homology"])
            add("%s: no homology above degree 1" % tag,
                row.get("higher_groups_vanish", False), row["lambda_homology"])
        col = row["collapse"]
        add("%s: Lambda collapses to a graph" % tag, col["dim"] <= 1, col["f"])
        add("%s: collapse preserves chi" % tag, col["chi"] == row["chi"],
            col["chi"], row["chi"])
        add("%s: collapsed graph is connected and has b1 = 1-chi = s^2 t^2" % tag,
            col["components"] == 1 and col["edges"] - col["vertices"] + 1 == row["b1_formula"],
            col["edges"] - col["vertices"] + 1, row["b1_formula"])
        if "delta_faces" in row:
            add("%s: Delta faces reproduce the published count" % tag,
                row["delta_faces_ok"], row["delta_faces"], row["delta_faces_published"])
        if "delta_chi_ok" in row:
            add("%s: Delta chi reproduces the published value" % tag,
                row["delta_chi_ok"], row["delta_chi"], row["delta_chi_published"])
    for row in family:
        tag = row["board"]
        add("%s: points = (s+1)(st+1)" % tag, row["points_ok"], row["points"], row["point_formula"])
        add("%s: lines = (t+1)(st+1)" % tag, row["lines_ok"], row["line_count"], row["line_formula"])
        add("%s: SRG parameters" % tag,
            row["srg"]["degree_uniform"] and not row["srg"]["bad_lambda"]
            and not row["srg"]["bad_mu"], row["srg"])
        add("%s: f_k = L*C(s+1,k+1)" % tag, row["f_formula_ok"], row["lambda_f"])
        add("%s: chi = (st+1)(1-st)" % tag, row["chi"] == row["chi_formula"],
            row["chi"], row["chi_formula"])
        add("%s: b1 = s^2 t^2" % tag, row["b1_from_chi"] == row["b1_formula"],
            row["b1_from_chi"], row["b1_formula"])
        if "homology_agrees" in row:
            add("%s: H_* of Lambda = H_* of the dual's" % tag, row["homology_agrees"])
        if "collapse" in row:
            col = row["collapse"]
            add("%s: Lambda collapses to a graph" % tag, col["dim"] <= 1, col["f"])
            add("%s: collapsed graph has b1 = s^2 t^2" % tag,
                col["components"] == 1
                and col["edges"] - col["vertices"] + 1 == row["b1_formula"],
                col["edges"] - col["vertices"] + 1, row["b1_formula"])
        # Cross-construction gate: W(3,2) must agree with the corpus doily and
        # W(3,3) with the corpus board, digit for digit.
        for corpus_name in ("doily", "W(3,3)"):
            match = [c for c in corpus if c["board"] == corpus_name]
            if not match:
                continue
            if row["points"] == match[0]["points"] and row["line_count"] == match[0]["line_count"]:
                add("%s: independent build agrees with the corpus board %s"
                    % (tag, corpus_name),
                    row["lambda_f"] == match[0]["lambda_f"] and row["chi"] == match[0]["chi"]
                    and row["lambda_f2"] == match[0]["lambda_f2"],
                    row["lambda_f"], match[0]["lambda_f"])
    return out


def main():
    corpus = corpus_rows()
    family = family_rows()
    rows = gates(corpus, family)
    controls = {row["board"]: LC.control_drop_one_line(row["board"])
                for row in corpus if row["board"] != "W(3,4)" or True}
    for name, control in controls.items():
        rows.append({"gate": "%s: dropping one line breaks the link prediction" % name,
                     "ok": control["all_fail"], "measured": control["links"][0]["components"],
                     "predicted": control["predicted_components"]})
    failed = [row["gate"] for row in rows if not row["ok"]]
    payload = {
        "round": 116,
        "corpus_boards": corpus,
        "family": family,
        "controls": controls,
        "gates": rows,
        "gate_count": len(rows),
        "failed": failed,
        "all_ok": not failed,
        "summary": [
            {"board": row["board"], "order": row["order"], "points": row["points"],
             "lines": row["line_count"], "lambda_f": row["lambda_f"],
             "dim": row["lambda_dim"], "chi": row["chi"], "b1": row["b1_from_chi"],
             "b1_formula": row["b1_formula"],
             "homology": row.get("lambda_homology"),
             "dual_points": row["dual_points"], "dual_lines": row["dual_lines"]}
            for row in corpus + family
        ],
    }
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "line.json")
    text = json.dumps(payload, indent=1, sort_keys=True) + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("gates", len(rows), "failed", len(failed))
    for name in failed:
        print("  FAIL", name)
    for row in payload["summary"]:
        print("%-9s order %-8s n %4d lines %4d f %-28s chi %5d b1 %4d (formula %4d) H %s"
              % (row["board"], tuple(row["order"]), row["points"], row["lines"],
                 row["lambda_f"], row["chi"], row["b1"], row["b1_formula"],
                 row["homology"] if row["homology"] else "F_2 only"))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
