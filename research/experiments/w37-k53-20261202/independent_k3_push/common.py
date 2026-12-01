"""Shared board I/O + structural helpers for the W(3,7) 3-safe-set push.

Board: research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt
  400 points, 400 lines, every line 8 points, every point 8 lines (GQ(7,7) = W(3,7)).

A set S is "3-safe" iff every line meets S in at most 3 points.
"""
from __future__ import annotations

import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
BOARD_PATH = os.path.join(
    REPO, "research", "experiments", "tau-q7-and-w35-census-20261202", "w37_board.txt"
)
WITNESS_PATH = os.path.join(
    REPO, "research", "experiments", "w37-k53-20261202", "independent_ladder37", "witnesses.json"
)

N = 400
M = 400
W = 8


def load_board(path: str = BOARD_PATH):
    """Parse the raw text board. Returns (LINES, INC, LINE_THRU) with
    LINES (400,8) line -> points, INC (400,8) point -> lines,
    LINE_THRU (400,400) int16 shared-line index (>=0 iff distinct collinear, else -1)."""
    with open(path, "r", encoding="utf-8") as f:
        raw = [ln.strip() for ln in f if ln.strip()]
    n, m = (int(x) for x in raw[0].split())
    if (n, m) != (N, M):
        raise ValueError(f"unexpected header {n} {m}")
    rows = [[int(x) for x in ln.split()] for ln in raw[1:]]
    if len(rows) != M:
        raise ValueError(f"got {len(rows)} lines, expected {M}")
    for i, r in enumerate(rows):
        if len(r) != W:
            raise ValueError(f"line {i} has {len(r)} points")
        if len(set(r)) != W:
            raise ValueError(f"line {i} repeats a point")
        if min(r) < 0 or max(r) >= N:
            raise ValueError(f"line {i} point out of range")
    LINES = np.array(rows, dtype=np.int32)

    if len({tuple(sorted(r)) for r in rows}) != M:
        raise ValueError("duplicate lines")

    # point -> lines
    deg = np.zeros(N, dtype=np.int32)
    INC = np.full((N, W), -1, dtype=np.int32)
    inv = np.full((N, W + 1), -1, dtype=np.int16)  # (point,line) -> slot, slot W = forbidden
    for li in range(M):
        for p in rows[li]:
            if deg[p] >= W:
                raise ValueError(f"point {p} has degree > {W}")
            inv[p, deg[p]] = li
            INC[p, deg[p]] = li
            deg[p] += 1
    if np.any(deg != W):
        raise ValueError("point degrees not all 8")

    # shared line between distinct points (must be unique: partial linear space)
    LINE_THRU = np.full((N, N), -1, dtype=np.int16)
    for li in range(M):
        r = rows[li]
        for i in range(W):
            for j in range(i + 1, W):
                a, b = r[i], r[j]
                if LINE_THRU[a, b] != -1:
                    raise ValueError(f"pair {a},{b} on two lines")
                LINE_THRU[a, b] = li
                LINE_THRU[b, a] = li
    return LINES, INC, LINE_THRU


def counts(LINES, S):
    """line counts for the point set S (bool array of length 400)."""
    return np.bincount(LINES[np.asarray(S, dtype=bool)].ravel(), minlength=M).astype(np.int32)


def counts(INC, S):
    """Per-line counts |S cap L|, from the point->lines table (NOT LINES[S],
    which would select rows of the line table and silently give nonsense)."""
    S = np.asarray(S, dtype=bool)
    return np.bincount(INC[S].ravel(), minlength=M).astype(np.int32)


def excess(C):
    """sum over lines of max(0, count-3): number of 'overfull' incidences."""
    return int(np.maximum(C.astype(np.int32) - 3, 0).sum())


def hist(C):
    vals, cnts = np.unique(C, return_counts=True)
    return {int(v): int(c) for v, c in zip(vals, cnts)}


def verify_set(points, LINES, INC) -> dict:
    """Independent recheck straight off the parsed board."""
    S = np.zeros(N, dtype=bool)
    pts = sorted(int(p) for p in points)
    if len(set(pts)) != len(pts):
        raise ValueError("duplicate points")
    if min(pts) < 0 or max(pts) >= N:
        raise ValueError("point out of range")
    S[pts] = True
    C = counts(INC, S)
    # second, independent path: count from the line table
    C2 = np.zeros(M, dtype=np.int32)
    for L in range(M):
        for p in LINES[L]:
            if S[p]:
                C2[L] += 1
    if not np.array_equal(C, C2):
        raise AssertionError("counts disagree between the two tables")
    h = hist(C)
    return {
        "size": len(pts),
        "line_hist": h,
        "max_line_count": int(C.max()),
        "min_line_count": int(C.min()),
        "n_violating_lines": int((C >= 4).sum()),
        "excess": excess(C),
        "three_safe": bool(C.max() <= 3),
        "incidence_check": int(C.sum()) == len(pts) * W,
        "cross_check_from_line_table": True,
    }


def write_json(obj, path):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, sort_keys=True)
    os.replace(tmp, path)


def seeds():
    """(2-ovoid 100 points, 142-point 3-safe set) from the ladder37 witnesses."""
    with open(WITNESS_PATH, "r", encoding="utf-8") as f:
        d = json.load(f)
    w = d["witnesses"]
    return sorted(w["m2_run_csp"]["points"]), sorted(w["s3_set_142_run"]["points"])
