"""Task 5: direct verification of the individual steps of the proof, for q = 2,3,5,7.

Step 1 (forced points on L):  for z in L\\{x,y} and every GQ line M through z with
   M != L:  M cap (P_x u P_y) = {z}   =>  z in S.
Step 2 (edge lines):  for a in P_x\\L, b in P_y\\L with B(a,b)=0:  line ab meets
   P_x u P_y exactly in {a,b}        =>  a in S or b in S.
Step 3 (pencils): for the GQ line A through x, A != L:  A cap P_y = {x}, and
   A meets U_t in exactly one point, W_t not at all.
Step 4 (closure): the q x-lines and q y-lines force 1 <= |T| <= q-1.
"""
from __future__ import annotations

import json

from gq import Board
from task2_general import components, dp_set


def main():
    out = {}
    for q in (2, 3, 5, 7):
        B = Board(q)
        x, y = B.idx[(1, 0, 0, 0)], B.idx[(0, 0, 1, 0)]
        L = B.proj_line(x, y)
        Px, Py = B.plane_pts(x), B.plane_pts(y)
        U, W = Px - L, Py - L
        Lp, comps = components(B, x, y)
        assert Px & Py == L

        # Step 1
        s1 = True
        for z in sorted(L - {x, y}):
            for li in B.through[z]:
                M = set(B.lines[li])
                if M == L:
                    continue
                if M & (Px | Py) != {z}:
                    s1 = False
        # Step 2
        s2 = True
        edges = 0
        for a in U:
            for b in (B.nbr[a] & W):
                edges += 1
                if {a, b} != (set(B.proj_line(a, b)) & (Px | Py)):
                    s2 = False
        # Step 3
        s3 = True
        for li in B.through[x]:
            A = set(B.lines[li])
            if A == L:
                continue
            if A & Py != {x}:
                s3 = False
            for (Ut, Wt) in comps:
                if len(A & Ut) != 1 or (A & Wt):
                    s3 = False
        for li in B.through[y]:
            Bm = set(B.lines[li])
            if Bm == L:
                continue
            if Bm & Px != {y}:
                s3 = False
            for (Ut, Wt) in comps:
                if len(Bm & Wt) != 1 or (Bm & Ut):
                    s3 = False
        # Step 4
        fails = []
        for TT in (frozenset(), frozenset(range(q))):
            S = dp_set(B, x, y, set(TT))
            if B.blocks(S):
                fails.append(sorted(TT))
        out[f"q{q}"] = {
            "step1_L_points_forced": s1,
            "step2_edge_lines_meet_perp_union_in_a_b": s2,
            "step2_n_edges": edges,
            "step3_pencil_incidence": s3,
            "step4_extreme_T_that_would_still_block": fails,
            "|U|": len(U), "|W|": len(W), "components": len(comps),
        }
        assert s1 and s2 and s3 and edges == q * q * q and not fails
    with open("task5_geometry_checks.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))
    print("\nwrote task5_geometry_checks.json")


if __name__ == "__main__":
    main()
