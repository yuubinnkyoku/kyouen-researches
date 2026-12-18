#!/usr/bin/env python3
"""xcheck_0445z.py — 0420z scan vs 0445z published odd-band table cross-check.

Compares the 0420z single-process scan (scan-oddband-4e8.json, scan4q.js
sha256 88a2d108..., corn cache rebuilt locally) against the 0445z lane's
published odd-band-table-4e8.json (2-process scan, same script sha), field by
field, for the 50 odd denominators q0 in [101,199], plus the 4 even anchors
78/82/112/164 against the published anchor values quoted in the 0445z README
(minM/bestNcut5). Also checks visitedF / visitedProc against the published
anchor values (29,390,799 / 6,878,455).

Usage: python3 xcheck_0445z.py <my-scan.json> <0445z-table.json> <out.json>
"""
import json
import sys

def main():
    mine = json.load(open(sys.argv[1]))
    ref = json.load(open(sys.argv[2]))
    out_path = sys.argv[3]

    # even anchors: q0 -> (minM, bestNcut5) published values (0445z README / K published)
    even_anchors = {
        78: (16492010, 94), 82: (7577410, 66),
        112: (62856485, 142), 164: (267990125, 194),
    }

    rows = []
    n_match = n_mismatch = 0
    mismatches = []

    for r in ref["rows"]:
        q = r["q0"]
        if str(q) not in mine["st"]:
            mismatches.append({"q0": q, "field": "presence", "mine": None, "ref": "row"})
            n_mismatch += 1
            continue
        m = mine["st"][str(q)]
        checks = {
            "minM": (m["minM"], r["minM"]),
            "nPrimGe5": (m["nPrimGe5"], r["nPrimGe5"]),
            "bestNcut5": (m["best"]["ncut5"] if m["best"] else None, r["bestNcut5"]),
            "bestM": (m["best"]["M"] if m["best"] else None, r["bestM"]),
            "bestSpan": (m["best"]["span"] if m["best"] else None, r["bestSpan"]),
            "bestResidue": (m["best"]["residue"] if m["best"] else None, r["bestResidue"]),
        }
        row_ok = True
        for f, (a, b) in checks.items():
            if a != b:
                mismatches.append({"q0": q, "field": f, "mine": a, "ref": b})
                row_ok = False
        if row_ok:
            n_match += 1
        else:
            n_mismatch += 1
        rows.append({"q0": q, "ok": row_ok})

    anchor_rows = []
    for q, (minm, bestn) in sorted(even_anchors.items()):
        m = mine["st"].get(str(q))
        ok = m is not None and m["minM"] == minm and m["best"] and m["best"]["ncut5"] == bestn
        anchor_rows.append({
            "q0": q, "ok": ok,
            "mine": {"minM": m["minM"], "bestNcut5": m["best"]["ncut5"]} if m else None,
            "ref": {"minM": minm, "bestNcut5": bestn},
        })
        if not ok:
            n_mismatch += 1
        else:
            n_match += 1

    meta_ok = (mine["visitedF"] == 29390799 and mine["visitedProc"] == 6878455
               and ref["scanMeta"][0]["visitedF"] == 29390799)
    if meta_ok:
        n_match += 1
    else:
        n_mismatch += 1

    out = {
        "mine": {
            "file": "outputs/scan-oddband-4e8.json",
            "visitedF": mine["visitedF"], "visitedProc": mine["visitedProc"],
            "secs": mine["secs"], "targets": len(mine["targets"]),
            "scanMetaNote": "single process, 54 targets (50 odd + 4 even anchors)",
        },
        "ref": {
            "file": "research/experiments/odd-band-minm-slab-firsts-0445z-20261218/outputs/odd-band-table-4e8.json",
            "scanMeta": ref["scanMeta"],
        },
        "oddBand": {"checked": len(ref["rows"]), "match": sum(1 for r in rows if r["ok"]),
                    "mismatch": sum(1 for r in rows if not r["ok"])},
        "evenAnchors": anchor_rows,
        "metaCheck": {"visitedF_29390799": mine["visitedF"] == 29390799,
                      "visitedProc_6878455": mine["visitedProc"] == 6878455, "ok": meta_ok},
        "verdict": "ALL-MATCH" if n_mismatch == 0 else "MISMATCH",
        "nMatch": n_match, "nMismatch": n_mismatch,
        "mismatches": mismatches,
    }
    json.dump(out, open(out_path, "w"), indent=1)
    print(json.dumps({"verdict": out["verdict"], "nMatch": n_match, "nMismatch": n_mismatch,
                      "mismatches": mismatches[:20]}))

if __name__ == "__main__":
    main()
