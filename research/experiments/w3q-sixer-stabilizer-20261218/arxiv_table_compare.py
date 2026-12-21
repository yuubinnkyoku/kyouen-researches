"""Compare the arXiv (ar5iv) HTML Table 1 of Das 2020 with the two model transcriptions.

The raw table was extracted from https://ar5iv.labs.arxiv.org/html/2002.11183
(Table 1, "The number of cubic surfaces ... on whose 27 lines Frob_q acts by a given
conjugacy class of W(E6)") into output/arxiv_table1_raw.txt: 25 rows of
(V6-label, factored polynomial, zeros).

Here we expand each factored polynomial with sympy, get (a,b,c,d) for
P_C(q) = q^4 + a q^3 + b q^2 + c q + d, and compare with
  * the muse-ember 1.1 transcription (das_table1_muse.txt, K2910)
  * the deepseek-v4.1-flash transcription (das_table1_deepseek.txt, K2913).

Writes output/arxiv_table1_comparison.json.
"""
import json
import os
import re

import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))

import sympy.parsing.sympy_parser as spp

q = sp.symbols("q")


def expand_poly(txt):
    s = txt.replace("^{", "**(").replace("}", ")")
    expr = spp.parse_expr(
        s, transformations=spp.standard_transformations + (spp.implicit_multiplication_application,))
    poly = sp.Poly(sp.expand(expr), q)
    coeffs = poly.all_coeffs()
    return [int(c) for c in coeffs]


def norm_label(lbl):
    s = lbl.replace("{", "").replace("}", "").replace(" ", "")
    return s


def main():
    raw = [line.rstrip("\n").split("\t") for line in
           open(os.path.join(HERE, "output", "arxiv_table1_raw.txt"), encoding="utf-8")
           if line.strip()]
    assert len(raw) == 25, len(raw)

    paper = {}
    for lbl, poly, zeros in raw:
        c = expand_poly(poly)
        assert len(c) == 5 and c[0] == 1, (lbl, c)
        paper[norm_label(lbl)] = {"abcd": c[1:], "zeros": zeros.strip()}
    print("expanded", len(paper), "paper polynomials")

    # muse table: labels like 'C1=(1^6)'
    import das_exact_prediction as D
    muse_rows = D.parse_table()
    import table_crosscheck as TC
    deep_rows = TC.parse_deepseek(os.path.join(HERE, "output", "das_table1_deepseek.txt"))

    def label_of_muse(r):
        return norm_label(r["label"].split("=", 1)[1])

    muse = {label_of_muse(r): r["abcd"] for r in muse_rows}
    # deepseek: labels C1..C25 -- same Das V6 labels (C_i); compare by that label
    deep = {r["label"]: r["abcd"] for r in deep_rows}

    # muse labels keyed by 'C1=' prefix too: extract C number
    muse_num = {}
    for r in muse_rows:
        num = r["label"].split("=")[0].strip()
        muse_num[num] = r["abcd"]
    deep_num = {}
    for r in deep_rows:
        deep_num[r["label"].strip()] = r["abcd"]

    def compare(other):
        mism = []
        for lbl, v in paper.items():
            # find the other-table entry with the same V6 label -> need mapping via labels
            pass
        return mism

    # Build paper dict keyed by C-number via matching label to muse_num's labels
    # muse rows have '(label)' in their label string; parse them
    import table_crosscheck
    # we need labels for deepseek: use deepseek's cycle type mapping? simplest: match by expanded
    # coefficients against each table and report exact equality per label.
    # For muse: use the muse label to get (a,b,c,d) from the muse row.
    muse_by_label = {}
    for r in muse_rows:
        lab = norm_label(r["label"].split("=", 1)[1])
        muse_by_label[lab] = r["abcd"]
    paper_muse_mismatch = [l for l in paper if list(muse_by_label.get(l, ())) != paper[l]["abcd"]]
    print("paper vs muse: mismatches", len(paper_muse_mismatch), paper_muse_mismatch)

    # deepseek: match by (cycle_type, trace) via the muse row of the same V6 label
    deep_by_key = {(r["cycle_type"], r["trace"]): r["abcd"] for r in deep_rows}
    muse_row_by_label = {norm_label(r["label"].split("=", 1)[1]): r for r in muse_rows}
    paper_deep_mismatch = []
    for lab in paper:
        mr = muse_row_by_label[lab]
        key = (tuple(mr["cycle_type"]), mr["trace"])
        if list(deep_by_key.get(key, ())) != paper[lab]["abcd"]:
            paper_deep_mismatch.append(lab)
    print("paper vs deepseek (by cycle type): mismatches", len(paper_deep_mismatch), paper_deep_mismatch)

    # deepseek rows lack the V6 label; compare by its cycle_type mapping to paper labels is hard,
    # so compare deepseek entries to the *muse* labels via (cycle type, trace) in table_crosscheck
    # -> simply compare the multiset of coefficient tuples
    paper_set = {tuple(v["abcd"]) for v in paper.values()}
    deep_set = {tuple(v) for v in deep_num.values()}
    muse_set = {tuple(v) for v in muse_by_label.values()}
    print("distinct coefficient sets: paper", len(paper_set), "muse", len(muse_set), "deep", len(deep_set))
    print("paper==muse set:", paper_set == muse_set, "| paper==deep set:", paper_set == deep_set)

    # deepseek: which of its entries are not in the paper's set
    bad_deep = [k for k, v in deep_num.items() if tuple(v) not in paper_set]
    print("deepseek entries not in paper:", bad_deep, [deep_num[k] for k in bad_deep])

    # zeros column consistency: for each paper label, numbers in zeros == q with P(q)=0
    zero_ok = 0
    zero_bad = []
    for lbl, v in paper.items():
        a, b, c, d = v["abcd"]
        calc = [str(x) for x in (2, 3, 4, 5, 7) if x ** 4 + a * x ** 3 + b * x ** 2 + c * x + d == 0]
        got = [x.strip() for x in v["zeros"].split(",") if x.strip()]
        if calc == got:
            zero_ok += 1
        else:
            zero_bad.append((lbl, got, calc))
    print("zeros column matches computed zeros (in {2,3,4,5,7}):", zero_ok, "of 25")
    for z in zero_bad[:5]:
        print("   ", z)

    out = {"n_paper_rows": len(paper),
           "paper_vs_muse_mismatch": paper_muse_mismatch,
           "paper_muse_sets_equal": paper_set == muse_set,
           "deepseek_entries_not_in_paper": bad_deep,
           "paper_deep_sets_equal": paper_set == deep_set,
           "paper_vs_deepseek_mismatch_labels": paper_deep_mismatch,
           "paper_vs_deepseek_mismatch_count": len(paper_deep_mismatch),
           "zeros_consistent": zero_ok,
           "zeros_inconsistent": zero_bad,
           "paper_table": {k: v["abcd"] for k, v in paper.items()},
           "paper_zeros": {k: v["zeros"] for k, v in paper.items()}}
    with open(os.path.join(HERE, "output", "arxiv_table1_comparison.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
