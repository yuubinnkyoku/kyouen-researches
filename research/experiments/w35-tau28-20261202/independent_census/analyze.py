"""Classify the found 29-sets into structural types and verify soundness of the
spread reduction on the known W29."""
import ast
import json
import os
import sys
import glob
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as K
import decode
import run_census as R

W29 = (1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
       90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141)


def classify(C, v, lines, pt_lines):
    C = set(C)
    hist = Counter(len(C & set(L)) for L in lines)
    types = []
    # Type A: double pencil  (axis with 4 C-points, one off-point carrying 5x2,
    #         the other 5x3).  The axis' two off-points are x,y.
    for L in lines:
        if len(C & set(L)) != 4:
            continue
        off = [p for p in L if p not in C]
        if len(off) != 2:
            continue
        x, y = off
        cx = sorted(len(C & set(lines[i])) for i in pt_lines[x] if lines[i] != L)
        cy = sorted(len(C & set(lines[i])) for i in pt_lines[y] if lines[i] != L)
        if (cx == [2] * 5 and cy == [3] * 5) or (cx == [3] * 5 and cy == [2] * 5):
            types.append({"type": "A_double_pencil", "axis": list(L),
                          "x": x, "y": y,
                          "x_profile": cx, "y_profile": cy})
    # Type B: a point x (not in C) whose six lines each carry exactly 4 C-points,
    #         plus 5 isolated C-points (all their lines are 1-lines).
    isolated = [p for p in C
                if all(len(C & set(lines[i])) == 1 for i in pt_lines[p])]
    for x in range(v):
        if x in C:
            continue
        six = [len(C & set(lines[i])) for i in pt_lines[x]]
        if six == [4] * 6:
            types.append({"type": "B_sixfold_4pencil", "center": x,
                          "center_line_profile": six,
                          "n_isolated_points": len(isolated),
                          "isolated_points": sorted(isolated),
                          "n_points_on_center_lines": len(C) - len(isolated)})
    # Type C: anything else -> describe its multi-line pattern
    if not types:
        types.append({"type": "C_other",
                      "multi_lines": {k: hist.get(k, 0) for k in range(2, 7)},
                      "n_isolated_points": len(isolated)})
    return {"profile": dict(sorted(hist.items())),
            "collinear_pairs": K.collinear_pairs(C, lines),
            "n_multi_lines": sum(1 for L in lines if len(C & set(L)) >= 2),
            "types": types}


def verify_reduction_on_W29():
    """Soundness check: W29 must be a legal transversal+extras solution for the
    S1 spread (i.e. the reduction really contains the known 29-set)."""
    v, lines = K.load_board()
    four = [L for L in lines if len(set(W29) & set(L)) == 4][0]
    sp = K.Spread(v, lines, R.spread_containing(v, lines, four))
    ci = [i for i, L in enumerate(sp.spread) if len(set(L) & set(W29)) == 4][0]
    pts = sorted(set(sp.spread[ci]) & set(W29))
    E = set(pts[:3])
    T = set(W29) - E
    assert all(sp.class_of[p] == ci for p in pts)
    assert len(T) == 26 and len({sp.class_of[p] for p in T}) == 26, "not a transversal"
    assert not (T & E)
    req = [L for L in sp.nonspread if not (E & set(L))]
    unhit = [L for L in req if not (T & set(L))]
    return {"E": sorted(E), "T_size": len(T), "required_lines": len(req),
            "unhit_lines": len(unhit), "valid": len(unhit) == 0}


def main():
    v, lines = K.load_board()
    pt_lines = K.incidence(v, lines)
    raw = sorted(glob.glob(os.path.join(K.HERE, "raw", "s1_chunk*.json")))
    m1raw = sorted(glob.glob(os.path.join(K.HERE, "raw", "m1_chunk*.json")))
    sets, prov = {}, defaultdict(list)
    cases = []
    for f in raw:
        d = json.load(open(f, encoding="utf-8"))
        cases.extend(d.get("cases", []))
        for k, pv in d.get("provenance", {}).items():
            prov[ast.literal_eval(k)].extend(pv)
        for k in d.get("sets", []):
            sets[tuple(k)] = True
    for f in m1raw:
        d = json.load(open(f, encoding="utf-8"))
        cases.extend(d.get("cases", []))
    print(f"chunk files: {len(raw)}, case records: {len(cases)}, sets: {len(sets)}")

    out_sets = []
    for key in sorted(sets):
        cl = classify(key, v, lines, pt_lines)
        cl["points"] = sorted(key)
        cl["provenance_example"] = prov.get(key, [])[:2]
        out_sets.append(cl)

    type_counts = Counter()
    for s in out_sets:
        for t in s["types"]:
            type_counts[t["type"]] += 1
    profiles = Counter(json.dumps(s["profile"]) for s in out_sets)
    status = Counter(c.get("status") for c in cases if "class" in c)
    m1_status = Counter(c.get("status") for c in cases if "extra" in c)

    res = {
        "m3_case_status": dict(status),
        "m3_case_records": sum(1 for c in cases if "class" in c),
        "m1_case_status": dict(m1_status),
        "n_distinct_29_sets": len(out_sets),
        "type_counts": dict(type_counts),
        "profiles": dict(profiles),
        "W29_in_reduction_check_S1": verify_reduction_on_W29(),
        "W29_is_double_pencil": None,
        "sets": out_sets,
    }
    dp = [s for s in out_sets if any(t["type"] == "A_double_pencil" for t in s["types"])]
    six = [s for s in out_sets if any(t["type"] == "B_sixfold_4pencil" for t in s["types"])]
    other = [s for s in out_sets if all(t["type"] == "C_other" for t in s["types"])]
    res["n_typeA_double_pencil"] = len(dp)
    res["n_typeB_sixfold_4pencil"] = len(six)
    res["n_typeC_other"] = len(other)
    res["typeA_profiles"] = dict(Counter(json.dumps(s["profile"]) for s in dp))
    res["typeB_profiles"] = dict(Counter(json.dumps(s["profile"]) for s in six))
    if other:
        res["typeC_samples"] = [{"points": s["points"], "profile": s["profile"],
                                 "collinear_pairs": s["collinear_pairs"],
                                 "n_multi_lines": s["n_multi_lines"]} for s in other[:10]]
    # type B centres / isolated structure summary
    res["typeB_center_summary"] = sorted({(t["center"], t["n_isolated_points"])
                                          for s in six for t in s["types"]
                                          if t["type"] == "B_sixfold_4pencil"})
    res["typeB_n_centers"] = len({t["center"] for s in six for t in s["types"]
                                  if t["type"] == "B_sixfold_4pencil"})
    with open(os.path.join(K.HERE, "results", "census_29.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)

    print("m3 statuses:", dict(status))
    print("distinct 29-sets:", len(out_sets))
    print("types:", dict(type_counts), "| A:", len(dp), "B:", len(six), "C:", len(other))
    print("profiles:", dict(profiles))
    print("W29 reduction check:", res["W29_in_reduction_check_S1"])
    print("typeB centers:", res["typeB_center_summary"], "n=", res["typeB_n_centers"])


if __name__ == "__main__":
    main()
