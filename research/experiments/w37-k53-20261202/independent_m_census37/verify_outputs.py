"""Independent verifier: reads ONLY the W(3,7) board file and the witness
files, recomputes every line intersection, and re-derives the invariant
vectors from scratch.  Nothing here trusts the search code.

Run:  uv run --locked python verify_outputs.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOARD = HERE.parents[0] / "independent_ladder37" / "w37_board.txt"


def load_board():
    vals = list(map(int, BOARD.read_text().split()))
    n, m = vals[0], vals[1]
    body = vals[2:]
    w = len(body) // m
    return n, [tuple(body[i * w:(i + 1) * w]) for i in range(m)]


def popcount(x):
    return bin(x).count("1")


def main():
    n, lines = load_board()
    assert n == 400 and len(lines) == 400
    assert all(len(L) == 8 for L in lines)
    assert len({tuple(sorted(L)) for L in lines}) == 400
    deg = [0] * n
    for L in lines:
        for p in L:
            deg[p] += 1
    assert set(deg) == {8}, set(deg)
    print("board: 400 points, 400 lines, 8 points per line, each point on 8 lines  OK")
    masks = [sum(1 << p for p in L) for L in lines]

    # rebuild the 2450 non-isotropic lines from the board + the form
    pts = sorted({_canon(v) for v in _vectors()})
    assert len(pts) == 400
    iso = {tuple(sorted(L)) for L in lines}
    # every board line must be totally isotropic for B, and the collinearity
    # relation of the board must be exactly B(x,y) == 0
    assert all(_b(pts[i], pts[j]) == 0 for L in lines for i in L for j in L)
    collpairs = {(min(a, b), max(a, b)) for L in lines for a in L for b in L if a < b}
    formpairs = {(i, j) for i in range(400) for j in range(i + 1, 400) if _b(pts[i], pts[j]) == 0}
    assert collpairs == formpairs, (len(collpairs), len(formpairs))
    print("board collinearity == B(x,y)=0 exactly (%d collinear pairs)  OK" % len(collpairs))

    noniso = []
    seen_lines = set()
    for i in range(400):
        for j in range(i + 1, 400):
            if _b(pts[i], pts[j]) == 0:
                continue
            span = set()
            for a in range(7):
                for b in range(7):
                    if a == 0 and b == 0:
                        continue
                    span.add(_canon(tuple((a * pts[i][k] + b * pts[j][k]) % 7 for k in range(4))))
            L = tuple(sorted(pts.index(x) for x in span))
            if L in iso or L in seen_lines:
                continue
            seen_lines.add(L)
            noniso.append(L)
    noniso.sort()
    assert len(noniso) == 2450, len(noniso)
    nmasks = [sum(1 << p for p in L) for L in noniso]
    print("non-isotropic lines: 2450  OK")

    ok = True
    summary = {}
    for m in (2, 4):
        path = HERE / ("witnesses_%dovoids.jsonl" % m)
        rows = [json.loads(l) for l in path.read_text().splitlines() if l.strip()]
        seen = set()
        for r in rows:
            S = r["points"]
            key = tuple(S)
            assert key not in seen, ("duplicate", r["id"])
            seen.add(key)
            assert len(S) == 50 * m, (r["id"], len(S))
            mask = sum(1 << p for p in S)
            hist = {}
            for M in masks:
                j = popcount(mask & M)
                hist[j] = hist.get(j, 0) + 1
            good = hist.get(m, 0) == 400 and len(hist) == 1
            nj = [0] * 9
            for M in nmasks:
                nj[popcount(mask & M)] += 1
            # independent K4
            K4 = 0
            for j in range(9):
                K4 += (j * (j - 1) * (j - 2) * (j - 3) // 24) * nj[j]
            r2 = {"id": r["id"], "m": m, "size": len(S), "hist": hist,
                  "is_m_ovoid": good, "nj": nj, "K4": K4}
            summary.setdefault(m, []).append(r2)
            if not good:
                ok = False
                print("FAIL", r["id"], hist)
        print("m=%d: %d witness sets verified as genuine %d-ovoids" % (m, len(rows), m))
    # cross-check against the recorded invariant table
    inv = json.loads((HERE / "invariants.json").read_text())
    rec = {r["id"]: r for r in inv["rows"]}
    bad = 0
    for m in (2, 4):
        for r2 in summary[m]:
            ref = rec[r2["id"]]
            if list(ref["nj"]) != r2["nj"] or ref["K4"] != r2["K4"]:
                bad += 1
                print("MISMATCH", r2["id"], ref["nj"], r2["nj"], ref["K4"], r2["K4"])
    print("invariant table cross-check: %d mismatches" % bad)
    (HERE / "verify_report.json").write_text(json.dumps(
        {"ok": ok and bad == 0,
         "n_verified": {str(m): len(summary[m]) for m in (2, 4)},
         "sets": {str(m): summary[m] for m in (2, 4)}}, indent=1))
    print("VERDICT:", "OK" if (ok and bad == 0) else "PROBLEM")
    return 0 if (ok and bad == 0) else 1


def _vectors():
    import itertools
    return [v for v in itertools.product(range(7), repeat=4) if any(v)]


def _canon(v):
    for x in v:
        if x % 7:
            f = pow(x, -1, 7)
            return tuple((f * y) % 7 for y in v)
    raise ValueError


def _b(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % 7


if __name__ == "__main__":
    sys.exit(main())
