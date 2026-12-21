#!/usr/bin/env python3
"""Catalog-free geometry verifier for maximal safe configurations (4 x m, q).

Independent of any circle catalog and of the enumeration framework:
every circle is recomputed from scratch with exact Fraction arithmetic.

A configuration S (set of (x, y), 0 <= y <= 3, 0 <= x < m) is checked for:
  (1) size == expected size (optional, --size)
  (2) safety: no circle and no line contains q points of S
  (3) maximality: every empty board cell e lies on a line or circle that
      contains >= q-1 points of S (so adding e would create q collinear /
      concyclic points).

Method:
  - lines: all pairs of stones -> normalized line (a, b, c), count stones on it.
  - circles: all triples of stones -> normalized circle (Fraction quadruple),
    count stones on it. A circle through >= q-1 stones blocks each of its
    other board points; a line through >= q-1 stones likewise.
  - maximality: for each empty cell e, take all circles through e and 2 stones
    (exact) and all lines through e and 1 stone; check one has >= q-1 stones.
    (A blocking circle/line through e must contain >= q-1 stones plus e, so
    it is found from e + 2 stones (circle) / e + 1 stone (line).)

Usage: python3 verify_witness_q67.py <witnesses.jsonl> <q>
  each line: {"m":..,"q":..,"size":..,"rows":[[x...],[x...],[x...],[x...]]}
Exit code 0 iff all witnesses pass.

Verbatim copy of research/experiments/four-row-q6-q7-mu-20261204/scripts/verify_witness_q67.py
(published verifier, reused unchanged for the q=7 mu(4,10) lane).
"""
import sys
import json
from fractions import Fraction
from itertools import combinations


def line_key(p1, p2):
    (x1, y1), (x2, y2) = p1, p2
    # a*x + b*y + c = 0
    a = y2 - y1
    b = x1 - x2
    c = -(a * x1 + b * y1)
    import math
    g = math.gcd(math.gcd(abs(a), abs(b)), abs(c))
    if g == 0:
        g = 1
    a, b, c = a // g, b // g, c // g
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    return (a, b, c)


def circle_key(p1, p2, p3):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    a11, a12 = x2 - x1, y2 - y1
    a21, a22 = x3 - x1, y3 - y1
    det = a11 * a22 - a12 * a21
    if det == 0:
        return None
    r1 = x1 * x1 + y1 * y1
    r2 = x2 * x2 + y2 * y2
    r3 = x3 * x3 + y3 * y3
    b1 = -(r2 - r1)
    b2 = -(r3 - r1)
    nB = b1 * a22 - b2 * a12
    nC = a11 * b2 - a21 * b1
    nD = -(r1 * det + nB * x1 + nC * y1)
    # integer normalization: D*(x^2+y^2) + B*x + C*y + E = 0, D > 0, gcd = 1
    import math
    g = math.gcd(math.gcd(abs(det), abs(nB)), math.gcd(abs(nC), abs(nD)))
    if g == 0:
        g = 1
    D, B, C, E = det // g, nB // g, nC // g, nD // g
    if D < 0:
        D, B, C, E = -D, -B, -C, -E
    return (D, B, C, E)


def on_circle(key, x, y):
    D, B, C, E = key
    return D * (x * x + y * y) + B * x + C * y + E == 0


def on_line(key, x, y):
    a, b, c = key
    return a * x + b * y + c == 0


def verify(w, q, expect_size=None):
    m = w["m"]
    rows = w["rows"]
    S = set()
    for y, xs in enumerate(rows):
        for x in xs:
            if not (0 <= x < m):
                return f"FAIL: stone ({x},{y}) outside board m={m}"
            if (x, y) in S:
                return f"FAIL: duplicate stone ({x},{y})"
            S.add((x, y))
    if expect_size is not None and len(S) != expect_size:
        return f"FAIL: size {len(S)} != expected {expect_size}"
    board = [(x, y) for y in range(4) for x in range(m)]
    pts = sorted(S)
    # safety: lines
    seen_lines = set()
    for p1, p2 in combinations(pts, 2):
        k = line_key(p1, p2)
        if k in seen_lines:
            continue
        seen_lines.add(k)
        cnt = sum(1 for (x, y) in pts if on_line(k, x, y))
        if cnt >= q:
            return f"FAIL: unsafe line {k} with {cnt} stones"
    # safety: circles
    seen_cir = set()
    for p1, p2, p3 in combinations(pts, 3):
        k = circle_key(p1, p2, p3)
        if k is None or k in seen_cir:
            continue
        seen_cir.add(k)
        cnt = sum(1 for (x, y) in pts if on_circle(k, x, y))
        if cnt >= q:
            return f"FAIL: unsafe circle with {cnt} stones"
    # maximality
    empties = [c for c in board if c not in S]
    for e in empties:
        blocked = False
        # lines through e and one stone
        for s in pts:
            k = line_key(e, s)
            cnt = sum(1 for t in pts if on_line(k, t[0], t[1]))
            if cnt >= q - 1:
                blocked = True
                break
        if blocked:
            continue
        # circles through e and two stones
        for s1, s2 in combinations(pts, 2):
            k = circle_key(e, s1, s2)
            if k is None:
                continue
            cnt = sum(1 for t in pts if on_circle(k, t[0], t[1]))
            if cnt >= q - 1:
                blocked = True
                break
        if not blocked:
            return f"FAIL: empty cell {e} not blocked (not maximal)"
    return None


def main():
    path = sys.argv[1]
    q = int(sys.argv[2])
    n = 0
    fails = 0
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            w = json.loads(line)
            wq = w.get("q", q)
            assert wq == q, f"witness q {wq} != {q}"
            r = verify(w, q, w.get("size"))
            n += 1
            if r is not None:
                fails += 1
                print(r)
    print(f"VERIFIED {n - fails}/{n} witnesses PASS ({fails} failures), q={q}")
    sys.exit(0 if fails == 0 and n > 0 else 1)


if __name__ == "__main__":
    main()
