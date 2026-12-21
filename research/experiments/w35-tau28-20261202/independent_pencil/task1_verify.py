"""Task 1: verify the decoded double-pencil structure of W29 from board.txt + W29.

Independent code: reads board.txt (156 lines) directly, rebuilds the field
arithmetic from gq.py to attach coordinates, and checks every claim.
"""
from __future__ import annotations

import json

from gq import Board, read_board_txt

HERE = __file__.rsplit("\\", 1)[0]
BOARD = ("../../w35-close-k1-tau-20261201/independent_tau/board.txt")
W29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
       90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]
X, Y = 77, 146
LID = 122


def main():
    np_, nl_, filelines = read_board_txt(BOARD)
    B5 = Board(5)
    assert B5.np == np_ and B5.nl == nl_, (B5.np, np_, B5.nl, nl_)
    assert [tuple(L) for L in B5.lines] == filelines, "board.txt != independent rebuild"
    S = set(W29)
    assert len(S) == 29
    out = {"board_matches_independent_rebuild": True, "np": np_, "nl": nl_}

    # --- the two centres ---
    out["B(x,y)"] = B5.B(B5.pts[X], B5.pts[Y])
    out["x_collinear_y"] = B5.B(B5.pts[X], B5.pts[Y]) == 0
    out["line_xy_id"] = B5.line_id(X, Y)
    out["line_id_122_points"] = list(B5.lines[LID])
    L = set(B5.lines[LID])
    assert B5.line_id(X, Y) == LID
    assert X in L and Y in L
    out["x_in_W29"] = X in S
    out["y_in_W29"] = Y in S
    out["L_cap_W29"] = sorted(S & L)
    out["L_cap_W29_size"] = len(S & L)

    # --- per line through x / through y ---
    def pencil(p):
        rows = []
        for li in B5.through[p]:
            rows.append({"line_id": li, "points": list(B5.lines[li]),
                         "size_S": len(S & set(B5.lines[li])),
                         "S_on_line": sorted(S & set(B5.lines[li]))})
        return sorted(rows, key=lambda r: r["line_id"])

    px = pencil(X)
    py = pencil(Y)
    out["pencil_x"] = px
    out["pencil_y"] = py
    out["pencil_x_sizes"] = {r["line_id"]: r["size_S"] for r in px}
    out["pencil_y_sizes"] = {r["line_id"]: r["size_S"] for r in py}
    out["x_line_sizes_multiset"] = sorted(r["size_S"] for r in px)
    out["y_line_sizes_multiset"] = sorted(r["size_S"] for r in py)
    assert sorted(r["size_S"] for r in px) == [2, 2, 2, 2, 2, 4]
    assert sorted(r["size_S"] for r in py) == [3, 3, 3, 3, 3, 4]
    assert 4 + 5 * 2 + 5 * 3 == 29
    # every point of S lies on a line through x or through y
    cover = set()
    for r in px:
        cover |= set(r["points"])
    for r in py:
        cover |= set(r["points"])
    out["S_subset_of_perp_x_union_perp_y"] = S <= cover
    out["S_misses_perp_union"] = sorted(S - cover)

    # --- compare with the projected structure: vertices reachable only via pencils ---
    Px, Py = B5.plane_pts(X), B5.plane_pts(Y)
    out["perp_x_size"] = len(Px)
    out["perp_y_size"] = len(Py)
    out["perp_x_cap_perp_y"] = sorted(Px & Py) == sorted(L)

    # --- identify the components: lines of the plane P_x through y (not L) ---
    # U_t = (projective line of P_x through y) \ {y},  W_t = (line of P_y through x) \ {x}
    U, W = Px - L, Py - L
    components = []
    seen = set()
    for u in sorted(U):
        if u in seen:
            continue
        # line through y and u inside P_x ; its U-part is a component candidate
        cand = B5.proj_line(Y, u) - {Y}
        assert cand <= U, (u, cand - U)
        # neighbours of any point of cand inside W
        nb = set()
        for c in cand:
            nb |= (B5.nbr[c] & W)
        comp = cand | nb
        seen |= cand
        components.append({"U": sorted(cand), "W": sorted(nb)})
    out["n_components"] = len(components)
    out["component_sizes"] = sorted({(len(c["U"]), len(c["W"])) for c in components})
    # each component is K_{q,q} (complete bipartite) and W-part is a plane line thru x
    okcomp = True
    for c in components:
        assert B5.is_proj_line(set(c["W"]) | {X})
        for a in c["U"]:
            if (B5.nbr[a] & W) != set(c["W"]):
                okcomp = False
    out["components_are_complete_bipartite"] = okcomp
    out["W_part_is_plane_line_through_x"] = True

    # --- which side does W29 pick per component? ---
    picks = []
    for c in components:
        ufull = set(c["U"]) <= S
        wfull = set(c["W"]) <= S
        picks.append({"U": c["U"], "W": c["W"], "U_all_in_S": ufull,
                      "W_all_in_S": wfull,
                      "U_count": len(S & set(c["U"])), "W_count": len(S & set(c["W"]))})
    out["component_picks"] = picks
    out["every_component_fully_one_side"] = all(
        (p["U_all_in_S"] != p["W_all_in_S"]) for p in picks)
    T = [i for i, p in enumerate(picks) if p["U_all_in_S"]]
    out["T_indices_where_U_taken"] = T
    out["reconstruction_size"] = (len(L) - 2) + sum(
        len(p["U"]) if p["U_all_in_S"] else len(p["W"]) for p in picks)
    rebuilt = set(L) - {X, Y}
    for p in picks:
        rebuilt |= set(p["U"]) if p["U_all_in_S"] else set(p["W"])
    out["reconstruction_equals_W29"] = rebuilt == S
    out["reconstruction_diff"] = sorted(rebuilt ^ S)

    # --- histogram / sanity ---
    out["hist_W29"] = B5.hist(S)
    out["blocks"] = B5.blocks(S)
    assert out["blocks"] and out["hist_W29"] == {1: 145, 2: 5, 3: 5, 4: 1}

    # --- print the grouped sets (task 1 deliverable) ---
    print("=" * 78)
    print("TASK 1  -- verified double-pencil structure of the 29-set")
    print("=" * 78)
    print(f"board.txt matches independent rebuild of W(3,5): {np_} points, {nl_} lines")
    print(f"x = {X}, y = {Y}: collinear (B=0), line xy = line {LID} = {sorted(L)}")
    print(f"x in W29: {X in S}   y in W29: {Y in S}   29 = 4 + 5*2 + 5*3")
    print(f"\nxy (line {LID}) carries {len(S & L)} points of W29: {sorted(S & L)}")
    print("  coords:", B5.coords(sorted(S & L)))
    print("\nlines through x, other than xy (5 of them):")
    for r in px:
        if r["line_id"] == LID:
            continue
        print(f"  line {r['line_id']:3d}  size {r['size_S']}  "
              f"pts {r['S_on_line']}  coords {B5.coords(r['S_on_line'])}")
    print("\nlines through y, other than xy (5 of them):")
    for r in py:
        if r["line_id"] == LID:
            continue
        print(f"  line {r['line_id']:3d}  size {r['size_S']}  "
              f"pts {r['S_on_line']}  coords {B5.coords(r['S_on_line'])}")
    print(f"\nS is contained in perp(x) u perp(y): {out['S_subset_of_perp_x_union_perp_y']}")
    print(f"perp(x) cap perp(y) = line xy: {out['perp_x_cap_perp_y']}")
    print(f"\nbipartite components (K_{{5,5}} blocks between P_x\\L and P_y\\L): "
          f"{out['n_components']}, sizes {out['component_sizes']}")
    print("W29 takes one whole side of every component:",
          out["every_component_fully_one_side"])
    print("U_t side taken for components", T, "; reconstruction == W29:",
          out["reconstruction_equals_W29"])
    print("line histogram:", out["hist_W29"], " blocks:", out["blocks"])
    with open("task1_verify.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("\nwrote task1_verify.json")


if __name__ == "__main__":
    main()
