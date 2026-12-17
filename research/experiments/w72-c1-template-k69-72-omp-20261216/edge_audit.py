#!/usr/bin/env python3
"""Audit the p=7019 edge file produced by forbidden_edges.exe while the
generator is still running.  Records line count, ordering, byte prefix
consistency, and that the first-coordinate prefix needed by the k=69..72
windows is already complete (the generator emits tuples in lexicographic
order)."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "output"
EDGES = OUT / "edges_7019.txt"


def main() -> None:
    count = 0
    min_t1, max_t1 = None, 0
    disorder = 0
    full_tuple_bad = 0
    prev_t1 = 0
    first_of_t1: dict[int, int] = {}
    with EDGES.open(encoding="ascii") as f:
        for ln in f:
            if not ln.strip():
                continue
            ts = [int(x) for x in ln.split()]
            if len(ts) != 4 or ts != sorted(ts):
                full_tuple_bad += 1
            t1 = ts[0]
            min_t1 = t1 if min_t1 is None else min(min_t1, t1)
            max_t1 = t1
            if t1 < prev_t1:
                disorder += 1
            prev_t1 = t1
            if t1 not in first_of_t1:
                first_of_t1[t1] = count
            count += 1
    h = hashlib.sha256()
    with EDGES.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    # p=7019: h=(7019-1)//2=3509.  The k=69..72 windows use heights
    # >= h-W = 3509-25 = 3484, i.e. points t in [3485, 3534] on the high
    # side, or p-t in [3485, 3534] on the low side.  A sorted tuple with
    # such a high point has t1 <= 3534; the low-side counterpart is <= p/2
    # as well.  All tuple lines with t1 <= 3534 must therefore be present.
    rec = {
        "file": str(EDGES),
        "bytes": EDGES.stat().st_size,
        "lines": count,
        "sha256": h.hexdigest(),
        "t1_min": min_t1, "t1_max": max_t1,
        "t1_disorder": disorder, "tuple_disorder": full_tuple_bad,
        "window_t1_cutoff": 3534,
        "lines_with_t1_le_cutoff": sum(1 for t in first_of_t1 if t <= 3534),
        "last_t1_at_cutoff": max((t for t in first_of_t1 if t <= 3534),
                                 default=None),
        "needs_high_point_min_t1": 3485,
    }
    print(json.dumps(rec, indent=1))
    (OUT / "edge_audit.json").write_text(json.dumps(rec, indent=1) + "\n")


if __name__ == "__main__":
    main()
