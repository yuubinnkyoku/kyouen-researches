#!/usr/bin/env python3
"""Shared geometry/CNF/pool helpers for scratch/asym-sat-round18."""
from __future__ import annotations
import gzip, itertools, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

POOLS = ROOT / "research/experiments/w37-m2-hybrids-round13-20261226/among186/pools.json.gz"
ORBIT = ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json"


def load_geometry():
    g = wplane.build(7)
    lines = [tuple(sorted(L)) for L in g["iso_lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    assert all(len(x) == 8 for x in pt_lines)
    return lines, pt_lines


def load_pools():
    out = {}
    with gzip.open(POOLS, "rt", encoding="utf-8") as f:
        d = json.load(f)
    for k in ("A", "B", "E"):
        out[k] = [int(r["hex"], 16) for r in d[k]]
    out["1621"] = out["A"] + out["B"] + out["E"]
    out["1428"] = list(out["B"])
    out["10080"] = [int(h, 16) for h in json.loads(ORBIT.read_text())["mask_hex"]]
    for k in ("1621", "1428", "10080"):
        assert len(out[k]) == len(set(out[k]))
    return out


def base_clauses(pt_lines, perm=None, shuffle_rng=None):
    """Exact2of8 CNF on new variable numbering: original line l -> perm[l]+1.
    Returns (clauses, perm, inv). perm[new_index] = orig_line.
    """
    if perm is None:
        perm = list(range(400))
    pos = [0] * 400
    for ni, ol in enumerate(perm):
        pos[ol] = ni
    clauses = []
    for p in range(400):
        g = [pos[l] + 1 for l in pt_lines[p]]
        for tri in itertools.combinations(g, 3):
            clauses.append([-x for x in tri])
        for omit in range(8):
            clauses.append([g[i] for i in range(8) if i != omit])
    assert len(clauses) == 25600
    if shuffle_rng is not None:
        shuffle_rng.shuffle(clauses)
    return clauses, pos


def block_clauses(masks, pos):
    res = []
    for m in masks:
        blk = []
        x = m
        while x:
            b = x & -x
            ol = b.bit_length() - 1
            blk.append(-(pos[ol] + 1))
            x ^= b
        assert len(blk) == 100
        res.append(blk)
    return res


def validate_mask(m, lines):
    H = [l for l in range(400) if (m >> l) & 1]
    if len(H) != 100:
        return None, False
    loads = [0] * 400
    for l in H:
        for p in lines[l]:
            loads[p] += 1
    return H, all(v == 2 for v in loads)


def profile_of(H, lines, pt_lines=None):
    pos = {l: i for i, l in enumerate(H)}
    adj = [0] * len(H)
    if pt_lines is None:
        pt_lines = [[] for _ in range(400)]
        for l in range(400):
            for p in lines[l]:
                pt_lines[p].append(l)
    for pl in pt_lines:
        sel = [l for l in pl if l in pos]
        if len(sel) != 2:
            return None
        a, b = pos[sel[0]], pos[sel[1]]
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    h = {}
    for i in range(len(H)):
        ai = adj[i]
        for j in range(i + 1, len(H)):
            if not ((ai >> j) & 1):
                k = (ai & adj[j]).bit_count()
                h[k] = h.get(k, 0) + 1
    return dict(sorted(h.items()))


PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}


def profile_label(prof):
    for k, v in PROFILES.items():
        if prof == v:
            return k
    return "NEW"
