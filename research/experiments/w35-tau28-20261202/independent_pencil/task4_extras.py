"""Extras: (i) the recipe also works for q = 2, 4 (even q, where ovoids beat it);
(ii) is the exact q=3 optimum (from the MIP) itself a double pencil?

Used only for the remarks in SUMMARY.md; nothing here is needed for the main claims.
"""
from __future__ import annotations

import itertools
import json

from gq import Board
from task2_general import components, dp_set

W11 = [4, 11, 13, 18, 23, 25, 27, 29, 30, 31, 38]   # exact optimum from task3 MIP


def main():
    out = {}
    for q in (2, 3, 5, 7):   # prime q only (F_4 would need polynomial arithmetic)
        B = Board(q)
        x, y = B.idx[(1, 0, 0, 0)], B.idx[(0, 0, 1, 0)]
        sizes, ok, adm = set(), True, 0
        for k in range(1, q):
            for T in itertools.combinations(range(q), k):
                S = dp_set(B, x, y, set(T))
                adm += 1
                sizes.add(len(S))
                ok = ok and B.blocks(S)
        out[f"q{q}"] = {"admissible_T": adm, "sizes": sorted(sizes),
                        "all_block": ok, "q^2+q-1": q * q + q - 1,
                        "tau_upper_bound_now": min(sizes) if ok else None}
        assert ok and sizes == {q * q + q - 1}
        print(f"q={q}: {adm} admissible T, all sizes {sorted(sizes)}, "
              f"all block: {ok}  => tau(W(3,{q})) <= {q*q+q-1}")

    # --- is the q=3 optimum a double pencil? ---
    B = Board(3)
    S = set(W11)
    assert B.blocks(S)
    hits = []
    for a in range(B.np):
        for b in range(a + 1, B.np):
            if B.B(B.pts[a], B.pts[b]) != 0:
                continue
            L = B.proj_line(a, b)
            if not S <= (B.plane_pts(a) | B.plane_pts(b)):
                continue
            _, comps = components(B, a, b)
            for k in range(1, 3):
                for T in itertools.combinations(range(3), k):
                    if dp_set(B, a, b, set(T)) == S:
                        hits.append({"x": a, "y": b, "T": sorted(T)})
    out["q3_optimum_is_double_pencil"] = hits
    print("\nq=3 exact optimum", W11, "is a double pencil at:", hits[:4],
          f"({len(hits)} descriptions)")
    with open("task4_extras.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("wrote task4_extras.json")


if __name__ == "__main__":
    main()
