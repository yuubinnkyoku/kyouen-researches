#!/usr/bin/env python3
"""Independent verifier for m-ovoid witnesses of W(3,q).

It trusts nothing but the board file: it re-reads all lines from
`--board` (by default the shared reference board
research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt) and recomputes
the intersection histogram of the witness with every single line.

Usage
    python verify_witness.py --witness results/main_m3_sym2.json --m 3
    python verify_witness.py --witness results/main_m3_sym2.json --m 3 --board <path>

A witness JSON is any dict with a "solution_points" list (the format written by
cpsat_m3.py).  Exit code 0 iff the verification passes.
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_witness(path):
    data = json.load(open(path))
    if isinstance(data, list):
        return data
    if "solution_points" in data:
        return data["solution_points"]
    raise SystemExit(f"{path}: no 'solution_points' key")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--witness", required=True)
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--board", default=str(HERE.parent.parent / "tau-q7-and-w35-census-20261202"
                                          / "w37_board.txt"))
    args = ap.parse_args()

    pts = load_witness(args.witness)
    with open(args.board) as f:
        head = f.readline().split()
        npoints, nlines = int(head[0]), int(head[1])
        lines = [[int(x) for x in row.split()] for row in f if row.strip()]
    assert len(lines) == nlines, (len(lines), nlines)
    q = len(lines[0]) - 1

    S = set(pts)
    assert len(S) == len(pts), "witness has duplicate points"
    assert all(0 <= p < npoints for p in S), "point index out of range"
    hist = {}
    bad = []
    for li, L in enumerate(lines):
        c = len(S & set(L))
        hist[c] = hist.get(c, 0) + 1
        if c != args.m:
            bad.append((li, c))

    expected_size = args.m * (q * q + 1)
    ok = (not bad) and len(S) == expected_size
    print(f"board            : {args.board}")
    print(f"q                : {q}   points={npoints}  lines={nlines}")
    print(f"witness          : {args.witness}")
    print(f"|S|              : {len(S)}   (required m(q^2+1) = {expected_size})")
    print(f"line histogram   : {dict(sorted(hist.items()))}")
    print(f"lines with != {args.m} : {len(bad)}")
    if bad[:5]:
        print(f"  first offenders: {bad[:5]}")
    print("VERDICT          :", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
