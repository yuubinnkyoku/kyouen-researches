"""Core helpers for m2 (W(3,7), 400 isotropic lines, 100-line 2-covers).

All line sets are Python ints used as 400-bit masks.  A signed trade is
(Pmask, Nmask): lines removed from D and lines added from K.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402


def geometry():
    geo = wplane.build(7)
    lines = [tuple(sorted(L)) for L in geo["iso_lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    pt_lines = [[] for _ in range(400)]
    for l, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(l)
    assert all(len(v) == 8 for v in pt_lines)
    return lines, pt_lines


def loads(mask, lines):
    ld = [0] * 400
    m = mask
    while m:
        b = m & -m
        l = b.bit_length() - 1
        for p in lines[l]:
            ld[p] += 1
        m ^= b
    return ld


def verify_2cover(mask, lines):
    return mask.bit_count() == 100 and all(v == 2 for v in loads(mask, lines))


_POINT_MASKS = None


def point_masks(pt_lines):
    global _POINT_MASKS
    if _POINT_MASKS is None:
        _POINT_MASKS = [sum(1 << l for l in ls) for ls in pt_lines]
    return _POINT_MASKS


def components_fast(P, N, pt_lines):
    """Number of connected balanced components only (DSU, no load recompute)."""
    U = P | N
    pm = point_masks(pt_lines)
    parent = list(range(400))
    for msk in pm:
        b = U & msk
        if b & (b - 1):  # >= 2 trade lines through this point
            lb = b & -b
            r0 = lb.bit_length() - 1
            while parent[r0] != r0:
                parent[r0] = parent[parent[r0]]
                r0 = parent[r0]
            b ^= lb
            while b:
                lb = b & -b
                x = lb.bit_length() - 1
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                if x != r0:
                    parent[x] = r0
                b ^= lb
    roots = set()
    m = U
    while m:
        b = m & -m
        x = b.bit_length() - 1
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        roots.add(x)
        m ^= b
    return len(roots)


def hexmask(mask):
    return format(mask, "0100x")


def trade_components(P, N, lines, pt_lines):
    """Decompose balanced trade P->N into connected balanced components.

    Vertices are lines in P|N; two lines are joined when they share a point
    (equivalently, for each point all incident trade lines form a clique).
    Returns list of (Pc, Nc), sorted deterministically, plus balance check.
    """
    U = P | N
    assert P & N == 0
    # balance check via point loads
    lp = [0] * 400
    ln = [0] * 400
    m = P
    while m:
        b = m & -m
        l = b.bit_length() - 1
        for p in lines[l]:
            lp[p] += 1
        m ^= b
    m = N
    while m:
        b = m & -m
        l = b.bit_length() - 1
        for p in lines[l]:
            ln[p] += 1
        m ^= b
    balanced = lp == ln
    # DSU over 400 ids
    parent = list(range(400))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for p in range(400):
        inc = [l for l in pt_lines[p] if (U >> l) & 1]
        if len(inc) > 1:
            r0 = find(inc[0])
            for l in inc[1:]:
                r = find(l)
                if r != r0:
                    parent[r] = r0
    groups = {}
    m = U
    while m:
        b = m & -m
        l = b.bit_length() - 1
        r = find(l)
        g = groups.get(r)
        if g is None:
            g = [0, 0]
            groups[r] = g
        if (P >> l) & 1:
            g[0] |= b
        else:
            g[1] |= b
        m ^= b
    comps = [tuple(g) for g in groups.values()]
    comps.sort(key=lambda t: (t[0].bit_count(), t[0], t[1]))
    return comps, balanced


def switch(D, comps, subset_bits):
    """Hybrid obtained from D by swapping selected components' P for N."""
    H = D
    for i, (Pc, Nc) in enumerate(comps):
        if (subset_bits >> i) & 1:
            H ^= Pc | Nc
    return H


def load_population():
    """Return (lines, pt_lines, recs186, masks186 list, known1428 list, Y0)."""
    lines, pt_lines = geometry()
    r12 = ROOT / "research/experiments/w37-repair-e16-localsearch-round12-20261226/validated_covers.json"
    recs = json.loads(r12.read_text())
    masks186 = [int(r["mask_hex"], 16) for r in recs]
    assert len(set(masks186)) == 186
    for m in masks186:
        assert verify_2cover(m, lines)
    y0 = int(
        sum(1 << int(l) for l in json.loads(
            (ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json").read_text()
        )["solution"])
    )
    assert verify_2cover(y0, lines)
    kdata = json.loads((HERE / "pseudo1428_masks.json").read_text())
    known = [int(h, 16) for h in kdata["mask_hex"]]
    assert len(known) == len(set(known)) == 1428
    for m in known:
        assert verify_2cover(m, lines)
    return lines, pt_lines, recs, masks186, known, y0


def load_extended():
    """Explicit tracked valid 2-cover witnesses:
    known1428 + 2 root m2_trade_closure new + 4 root CP-SAT/repaired Hnew
    + repaired186, plus Y0 separately.  Returns dict of parts and all masks.
    """
    lines, pt_lines, recs, masks186, known, y0 = load_population()
    root = ROOT / "research/experiments/w37-repair-e16-cpsat-round12-20261226/root"
    closure = json.loads((root / "m2_trade_closure.json").read_text())
    closure2 = [int(r["mask_hex"], 16) for r in closure["records"]]
    extra4 = []
    for line in (root / "repair_more.jsonl").read_text().splitlines():
        r = json.loads(line)
        extra4.append(int(r["hex"], 16))
    r = json.loads((root / "repair_idx404.json").read_text())
    extra4.append(sum(1 << int(l) for l in r["Hnew"]))
    for m in closure2 + extra4:
        assert verify_2cover(m, lines)
    pop = list(known) + closure2 + extra4 + list(masks186)
    names = ([f"K{j}" for j in range(len(known))] + [f"CL{j}" for j in range(len(closure2))]
             + [f"R{j}" for j in range(len(extra4))] + [f"D{r['cid']}" for r in recs])
    assert len(pop) == len(set(pop)) == 1620, (len(pop), len(set(pop)))
    assert y0 not in set(pop)
    return dict(lines=lines, pt_lines=pt_lines, recs=recs, masks186=masks186, known=known,
                y0=y0, closure2=closure2, extra4=extra4, pop=pop, names=names)
