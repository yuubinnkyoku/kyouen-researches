#!/usr/bin/env python3
"""Write forced-variable cube systems for B_pseudo m2, partitioning all 0/1
assignments by the first three orbit variables x0,x1,x2."""
from __future__ import annotations
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
BASE = HERE / "systems" / "B_pseudo_lines_m2.txt"
OUT = HERE / "systems" / "cubes"
OUT.mkdir(parents=True, exist_ok=True)


def main():
    lines = BASE.read_text().splitlines()
    header, constraints = [], []
    for ln in lines:
        if ln.startswith("c "):
            constraints.append(ln)
        else:
            header.append(ln)
    # nvars must precede forced lines for quotient_search.c
    assert any(ln.startswith("nvars ") for ln in header)
    vox = [0, 1, 2]
    for bits in product((0, 1), repeat=len(vox)):
        if sum(bits) > 2:
            # root equation0 requires exactly two of x0..x7 =1, so >2 is
            # immediately infeasible; skip as a separate run but record it
            continue
        tag = "".join(str(b) for b in bits)
        body = header + ["forced %d %d" % (v, b) for v, b in zip(vox, bits)] + constraints
        (OUT / ("B_cube_%s.txt" % tag)).write_text("\n".join(body) + "\n")
        print("wrote cube", tag, "forced", list(zip(vox, bits)))


if __name__ == "__main__":
    main()
