"""Decode the structure of a 29-point blocking set, and aggregate the census."""
import json
import os
import sys
import glob
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as K


def decode(C, v, lines, pt_lines):
    C = set(C)
    hist = Counter(len(C & set(L)) for L in lines)
    multi = {k: hist.get(k, 0) for k in range(2, 7)}
    coll_pairs = K.collinear_pairs(C, lines)
    # lines carrying exactly 4 points of C -> candidate double-pencil axes
    axes = []
    for L in lines:
        if len(C & set(L)) != 4:
            continue
        off = [p for p in L if p not in C]
        assert len(off) == 2
        x, y = off
        cx = sorted(len(C & set(lines[i])) for i in pt_lines[x] if lines[i] != L)
        cy = sorted(len(C & set(lines[i])) for i in pt_lines[y] if lines[i] != L)
        axes.append({
            "axis_line": list(L), "x": x, "y": y,
            "x_other_line_counts": cx, "y_other_line_counts": cy,
            "pencil_sum": 4 + sum(cx) + sum(cy),
            "double_pencil": cx == [2] * 5 and cy == [3] * 5,
            "double_pencil_swapped": cx == [3] * 5 and cy == [2] * 5,
        })
    # generic pencil scan: every ordered pair (x,y) of non-C points on a
    # multi-line, with the full multiset of counts on the 5 other lines each.
    pencil_scan = []
    for L in lines:
        k = len(C & set(L))
        if k < 2 or k > 4:
            continue
        off = [p for p in L if p not in C]
        for a in off:
            for b in off:
                if a >= b:
                    continue
                ca = sorted(len(C & set(lines[i])) for i in pt_lines[a] if lines[i] != L)
                cb = sorted(len(C & set(lines[i])) for i in pt_lines[b] if lines[i] != L)
                pencil_scan.append({"line": list(L), "nC": k, "x": a, "y": b,
                                    "x_counts": ca, "y_counts": cb,
                                    "total": k + sum(ca) + sum(cb)})
    # do all 29 points lie on the 11 lines of some pencil? (definition check)
    is_dp = any(a["double_pencil"] or a["double_pencil_swapped"] for a in axes)
    return {
        "points": sorted(C),
        "size": len(C),
        "blocking": K.covers_all(C, lines),
        "profile": dict(sorted(hist.items())),
        "multi_lines": multi,
        "collinear_pairs": coll_pairs,
        "n_four_lines": len(axes),
        "four_line_axes": axes,
        "is_double_pencil": is_dp,
        "pencil_scan": pencil_scan,
    }


def main():
    v, lines = K.load_board()
    pt_lines = K.incidence(v, lines)
    raw = sorted(glob.glob(os.path.join(K.HERE, "raw", "*.json")))
    cases = []
    prov = defaultdict(list)
    sets = {}
    for f in raw:
        d = json.load(open(f, encoding="utf-8"))
        cases.extend(d["cases"])
        for k, pv in d["provenance"].items():
            prov[k].extend(pv)
        for k in d["sets"]:
            sets[tuple(k)] = True
    print(f"loaded {len(raw)} chunk files, {len(cases)} case records, "
          f"{len(sets)} distinct 29-sets", flush=True)

    st = Counter(c["status"] for c in cases)
    decoded = []
    for key in sorted(sets):
        dec = decode(key, v, lines, pt_lines)
        dec["provenance"] = prov.get(str(list(key)), [])[:6]
        decoded.append(dec)

    dp = [d for d in decoded if d["is_double_pencil"]]
    non = [d for d in decoded if not d["is_double_pencil"]]
    out = {
        "case_status_counts": dict(st),
        "n_cases": len(cases),
        "n_distinct_29_sets": len(decoded),
        "n_double_pencil": len(dp),
        "n_non_double_pencil": len(non),
        "profiles": dict(Counter(json.dumps(d["profile"]) for d in decoded)),
        "decoded": decoded,
    }
    with open(os.path.join(K.HERE, "results", "census_29.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("statuses:", dict(st))
    print("distinct 29-sets:", len(decoded), " double pencils:", len(dp),
          " others:", len(non))
    print("profiles:", out["profiles"])
    # cross-check the known W29 is among them
    W29 = (1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
           90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141)
    print("known W29 present in census:", W29 in sets)
    if non:
        for d in non[:5]:
            print("NON-DP:", d["profile"], d["collinear_pairs"],
                  [(a["x_other_line_counts"], a["y_other_line_counts"])
                   for a in d["four_line_axes"]])


if __name__ == "__main__":
    main()
