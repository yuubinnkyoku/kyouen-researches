#!/usr/bin/env python3
"""Independent verifier for any FOUND JSONL emitted by pback_general.exe.

Round25 copy of tracked round24 verify_found.py, extended to a=23. Verifies
arbitrary trade size a (20/21/22/23/24). Uses the independent common.verify plus explicit checks:
sizes a/a, distinct lines, disjoint sides, pairwise skew within each side,
equal point incidence, partial spread (loads 0/1, union 2a points), and the
round22 normalization P0=line0, N crosses line0 at points 0..7 with fixed
lines 1,13,19 at points 0,1,2 (and the emitted crossers list agreeing).
Run from repo root: python scratch/partial-a23-round25/verify_found.py PATH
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


def verify_obj(obj, lines, through, lsets, verbose=True):
    pts, _, through2, _ = common.get_geom()
    P, N = list(map(int, obj["P"])), list(map(int, obj["N"]))
    a = len(P)
    assert a in (20, 21, 22, 23, 24), a
    assert len(N) == a, (len(P), len(N))
    assert len(set(P)) == a and len(set(N)) == a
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
    assert set(incP) <= {0, 1} and sum(incP) == 8 * a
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
    cross_by_pt = [l for l, _ in sorted(cross, key=lambda t: t[1])]
    assert list(obj.get("crossers", cross_by_pt)) == cross_by_pt, (obj.get("crossers"), cross_by_pt)
    assert set(cross_by_pt[3:]) <= set(range(22, 57))
    v = common.verify(P, N, lines, through)
    expected_hist = {str(0): 400 - 8 * a, str(1): 8 * a}
    assert v["ok"] and v["partial_spread"] and v["disjoint"], v
    assert v["incidence_hist"] == expected_hist, (v["incidence_hist"], expected_hist)
    assert v["sizes"] == [a, a]
    out = {
        "ok": True, "a": a, "sizes": v["sizes"], "incidence_hist": v["incidence_hist"],
        "partial_spread": v["partial_spread"], "disjoint": v["disjoint"],
        "equal_incidence": v["equal_incidence"], "pairwise_skew_both": True,
        "crossers": cross_by_pt, "crossing": cross, "P": P, "N": N,
        "idx": obj.get("idx"), "hex_P": hexmask(P), "hex_N": hexmask(N),
    }
    if verbose:
        print("VERIFIED " + json.dumps(out))
    return out


def main(paths):
    pts, lines, through, _ = common.get_geom()
    lsets = [set(L) for L in lines]
    total = 0
    for path in paths:
        p = Path(path)
        if not p.exists():
            print(f"no FOUND certificate file at {path}: nothing to verify")
            continue
        for raw in p.read_text().splitlines():
            raw = raw.strip()
            if raw:
                verify_obj(json.loads(raw), lines, through, lsets)
                total += 1
    print(f"checked {total} FOUND certificate(s)")
    return total


if __name__ == "__main__":
    args = sys.argv[1:] or [str(HERE / "control24_progress.tsv.FOUND.json")]
    main(args)
