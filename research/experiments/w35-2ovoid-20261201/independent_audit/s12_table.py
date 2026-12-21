"""Parse the K1472 measurement table and compare every cell with the artifacts.

Output: table_check.json  (per-row, per-field verdicts with evidence paths)
"""

from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
CIS = REPO / "research/experiments/cis-constant-intersection-20261201"
ITEM = REPO / "research/knowledge/items/K1472-constant-intersection-spectrum.md"


def load(p):
    return json.load(open(p, encoding="utf8"))


# ---------------------------------------------------------------- artifacts
csm = load(CIS / "output/cis_small_boards.json")
ranks = load(CIS / "output/cis_ranks.json")
planes = {b["name"]: b for b in load(CIS / "independent_planes/result.json")["boards"]}
sd = {b["name"]: b for b in load(CIS / "independent_small_designs/result.json")["boards"]}
w2223 = load(CIS / "independent_w2223/result.json")["boards"]
w24 = load(CIS / "independent_w24/result.json")
gq = load(CIS / "independent_gq/result.json")
misc = {b["name"]: b for b in load(CIS / "independent_misc/result.json")["boards"]}
recomp = load(HERE / "recompute_result.json")
extra = load(HERE / "extra_checks.json")

SRC = {
    "csm": "research/experiments/cis-constant-intersection-20261201/output/cis_small_boards.json",
    "ranks": "research/experiments/cis-constant-intersection-20261201/output/cis_ranks.json",
    "planes": "research/experiments/cis-constant-intersection-20261201/independent_planes/result.json",
    "sd": "research/experiments/cis-constant-intersection-20261201/independent_small_designs/result.json",
    "w2223": "research/experiments/cis-constant-intersection-20261201/independent_w2223/result.json",
    "w24": "research/experiments/cis-constant-intersection-20261201/independent_w24/result.json",
    "gq": "research/experiments/cis-constant-intersection-20261201/independent_gq/result.json",
    "misc": "research/experiments/cis-constant-intersection-20261201/independent_misc/result.json",
    "recomp": "research/experiments/w35-2ovoid-20261201/independent_audit/recompute_result.json",
    "extra": "research/experiments/w35-2ovoid-20261201/independent_audit/extra_checks.json",
    "w37": "research/experiments/w35-2ovoid-20261201/independent_w37/result.json",
}

# table row key -> artifact handles
BOARDS = {
    "PG(2,2)": {"csm": "PG(2,2)", "planes": "PG(2,2)", "recomp": "PG(2,2)"},
    "PG(2,3)": {"csm": "PG(2,3)", "planes": "PG(2,3)", "recomp": "PG(2,3)"},
    "AG(2,2)": {"csm": "AG(2,2)", "planes": "AG(2,2)", "recomp": "AG(2,2)"},
    "AG(2,3)": {"csm": "AG(2,3)", "planes": "AG(2,3)", "recomp": "AG(2,3)"},
    "AG(3,2)": {"csm": "AG(3,2) 4-point blocks", "misc": "AG(3,2) 4-point blocks (board_ag32.txt)",
                "sd": "AG(3,2)", "recomp": "AG(3,2) 14 planes"},
    "AG(4,2)": {"misc": "AG(4,2) 4-point blocks (board_ag42.txt)", "sd": "AG(4,2)"},
    "W_11": {"sd": "W_11"},
    "W_12": {"sd": "W_12"},
    "W_22": {"w2223": "W_22"},
    "W_23": {"w2223": "W_23"},
    "W_24": {"w24": None},
    "M(3)": {"misc": "M(3) inversive plane"},
    "M(5)": {"misc": "M(5) inversive plane"},
    "doily": {"csm": "doily GQ(2,2)", "ranks": "doily GQ(2,2)", "gq": "doily_GQ(2,2)", "recomp": "doily"},
    "W(3,3)": {"ranks": "W(3,3)", "gq": "W(3,3)_GQ(3,3)", "recomp": "W(3,3)"},
    "3x3 rook": {"csm": "3x3 rook", "ranks": "3x3 rook", "misc": "3x3 rook (3 rows + 3 columns)",
                 "recomp": "3x3 rook"},
    "cube": {"misc": "2x2x2 cube (coplanar 4-subsets)", "recomp": "2x2x2 cube"},
    "W(3,7)": {"w37": None, "extra": "w37"},
}

# table row text -> board key
ROWMAP = {
    "PG(2,2)": "PG(2,2)", "PG(2,3)": "PG(2,3)", "AG(2,2)": "AG(2,2)", "AG(2,3)": "AG(2,3)",
    "AG(3,2) 4 点": "AG(3,2)", "AG(4,2) 4 点": "AG(4,2)",
    "W_11 = 4-(11,5,1)": "W_11", "W_12 = S(5,6,12)": "W_12", "W_22 = S(3,6,22)": "W_22",
    "W_23 = S(4,7,23)": "W_23", "W_24 = S(5,8,24)": "W_24",
    "M(3) 反転平面": "M(3)", "M(5) 反転平面": "M(5)",
    "doily GQ(2,2)": "doily", "W(3,3)": "W(3,3)", "3x3 rook": "3x3 rook",
    "2x2x2 cube（12 面相平面）": "cube",
    "W(3,7)（部分）": "W(3,7)",
}


def artifact_values(key):
    """Collect {field: [(value, source_path)]} for one board."""
    out = {}
    h = BOARDS[key]
    for tag, name in h.items():
        if tag == "csm":
            b = csm[name]
            out.setdefault("v", []).append((b["v"], SRC["csm"]))
            out.setdefault("b", []).append((b["b"], SRC["csm"]))
            out.setdefault("k", []).append((b["k"], SRC["csm"]))
            out.setdefault("counts", []).append(
                ({str(t): c for t, c in b["counts"].items()}, SRC["csm"]))
            out.setdefault("spectrum", []).append((b["spectrum"], SRC["csm"]))
        elif tag == "ranks":
            b = ranks[name]
            out.setdefault("v", []).append((b["v"], SRC["ranks"]))
            out.setdefault("b", []).append((b["b"], SRC["ranks"]))
            out.setdefault("k", []).append((b["k"], SRC["ranks"]))
            out.setdefault("rank", []).append((b["rank"], SRC["ranks"]))
            out.setdefault("corank", []).append((b["corank"], SRC["ranks"]))
            out.setdefault("counts", []).append(
                ({str(t): c for t, c in b["counts"].items()}, SRC["ranks"]))
        elif tag == "planes":
            b = planes[name]
            out.setdefault("v", []).append((b["v"], SRC["planes"]))
            out.setdefault("b", []).append((b["b"], SRC["planes"]))
            out.setdefault("k", []).append((b["k"], SRC["planes"]))
            out.setdefault("rank", []).append((b["rank_A"], SRC["planes"]))
            out.setdefault("corank", []).append((b["v"] - b["rank_A"], SRC["planes"]))
            out.setdefault("counts", []).append((b["counts"], SRC["planes"]))
            out.setdefault("lambda2", []).append((b["design"]["measured"]["lambda"], SRC["planes"]))
        elif tag == "sd":
            b = sd[name]
            out.setdefault("v", []).append((b["v"], SRC["sd"]))
            out.setdefault("b", []).append((b["b"], SRC["sd"]))
            out.setdefault("k", []).append((b["k"], SRC["sd"]))
            out.setdefault("rank", []).append((b["rank_A"], SRC["sd"]))
            out.setdefault("corank", []).append((b["v"] - b["rank_A"], SRC["sd"]))
            out.setdefault("counts", []).append((b["counts"], SRC["sd"]))
            out.setdefault("lambda2", []).append((b["lambda"], SRC["sd"]))
        elif tag == "w2223":
            b = w2223[name]
            out.setdefault("v", []).append((b["v"], SRC["w2223"]))
            out.setdefault("b", []).append((b["b"], SRC["w2223"]))
            out.setdefault("k", []).append((b["k"], SRC["w2223"]))
            out.setdefault("rank", []).append((b["rank_A"], SRC["w2223"]))
            out.setdefault("corank", []).append((b["v"] - b["rank_A"], SRC["w2223"]))
            out.setdefault("counts", []).append((b["counts"], SRC["w2223"]))
            out.setdefault("lambda2", []).append((b["lambda"], SRC["w2223"]))
        elif tag == "w24":
            out.setdefault("v", []).append((w24["board"]["v"], SRC["w24"]))
            out.setdefault("b", []).append((w24["board"]["b"], SRC["w24"]))
            out.setdefault("k", []).append((w24["board"]["k"], SRC["w24"]))
            out.setdefault("rank", []).append((w24["rank_A"], SRC["w24"]))
            out.setdefault("corank", []).append((w24["board"]["v"] - w24["rank_A"], SRC["w24"]))
            out.setdefault("counts", []).append((w24["counts"], SRC["w24"]))
            out.setdefault("lambda2", []).append((w24["board"]["lambda"], SRC["w24"]))
        elif tag == "gq":
            b = gq[name]
            out.setdefault("v", []).append((b["v"], SRC["gq"]))
            out.setdefault("b", []).append((b["b"], SRC["gq"]))
            out.setdefault("k", []).append((b["k"], SRC["gq"]))
            out.setdefault("rank", []).append((b["rank_A"], SRC["gq"]))
            out.setdefault("corank", []).append((b["corank"], SRC["gq"]))
            out.setdefault("counts", []).append((b["counts"], SRC["gq"]))
        elif tag == "misc":
            b = misc[name]
            out.setdefault("v", []).append((b["v"], SRC["misc"]))
            out.setdefault("b", []).append((b["b"], SRC["misc"]))
            out.setdefault("k", []).append((b["k"], SRC["misc"]))
            out.setdefault("rank", []).append((b["rank_A"], SRC["misc"]))
            out.setdefault("corank", []).append((b["v"] - b["rank_A"], SRC["misc"]))
            out.setdefault("counts", []).append((b["counts"], SRC["misc"]))
            if "lambda2" in b:
                out.setdefault("lambda2", []).append((b["lambda2"], SRC["misc"]))
        elif tag == "extra":
            b = extra.get(name)
            if b:
                out.setdefault("v", []).append((b["v"], SRC["extra"]))
                out.setdefault("b", []).append((b["b"], SRC["extra"]))
                out.setdefault("k", []).append((b["line_size_set"][0], SRC["extra"]))
                out.setdefault("rank", []).append((b["rank_from_srg"], SRC["extra"]))
                out.setdefault("corank", []).append((b["corank_from_srg"], SRC["extra"]))
                out.setdefault("lambda2", []).append(("not constant", SRC["extra"]))
        elif tag == "w37":
            b = load(REPO / SRC["w37"])
            out.setdefault("v", []).append((b["board"]["points"], SRC["w37"]))
            out.setdefault("b", []).append((b["board"]["lines"], SRC["w37"]))
            out.setdefault("k", []).append((b["board"]["points_per_line"][0], SRC["w37"]))
            out.setdefault("rank", []).append((b["rank_A"], SRC["w37"]))
            out.setdefault("corank", []).append((b["corank"], SRC["w37"]))
            out.setdefault("lambda2", []).append(("not constant", SRC["w37"]))
        elif tag == "recomp":
            b = recomp["small_boards"].get(name)
            if b:
                out.setdefault("v", []).append((b["v"], SRC["recomp"]))
                out.setdefault("b", []).append((b["b"], SRC["recomp"]))
                out.setdefault("k", []).append((b["k"], SRC["recomp"]))
                out.setdefault("rank", []).append((b["rank_q"], SRC["recomp"]))
                out.setdefault("corank", []).append((b["corank"], SRC["recomp"]))
                out.setdefault("counts", []).append((b["cis_counts"], SRC["recomp"]))
                out.setdefault("lambda2", []).append(
                    (b["pairs"].get("lambda") if b["pairs"]["constant"] else "not constant", SRC["recomp"]))
            else:
                g = recomp["gq_small"].get(name)
                if g:
                    out.setdefault("v", []).append((g["v"], SRC["recomp"]))
                    out.setdefault("b", []).append((g["b"], SRC["recomp"]))
                    out.setdefault("rank", []).append((g["rank_q"], SRC["recomp"]))
                    out.setdefault("corank", []).append((g["corank"], SRC["recomp"]))
                    out.setdefault("lambda2", []).append(
                        (g["pairs"].get("lambda") if g["pairs"]["constant"] else "not constant",
                         SRC["recomp"]))
    return out


def parse_cis(cell):
    inner = cell.strip().strip("{}\"")
    if not inner:
        return []
    return [int(x.strip()) for x in inner.split(",") if x.strip() != ""]


def num(cell):
    return int(cell.replace("*", "").strip())


def text_claims(text, n_rows, n_triv, n_nontriv):
    """Cross-check the prose counts (rows / 13 / 5) against the parsed table."""
    pats = {
        "scope_rows": (r"および (\d+) 盤での計算", 61),
        "heading_rows": (r"## (\d+) 盤の実測", None),
        "limits_rows": (r"本項は (\d+) 盤の計算", None),
        "split_counts": (r"CIS が自明な (\d+) 盤.*?非自明な (\d+) 盤", None),
        "evidence_counts": (r"の (\d+) 盤と M\(3\)・M\(5\) が CIS = \{0, k\}（計 (\d+) 盤", None),
    }
    out = {"rows": n_rows, "trivial": n_triv, "nontrivial": n_nontriv}
    m = re.search(pats["scope_rows"][0], text)
    out["scope_rows_claim"] = int(m.group(1)) if m else None
    out["scope_matches_rows"] = out["scope_rows_claim"] == n_rows
    m2 = re.search(pats["heading_rows"][0], text)
    out["heading_rows_claim"] = int(m2.group(1)) if m2 else None
    out["heading_matches_rows"] = out["heading_rows_claim"] == n_rows
    m3 = re.search(pats["limits_rows"][0], text)
    out["limits_rows_claim"] = int(m3.group(1)) if m3 else None
    out["limits_matches_rows"] = out["limits_rows_claim"] == n_rows
    m4 = re.search(pats["split_counts"][0], text, re.S)
    out["split_claim"] = (int(m4.group(1)), int(m4.group(2))) if m4 else None
    out["split_matches"] = out["split_claim"] == (n_triv, n_nontriv)
    m5 = re.search(pats["evidence_counts"][0], text)
    out["evidence_claim"] = (int(m5.group(1)), int(m5.group(2))) if m5 else None
    out["evidence_matches"] = bool(m5) and int(m5.group(1)) + 2 == int(m5.group(2)) == n_triv
    return out


def main():
    text = ITEM.read_text(encoding="utf8")
    lines = text.split("\n")
    rows = []
    for ln, line in enumerate(lines, 1):
        if line.startswith("|") and "---" not in line and "| 盤 |" not in line:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) != 9:
                continue
            rows.append({"line": ln, "raw": line, "cells": cells})

    checked = []
    unmapped = []
    for row in rows:
        name = row["cells"][0]
        key = ROWMAP.get(name)
        rec = {"line": row["line"], "name": name, "raw": row["raw"], "fields": {}}
        if key is None:
            rec["error"] = "unmapped row"
            unmapped.append(rec)
            continue
        av = artifact_values(key)
        # numeric fields
        want = {"v": num(row["cells"][1]), "b": num(row["cells"][2]), "k": num(row["cells"][3]),
                "rank": num(row["cells"][5]), "corank": num(row["cells"][6])}
        for f, w in want.items():
            got = av.get(f, [])
            ok = all(g == w for g, _ in got)
            rec["fields"][f] = {"table": w, "artifact": got, "verdict": "MATCH" if ok and got else
                                ("NO EVIDENCE" if not got else "MISMATCH")}
        # CIS + counts (the W(3,7) row is explicitly partial: "⊇ {0,4,8}" / "m=4 を構成")
        partial = row["cells"][7].startswith("⊇") or not re.fullmatch(r"[\d,\s]+", row["cells"][8])
        cis = parse_cis(row["cells"][7].replace("⊇", ""))
        counts = None
        if re.fullmatch(r"[\d,\s]+", row["cells"][8]):
            counts = [int(x.strip()) for x in row["cells"][8].split(",") if x.strip()]
        got_counts = av.get("counts", [])
        art_counts = got_counts[0][0] if got_counts else None
        converted = None
        if art_counts is not None and counts is not None:
            converted = [art_counts.get(str(t), 0) for t in cis]
        counts_cis = sorted(int(t) for t, c in (art_counts or {}).items() if c > 0)
        if partial:
            # the row asserts only CIS ⊇ {0,4,8}; 0 and k are trivial, 4 needs the artifact
            k = num(row["cells"][3])
            ovoid4 = extra["w37"]["ovoid_is_4_ovoid"]
            ok = (0 in cis) and (k in cis) and (4 in cis) and ovoid4
            rec["partial"] = True
            rec["fields"]["cis"] = {
                "table": cis, "cell_text": row["cells"][7],
                "artifact_4_ovoid_verified": ovoid4,
                "verdict": "MATCH" if ok else "MISMATCH",
                "note": "partial row: only the lower bound {{0,4,8}} is asserted",
            }
            rec["fields"]["counts"] = {"table": None, "cell_text": row["cells"][8],
                                       "verdict": "N/A (partial row)"}
        else:
            rec["fields"]["cis"] = {
                "table": cis,
                "artifact_counts": art_counts,
                "artifact_sources": [s for _, s in got_counts],
                "artifact_cis_from_counts": counts_cis,
                "verdict": "MATCH" if counts_cis == cis else "MISMATCH",
            }
            rec["fields"]["counts"] = {
                "table": counts,
                "artifact_in_t_order": converted,
                "verdict": ("MATCH" if converted == counts else "MISMATCH") if converted else "NO EVIDENCE",
                "length_matches_cis": len(counts) == len(cis),
            }
        # 2-design column
        design = row["cells"][4]
        lam = av.get("lambda2", [])
        lamvals = [v for v, _ in lam]
        if lamvals and all(v == "not constant" or v is None or v == 0 for v in lamvals):
            derived = "no"
        elif lamvals:
            derived = "yes"
        else:
            derived = "UNKNOWN"
        rec["fields"]["2design"] = {"table": design, "lambda2_evidence": lam, "derived": derived,
                                    "verdict": "MATCH" if derived == design else "CHECK"}
        # rank + corank == v
        rec["rank_plus_corank"] = want["rank"] + want["corank"] == want["v"]
        checked.append(rec)

    # ---- global checks ----
    triv, nontriv, partial_rows = [], [], []
    for r in checked:
        cis = r["fields"]["cis"]["table"]
        k = r["fields"]["k"]["table"]
        if r.get("partial"):
            partial_rows.append(r["name"])
        (triv if (not r.get("partial") and cis == [0, k]) else nontriv).append(r["name"])
    types = {r["name"]: r["fields"]["2design"]["table"] for r in checked}
    summary = {
        "rows": len(checked),
        "full_rows": len(checked) - len(partial_rows),
        "partial_rows": partial_rows,
        "trivial_rows": triv,
        "nontrivial_rows": nontriv,
        "n_trivial": len(triv),
        "n_nontrivial": len(nontriv),
        "trivial_all_2design": all(types[n] == "yes" for n in triv),
        "nontrivial_none_2design": all(types[n] == "no" for n in nontriv),
        "every_row_rank_plus_corank_eq_v": all(r["rank_plus_corank"] for r in checked),
        "text_claims": text_claims(text, len(checked), len(triv), len(nontriv)),
        "mismatch_fields": [
            {"line": r["line"], "name": r["name"], "field": f, "detail": v}
            for r in checked for f, v in r["fields"].items()
            if isinstance(v, dict) and v.get("verdict") == "MISMATCH"
        ],
        "no_evidence_fields": [
            {"line": r["line"], "name": r["name"], "field": f}
            for r in checked for f, v in r["fields"].items()
            if isinstance(v, dict) and v.get("verdict") in ("NO EVIDENCE", "CHECK")
        ],
    }

    # ---- closed forms for the GQ boards ----
    cf = {}
    for q, board in ((2, "doily GQ(2,2)"), (3, "W(3,3)"), (5, "W(3,5)")):
        cf[q] = {"board": board,
                 "closed_form_rank": 1 + q * (q + 1) ** 2 // 2,
                 "closed_form_corank": q * (q * q + 1) // 2}
    cf[2]["artifact_rank"] = ranks["doily GQ(2,2)"]["rank"]
    cf[2]["artifact_corank"] = ranks["doily GQ(2,2)"]["corank"]
    cf[2]["recomputed_rank"] = recomp["gq_small"]["W(3,2)"]["rank_q"]
    cf[2]["recomputed_corank"] = recomp["gq_small"]["W(3,2)"]["corank"]
    cf[3]["artifact_rank"] = ranks["W(3,3)"]["rank"]
    cf[3]["artifact_corank"] = ranks["W(3,3)"]["corank"]
    cf[3]["recomputed_rank"] = recomp["gq_small"]["W(3,3)"]["rank_q"]
    cf[3]["recomputed_corank"] = recomp["gq_small"]["W(3,3)"]["corank"]
    cf[5]["artifact_rank"] = gq["W(3,5)_GQ(5,5)"]["rank_A"]
    cf[5]["artifact_corank"] = gq["W(3,5)_GQ(5,5)"]["corank"]
    cf[5]["recomputed_rank"] = recomp["w35"]["rank_from_srg"]
    cf[5]["recomputed_corank"] = recomp["w35"]["corank_from_srg"]
    for q, d in cf.items():
        d["consistent"] = (d["artifact_rank"] == d["recomputed_rank"] == d["closed_form_rank"]
                           and d["artifact_corank"] == d["recomputed_corank"] == d["closed_form_corank"])

    out = {"rows": checked, "unmapped_rows": unmapped, "summary": summary, "gq_closed_forms": cf}
    (HERE / "table_check.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n",
                                           encoding="utf8")
    print(json.dumps(summary, indent=1, ensure_ascii=False))
    print("\nGQ closed forms:")
    print(json.dumps({str(k): v for k, v in cf.items()}, indent=1, ensure_ascii=False))
    print("\nrows parsed:", len(checked))
    for r in checked:
        print(f"  line {r['line']:3d} {r['name']:22s} "
              f"v={r['fields']['v']['verdict'][:4]:4s} b={r['fields']['b']['verdict'][:4]:4s} "
              f"k={r['fields']['k']['verdict'][:4]:4s} d={r['fields']['2design']['verdict'][:4]:4s} "
              f"rank={r['fields']['rank']['verdict'][:4]:4s} cor={r['fields']['corank']['verdict'][:4]:4s} "
              f"cis={r['fields']['cis']['verdict'][:4]:4s} cnt={r['fields']['counts']['verdict'][:4]:4s}")


if __name__ == "__main__":
    main()
