"""Table / arithmetic internal-consistency checks and numeric-claim extraction.

1. Parse the 19-row table of K1472, verify rank + corank = v for every row, the
   row count against the stated '19 盤', and the trivial/nontrivial split.
2. Verify the closed forms rank = 1+q(q+1)^2/2, corank = q(q^2+1)/2 for
   q = 2,3,4,5,7 and against the table.
3. Dump every numeric token of both items with line numbers (claim inventory).
Writes table_check.json and claim_inventory.txt.
"""
from __future__ import annotations

import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
ITEMS = {
    "K1472": "research/knowledge/items/K1472-constant-intersection-spectrum.md",
    "K1473": "research/knowledge/items/K1473-w35-two-ovoid.md",
}

NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")


def read(rel):
    with open(os.path.join(ROOT, rel.replace("/", os.sep)), "r", encoding="utf-8") as fh:
        return fh.read().split("\n")


def main():
    out = {}
    lines = read(ITEMS["K1472"])

    # ---- table -----------------------------------------------------------
    rows = []
    for i, ln in enumerate(lines, start=1):
        if ln.startswith("|") and not re.match(r"^\|[\s\-:|]+\|$", ln) and "盤" not in ln:
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(cells) == 9 and cells[1].isdigit():
                def as_int(s):
                    return int(s.replace("*", "").replace(",", "").strip())
                rows.append({"line": i, "name": cells[0].replace("**", ""), "v": as_int(cells[1]),
                             "b": as_int(cells[2]), "k": as_int(cells[3]),
                             "design": cells[4], "rank": as_int(cells[5]),
                             "corank": as_int(cells[6]), "cis": cells[7],
                             "counts": cells[8]})
    for r in rows:
        r["rank_plus_corank"] = r["rank"] + r["corank"]
        r["rank_plus_corank_eq_v"] = r["rank"] + r["corank"] == r["v"]
        r["r"] = r["b"] * r["k"] // r["v"]
        r["r_eq_k"] = r["b"] * r["k"] == r["v"] * r["k"]
    out["table"] = {
        "row_count": len(rows),
        "rows": rows,
        "all_rank_plus_corank_eq_v": all(r["rank_plus_corank_eq_v"] for r in rows),
        "trivial_rows": sum(1 for r in rows if r["design"] == "yes"),
        "nontrivial_rows": sum(1 for r in rows if r["design"] == "no"),
        "stated_total": 19,
        "stated_trivial": 13,
        "stated_nontrivial": 5,
        "nontrivial_names_in_table": [r["name"] for r in rows if r["design"] == "no"],
    }
    listed = re.search(r"非自明な 5 盤（([^）]+)）", "\n".join(lines))
    out["table"]["nontrivial_list_in_prose"] = listed.group(1) if listed else None
    out["table"]["nontrivial_list_length"] = (
        len([x for x in re.split(r"・", listed.group(1)) if x]) if listed else None)

    # ---- closed forms ----------------------------------------------------
    forms = {}
    for q in (2, 3, 4, 5, 7):
        v = (q + 1) * (q * q + 1)
        rk = 1 + q * (q + 1) ** 2 // 2
        cr = q * (q * q + 1) // 2
        forms[str(q)] = {"v": v, "rank": rk, "corank": cr,
                         "sum_is_v": rk + cr == v}
    out["closed_forms"] = forms
    table_pairs = {r["name"]: (r["v"], r["rank"], r["corank"]) for r in rows}
    out["closed_forms_vs_table"] = {
        "doily": {"table": table_pairs.get("doily GQ(2,2)"), "formula_q2": (15, forms["2"]["rank"], forms["2"]["corank"])},
        "W(3,3)": {"table": table_pairs.get("W(3,3)"), "formula_q3": (40, forms["3"]["rank"], forms["3"]["corank"])},
        "W(3,4)": {"table": table_pairs.get("W(3,4)"), "formula_q4": (85, forms["4"]["rank"], forms["4"]["corank"])},
        "W(3,7)": {"table": table_pairs.get("W(3,7)（部分）"), "formula_q7": (400, forms["7"]["rank"], forms["7"]["corank"])},
        "W(3,5) (artifact note)": {"mentioned": (156, 91, 65), "formula_q5": (156, forms["5"]["rank"], forms["5"]["corank"])},
    }

    # ---- numeric claim inventory ----------------------------------------
    inv = []
    for key, rel in ITEMS.items():
        for i, ln in enumerate(read(rel), start=1):
            nums = NUM.findall(ln)
            if nums:
                inv.append({"item": key, "line": i, "numbers": nums,
                            "text": ln.strip()[:220]})
    out["numeric_lines"] = len(inv)

    with open(os.path.join(HERE, "table_check.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(HERE, "claim_inventory.txt"), "w", encoding="utf-8") as fh:
        for rec in inv:
            fh.write(f"{rec['item']} L{rec['line']}: {rec['numbers']}\n    {rec['text']}\n")
    print(json.dumps({k: out[k] for k in ("table", "closed_forms_vs_table", "numeric_lines")},
                     ensure_ascii=False, indent=1))
    print("WROTE table_check.json, claim_inventory.txt")


if __name__ == "__main__":
    main()
