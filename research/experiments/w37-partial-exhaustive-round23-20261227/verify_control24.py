#!/usr/bin/env python3
"""Verify the a=24 positive-control FOUND certificate independently."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common


def main():
    pts, lines, through, _ = common.get_geom()
    h = json.loads((HERE / "control24_progress.tsv.FOUND.json").read_text())
    P, N = h["P"], h["N"]
    assert len(P) == 24 and len(N) == 24 and len(set(P)) == 24 and len(set(N)) == 24
    assert not set(P) & set(N)
    v = common.verify(P, N, lines, through)
    assert v["ok"] and v["partial_spread"] and v["disjoint"]
    assert v["incidence_hist"] == {"0": 208, "1": 192}, v["incidence_hist"]
    assert 0 in P and 0 not in N
    cross = []
    for l in N:
        inter = set(lines[l]) & set(lines[0])
        if inter:
            assert len(inter) == 1
            cross.append((l, next(iter(inter))))
    cross.sort(key=lambda t: t[1])
    assert cross == [(1, 0), (13, 1), (19, 2), (25, 3), (31, 4), (36, 5), (43, 6), (51, 7)], cross
    out = {
        "ok": True, "sizes": v["sizes"], "incidence_hist": v["incidence_hist"],
        "partial_spread": v["partial_spread"], "disjoint": v["disjoint"],
        "crossing": cross, "P": P, "N": N,
    }
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
