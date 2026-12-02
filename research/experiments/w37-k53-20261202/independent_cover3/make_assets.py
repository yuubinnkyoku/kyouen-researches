"""Write cover3_w37.json: the W(3,7) model + the found spread + honest search status."""
import json

from w37lib import build_space


def main():
    sp = build_space()
    data = json.load(open("spread_and_complement_test.json", encoding="utf-8"))
    spread = data["spread"]
    cov = [0] * 400
    for l in spread:
        for p in sp["lines"][l]:
            cov[p] += 1
    assert len(spread) == 50 == len(set(spread)) and sorted(set(cov)) == [1]

    out = {
        "q": 7,
        "status": "NO 3-COVER FOUND (see SUMMARY.md); this file carries the verified "
                  "W(3,7) model and a verified spread",
        "model": {
            "space": "W(3,7): points = 1-spaces of F_7^4, lines = totally isotropic 2-spaces",
            "point_representatives": "first non-zero coordinate normalised to 1",
            "point_order": "lexicographic order of the 400 representatives as 4-tuples",
            "form": "<x,y> = x0*y2 - x2*y0 + x1*y3 - x3*y1 (mod 7)",
            "point_count": 400,
            "line_count": 400,
            "points_per_line": 8,
            "lines_per_point": 8,
        },
        "points": [list(p) for p in sp["points"]],
        "all_lines": [list(l) for l in sp["lines"]],
        "spread": spread,
        "cover_lines": [],
        "search_status": {
            "spread_found": True,
            "disjoint_spread_exists": False,
            "disjoint_spread_search_exhausted": data["complement_search_exhausted"],
            "disjoint_spread_search_nodes": data["complement_search_nodes"],
            "consequence": "a union of three pairwise disjoint spreads cannot give a "
                           "3-cover of W(3,7)",
        },
    }
    with open("cover3_w37.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("wrote cover3_w37.json", len(spread), "spread lines")


if __name__ == "__main__":
    main()
