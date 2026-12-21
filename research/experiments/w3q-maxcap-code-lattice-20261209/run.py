"""Driver: write output/code.json with every round-61 invariant.

The payload is deterministic -- no timings, no paths, sorted keys -- so two runs
must produce byte-identical files.  Progress goes to stdout instead.
"""

import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import codelattice as CL  # noqa: E402


BOARDS = ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)", "W(3,4)")
OUT = os.path.join(HERE, "output")


def main():
    boards = {}
    for name in BOARDS:
        t0 = time.time()
        board = CL.board(name)
        rep, _ = CL.analyse(board)
        rep["srg"] = CL.L.check_strong_regularity(board)
        boards[name] = rep
        # The JSON always carries the key, possibly as None with a separate
        # lower bound; the console line must show the bound, not "None".
        dd = rep["dual_distance"]
        dd_text = dd if dd is not None else ">=%d" % rep["dual_distance_lower_bound"]
        kk = rep["min_even_cover"]
        kk_text = kk if kk is not None else ">=%d" % rep["min_even_cover_lower_bound"]
        print("%-9s v=%-4d alpha=%-3d |MAX|=%-5d rank_Q=%-3d dim_C=%-3d "
              "d_perp=%-5s kappa=%-5s  %.1fs"
              % (name, rep["points"], rep["alpha"], rep["maxcaps"],
                 rep["rank_Q"], rep["dim_C"], dd_text, kk_text,
                 time.time() - t0))

    payload = {
        "artifact": "maximum-cap code and incidence lattice",
        "board_order": list(BOARDS),
        "boards": boards,
        "conventions": {
            "C": "F_2-span of the incidence vectors of every maximum cap",
            "L": "Z-span of the same vectors",
            "d_perp": "minimum size of a point set meeting every maximum cap "
                      "in an even number of points (= minimum weight of C^perp)",
            "kappa": "minimum number of maximum caps covering every point an "
                     "even number of times (= minimum weight of ker(A mod 2))",
            "mult_p": "rank_Q - rank_Fp = number of Smith invariant factors "
                      "divisible by p",
        },
    }
    os.makedirs(OUT, exist_ok=True)
    text = json.dumps(payload, indent=1, sort_keys=True, ensure_ascii=True)
    with open(os.path.join(OUT, "code.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print("wrote", os.path.join("output", "code.json"), len(text), "bytes")


if __name__ == "__main__":
    main()
