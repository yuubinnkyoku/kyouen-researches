#!/usr/bin/env python3
"""Independent verifier for any FOUND certificate emitted by pback.exe.

Reads the FOUND JSONL (one JSON object per line) and verifies with common.verify
plus explicit pairwise-skew / normalization / union checks. Run from repo root.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common


def hexmask(ls):
    v = 0
    for l in ls:
        v |= 1 << l
    return f"{v:0100x}"


def main(path):
    pts, lines, through, _ = common.get_geom()
    lsets = [set(L) for L in lines]
    if not Path(path).exists():
        print(f"no FOUND certificate file at {path}: nothing to verify")
        return 0
    found = 0
    for raw in Path(path).read_text().splitlines():
        raw = raw.strip()
        if not raw:
            continue
        obj = json.loads(raw)
        P, N = list(map(int, obj["P"])), list(map(int, obj["N"]))
        a = len(P)
        assert a == 20 and len(set(P)) == 20 and len(set(N)) == 20
        assert not (set(P) & set(N)), "sides not disjoint"
        assert all(0 <= l < 400 for l in P + N)
        # pairwise skew within each side
        for side, name in ((P, "P"), (N, "N")):
            for i in range(len(side)):
                for j in range(i + 1, len(side)):
                    assert not (lsets[side[i]] & lsets[side[j]]), f"{name} lines meet: {side[i]} {side[j]}"
        incP = [0] * 400
        incN = [0] * 400
        for l in P:
            for p in lines[l]:
                incP[p] += 1
        for l in N:
            for p in lines[l]:
                incN[p] += 1
        assert incP == incN
        assert set(incP) <= {0, 1} and sum(incP) == 160
        # normalization: P contains line0; N crosses line0 at pts 0..7 with 1,13,19 at 0,1,2
        assert 0 in P and 0 not in N
        cross = []
        for l in N:
            inter = lsets[l] & lsets[0]
            if inter:
                assert len(inter) == 1
                cross.append((l, next(iter(inter))))
        assert (1, 0) in cross and (13, 1) in cross and (19, 2) in cross, cross
        assert sorted(p for _, p in cross) == list(range(8)), cross
        assert all(l != 0 and not (lsets[l] & lsets[0]) for l in P if l != 0)
        v = common.verify(P, N, lines, through)
        assert v["ok"] and v["partial_spread"] and v["incidence_hist"] == {"0": 240, "1": 160}
        found += 1
        print("VERIFIED", json.dumps({
            "idx": obj.get("idx"), "crossers": obj["crossers"], "sizes": [len(P), len(N)],
            "disjoint": True, "pairwise_skew_both": True, "equal_incidence": True,
            "incidence_hist": v["incidence_hist"], "crossing": cross,
            "hex_P": hexmask(P), "hex_N": hexmask(N),
            "P": P, "N": N,
        }))
    print(f"checked {found} FOUND certificate(s)")
    return found


if __name__ == "__main__":
    p = sys.argv[1] if len(sys.argv) > 1 else str(HERE / "progress_resume.tsv.FOUND.json")
    main(p)
