#!/usr/bin/env python3
"""Shared geometry, independent verifier, and small helpers for round16.

Only reads the tracked round9 geometry module; writes nothing outside this
scratch directory.  W(3,7) ordering is canonical quotient.geometry(7), same as
round9 / K3390.
"""
from __future__ import annotations
import itertools
import json
import sys
from collections import Counter, deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-quotient-exact-20261206"))
import quotient as Q  # noqa: E402


def get_geom():
    pts, raw = Q.geometry(7)
    lines = [tuple(sorted(L)) for L in raw]
    assert len(pts) == 400 and len(lines) == 400 and all(len(L) == 8 for L in lines)
    through = [[] for _ in range(400)]
    point_of_pair = {}
    for li, L in enumerate(lines):
        for p in L:
            through[p].append(li)
        for a, b in itertools.combinations(L, 2):
            point_of_pair[(a, b)] = li
    assert all(len(x) == 8 for x in through)
    return pts, lines, through, point_of_pair


def adjacent_pairs(lines, through):
    """All unordered adjacent line pairs with their unique common point."""
    out = []
    for p in range(400):
        ls = sorted(through[p])
        for i in range(len(ls)):
            for j in range(i + 1, len(ls)):
                out.append((ls[i], ls[j], p))
    return out


def line_neighbours(through, point_of_pair):
    """For every line l, sorted list of the 56 lines meeting l (l excluded)."""
    nbr = []
    for l in range(400):
        ns = set()
        for p in through:
            pass
        # derive from all point pencils: through[p] contains lines meeting at p
        # filled below more efficiently
        nbr.append(set())
    for p in range(400):
        ls = through[p]
        for l in ls:
            for m in ls:
                if m != l:
                    nbr[l].add(m)
    nbr = [sorted(s) for s in nbr]
    assert all(len(s) == 56 for s in nbr)
    return nbr


def verify(A, R, lines, through=None):
    """Independent certificate verifier: equal point incidence, sizes, disjoint.

    Also returns multiplicities, Gamma_A/Gamma_R degree lists, bipartite
    intersection-graph components (hence decomposability), and expected a16
    structural assertions when applicable.
    """
    if through is None:
        _, _, through, _ = get_geom()
    A, R = sorted(map(int, A)), sorted(map(int, R))
    out = dict(a=len(A), sizes=[len(A), len(R)])
    out["distinct_each"] = len(set(A)) == len(A) and len(set(R)) == len(R) and all(0 <= x < 400 for x in A + R)
    out["disjoint"] = not (set(A) & set(R))
    incA = [0] * 400
    incR = [0] * 400
    for l in A:
        for p in lines[l]:
            incA[p] += 1
    for l in R:
        for p in lines[l]:
            incR[p] += 1
    out["equal_incidence"] = incA == incR
    out["incidence_hist"] = {str(k): v for k, v in sorted(Counter(incA).items())}
    out["partial_spread"] = max(incA) <= 1
    out["ok"] = bool(out["distinct_each"] and out["disjoint"] and out["equal_incidence"] and len(A) == len(R) and len(A) > 0)
    # Double points and Gamma degrees (same-side intersections = k2 points).
    dbl = [p for p in range(400) if incA[p] == 2]
    out["n2"] = len(dbl)
    rdegA = [sum(1 for p in lines[l] if incA[p] == 2) for l in A]
    rdegR = [sum(1 for p in lines[l] if incR[p] == 2) for l in R]
    out["gamma_A_degrees_sorted"] = sorted(rdegA)
    out["gamma_R_degrees_sorted"] = sorted(rdegR)
    out["gamma_A_matching"] = all(x in (0, 1) for x in rdegA)
    out["gamma_R_matching"] = all(x in (0, 1) for x in rdegR)
    # Every double point lies on exactly 2 lines of each side iff same-side
    # Gamma degrees sum to 2*n2 and point incidences are 2.
    out["double_point_lines_ok"] = all(
        sum(1 for l in A if p in lines[l]) == 2 and sum(1 for l in R if p in lines[l]) == 2 for p in dbl
    )
    # Bipartite intersection graph between A and R.
    adjA = [set() for _ in A]
    adjR = [set() for _ in R]
    for p in range(400):
        al = [i for i, l in enumerate(A) if p in lines[l]]
        rl = [j for j, l in enumerate(R) if p in lines[l]]
        for i in al:
            for j in rl:
                adjA[i].add(j)
                adjR[j].add(i)
    out["bipartite_edges"] = sum(len(s) for s in adjA)
    seenA = set()
    seenR = set()
    comps = []
    for st in range(len(A)):
        if st in seenA:
            continue
        qa = deque([st])
        seenA.add(st)
        ca = cr = 0
        while qa:
            i = qa.popleft()
            ca += 1
            for j in adjA[i]:
                if j not in seenR:
                    seenR.add(j)
                    cr += 1
                    for i2 in adjR[j]:
                        if i2 not in seenA:
                            seenA.add(i2)
                            qa.append(i2)
        comps.append([ca, cr])
    out["component_sizes"] = comps
    out["indecomposable"] = len(comps) == 1
    out["A"] = A
    out["R"] = R
    # Expected a=16 nonpartial matching facts; reported, not silently assumed.
    out["a16_structure"] = None
    if len(A) == 16 and len(R) == 16 and out["ok"] and out["n2"] >= 1:
        n2 = out["n2"]
        out["a16_structure"] = dict(
            n1=out["incidence_hist"].get("1", 0),
            expected_n1=128 - 2 * n2,
            n2=n2,
            n2_in_1_2_3=n2 in (1, 2, 3),
            matching_A=out["gamma_A_matching"],
            matching_R=out["gamma_R_matching"],
            two_active_lines_each_side=sum(rdegA) == 2 * n2 and sum(rdegR) == 2 * n2,
            edges_formula=out["bipartite_edges"] == 128 + 2 * n2,
        )
    return out


def load_json(path):
    return json.loads(Path(path).read_text())


