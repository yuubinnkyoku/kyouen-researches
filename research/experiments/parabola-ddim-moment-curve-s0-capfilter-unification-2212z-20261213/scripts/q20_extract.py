#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Q20 step 1: block-based BFS at cap 20m + lockstep schema extraction.

Setting (identical to the published census protocol, in relative
coordinates A=0): d = 2m, W = [0..m-1] u [m+1..4m] (4m stones, single hole
at m). Unit exchange: block bottom x -> x-1 paired with block top y -> y+1
(sum-preserving). A state is kept iff its cumulative norm increment
inc = norm(X) - norm(W) satisfies inc <= cap = 20m (census semantics:
negative/zero inc states are kept as well).

inc of one step from w to nw is 2(y-x)+2 (A-free); cumulative inc
telescopes along the BFS path.

X1: implementation cross-check vs the published census
    (d2m_deep_census.census_states, absolute coords = rel - 2m):
    identical state sets and value multisets at sample m.
X2: lockstep BFS at (m0, m0+1): canonical parent-tree paths agree,
    giving a bijection phi between reachable sets.
X3: schema (affine block-endpoint forms) fitted from phi; the schema
    evaluations at m0+2 reproduce the m0+2 reachable set EXACTLY.
Output: patterns written to q20_patterns.json
  [{tag, schema: [((a,b),(a,b))...], inc: [c, d], canon: [[i,j],...]}]
"""
import json
import sys

sys.path.insert(0, ".")


def W_blocks(m):
    return ((0, m - 1), (m + 1, 4 * m))


def sym_apply(w, i, j):
    """Exchange x=w[i][0] -> x-1, y=w[j][1] -> y+1 on block tuple w.
    Returns the new block tuple, or None when the census would skip
    (x == y single-point block, or x == y+2 add-add collision)."""
    x = w[i][0]
    y = w[j][1]
    if x == y or x == y + 2:
        return None
    pts = []
    for h, (s, e) in enumerate(w):
        if h == i and h == j:
            if x + 1 <= y - 1:
                pts.append((x + 1, y - 1))
        elif h == i:
            if x + 1 <= e:
                pts.append((x + 1, e))
        elif h == j:
            if s <= y - 1:
                pts.append((s, y - 1))
        else:
            pts.append((s, e))
    pts.append((x - 1, x - 1))
    pts.append((y + 1, y + 1))
    pts.sort()
    merged = []
    for s, e in pts:
        if merged and s <= merged[-1][1] + 1:
            if e > merged[-1][1]:
                merged[-1] = (merged[-1][0], e)
        else:
            merged.append((s, e))
    return tuple(merged)


def bfs(m, cap):
    """Block BFS. Returns (seen: state->cumulative inc, parent: state->(p,i,j))."""
    W = W_blocks(m)
    seen = {W: 0}
    parent = {W: None}
    frontier = [W]
    while frontier:
        nxt = []
        for w in frontier:
            nb = len(w)
            base = seen[w]
            for i in range(nb):
                for j in range(nb):
                    x = w[i][0]
                    y = w[j][1]
                    if x == y or x == y + 2:
                        continue
                    inc = base + 2 * (y - x) + 2
                    if inc > cap:
                        continue
                    nw = sym_apply(w, i, j)
                    if nw is None or nw in seen:
                        continue
                    seen[nw] = inc
                    parent[nw] = (w, i, j)
                    nxt.append(nw)
        frontier = nxt
    return seen, parent


def canon_of(state, parent):
    path = []
    cur = state
    while parent[cur] is not None:
        p, i, j = parent[cur]
        path.append((i, j))
        cur = p
    path.reverse()
    return tuple(path)


def feval(f, m):
    return f[0] * m + f[1]


def schema_eval(schema, m):
    return tuple((feval(s, m), feval(e, m)) for s, e in schema)


def x1_crosscheck():
    from d2m_deep_census import census_states, blocks_of
    from s0_minnorm_theorem import candidate, norm_of
    ok = True
    # verbatim-semantics element-wise census BFS (published protocol) that
    # returns the FULL reachable state set (the published census_states
    # keeps only one example state per value).
    def census_full(m, cap):
        d = 2 * m
        k = m
        s0 = (d - k) % (2 * d)
        W = tuple(candidate(d, s0))
        mu1 = norm_of(W)
        seen = {W}
        frontier = [W]
        while frontier:
            nxt = []
            for w in frontier:
                bs = blocks_of(w)
                bottoms = sorted(set(a for a, _ in bs))
                tops = sorted(set(b for _, b in bs))
                for x in bottoms:
                    for y in tops:
                        if x == y or x - 1 == y + 1:
                            continue
                        X = tuple(sorted([t for t in w if t != x and t != y]
                                         + [x - 1, y + 1]))
                        if len(set(X)) != len(w):
                            continue
                        inc = norm_of(X) - mu1
                        if inc > cap or X in seen:
                            continue
                        seen.add(X)
                        nxt.append(X)
            frontier = nxt
        return seen
    for m in (58, 100):
        cap = 20 * m
        seen, _ = bfs(m, cap)
        theirs = census_full(m, cap)
        # absolute coords = rel - 2m: expand blocks to elements
        mine = set()
        for st in seen:
            els = []
            for s, e in st:
                els.extend(range(s, e + 1))
            mine.add(tuple(x - 2 * m for x in els))
        if mine != theirs:
            ok = False
            print(f"  X1 m={m}: MISMATCH mine={len(mine)} census={len(theirs)} "
                  f"only-mine={len(mine - theirs)} only-census={len(theirs - mine)}")
        else:
            print(f"  X1 m={m}: FULL state sets identical ({len(mine)} states)")
        my_vals = set(v for v in seen.values() if v > 0)
        W2, valstates, _, _ = census_states(m, cap)
        their_vals = set(valstates.keys())
        if my_vals != their_vals:
            ok = False
            print(f"  X1 m={m}: VALUE MISMATCH mine={len(my_vals)} census={len(their_vals)}")
        else:
            print(f"  X1 m={m}: value sets identical ({len(my_vals)} values)")
    return ok


def lockstep(m0):
    """BFS at m0 and m0+1; match states by canonical parent path.
    Returns (tree0, tree1, phi) with phi: state0 -> state1."""
    seen0, par0 = bfs(m0, 20 * m0)
    seen1, par1 = bfs(m0 + 1, 20 * (m0 + 1))
    c0 = {}
    c1 = {}
    for st in seen0:
        c0[canon_of(st, par0)] = st
    for st in seen1:
        c1[canon_of(st, par1)] = st
    if set(c0) != set(c1):
        only0 = sorted(set(c0) - set(c1))[:5]
        only1 = sorted(set(c1) - set(c0))[:5]
        raise AssertionError(f"lockstep canon mismatch at m0={m0}: "
                              f"n0={len(c0)} n1={len(c1)} only0={only0} only1={only1}")
    phi = {st: c1[c] for c, st in c0.items()}
    return (seen0, par0), (seen1, par1), phi


def extract(m0):
    (seen0, par0), (seen1, par1), phi = lockstep(m0)
    print(f"  lockstep at m0={m0}: {len(seen0)} states, canon bijection OK")
    # fit schemas
    patterns = []
    for st0, st1 in phi.items():
        assert len(st0) == len(st1), (st0, st1)
        schema = []
        for (s0, e0), (s1, e1) in zip(st0, st1):
            for a, b in ((s0, s1), (e0, e1)):
                pass
            sa = s1 - s0
            sb = s0 - sa * m0
            ea = e1 - e0
            eb = e0 - ea * m0
            assert sa * m0 + sb == s0 and sa * (m0 + 1) + sb == s1
            assert ea * m0 + eb == e0 and ea * (m0 + 1) + eb == e1
            schema.append(((sa, sb), (ea, eb)))
        schema = tuple(schema)
        # inc form
        i0 = seen0[st0]
        i1 = seen1[st1]
        c = i1 - i0
        d = i0 - c * m0
        assert c * m0 + d == i0 and c * (m0 + 1) + d == i1
        canon = list(canon_of(st0, par0))
        patterns.append({
            "tag": None,
            "schema": [[list(s), list(e)] for s, e in schema],
            "inc": [c, d],
            "canon": [list(p) for p in canon],
        })
    # dedup by schema
    by_schema = {}
    for p in patterns:
        key = json.dumps(p["schema"])
        if key in by_schema:
            raise AssertionError(f"schema collision: {key}")
        by_schema[key] = p
    print(f"  schemas fitted: {len(patterns)} (all distinct)")
    # X3: verify at m0+2
    m2 = m0 + 2
    seen2, par2 = bfs(m2, 20 * m2)
    evals = set()
    for p in patterns:
        ev = schema_eval(tuple((tuple(s), tuple(e)) for s, e in p["schema"]), m2)
        # validity of eval: blocks strictly increasing, nonempty, gaps >= 1
        valid = all(s <= e for s, e in ev) and all(ev[k][1] + 2 <= ev[k + 1][0]
                                                   for k in range(len(ev) - 1))
        if not valid:
            raise AssertionError(f"schema degenerate at m2: {p['schema']}")
        evals.add(ev)
        c, d = p["inc"]
        iv = c * m2 + d
        if iv > 20 * m2:
            raise AssertionError(f"inc above cap at m2: {p['inc']}")
        if iv != seen2.get(ev):
            raise AssertionError(f"inc mismatch at m2 for schema {p['schema']}: "
                                 f"{iv} vs {seen2.get(ev)}")
    if evals != set(seen2):
        raise AssertionError(f"X3 FAILED: evals={len(evals)} bfs2={len(seen2)}")
    print(f"  X3: schema evaluations at m0+2={m2} reproduce the reachable set "
          f"exactly ({len(evals)} states)")
    # tag
    for k, p in enumerate(patterns):
        p["tag"] = f"P{k:03d}"
    return patterns


def main():
    mlo = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    print("== X1: cross-check vs published census (m=58, 100)")
    ok = x1_crosscheck()
    if not ok:
        print("X1 FAILED")
        return 1
    print(f"== extraction at m0={mlo}")
    pats = extract(mlo)
    with open("q20_patterns.json", "w") as f:
        json.dump(pats, f, indent=1)
    # summary: inc forms
    forms = {}
    for p in pats:
        c, d = p["inc"]
        forms.setdefault((c, d), []).append(p["tag"])
    print(f"== patterns: {len(pats)}, distinct inc forms: {len(forms)}")
    over = [(c, d) for (c, d) in forms if c > 20 or (c == 20 and d > 0)]
    print(f"   forms with c>20 or (c=20,d>0): {over}")
    cs = sorted(forms)
    print(f"   inc form range: c in [{cs[0][0]},{cs[-1][0]}]")
    print("EXTRACT DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
