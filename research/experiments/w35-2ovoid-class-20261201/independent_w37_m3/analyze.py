"""Analyse the best configurations produced by search.exe.

Reads board.json + bestz_m*_*.bin, recomputes everything exactly from the
point/line incidence (no reuse of search internals), and reports:
  size, line histogram, penalty F, plane histogram (perp-plane intersections),
  and the structure of the bad lines.
"""
import glob
import json
import os
import struct
import sys
import itertools

HERE = os.path.dirname(os.path.abspath(__file__))
Q = 7


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def load():
    with open(os.path.join(HERE, "board.json")) as f:
        d = json.load(f)
    points = [tuple(p) for p in d["points"]]
    lines = [list(L) for L in d["lines"]]
    perp = []
    for p in points:
        perp.append([q for q in range(len(points)) if B(p, points[q]) == 0])
    return points, lines, perp


def read_bins():
    rows = []
    for fn in sorted(glob.glob(os.path.join(HERE, "bestz_m*_*.bin"))):
        with open(fn, "rb") as f:
            data = f.read()
        pos = 0
        while pos < len(data):
            seed, fval, step, size = struct.unpack_from("<iiqi", data, pos)
            pos += 20
            bits = list(data[pos:pos + 400])
            pos += 400
            rows.append((fn, seed, fval, step, size, bits))
    return rows


def stats(bits, lines, perp):
    n = len(bits)
    assert n == 400
    size = sum(bits)
    hist = {}
    bad = []
    for li, L in enumerate(lines):
        c = sum(bits[p] for p in L)
        hist[c] = hist.get(c, 0) + 1
        if c != 3:
            bad.append((li, c, L))
    F = sum((2 * (sum(bits[p] for p in L)) - 8 + 2) ** 2 for L in lines)
    # equivalent: 4*sum (c-3)^2
    F2 = 4 * sum((sum(bits[p] for p in L) - 3) ** 2 for L in lines)
    assert F == F2, (F, F2)
    phist = {}
    for pi, P in enumerate(perp):
        c = sum(bits[q] for q in P)
        phist[c] = phist.get(c, 0) + 1
    return size, hist, F, bad, phist


if __name__ == "__main__":
    points, lines, perp = load()
    rows = read_bins()
    if not rows:
        print("no bestz files")
        sys.exit(0)
    print("configs:", len(rows), " files:", len({r[0] for r in rows}))
    evals = []
    for fn, seed, fval, step, size, bits in rows:
        s, hist, F, bad, phist = stats(bits, lines, perp)
        assert F == fval, (seed, F, fval)
        assert s == size, (seed, s, size)
        evals.append((seed, fval, s, step, hist, bad, phist, bits))
    print("penalty values:", sorted({e[1] for e in evals}))
    print("sizes:", sorted({e[2] for e in evals}))
    histos = {}
    for e in evals:
        key = tuple(sorted(e[4].items()))
        histos[key] = histos.get(key, 0) + 1
    print("line histograms:")
    for k, v in sorted(histos.items(), key=lambda kv: -kv[1]):
        print("  ", dict(k), "count", v)
    phs = {}
    for e in evals:
        key = tuple(sorted(e[6].items()))
        phs[key] = phs.get(key, 0) + 1
    print("plane histograms (perp-plane intersection sizes):")
    for k, v in sorted(phs.items(), key=lambda kv: -kv[1]):
        print("  ", dict(k), "count", v)
    # bad-line structure of a few representatives
    print()
    for e in evals[:5]:
        seed, fval, s, step, hist, bad, phist, bits = e
        print(f"seed {seed}: F={fval} |S|={s} badlines={len(bad)}")
        for li, c, L in bad:
            print(f"   line {li}: |L cap S|={c}")
        deg = [0] * 400
        for L in lines:
            for p in L:
                deg[p] += 1
        # induced degree of S points in collinearity graph
        neigh = [set() for _ in range(400)]
        for L in lines:
            for a, b in itertools.combinations(L, 2):
                neigh[a].add(b)
                neigh[b].add(a)
        dS = sorted({sum(bits[q] for q in neigh[p]) for p in range(400) if bits[p]})
        dO = sorted({sum(bits[q] for q in neigh[p]) for p in range(400) if not bits[p]})
        print("   induced deg of S-points:", dS, " of outside points into S:", dO)
