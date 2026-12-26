"""Shared geometry / symplectic generator / profile helpers (task-33).

Writes only under scratch/cyclic-round8. Geometry and transvection permutation
cache are read from this directory after first build. Tracked sources are only
imported read-only.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import math
import os
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "research/experiments/w37-orbit-local2cover-20261226")) if False else None
# import tracked functions without writing __pycache__ into tracked dirs
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-orbit-local2cover-20261226"))
import numpy as np  # noqa: E402
import wplane  # noqa: E402

CACHE = HERE / "cache"
OUT = HERE / "output"
Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
KNOWN_2COVER_PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}
P = 400
NL = 400


def load_tools(rebuild=False, verbose=False):
    """Return (lines, through, perms int16 (2400,400), adj ints)."""
    CF = CACHE / "tools.npz"
    if CF.exists() and not rebuild:
        d = np.load(CF)
        lines = [tuple(int(x) for x in L) for L in d["lines"]]
        through = [list(int(x) for x in t) for t in d["through"]]
        perms = d["perms"].astype(np.int16)
    else:
        t0 = time.time()
        import orbit_search
        wlines, plist = orbit_search.build_orbit_tools()
        geo = wplane.build(7)
        lines = [tuple(int(x) for x in L) for L in geo["iso_lines"]]
        assert lines == [tuple(L) for L in wlines]
        through = [list(t) for t in geo["lines_through"]]
        perms = np.asarray(plist, dtype=np.int16)
        assert perms.shape == (2400, 400)
        CACHE.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(CF, lines=np.asarray(lines, dtype=np.int16),
                            through=np.asarray(through, dtype=np.int16), perms=perms)
        if verbose:
            print("built tools cache in %.2fs" % (time.time() - t0), flush=True)
    adj = build_adjacency(lines, through)
    return lines, through, perms, adj


def build_adjacency(lines, through):
    adj = [0] * NL
    for u, L in enumerate(lines):
        m = 0
        for p in L:
            for v in through[p]:
                if v != u:
                    m |= 1 << v
        adj[u] = m
    for u in range(NL):
        assert adj[u].bit_count() == 56
    return adj


def random_g(perms, rng, steps):
    """Product of len steps random transvections; g[i]=image of line i."""
    g = np.arange(NL, dtype=np.int16)
    idxs = [int(rng.integers(len(perms))) for _ in range(steps)]
    for idx in idxs:
        g = perms[idx][g]
    return g, idxs


def order_and_cycles(g):
    g = np.asarray(g)
    seen = np.zeros(NL, dtype=bool)
    cycles = []
    order = 1
    for i in range(NL):
        if seen[i]:
            continue
        cyc = []
        j = i
        while not seen[j]:
            seen[j] = True
            cyc.append(int(j))
            j = int(g[j])
        assert j == i
        cycles.append(cyc)
        order = math.lcm(order, len(cyc))
    return order, cycles


def orbit_matrix(cycles, lines):
    """Return (sizes list, contrib matrix [n_orbits,400] or [400,n_orbits])."""
    norb = len(cycles)
    A = np.zeros((norb, P), dtype=np.int16)
    sizes = np.zeros(norb, dtype=np.int16)
    for oi, cyc in enumerate(cycles):
        sizes[oi] = len(cyc)
        for li in cyc:
            for p in lines[li]:
                A[oi, p] += 1
    return sizes, A


def size100_reachable(sizes, target=100):
    """Subset-sum DP; return one witness mask or None (also cap counts?)."""
    # bitset DP with parent tracking
    reach = {0: None}
    for oi, s in enumerate(sizes):
        for v in list(reach.keys()):
            nv = v + int(s)
            if nv <= target and nv not in reach:
                reach[nv] = (v, oi)
        if target in reach:
            break
    if target not in reach:
        return None
    sel = []
    v = target
    while reach[v] is not None:
        v0, oi = reach[v]
        sel.append(oi)
        v = v0
    sel.sort()
    return sel


def loads_from_subset(S, lines):
    loads = [0] * P
    for li in S:
        for p in lines[li]:
            loads[p] += 1
    return loads


def histogram_2cover(S):
    S = sorted(int(x) for x in S)
    adj = HIST_ADJ
    m = 0
    for li in S:
        m |= 1 << li
    h_non = {}
    h_adj = {}
    degs = {}
    for i, u in enumerate(S):
        nu = adj[u] & m
        du = nu.bit_count()
        degs[du] = degs.get(du, 0) + 1
        for v in S[i + 1:]:
            c = (nu & adj[v] & m).bit_count()
            if (nu >> v) & 1:
                h_adj[c] = h_adj.get(c, 0) + 1
            else:
                h_non[c] = h_non.get(c, 0) + 1
    # compact nonadjacent histogram with zero-counts omitted, like validator
    compact = {k: v for k, v in sorted(h_non.items()) if v}
    label = "NEW_profile"
    for k, v in KNOWN_2COVER_PROFILES.items():
        if compact == v:
            label = k
    return {
        "adjacent_common_neighbor_hist": {str(k): v for k, v in sorted(h_adj.items())},
        "nonadjacent_common_neighbor_hist": {str(k): v for k, v in sorted(h_non.items())},
        "nonadjacent_compact": {str(k): v for k, v in compact.items()},
        "degree_histogram": {str(k): v for k, v in sorted(degs.items())},
        "profile_label": label,
    }


def classify_cover(S, lines=None, adj=None):
    """Full independent verification + profile + overlaps."""
    global HIST_ADJ
    if lines is None:
        lines, through, perms, adj = load_tools()
    HIST_ADJ = adj
    S = sorted(int(x) for x in S)
    loads = loads_from_subset(S, lines)
    prof = Counter(loads)
    valid = (len(S) == 100 and len(set(S)) == 100 and all(0 <= x < 400 for x in S)
             and all(loads[p] == 2 for p in range(P)))
    rec = {
        "size": len(S), "distinct": len(set(S)),
        "all_loads_2": valid,
        "load_profile": {str(k): prof[k] for k in sorted(prof)},
        "sha256_sorted_csv": hashlib.sha256(",".join(map(str, S)).encode()).hexdigest(),
        "overlap_Y0": len(set(S) & Y0_SET),
        "disjoint_Y0": len(set(S) & Y0_SET) == 0,
    }
    if valid:
        rec.update(histogram_2cover(S))
    return rec


def Y0():
    return sorted(int(x) for x in json.loads(Y0_PATH.read_text())["solution"])


Y0_SET = set(Y0())


def save_json(path, obj):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(obj, indent=1) + "\n")
