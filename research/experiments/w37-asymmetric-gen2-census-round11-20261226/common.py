"""Shared geometry / cover loading / 1-WL refinement for the round10 asymmetry audit.

Scratch-only (gitignored). No tracked files are modified.
Geometry: research/experiments/w37-3ovoid-plane-20261205/wplane.py,
W(3,7), 400 isotropic lines, 400 points, each line has q+1=8 points.
A line cover C is a 400-bit integer mask (bit l = line l is in C); round9 masks
are exactly this wplane indexing (prep_round9.py asserted geometry.json lines ==
wplane.build(7)['iso_lines'] and we re-assert it here on the witnesses).
"""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROUND9 = ROOT / "research/experiments/w37-automorphic-switch-round9-20261226"
WPLANE_DIR = ROOT / "research/experiments/w37-3ovoid-plane-20261205"
FULL = (1 << 400) - 1

if str(WPLANE_DIR) not in sys.path:
    sys.path.insert(0, str(WPLANE_DIR))
import wplane  # noqa: E402


def geometry():
    g = wplane.build(7)
    lines = [tuple(sorted(L)) for L in g["iso_lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    pt_lines = [[] for _ in range(400)]
    for li, L in enumerate(lines):
        for p in L:
            pt_lines[p].append(li)
    for p in range(400):
        assert len(pt_lines[p]) == 8
    return lines, pt_lines


def mask_lines(mask):
    out = []
    x = mask
    while x:
        b = x & -x
        out.append(b.bit_length() - 1)
        x ^= b
    return out


def check_cover(mask, lines, pt_lines, want_adj=False):
    """Verify C is an exact m=4 line cover: 200 distinct isotropic lines, loads {4:400}."""
    ls = mask_lines(mask)
    assert len(ls) == 200, len(ls)
    loads = [0] * 400
    for l in ls:
        for p in lines[l]:
            loads[p] += 1
    assert set(loads) == {4}, sorted(set(loads))
    if not want_adj:
        return ls
    pos = [-1] * 400
    for i, l in enumerate(ls):
        pos[l] = i
    adj = [0] * 200
    edges = 0
    for p in range(400):
        mem = [pos[l] for l in pt_lines[p] if pos[l] >= 0]
        assert len(mem) == 4
        for a in range(len(mem)):
            for b in range(a + 1, len(mem)):
                ia, ib = mem[a], mem[b]
                assert not ((adj[ia] >> ib) & 1), "two isotropic lines share two points?"
                adj[ia] |= 1 << ib
                adj[ib] |= 1 << ia
                edges += 1
    assert edges == 2400, edges
    assert all(v.bit_count() == 24 for v in adj)
    return ls, adj


def adj_lists(adj):
    return [[u for u in range(len(adj)) if (adj[v] >> u) & 1] for v in range(len(adj))]


def wl_refine(adj, colors=None, trace=False):
    """Deterministic 1-WL color refinement on graph given by adjacency bitmasks.

    New color = (old color, sorted multiset of neighbor old colors), compressed
    by sorting the distinct signatures.  Returns (colors, rounds, trace_list).
    Any graph automorphism preserves every color class at every round (induction).
    """
    n = len(adj)
    if colors is None:
        colors = [0] * n
    else:
        colors = list(colors)
    # normalize initial colors to 0..k-1 by sorted distinct values
    uniq = sorted(set(colors))
    ren = {c: i for i, c in enumerate(uniq)}
    colors = [ren[c] for c in colors]
    trace = []
    if trace:
        trace.append(list(colors))
    rounds = 0
    while True:
        sigs = []
        for v in range(n):
            nb = adj[v]
            cnt = {}
            x = nb
            while x:
                b = x & -x
                u = b.bit_length() - 1
                c = colors[u]
                cnt[c] = cnt.get(c, 0) + 1
                x ^= b
            sigs.append((colors[v], tuple(sorted(cnt.items()))))
        uniq = sorted(set(sigs))
        ren = {s: i for i, s in enumerate(uniq)}
        new = [ren[s] for s in sigs]
        rounds += 1
        if trace:
            trace.append(list(new))
        if len(uniq) == len(set(colors)):
            colors = new
            break
        colors = new
        if rounds > n + 5:
            raise RuntimeError("WL did not stabilize")
    return colors, rounds, trace


def first_non_singleton_class(colors):
    n = len(colors)
    cells = {}
    for v, c in enumerate(colors):
        cells.setdefault(c, []).append(v)
    cand = [(len(vs), c, vs) for c, vs in cells.items() if len(vs) > 1]
    if not cand:
        return None
    cand.sort()
    return cand[0][2]


def enumerate_isomorphisms(adj, cs, ct, max_count=None):
    """Exhaustively enumerate graph isomorphisms phi: (G, cs) -> (G, ct).

    Both copies are the same graph G (vertex set 0..n-1); cs and ct are initial
    colorings with the same number k of colors (ids 0..k-1).  Returns list of
    mappings phi as tuples (phi[source vertex] = target vertex).

    Exact individualization-refinement backtracking:
      * refine source and target jointly, assigning identical color ids to
        identical (oldcolor, neighbor-color-multiset) signatures in the two
        copies; an isomorphism must preserve these colors inductively.
      * if any color has different multiplicity in source and target, prune.
      * if both colorings are discrete (n colors), the unique color-preserving
        bijection is checked against adjacency and emitted if it is an iso.
      * otherwise pick a smallest non-singleton source color class, choose its
        first vertex v, and branch over all target vertices w of the same
        color: any iso maps v to exactly one of them; individualize v / w.
    Every isomorphism appears exactly once, so the count is exhaustive.
    """
    n = len(adj)
    out = []
    nodes = [0]
    stopped = [False]
    # adjacency as bitsets list adj bitmask; also neighbor list for checking
    nbrs = adj_lists(adj)

    def joint_refine(cs, ct):
        cs = list(cs)
        ct = list(ct)
        while True:
            # signatures in source and target share a namespace
            sig_s = []
            for v in range(n):
                cnt = {}
                for u in nbrs[v]:
                    c = cs[u]
                    cnt[c] = cnt.get(c, 0) + 1
                sig_s.append((cs[v], tuple(sorted(cnt.items()))))
            sig_t = []
            for w in range(n):
                cnt = {}
                for u in nbrs[w]:
                    c = ct[u]
                    cnt[c] = cnt.get(c, 0) + 1
                sig_t.append((ct[w], tuple(sorted(cnt.items()))))
            uniq = sorted(set(sig_s) | set(sig_t))
            ren = {s: i for i, s in enumerate(uniq)}
            ns = [ren[s] for s in sig_s]
            nt = [ren[s] for s in sig_t]
            # check color class multiplicities
            m_s = [0] * len(uniq)
            m_t = [0] * len(uniq)
            for c in ns:
                m_s[c] += 1
            for c in nt:
                m_t[c] += 1
            if m_s != m_t:
                return None, None, False
            if len(set(ns)) == len(set(cs)) and len(set(nt)) == len(set(ct)):
                return ns, nt, True
            cs, ct = ns, nt

    def rec(cs, ct):
        if stopped[0]:
            return
        nodes[0] += 1
        cs, ct, ok = joint_refine(cs, ct)
        if not ok:
            return
        cells_s = {}
        cells_t = {}
        for v in range(n):
            cells_s.setdefault(cs[v], []).append(v)
        for w in range(n):
            cells_t.setdefault(ct[w], []).append(w)
        # smallest non-singleton cell
        cand = [(len(vs), c) for c, vs in cells_s.items() if len(vs) > 1]
        if not cand:
            # discrete: unique color-preserving bijection
            tgt_of = {ct[w]: w for w in range(n)}
            phi = tuple(tgt_of[cs[v]] for v in range(n))
            # verify adjacency (and non-adjacency) exactly
            for v in range(n):
                pv = phi[v]
                # adjacency preserved as sets: phi(N(v)) == N(phi(v))
                img = 0
                for u in nbrs[v]:
                    img |= 1 << phi[u]
                if img != adj[pv]:
                    return
            out.append(phi)
            if max_count is not None and len(out) >= max_count:
                stopped[0] = True
            return
        cand.sort()
        _, c = cand[0]
        v = cells_s[c][0]
        for w in cells_t[c]:
            newc = max(max(cs), max(ct)) + 1
            cs2 = cs + [newc] if False else list(cs)
            ct2 = list(ct)
            cs2[v] = newc
            ct2[w] = newc
            rec(cs2, ct2)
            if stopped[0]:
                return

    rec(list(cs), list(ct))
    # complete == True means the recursion exhausted the whole search tree
    # (so len(out) is the exact automorphism-group order for cs == ct).
    return out, nodes[0], not stopped[0]
