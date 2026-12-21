"""Build the W(3,7) and W(3,5) boards from coordinates, cross-check W(3,7)
against the shared board file, and write both boards into this directory."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import board as B

HERE = Path(__file__).resolve().parent
SHARED = B.B37_BOARD


def main():
    out = {}
    pts7, lin7 = B.build_board(7)
    n7, lin_shared, pl7 = B.load_board(SHARED)
    same = (
        n7 == len(pts7)
        and len(lin_shared) == len(lin7)
        and {tuple(sorted(L)) for L in lin_shared} == {tuple(sorted(L)) for L in lin7}
    )
    out["w37"] = {
        "npoints": len(pts7),
        "nlines": len(lin7),
        "shared_board_npoints": n7,
        "shared_board_nlines": len(lin_shared),
        "identical_to_shared_board": bool(same),
        "sanity": B.sanity(len(pts7), lin7),
        "sanity_shared": B.sanity(n7, lin_shared),
    }
    B.save_board(HERE / "w37_board_local.txt", len(pts7), lin7)

    pts5, lin5 = B.build_board(5)
    B.save_board(HERE / "w35_board_local.txt", len(pts5), lin5)
    out["w35_calibration"] = {
        "npoints": len(pts5),
        "nlines": len(lin5),
        "sanity": B.sanity(len(pts5), lin5),
    }
    (HERE / "board_build.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
