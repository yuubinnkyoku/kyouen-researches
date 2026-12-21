#!/usr/bin/env python3
"""Independent re-computation of the maximum Grundy value for the small
boards that decide the "smallest board with Grundy k" questions.

Only the Python standard library is used.  Every board here has at most
15 points, so a full 2^n DP is cheap.

Two board families are built from scratch:

  * lattice(w, m, q):  points (x, y), 0 <= x < m, 0 <= y < w.
        A q-subset is FORBIDDEN iff it is collinear or concyclic.
        A position S is SAFE iff no forbidden q-subset is contained in S.
        (This is the repo's "q 点共円・共線禁止" fixed-width family,
         K0024 / research/experiments/fixed-width.)

  * linear_space(points, lines, s):  a position S is safe iff
        |S cap L| <= s for every block L.

Boards are listed with the value recorded elsewhere in the repo, so the
script can be used as an audit:  PASS means the independent value equals
the recorded one.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from fractions import Fraction

# --------------------------------------------------------------------------
# generic machinery
# --------------------------------------------------------------------------


def grundy_spectrum(n_points, forbidden_sets, report_every=0):
    """Full Grundy spectrum of the "add one point, avoid forbidden sets" game.

    forbidden_sets: iterable of frozensets/ints-encoded masks of size >= 2.
    Returns dict with n_safe, grundy distribution, max grundy, layer maxima.
    """
    n = n_points
    full = 1 << n
    forbidden = [0] * full          # forbidden[mask] = number of forbidden sets inside mask
    bad_masks = []
    for f in forbidden_sets:
        m = 0
        for p in f:
            m |= 1 << p
        bad_masks.append(m)

    # forbidden[mask] counted by DP over subsets (superset-free style)
    for m in bad_masks:
        forbidden[m] += 1
    for i in range(n):
        bit = 1 << i
        for mask in range(full):
            if mask & bit:
                forbidden[mask] += forbidden[mask ^ bit]

    safe = [forbidden[m] == 0 for m in range(full)]

    # process by decreasing popcount
    by_size = {}
    for mask in range(full):
        if safe[mask]:
            by_size.setdefault(bin(mask).count("1"), []).append(mask)

    g = [-1] * full
    dist = {}
    layer_max = {}
    max_size = 0
    for k in sorted(by_size, reverse=True):
        max_size = max(max_size, k)
        layer_max[k] = -1
        for mask in by_size[k]:
            seen = set()
            for i in range(n):
                bit = 1 << i
                if not (mask & bit) and safe[mask | bit]:
                    seen.add(g[mask | bit])
            v = 0
            while v in seen:
                v += 1
            g[mask] = v
            dist[v] = dist.get(v, 0) + 1
            if v > layer_max[k]:
                layer_max[k] = v
    return {
        "n_points": n,
        "n_forbidden_sets": len(bad_masks),
        "n_safe": sum(1 for s in safe if s),
        "max_safe_size": max_size,
        "grundy_dist": {str(k): dist[k] for k in sorted(dist)},
        "max_grundy": max(dist),
        "layer_max_grundy": {str(k): layer_max[k] for k in sorted(layer_max)},
        "root_grundy": g[0],
    }


def linear_space_blocks(lines, s):
    """Forbidden sets for the 'at most s points per line' game."""
    blocks = []
    for L in lines:
        if len(L) > s:
            blocks.extend(itertools.combinations(sorted(L), s + 1))
    return blocks


# --------------------------------------------------------------------------
# geometry helpers for the integer lattice
# --------------------------------------------------------------------------


def _cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def collinear(pts):
    pts = list(pts)
    if len(pts) <= 2:
        return True
    o = pts[0]
    for i in range(1, len(pts) - 1):
        if _cross(o, pts[i], pts[i + 1]) != 0:
            return False
    return True


def concyclic(pts):
    """Exact test: is there a (non-degenerate) circle through all points?"""
    pts = list(pts)
    if len(pts) <= 3:
        return True
    if collinear(pts):
        return False  # the only 'circle' is the line: handled by collinear()
    # find first three points that are not collinear
    a = pts[0]
    b = c = None
    for i in range(1, len(pts)):
        for j in range(i + 1, len(pts)):
            if _cross(a, pts[i], pts[j]) != 0:
                b, c = pts[i], pts[j]
                break
        if b is not None:
            break
    if b is None:
        return False
    # circumcentre of a, b, c (exact rational arithmetic)
    ax, ay = Fraction(a[0]), Fraction(a[1])
    bx, by = Fraction(b[0]), Fraction(b[1])
    cx, cy = Fraction(c[0]), Fraction(c[1])
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if d == 0:
        return False
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay)
          + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx)
          + (cx * cx + cy * cy) * (bx - ax)) / d
    r2 = (ax - ux) ** 2 + (ay - uy) ** 2
    for p in pts:
        if (Fraction(p[0]) - ux) ** 2 + (Fraction(p[1]) - uy) ** 2 != r2:
            return False
    return True


def lattice_forbidden(w, m, q):
    pts = [(x, y) for y in range(w) for x in range(m)]
    out = []
    for sub in itertools.combinations(range(len(pts)), q):
        P = [pts[i] for i in sub]
        if collinear(P) or concyclic(P):
            out.append(sub)
    return out


# --------------------------------------------------------------------------
# board constructions
# --------------------------------------------------------------------------


def fano():
    """PG(2,2): 7 points, 7 lines of size 3."""
    pts = list(range(7))
    lines = []
    for i in range(7):
        # Fano lines via the standard {i, i+1, i+3} mod 7 difference set
        lines.append([i, (i + 1) % 7, (i + 3) % 7])
    return pts, [sorted(set(L)) for L in lines]


def pg2q3():
    """PG(2,3): the 13 one-dimensional subspaces of F_3^3."""
    def canon(v):
        # normalise to first nonzero coordinate = 1
        for x in v:
            if x % 3:
                inv = pow(x, -1, 3)
                return tuple((c * inv) % 3 for c in v)
        raise ValueError

    pts = sorted({canon(v) for v in itertools.product(range(3), repeat=3) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for a in itertools.product(range(3), repeat=3):
        if not any(a):
            continue
        L = tuple(sorted(idx[p] for p in pts if sum(x * y for x, y in zip(a, p)) % 3 == 0))
        if len(L) == 4:
            lines.add(L)
    return pts, [list(L) for L in sorted(lines)]


def ag2q3():
    """AG(2,3): 9 points, 12 lines of size 3."""
    pts = [(x, y) for y in range(3) for x in range(3)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = []
    # 4 directions, each line walked once (stop when the walk returns to its start)
    for dx, dy in ((1, 0), (0, 1), (1, 1), (1, 2)):
        seen = set()
        for p in pts:
            if p in seen:
                continue
            L = []
            cur = p
            while True:
                L.append(idx[cur])
                seen.add(cur)
                cur = ((cur[0] + dx) % 3, (cur[1] + dy) % 3)
                if cur == p:
                    break
            lines.append(sorted(set(L)))
    return pts, lines


def doily():
    """GQ(2,2): points = 2-subsets of {0..5}, lines = perfect matchings."""
    edges = list(itertools.combinations(range(6), 2))
    idx = {e: i for i, e in enumerate(edges)}
    lines = []
    for perm in itertools.permutations(range(6)):
        m = frozenset(edges[i] for i in range(0, 6, 2)
                      for _ in [0])
        # build matching from permutation (0,1),(2,3),(4,5)
        m = frozenset((min(perm[2 * i], perm[2 * i + 1]), max(perm[2 * i], perm[2 * i + 1]))
                      for i in range(3))
        lines.append(sorted(idx[e] for e in m))
    lines = sorted({tuple(L) for L in lines})
    return edges, [list(L) for L in lines]


def ag3q2():
    """S(3,4,8) = AG(3,2): 8 points, 14 affine planes of size 4."""
    pts = list(itertools.product(range(2), repeat=3))
    idx = {p: i for i, p in enumerate(pts)}
    # 2-dim subspaces of F_2^3 = 7 planes through 0; 14 affine planes
    planes = set()
    for a in pts:
        for b in pts:
            if a == b:
                continue
            span = frozenset(idx[tuple((u * x + v * y) % 2 for x, y in zip(a, b))]
                             for u in (0, 1) for v in (0, 1))
            planes.add(span)
    # affine planes = cosets
    cosets = set()
    for P in planes:
        for c in pts:
            cc = frozenset(i ^ idx[c] for i in P)  # XOR is addition in F_2^3
            cosets.add(cc)
    # convert back: plane coset members
    return pts, [sorted(C) for C in sorted(cosets)]


# --------------------------------------------------------------------------
# audit table
# --------------------------------------------------------------------------

CASES = []


def add(name, kind, params, recorded_max, recorded_safe, source):
    CASES.append(dict(name=name, kind=kind, params=params,
                      recorded_max=recorded_max, recorded_safe=recorded_safe,
                      source=source))


def run():
    results = []

    # ---- integer lattice, q-point collinear/cocircular forbidden ----------
    lattice_cases = [
        # name,                 w, m,  q, rec_max, rec_safe
        ("1x1  q=4", 1, 1, 4, 1, 2),
        ("2x2  q=4", 2, 2, 4, 1, 15),
        ("2x3  q=4", 2, 3, 4, 1, 54),
        ("2x4  q=4", 2, 4, 4, 2, 169),
        ("2x5  q=4", 2, 5, 4, 3, 470),
        ("3x3  q=4", 3, 3, 4, 1, 298),
        ("1x5  q=4", 1, 5, 4, 1, 26),
        ("2x6  q=4", 2, 6, 4, 3, 1167),
        ("3x4  q=4", 3, 4, 4, 3, 1199),
        ("3x4  q=5", 3, 4, 5, 3, 3308),
        ("3x4  q=6", 3, 4, 6, 3, 3972),
        ("2x7  q=4", 2, 7, 4, 3, 2674),
        ("3x5  q=4", 3, 5, 4, 5, 4672),
        ("3x5  q=5", 3, 5, 5, 7, 21125),
        ("3x5  q=6", 3, 5, 6, 5, 30866),
        ("3x6  q=4", 3, 6, 4, 6, 16992),
        ("3x6  q=5", 3, 6, 5, 8, 126508),
        ("3x6  q=6", 3, 6, 6, 8, 231312),
    ]
    for name, w, m, q, rec_max, rec_safe in lattice_cases:
        forb = lattice_forbidden(w, m, q)
        r = grundy_spectrum(w * m, forb)
        r.update(board=name, family="integer lattice w x m, q-point collinear/cocircular forbidden",
                 w=w, m=m, q=q, recorded_max=rec_max, recorded_safe=rec_safe)
        results.append(r)

    # ---- rook board: 3x3 cells, lines = rows and columns -------------------
    for s in (1, 2):
        pts = [(r, c) for r in range(3) for c in range(3)]
        idx = {p: i for i, p in enumerate(pts)}
        lines = [[idx[(r, c)] for c in range(3)] for r in range(3)]
        lines += [[idx[(r, c)] for r in range(3)] for c in range(3)]
        r = grundy_spectrum(9, linear_space_blocks(lines, s))
        r.update(board=f"3x3 rook (rows+columns) s={s}", family="linear space",
                 recorded_max=1 if s == 1 else 3,
                 recorded_safe=34 if s == 1 else 265)
        results.append(r)

    # ---- PG(2,2) -----------------------------------------------------------
    pts, lines = fano()
    for s, rec_max, rec_safe in ((1, 1, 8), (2, 1, 64)):
        r = grundy_spectrum(7, linear_space_blocks(lines, s))
        r.update(board=f"PG(2,2) s={s}", family="linear space",
                 recorded_max=rec_max, recorded_safe=rec_safe)
        results.append(r)

    # ---- AG(2,3) -----------------------------------------------------------
    pts, lines = ag2q3()
    for s, rec_max, rec_safe in ((1, 1, 10), (2, 1, 172)):
        r = grundy_spectrum(9, linear_space_blocks(lines, s))
        r.update(board=f"AG(2,3) s={s}", family="linear space",
                 recorded_max=rec_max, recorded_safe=rec_safe,
                 n_blocks=len(lines))
        results.append(r)

    # ---- PG(2,3) -----------------------------------------------------------
    pts, lines = pg2q3()
    for s, rec_max, rec_safe in ((2, 1, 560), (3, 1, 4330)):
        r = grundy_spectrum(13, linear_space_blocks(lines, s))
        r.update(board=f"PG(2,3) s={s}", family="linear space",
                 recorded_max=rec_max, recorded_safe=rec_safe,
                 n_blocks=len(lines))
        results.append(r)

    # ---- doily GQ(2,2) -----------------------------------------------------
    edges, lines = doily()
    assert len(edges) == 15 and len(lines) == 15 and all(len(L) == 3 for L in lines), \
        (len(edges), len(lines))
    for s, rec_max, rec_safe in ((1, 1, 192), (2, 3, 7945)):
        r = grundy_spectrum(15, linear_space_blocks(lines, s))
        r.update(board=f"doily GQ(2,2) s={s}", family="linear space",
                 recorded_max=rec_max, recorded_safe=rec_safe,
                 n_blocks=len(lines))
        results.append(r)

    # ---- AG(3,2) = S(3,4,8) ------------------------------------------------
    pts, blocks = ag3q2()
    r = grundy_spectrum(8, linear_space_blocks(blocks, 3))
    r.update(board="AG(3,2)/S(3,4,8) s=3", family="design",
             recorded_max=1, recorded_safe=149, n_blocks=len(blocks))
    results.append(r)

    # ---- report ------------------------------------------------------------
    print(f"{'board':34s} {'#forbid':>7s} {'#safe':>7s} {'rec_safe':>8s} "
          f"{'maxG':>5s} {'rec_max':>7s}  verdict")
    ok = True
    for r in results:
        safe_ok = (r["recorded_safe"] is None) or (r["n_safe"] == r["recorded_safe"])
        g_ok = r["max_grundy"] == r["recorded_max"]
        verdict = "PASS" if (safe_ok and g_ok) else (
            "SAFE-MISMATCH" if not safe_ok else "GRUNDY-MISMATCH")
        if verdict != "PASS":
            ok = False
        print(f"{r['board']:34s} {r['n_forbidden_sets']:7d} {r['n_safe']:7d} "
              f"{str(r['recorded_safe']):>8s} {r['max_grundy']:5d} "
              f"{r['recorded_max']:7d}  {verdict}"
              + ("" if safe_ok else f"  (safe {r['n_safe']} vs {r['recorded_safe']})"))

    # answers implied by this independent computation
    rows = [r for r in results if r["max_grundy"] is not None]
    answers = {}
    for thr in (2, 3, 4):
        cand = [r for r in rows if r["max_grundy"] >= thr]
        if cand:
            best = min(cand, key=lambda r: (r["n_points"], -r["max_grundy"]))
            answers[f"ge{thr}"] = dict(board=best["board"], n_points=best["n_points"],
                                       max_grundy=best["max_grundy"])
    print("\nindependent answers (this board set only):")
    for k, v in answers.items():
        print(f"  {k}: {v['n_points']} points, {v['board']}, max Grundy {v['max_grundy']}")

    out = dict(script="research/experiments/gq22-spread-blocking-20261201/"
                      "independent_scan/verify_small_boards.py",
               all_pass=ok, results=results, answers=answers)
    with open(__file__.replace("verify_small_boards.py", "verify_small_boards.json"),
              "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(run())
