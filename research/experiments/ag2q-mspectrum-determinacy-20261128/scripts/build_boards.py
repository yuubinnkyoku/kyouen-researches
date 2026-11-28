#!/usr/bin/env python3
"""Build AG(2,q) boards for q in {5,7,9,11} with design sanity checks.

GF(q) for prime q is Z/qZ; GF(9) = GF(3)[i]/(i^2+1), element e = 3*a + b
represents a + b*i.  Points are (X,Y) in GF(q)^2 with index X*q + Y.
Output: out/ag2q{q}.board.txt (audit) and design stats on stdout.
"""
import sys, os, json

def gf_new(q):
    if q in (3, 5, 7, 11):
        add = lambda a, b: (a + b) % q
        mul = lambda a, b: (a * b) % q
    elif q == 9:
        def add(a, b):
            a1, b1 = a // 3, a % 3
            a2, b2 = b // 3, b % 3
            return ((a1 + a2) % 3) * 3 + (b1 + b2) % 3
        def mul(a, b):
            a1, b1 = a // 3, a % 3
            a2, b2 = b // 3, b % 3
            # i^2 = -1 = 2 (mod 3)
            return ((a1 * a2 + 2 * b1 * b2) % 3) * 3 + (a1 * b2 + a2 * b1) % 3
    else:
        raise ValueError(q)
    return add, mul

def board_lines(q):
    """Return (points, lines). points[i] = (X, Y); lines = list of point-index lists."""
    add, mul = gf_new(q)
    n = q * q
    pts = [(x, y) for x in range(q) for y in range(q)]
    lines = set()
    # enumerate all lines as (base point, canonical direction)
    # direction up to scalar: fix first nonzero coord == 1
    dirs = []
    for dx in range(q):
        for dy in range(q):
            if dx == 0 and dy == 0:
                continue
            # canonical direction: first nonzero == 1
            if dx != 0:
                if dx != 1:
                    continue
            else:
                if dy != 1:
                    continue
            dirs.append((dx, dy))
    for (bx, by) in pts:
        for (dx, dy) in dirs:
            ln = []
            x, y = bx, by
            for t in range(q):
                ln.append(add(mul(t, dx), bx) * q + add(mul(t, dy), by))
            lines.add(tuple(sorted(ln)))
    return pts, [list(l) for l in sorted(lines)]

def design_check(q, pts, lines):
    n = q * q
    assert len(pts) == n
    assert len(lines) == q * (q + 1), (q, len(lines))
    for ln in lines:
        assert len(ln) == q and len(set(ln)) == q
    # every pair of points on exactly one line
    on = {}
    for li, ln in enumerate(lines):
        for a in range(len(ln)):
            for b in range(a + 1, len(ln)):
                key = (ln[a], ln[b])
                assert key not in on, ("pair on two lines", key)
                on[key] = li
    assert len(on) == n * (n - 1) // 2
    return {"q": q, "points": n, "lines": len(lines),
            "pairs_covered": len(on), "points_per_line": q}

def main():
    outdir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
    os.makedirs(outdir, exist_ok=True)
    stats = {}
    for q in [5, 7, 9, 11]:
        pts, lines = board_lines(q)
        stats[q] = design_check(q, pts, lines)
        path = os.path.join(outdir, f"ag2q{q}.board.txt")
        with open(path, "w") as f:
            f.write(f"# AG(2,{q}) board, points indexed X*{q}+Y\n")
            f.write("points: " + " ".join(f"{x*q+y}=({x},{y})" for x, y in pts) + "\n")
            f.write("lines:\n")
            for ln in lines:
                f.write(" ".join(str(p) for p in ln) + "\n")
        print(f"q={q}: design OK, wrote {path}")
    with open(os.path.join(outdir, "boards_design.json"), "w") as f:
        json.dump(stats, f, indent=1)

if __name__ == "__main__":
    main()
