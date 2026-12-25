#!/usr/bin/env python3
"""Independent cross-check: published output/census.txt vs cand11.

The census rows were produced by census_rows.py's own raw order-preserving
recursion (a third implementation, independent of the verifier's
H_ordered/H_canonical engines). This script re-derives every census value
from the T/P support sets and compares against the closed form cand11
over the full census box z=0..79, x=11..70, R=0..x+z+12, plus the tail
label (x+11)%2. Published as part 2 so the census-vs-closed-form
comparison is re-runnable, not ad hoc.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from verify_y11_universal import cand11


def main():
    census = Path(__file__).with_name("output") / "census.txt"
    n = bad = rows = 0
    first = None
    for line in census.read_text(encoding="utf-8").splitlines():
        if not line:
            continue
        parts = dict(p.split("=", 1) for p in line.split() if "=" in p)
        z = int(parts["z"])
        x = int(parts["x"])
        tail = int(parts["tail"])
        tset = set(int(v) for v in parts["T"].strip("{}").split(",") if v)
        pset = set(int(v) for v in parts["P"].strip("{}").split(",") if v)
        rows += 1
        if tail != (x + 11) % 2:
            bad += 1
            first = first or ("tail", z, x, tail)
        for R in range(0, x + z + 13):
            n += 1
            v = 2 if R in tset else (1 if R in pset else 0)
            c = cand11(z, x, R)
            if v != c:
                bad += 1
                if first is None:
                    first = (z, x, R, v, c)
    print(f"rows={rows} points={n} bad={bad} first={first}")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
