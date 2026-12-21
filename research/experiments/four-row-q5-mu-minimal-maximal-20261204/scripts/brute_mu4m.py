# Brute-force enumeration of ALL maximal safe configurations on 4 x m (q=5),
# ground truth for small m to validate the JS bulk-framework enumerator.
# Independent system: fractions.Fraction, direct checks.
#
# Board: rows y=0..3, columns x=0..m-1. Forbidden: 5 points on one circle or one line.
# For 4xm with q=5: horizontal rows are the only lines that can carry 5 points
# (non-horizontal lines meet <=4 board points). Rows cap at min(4,m) stones.
# Maximality: every empty cell c=(x,y): row y full (cap stones) OR some circle
# through c already carries >= 4 stones (any circle with >= 4 board points;
# a blocking circle through c and 4 stones has >= 5 board points, so circles
# with exactly 4 board points can never block but are harmless to include).
#
# Usage: python3 brute_mu4m.py <m> <maxSum>
# Prints one line: RESULT {...}

import sys
import itertools as it
from fractions import Fraction

def main():
    m = int(sys.argv[1])
    maxSum = int(sys.argv[2])
    ROWS = 4
    cap = min(4, m)
    cells = [(x, y) for y in range(ROWS) for x in range(m)]
    idx = {c: i for i, c in enumerate(cells)}
    N = len(cells)

    # --- circles through >=4 lattice points (only those can block or violate) ---
    circles = {}
    for tri in it.combinations(range(N), 3):
        (x1, y1), (x2, y2), (x3, y3) = cells[tri[0]], cells[tri[1]], cells[tri[2]]
        if (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1) == 0:
            continue
        # solve B,C: B(x2-x1)+C(y2-y1) = -(r2-r1); B(x3-x1)+C(y3-y1) = -(r3-r1)
        r1 = x1 * x1 + y1 * y1
        r2 = x2 * x2 + y2 * y2
        r3 = x3 * x3 + y3 * y3
        a11, a12 = x2 - x1, y2 - y1
        a21, a22 = x3 - x1, y3 - y1
        b1 = Fraction(-(r2 - r1))
        b2 = Fraction(-(r3 - r1))
        det = Fraction(a11 * a22 - a12 * a21)
        B = (b1 * a22 - b2 * a12) / det
        C = (a11 * b2 - a21 * b1) / det
        D = -(Fraction(r1) + B * x1 + C * y1)
        pts = frozenset(i for i, (x, y) in enumerate(cells)
                        if Fraction(x * x + y * y) + B * x + C * y + D == 0)
        if len(pts) >= 4:
            key = (B, C, D)
            circles[key] = pts  # same circle from different triples -> same key
    circ4 = [c for c in circles.values() if len(c) >= 4]  # ANY circle with >=4 pts can block
    circ5 = [c for c in circles.values() if len(c) >= 5]

    # forbidden masks: horizontal 5-sets + all 5-subsets of >=5-point circles
    forb = []
    if m >= 5:
        for y in range(ROWS):
            for xs in it.combinations(range(m), 5):
                forb.append(sum(1 << idx[(x, y)] for x in xs))
    for c in circ5:
        for s in it.combinations(sorted(c), 5):
            forb.append(sum(1 << i for i in s))
    forb_masks = forb

    c4_bits = [sum(1 << i for i in c) for c in circ4]
    circle_of = {}
    for cb, c in zip(c4_bits, circ4):
        for i in c:
            circle_of.setdefault(i, []).append(cb)

    row_full = {}
    for y in range(ROWS):
        row_full[y] = sum(1 << idx[(x, y)] for x in range(m))

    def is_safe(mask):
        for f in forb_masks:
            if mask & f == f:
                return False
        return True

    def is_maximal(mask):
        for i in range(N):
            if mask >> i & 1:
                continue
            y = cells[i][1]
            if bin(mask & row_full[y]).count("1") == cap:
                continue
            ok = False
            for cb in circle_of.get(i, ()):
                if bin(mask & cb).count("1") >= 4:
                    ok = True
                    break
            if not ok:
                return False
        return True

    row_opts = []
    for y in range(ROWS):
        opts = []
        for k in range(0, cap + 1):
            for xs in it.combinations(range(m), k):
                bm = 0
                for x in xs:
                    bm |= 1 << idx[(x, y)]
                opts.append(bm)
        row_opts.append(opts)

    counts = {}
    witnesses = []
    total = 0
    for r0 in row_opts[0]:
        for r1 in row_opts[1]:
            for r2 in row_opts[2]:
                for r3 in row_opts[3]:
                    mask = r0 | r1 | r2 | r3
                    s = bin(mask).count("1")
                    if s == 0 or s > maxSum:
                        continue
                    total += 1
                    if not is_safe(mask):
                        continue
                    if is_maximal(mask):
                        counts[s] = counts.get(s, 0) + 1
                        if len(witnesses) < 100:
                            witnesses.append(
                                {"size": s,
                                 "stones": [cells[i] for i in range(N) if mask >> i & 1]})
    mu = min(counts.keys()) if counts else None
    out = {
        "m": m, "cap": cap, "maxSum": maxSum, "total_configs": total,
        "mu": mu, "counts": {str(k): v for k, v in sorted(counts.items())},
        "n_witnesses_total": sum(counts.values()),
        "witnesses_sample": witnesses,
    }
    print("RESULT " + repr(out))

if __name__ == "__main__":
    main()
