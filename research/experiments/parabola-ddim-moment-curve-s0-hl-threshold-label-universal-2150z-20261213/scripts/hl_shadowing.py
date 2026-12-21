#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Shadowing addendum: cap-admissible high-c witnesses ABOVE the Theorem
Q20 threshold exist, but their states are S20 states (shadowed by low-c
census witnesses) - admissibility alone does not control the boundary;
reachability (Theorem Q20) does.

Family: the H+L+L witness W_A = (a=(A,0), f=(1,2), b=A+3), A >= 8.
  - value form: c = 2A+6, d = -2A^2-6A-4;
    cap-admissible (value <= 20m) iff m <= (A+1)(A+2)/(A-7);
  - valid iff m >= A+4 (distinctness fails at m = A+3: the stones
    a_2 = 0 and m-b = 0 collide);
  - so W_A has a nonempty admissibility window
      [A+4, floor((A+1)(A+2)/(A-7))] minus {2A+3}   (the excluded
      point is the duplicate-stone collision m-A-3 = A; it lies above
      the window for A >= 8 anyway only when 2A+3 > window top, i.e.
      A >= 8 windows of length ~7),
    which slides to infinity with A: for EVERY m >= 111 there is some
    A with m in the window (e.g. A in [m-10, m-4]).
  - c = 2A+6 > 20 whenever A >= 8: these are beyond-stable FORM
    witnesses, cap-admissible arbitrarily far above the threshold.

Shadowing (proved for this family, machine-checked here): at any m in
the window, the state of W_A,
    remove {A, 0, m-A-3},  add {-1, -2, m},
has canonical (min-c) H+L+L decomposition with H-removed = A (the
largest removed stone), i.e.
    (a=(0, m-A-3), f=(1,2), b=m-A),   c_canon = 2(m-A) <= 14,
which is a c <= 20 census witness (b = a2+3 <= 10, box sum <= 10) -
an S20 pattern state.  Hence the state-level witness space at m is NOT
enlarged by W_A.

Checks:
  S1  window formula: for A in [8, 130], the exact admissibility window
      (validity x value <= cap) matches [A+4, floor((A+1)(A+2)/(A-7))].
  S2  for A = 110 (window [114, 120], entirely above threshold 111):
      each state is REACHABLE in the capped BFS (cap 20m) - hence an
      S20(m) state by Theorem Q20 - and equals the evaluation of a
      unique stable pattern at m (tag identified by schema comparison);
      canonical c = 2(m-110) <= 20 with the canonical decomposition
      (a=(0, m-113), f=(1,2), b=m-110).
  S3  shadowing identity: for A in [100, 130] and m in the window,
      state(W_A, m) == state((0, m-A-3, 1, 2, m-A), m) (element sets).
"""
import json
import sys

sys.path.insert(0, ".")

from q20_extract import bfs, W_blocks


def W_set(m):
    return set(range(0, m)) | set(range(m + 1, 4 * m + 1))


def blocks_of(els):
    blocks = []
    for x in sorted(els):
        if blocks and x == blocks[-1][1] + 1:
            blocks[-1] = (blocks[-1][0], x)
        else:
            blocks.append((x, x))
    return tuple(blocks)


def hll_state(m, a1, a2, f1, f2, b):
    """H+L+L witness state element set at m (assumes validity)."""
    S = set(W_set(m))
    for x in (a1, a2, m - b):
        assert x in S, (m, x)
        S.remove(x)
    for x in (-f1, -f2, m):
        assert x not in S, (m, x)
        S.add(x)
    return S


def s1_windows():
    bad = 0
    for A in range(8, 131):
        lo = A + 4
        hi = (A + 1) * (A + 2) // (A - 7)
        for m in range(A + 1, hi + 3):
            # validity
            valid = (0 <= A <= m - 1 and 0 <= m - A - 3 <= m - 1
                     and 1 <= A + 3 <= m
                     and len({A, 0, m - A - 3}) == 3
                     and m - A - 3 not in (A, 0))
            valid = valid and (m >= A + 4)
            # value
            c, d = 2 * (A + 3), -2 * A * A - 6 * A - 4
            adm = c * m + d <= 20 * m
            inwin = valid and adm
            expect = (lo <= m <= hi) and m != 2 * A + 3
            if inwin != expect:
                bad += 1
                print(f"  S1 FAIL A={A} m={m}: in-window={inwin} "
                      f"expect={expect}")
    print(f"S1 window formula A in [8,130]: bad={bad}")
    return bad


def s2_bfs_shadowing():
    bad = 0
    with open("q20-patterns.json") as f:
        patterns = json.load(f)
    A = 110
    for m in range(114, 121):
        S = hll_state(m, A, 0, 1, 2, A + 3)
        st = blocks_of(S)
        seen, _ = bfs(m, 20 * m)
        reach = st in seen
        if not reach:
            bad += 1
        # identify matching stable pattern
        tags = []
        for p in patterns:
            schema = p["schema"]
            els = set()
            for s, e in schema:
                lo = s[0] * m + s[1]
                hi = e[0] * m + e[1]
                if lo > hi:
                    els = None
                    break
                els.update(range(lo, hi + 1))
            if els == S:
                tags.append(p["tag"])
        # canonical decomposition
        cc = 2 * (m - A)
        canon = (0, m - A - 3, 1, 2, m - A)
        S2 = hll_state(m, *canon)
        shadow = (S2 == S)
        if not shadow or len(tags) != 1:
            bad += 1
        print(f"  m={m}: W_110 state reachable={reach} "
              f"matching patterns={tags} canonical c={cc} "
              f"canonical=({canon}) shadow-identity={shadow}")
    print(f"S2 BFS shadowing (A=110, m in [114,120]): bad={bad}")
    return bad


def s3_identity():
    bad = 0
    n = 0
    for A in range(100, 131):
        hi = (A + 1) * (A + 2) // (A - 7)
        for m in range(A + 4, hi + 1):
            S1 = hll_state(m, A, 0, 1, 2, A + 3)
            S2 = hll_state(m, 0, m - A - 3, 1, 2, m - A)
            if S1 != S2:
                bad += 1
            n += 1
    print(f"S3 shadowing identity A in [100,130]: {n} window points, "
          f"bad={bad}")
    return bad


def main():
    print("== shadowing: high-c H+L+L witnesses above the threshold")
    bad = 0
    bad += s1_windows()
    bad += s2_bfs_shadowing()
    bad += s3_identity()
    if bad == 0:
        print("HL_SHADOWING_OK")
    else:
        print(f"HL_SHADOWING_BAD={bad}")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
