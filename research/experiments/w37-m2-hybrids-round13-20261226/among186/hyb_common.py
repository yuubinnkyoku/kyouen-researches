"""Shared geometry / cover helpers for task-56 (m2 component hybrids among 186).

Scratch-only; reads tracked files read-only. Geometry = wplane.build(7) isotropic
lines in exactly the same line order as validated_covers.json masks.
"""
from __future__ import annotations
import json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
WPLANE_DIR = ROOT / "research/experiments/w37-3ovoid-plane-20261205"
if str(WPLANE_DIR) not in sys.path:
    sys.path.insert(0, str(WPLANE_DIR))
import wplane  # noqa: E402

LS_LOCAL = ROOT / "research/experiments/w37-repair-e16-localsearch-round12-20261226"
Y0_PATH = ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"
FULL = (1 << 400) - 1

PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}


def geometry():
    g = wplane.build(7)
    lines = [tuple(sorted(L)) for L in g["iso_lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    return lines


def build_adj(lines):
    """adj[l] = 400-bit mask of lines intersecting line l (excluding itself)."""
    adj = [0] * 400
    # via point->lines: two distinct isotropic lines meet in at most one point
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    for p in range(400):
        mem = pt_lines[p]
        assert len(mem) == 8
        for a in mem:
            for b in mem:
                if a != b:
                    adj[a] |= 1 << b
    assert all(a.bit_count() == 56 for a in adj)
    return adj, pt_lines


def mask_lines(mask):
    out = []
    x = mask
    while x:
        b = x & -x
        out.append(b.bit_length() - 1)
        x ^= b
    return out


def validate_mask(mask, lines):
    """Return (ok, detail): 100 distinct bits, every point load 2."""
    ls = mask_lines(mask)
    if len(ls) != 100:
        return False, f"nlines={len(ls)}"
    loads = [0] * 400
    for l in ls:
        for p in lines[l]:
            loads[p] += 1
    c = Counter(loads)
    if c != {2: 400}:
        return False, f"loads={dict(c)}"
    return True, "loads={2:400}"


def profile(mask, lines, adj400):
    """Exact skew common-neighbour histogram of the 100-line intersection graph.

    Adjacent pairs = pairs of selected lines sharing a point (8-regular, 400 edges).
    Nonadjacent pairs: histogram of number of common neighbours (0..?).
    """
    ls = mask_lines(mask)
    assert len(ls) == 100
    pos = [-1] * 400
    for i, l in enumerate(ls):
        pos[l] = i
    adj = [0] * 100
    for i, l in enumerate(ls):
        nb = adj400[l]
        a = 0
        while nb:
            b = nb & -nb
            m = b.bit_length() - 1
            nb ^= b
            if pos[m] >= 0:
                a |= 1 << pos[m]
        adj[i] = a
    h = Counter()
    for i in range(100):
        ai = adj[i]
        for j in range(i + 1, 100):
            if not ((ai >> j) & 1):
                h[(ai & adj[j]).bit_count()] += 1
    return dict(sorted(h.items()))


def label_of(hist):
    return next((k for k, v in PROFILES.items() if hist == v), None)


def load_covers():
    recs = json.loads((LS_LOCAL / "validated_covers.json").read_text())
    assert len(recs) == 186
    covers = []
    seen = set()
    for i, r in enumerate(recs):
        m = int(r["mask_hex"], 16)
        assert m not in seen
        seen.add(m)
        covers.append(dict(idx=i, cid=r["cid"], run=r["run"], source=r.get("source"),
                           mask=m, hex=r["mask_hex"].lower(), H=r["H"], S=r["S"],
                           profile_label=r.get("profile_label"), overlap_Y0=r.get("overlap_Y0")))
    return covers


def y0_mask():
    y0 = json.loads(Y0_PATH.read_text())
    yl = [int(l) for l in y0["solution"]]
    assert len(yl) == 100 and len(set(yl)) == 100
    return sum(1 << l for l in yl)
