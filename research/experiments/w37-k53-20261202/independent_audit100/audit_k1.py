"""Audit of K1513 (K(1) witness, H structure/spectrum, q=7 spread). Fresh code."""
import json
import time
from pathlib import Path

import numpy as np

from board import Board, canon, form

ROOT = Path(__file__).resolve().parents[4]           # repo root
WIT = ROOT / "research/experiments/w37-k53-20261202/independent_k1/witness.json"
BOARD7 = ROOT / "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt"
SPREAD = ROOT / "research/experiments/w37-k53-20261202/independent_dfs/spread_w37.txt"

_BCACHE = {}


def get_board(q):
    if q not in _BCACHE:
        _BCACHE[q] = Board(q)
    return _BCACHE[q]


def load_board_file(path):
    toks = Path(path).read_text(encoding="utf-8").split()
    n, nl = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    per = len(vals) // nl
    lines = [tuple(sorted(vals[i * per:(i + 1) * per])) for i in range(nl)]
    return n, lines


def check_board_file(n, lines, q):
    per = {len(L) for L in lines}
    cnt = [0] * n
    for L in lines:
        for p in L:
            cnt[p] += 1
    adj = [set() for _ in range(n)]
    for L in lines:
        for a in L:
            adj[a].update(L)
    for a in range(n):
        adj[a].discard(a)
    lam, mu = set(), set()
    for u in range(n):
        for v in range(u + 1, n):
            c = len(adj[u] & adj[v])
            (lam if v in adj[u] else mu).add(c)
    return dict(n=n, nlines=len(lines), line_sizes=per, point_degrees=set(cnt),
                lambda_set=lam, mu_set=mu,
                n_coll_pairs=sum(len(adj[u]) for u in range(n)) // 2)


def greedy_spread(b):
    """independent construction of a spread: DFS for n//(q+1) disjoint lines."""
    need = b.n // (b.q + 1)
    used = set()
    chosen = []

    def dfs(idx):
        if len(chosen) == need:
            return True
        for li in range(idx, b.nlines):
            L = b.lines[li]
            if any(p in used for p in L):
                continue
            chosen.append(li)
            used.update(L)
            if dfs(li + 1):
                return True
            for p in L:
                used.discard(p)
            chosen.pop()
        return False

    ok = dfs(0)
    return ok, chosen[:], need


def main():
    out = {}
    b = get_board(7)
    q = 7

    # ---------- 1. 33-point witness ----------
    wit = json.loads(WIT.read_text(encoding="utf-8"))
    coords = [tuple(c) for c in wit["witness_point_coordinates"]]
    W = sorted({b.point_of(c) for c in coords})
    pairs = [(u, v) for i, u in enumerate(W) for v in W[i + 1:]]
    bad = [(u, v) for (u, v) in pairs if b.collinear(u, v)]
    hist = [0] * (q + 2)
    for L in b.lines:
        hist[sum(1 for p in L if p in set(W))] += 1
    out["witness"] = dict(n_raw=len(coords), n_distinct=len(W),
                          n_pairs=len(pairs), n_collinear_pairs=len(bad),
                          hist={i: hist[i] for i in range(len(hist)) if hist[i]},
                          partial_ovoid=(len(bad) == 0),
                          size=len(W),
                          contains_p0=(b.point_of([1, 0, 0, 0]) in W))
    print("witness:", out["witness"], flush=True)

    # ---------- 2. H : 343 vertices ----------
    p0 = b.point_of([1, 0, 0, 0])
    Hv = [u for u in range(b.n) if u != p0 and not b.collinear(p0, u)]
    assert len(Hv) == 343, len(Hv)
    hv = set(Hv)
    degs = [sum(1 for v in b.adj[u] if v in hv) for u in Hv]
    edges = sum(degs) // 2
    pos = {u: i for i, u in enumerate(Hv)}
    A = np.zeros((len(Hv), len(Hv)))
    for i, u in enumerate(Hv):
        for v in b.adj[u]:
            if v in hv:
                A[i, pos[v]] = 1.0
    ev = np.linalg.eigvalsh(A)
    spec = {}
    for x in np.round(ev, 6):
        key = round(float(x), 6)
        spec[key] = spec.get(key, 0) + 1
    out["H"] = dict(n=len(Hv), edges=edges, degrees=sorted(set(degs)),
                    regular=len(set(degs)) == 1,
                    spectrum={str(k): v for k, v in sorted(spec.items())})
    print("H:", out["H"], flush=True)

    # ---------- 3. Heisenberg Cayley structure ----------
    # affine model: point (a,1,b,c) <-> triple (a,b,c); adjacency B(u,v)=0
    tri = {}
    for u in Hv:
        v4 = b.points[u]
        assert v4[1] % q != 0
        ic = pow(v4[1], q - 2, q)
        vv = tuple((ic * x) % q for x in v4)
        assert vv[1] == 1
        tri[u] = (vv[0], vv[2], vv[3])
    assert len(set(tri.values())) == 343, len(set(tri.values()))

    def gmul(g, h):
        a, bb, cc = g
        ap, bp, cp = h
        return ((a + ap + bb * cp - cc * bp) % q, (bb + bp) % q, (cc + cp) % q)

    def ginv(g):
        return ((-g[0]) % q, (-g[1]) % q, (-g[2]) % q)

    S = {(0, bb, cc) for bb in range(q) for cc in range(q)} - {(0, 0, 0)}
    mism = 0
    checked = 0
    for i, u in enumerate(Hv):
        for v in Hv[i + 1:]:
            g = gmul(ginv(tri[u]), tri[v])
            inS = (g in S)
            col = b.collinear(u, v)
            checked += 1
            if inS != col:
                mism += 1
    # also check group axioms on the affine triples
    assoc = 0
    for g in tri.values():
        for h in tri.values():
            for k in list(tri.values())[:1]:
                if gmul(gmul(g, h), k) != gmul(g, gmul(h, k)):
                    assoc += 1
    ident = all(gmul(g, (0, 0, 0)) == g and gmul((0, 0, 0), g) == g
                for g in tri.values())
    out["cayley"] = dict(pairs_checked=checked, mismatches=mism,
                         assoc_failures=assoc, identity_ok=ident,
                         connection_set_size=len(S), expected=48,
                         note="G = {(a,b,c)} with (a,b,c)(a',b',c')="
                              "(a+a'+bc'-cb', b+b', c+c'); S = {(0,b,c) != 0}")
    print("cayley:", out["cayley"], flush=True)

    # ---------- 4. q=7 spread ----------
    n, lines = load_board_file(BOARD7)
    bf = check_board_file(n, lines, q)
    sp_lines = [int(x) for x in SPREAD.read_text(encoding="utf-8").split()]
    cover = {}
    disj = True
    for li in sp_lines:
        L = set(bf["n"], ) if False else set(lines[li])
        for p in L:
            if p in cover:
                disj = False
            cover[p] = li
    out["board_file"] = bf
    out["spread"] = dict(n_lines=len(sp_lines), distinct=len(set(sp_lines)),
                         disjoint=disj, n_points_covered=len(cover),
                         partitions=(len(cover) == n and disj),
                         line_sizes=sorted({len(lines[li]) for li in sp_lines}))
    print("spread(file):", out["spread"], flush=True)

    # own construction attempt: randomized greedy (weak heuristic, no claim either way)
    import random
    rng = random.Random(1)
    need = b.n // (q + 1)
    best = 0
    for _ in range(200):
        order = list(range(b.nlines))
        rng.shuffle(order)
        used, chosen = set(), []
        for li in order:
            L = b.lines[li]
            if any(p in used for p in L):
                continue
            chosen.append(li)
            used.update(L)
            if len(chosen) == need:
                break
        best = max(best, len(used))
    out["spread_own"] = dict(note="randomized greedy over shuffled line orders",
                             best_points_covered=best, need_points=b.n,
                             found=(best == b.n))
    print("spread(own greedy):", out["spread_own"], flush=True)

    Path("k1_results.json").write_text(json.dumps(out, indent=1, default=str),
                                       encoding="utf-8")
    print("wrote k1_results.json")


if __name__ == "__main__":
    main()
