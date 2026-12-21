"""Build W(3,q) from coordinates, verify against w37_board.txt, find spreads.

Self-contained.  No imports from sibling experiments; the only external object is
the reference board file `../../tau-q7-and-w35-census-20261202/w37_board.txt`
which is used exclusively as a *cross-check*.

Usage:
  python geom_spread.py geom  q=3,5,7
  python geom_spread.py spread q [count]
"""
import itertools
import json
import random
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOARD = HERE.parent.parent / "tau-q7-and-w35-census-20261202" / "w37_board.txt"


# ---------------------------------------------------------------- geometry
def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


def bform(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def build(q):
    t0 = time.time()
    pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)
    lines = set()
    for i in range(n):
        pi = pts[i]
        for j in range(i + 1, n):
            if bform(pi, pts[j], q) != 0:
                continue
            span = set()
            for a in range(q):
                for b in range(q):
                    if (a, b) == (0, 0):
                        continue
                    w = tuple((a * pi[k] + b * pts[j][k]) % q for k in range(4))
                    span.add(idx[canon(w, q)])
            if len(span) == q + 1:
                lines.add(tuple(sorted(span)))
    lines = sorted(lines)
    # per point: lines through it
    thru = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            thru[p].append(li)
    return {
        "q": q,
        "n": n,
        "points": [list(p) for p in pts],
        "lines": [list(L) for L in lines],
        "thru": thru,
        "build_sec": round(time.time() - t0, 2),
    }


def verify_board(g):
    """Cross-check the rebuilt q=7 geometry against the reference board file."""
    rows = BOARD.read_text().strip().splitlines()
    hdr = rows[0].split()
    ref = [tuple(int(t) for t in r.split()) for r in rows[1:]]
    mine = [tuple(L) for L in g["lines"]]
    return {
        "ref_header": hdr,
        "ref_lines": len(ref),
        "mine_lines": len(mine),
        "identical_in_order": ref == mine,
        "identical_as_set": sorted(ref) == sorted(mine),
        "same_num_points": int(hdr[0]) == g["n"],
    }


def checks(g):
    q, n, lines = g["q"], g["n"], g["lines"]
    per_line = sorted({len(L) for L in lines})
    per_pt = sorted({len(t) for t in g["thru"]})
    # collinearity graph degree
    nb = [set() for _ in range(n)]
    for L in lines:
        for a in L:
            for b in L:
                if a != b:
                    nb[a].add(b)
    deg = sorted({len(s) for s in nb})
    return {
        "q": q, "points": n, "lines": len(lines),
        "points_per_line": per_line, "lines_per_point": per_pt,
        "collinear_degree": deg,
        "expected": {"v": q ** 3 + q ** 2 + q + 1, "lines": q ** 3 + q ** 2 + q + 1,
                     "srg": (q ** 3 + q ** 2 + q + 1, q * (q + 1), q - 1, q + 1)},
    }


# ---------------------------------------------------------------- group action
def iso_points(g):
    """All isotropic points (needed for transvections t_a: x -> x + a B(x,u) u)."""
    q = g["q"]
    return [p for p in g["points"] if bform(p, p, q) == 0]


def transvection_perm(g, u, a):
    """Permutation of point indices induced by x -> x + a*B(x,u)*u (an isometry)."""
    q = g["q"]
    pts = g["points"]
    idx = {tuple(p): i for i, p in enumerate(pts)}
    perm = []
    for p in pts:
        c = bform(p, u, q)
        w = tuple((p[k] + a * c * u[k]) % q for k in range(4))
        perm.append(idx[canon(w, q)])
    assert sorted(perm) == list(range(g["n"]))
    return perm


def apply_perm_to_lines(g, perm):
    """Map each line to a line index. Returns list of line indices, or None if broken."""
    q = g["q"]
    lset = {tuple(L): i for i, L in enumerate(g["lines"])}
    out = []
    for L in g["lines"]:
        img = tuple(sorted(perm[p] for p in L))
        if img not in lset:
            return None
        out.append(lset[img])
    return out


# ---------------------------------------------------------------- spread search
def find_spread(g, rng, tries=4000):
    """Backtracking exact cover: 400 lines -> partition of the points into lines."""
    n = g["n"]
    lines = g["lines"]
    thru = g["thru"]
    nl = len(lines)
    target = n // (g["q"] + 1)          # number of lines in a spread

    def rec(covered, chosen, avail, budget):
        if len(chosen) == target:
            return list(chosen) if all(covered) else None
        if budget[0] <= 0:
            return None
        budget[0] -= 1
        # uncovered point with fewest available lines
        best, bestc = -1, None
        for p in range(n):
            if covered[p]:
                continue
            cand = [li for li in thru[p] if avail[li]]
            if not cand:
                return None
            if bestc is None or len(cand) < len(bestc):
                best, bestc = p, cand
                if len(cand) == 1:
                    break
        rng.shuffle(bestc)
        for li in bestc:
            L = lines[li]
            if any(covered[p] for p in L):
                continue
            for p in L:
                covered[p] = True
            avail[li] = False
            chosen.append(li)
            r = rec(covered, chosen, avail, budget)
            if r is not None:
                return r
            chosen.pop()
            avail[li] = True
            for p in L:
                covered[p] = False
        return None

    for _ in range(tries):
        r = rec([False] * n, [], [True] * nl, [200000])
        if r is not None:
            return sorted(r)
    return None


def spread_is_valid(g, sp):
    q = g["q"]
    seen = set()
    for li in sp:
        L = set(g["lines"][li])
        if seen & L:
            return False
        seen |= L
    return len(seen) == g["n"]


def make_spreads(g, count, seed=12345):
    """One spread by exact cover, then distinct images under random transvections."""
    rng = random.Random(seed)
    base = find_spread(g, rng)
    if base is None:
        raise SystemExit("no spread found")
    assert spread_is_valid(g, base)
    q = g["q"]
    iso = iso_points(g)
    spreads = [tuple(base)]
    seen = {tuple(base)}
    guard = 0
    while len(spreads) < count and guard < 20000:
        guard += 1
        u = rng.choice(iso)
        a = rng.randrange(1, q)
        perm = transvection_perm(g, u, a)
        img = apply_perm_to_lines(g, perm)
        if img is None:
            continue
        # base spread carried along by the collineation
        sp = tuple(sorted(img[li] for li in base))
        if sp in seen:
            continue
        if not spread_is_valid(g, sp):
            raise SystemExit("collineation did not preserve spreadness")
        seen.add(sp)
        spreads.append(sp)
    if len(spreads) < count:
        # top up with fresh exact-cover spreads
        for s in range(seed, seed + 10000):
            if len(spreads) >= count:
                break
            r2 = random.Random(s)
            sp = find_spread(g, r2)
            if sp is None:
                continue
            t = tuple(sp)
            if t in seen:
                continue
            seen.add(t)
            spreads.append(t)
    return spreads


# ---------------------------------------------------------------- main
def cmd_geom():
    out = {}
    for q in (3, 5, 7):
        g = build(q)
        c = checks(g)
        out[q] = c
        print(json.dumps(c), flush=True)
        if q == 7:
            vb = verify_board(g)
            print("board cross-check:", json.dumps(vb), flush=True)
            out["board"] = vb
        (HERE / f"geom_q{q}.json").write_text(json.dumps(
            {"q": q, "n": g["n"], "points": g["points"], "lines": g["lines"]},
            separators=(",", ":")))
    (HERE / "geom_checks.json").write_text(json.dumps(out, indent=1))


def cmd_spread():
    q = int(sys.argv[2])
    count = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    g = build(q)
    t0 = time.time()
    spreads = make_spreads(g, count)
    ok = all(spread_is_valid(g, sp) for sp in spreads)
    print(f"q={q}: {len(spreads)} spreads, all valid={ok}, {time.time()-t0:.1f}s")
    (HERE / f"spreads_q{q}.json").write_text(json.dumps(
        {"q": q, "count": len(spreads), "spreads": [list(s) for s in spreads]}))


if __name__ == "__main__":
    if sys.argv[1] == "geom":
        cmd_geom()
    elif sys.argv[1] == "spread":
        cmd_spread()
