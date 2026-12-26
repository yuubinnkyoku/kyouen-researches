#!/usr/bin/env python3
"""Extract best masks from tracked round18 raw TSVs and independently audit them.

Read-only on tracked inputs; writes only seeds_all.tsv / seeds_low.tsv here.
"""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R18 = ROOT / "research/experiments/w37-y0-local-round18-20261226"
FRAME = ROOT / "research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt"


def main():
    raw = FRAME.read_text().splitlines()
    lines = [tuple(map(int, raw[401 + i].split())) for i in range(400)]
    y0 = set(map(int, raw[801].split()))
    assert len(y0) == 100
    y0load = [0] * 400
    for li in y0:
        for p in lines[li]:
            y0load[p] += 1
    assert set(y0load) == {2}
    rows = []
    for path in sorted(R18.glob("*.tsv")):
        if path.name.startswith("pilot_descent"):
            continue  # only local minima, keep separately below
        for ln in path.read_text().splitlines():
            if not ln.startswith("TASK\t"):
                continue
            f = ln.split("\t")
            mode = f[1]
            task = int(f[2])
            if mode == "tabu":
                steps, ms, bestE, hexmask = int(f[4]), float(f[5]), int(f[6]), f[11]
            elif mode == "sa":
                steps, ms, bestE, hexmask = int(f[4]), float(f[5]), int(f[6]), f[11]
            else:
                raise ValueError(mode)
            rows.append((path.name, mode, task, steps, ms, bestE, hexmask))
    # Also keep all low-energy descent minima only for clustering if useful.
    out = HERE / "seeds_all.tsv"
    with open(out, "w") as fo:
        fo.write("source\tmode\ttask\tsteps\tms\tbestE\thex\tverifiedE\tlowPts\thighPts\n")
        cnt = Counter()
        for source, mode, task, steps, ms, bestE, hexmask in rows:
            assert len(hexmask) == 100, (source, task, len(hexmask))
            v = int(hexmask, 16)
            assert v < (1 << 400)
            chosen = [i for i in range(400) if (v >> i) & 1]
            n_y0 = sum(1 for i in chosen if i in y0)
            assert n_y0 == 0, (source, task, n_y0)
            assert len(chosen) == 100, (source, task, len(chosen))
            ld = [0] * 400
            for li in chosen:
                for p in lines[li]:
                    ld[p] += 1
            E = sum((x - 2) ** 2 for x in ld)
            assert E == bestE, (source, task, E, bestE)
            low = [p for p in range(400) if ld[p] == 1]
            high = [p for p in range(400) if ld[p] == 3]
            hist = Counter(ld)
            cnt[bestE] += 1
            fo.write(f"{source}\t{mode}\t{task}\t{steps}\t{ms}\t{bestE}\t{hexmask}\t{E}\t"
                     f"{','.join(map(str,low))}\t{','.join(map(str,high))}\n")
        print("validated rows:", len(rows))
        print("bestE histogram:", dict(sorted(cnt.items())))
        print("E16 rows:", cnt[16], "E24 rows:", cnt[24], "E26:", cnt[26])
        # write low seeds (E<=26) compact file for the C engine
        with open(HERE / "seeds_low.tsv", "w") as fl:
            for source, mode, task, steps, ms, bestE, hexmask in rows:
                if bestE <= 26:
                    fl.write(f"{bestE}\t{hexmask}\t{source}:{task}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
