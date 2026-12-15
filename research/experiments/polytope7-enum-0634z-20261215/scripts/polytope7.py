#!/usr/bin/env python3
"""polytope7.py -- complete enumeration of 7-vertex 3-polytope types with all
facets triangles or rectangles (candidate Delaunay-cell combinatorial types
for rank-3 lattice on-sets with r=7; K2382 next-task (c)).

Pipeline (exact, deterministic, stdlib only, no floats):
  A. Generate ALL 3-connected graph types on n=5,6,7 vertices by Tutte
     vertex-splitting from K4 (Tutte's contraction theorem: every
     3-connected graph G != K4 has an edge whose contraction is again
     3-connected; reversing contractions gives vertex splits, so iterating
     splits from K4 reaches every 3-connected type).  Splits are generated
     one per automorphism orbit of (vertex, assignment); every candidate is
     3-connectivity-tested.
  B. Planarity by explicit Kuratowski subdivision search (exact for n<=7:
     a K5 subdivision has <=2 subdivision vertices, a K3,3 subdivision
     <=1; all are enumerated).
  C. Face structure of each planar type: a spherical cycle 2-cover (every
     edge in exactly 2 faces, every vertex link a single cycle, Euler).
     For a 3-connected planar graph the embedding is unique (Whitney), so
     the cover found is THE face lattice; dual 3-connectivity is checked
     as a consistency condition.
  D. tri/rect types (all face sizes in {3,4}) with face lattices, degree
     sequences, (F3,F4).

Validation:
  - n=5 and n=6: full brute-force over ALL labeled graphs (every edge
    count), min-degree>=3 + 3-connectivity, must reproduce exactly the
    split-generated type sets (empirical completeness check of splitting).
  - planar type counts: n=5: 2, n=6: 7, n=7: 34 (OEIS A000944).
  - simplicial type counts: n=5: 1, n=6: 2, n=7: 5 (OEIS A000109).
  - every Kuratowski-free type yields a cover; a cover on a
    Kuratowski-non-free type would contradict Kuratowski's theorem.
  - K2382's contracted-cube (2,4) and box-minus-corner (4,3) graphs must
    appear among the 7-vertex tri/rect types with matching face structure.
"""
import itertools
import json
import sys

from collections import defaultdict


def make_edges(n):
    return [(i, j) for i in range(n) for j in range(i + 1, n)]


EDGES = {n: make_edges(n) for n in (4, 5, 6, 7)}
EIDX = {n: {e: k for k, e in enumerate(EDGES[n])} for n in (4, 5, 6, 7)}
# perm tables: for each n, for each permutation, an array mapping source
# edge index -> target edge index
PERM_EDGE = {}
for _n in (4, 5, 6, 7):
    _tabs = []
    for _perm in itertools.permutations(range(_n)):
        _row = [0] * len(EDGES[_n])
        for _k, (_i, _j) in enumerate(EDGES[_n]):
            _a, _b = _perm[_i], _perm[_j]
            if _a > _b:
                _a, _b = _b, _a
            _row[_k] = EIDX[_n][(_a, _b)]
        _tabs.append((_perm, _row))
    PERM_EDGE[_n] = _tabs


class Graph:
    __slots__ = ("n", "adj", "mask", "edges", "eidx", "bits")

    def __init__(self, n, mask):
        self.n = n
        self.mask = mask
        self.edges = EDGES[n]
        self.eidx = EIDX[n]
        adj = [0] * n
        for k, (i, j) in enumerate(self.edges):
            if mask >> k & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
        self.adj = adj
        bits = []
        m = mask
        k = 0
        while m:
            if m & 1:
                bits.append(k)
            m >>= 1
            k += 1
        self.bits = bits

    def bit(self, i, j):
        return 1 << self.eidx[(i, j) if i < j else (j, i)]

    def has(self, i, j):
        return (self.mask >> self.eidx[(i, j) if i < j else (j, i)]) & 1

    def degree(self, v):
        return bin(self.adj[v]).count("1")

    def degseq(self):
        return tuple(sorted(self.degree(v) for v in range(self.n)))

    def nedges(self):
        return len(self.bits)


def canonical_form(g):
    """Minimum mask over all relabelings (all n! permutations)."""
    best = None
    bits = g.bits
    for _perm, row in PERM_EDGE[g.n]:
        m2 = 0
        for k in bits:
            m2 |= 1 << row[k]
        if best is None or m2 < best:
            best = m2
    return best


def is_connected_after_removal(adj, n, removed):
    start = None
    total = 0
    for v in range(n):
        if not (removed >> v) & 1:
            if start is None:
                start = v
            total += 1
    if start is None:
        return False
    seen = 1 << start
    stack = [start]
    cnt = 1
    while stack:
        v = stack.pop()
        nb = adj[v] & ~removed & ~seen
        while nb:
            b = nb & -nb
            seen |= b
            nb ^= b
            cnt += 1
            stack.append(b.bit_length() - 1)
    return cnt == total


def is_3connected_adj(adj, n):
    for v in range(n):
        if bin(adj[v]).count("1") < 3:
            return False
    for i in range(n):
        for j in range(i + 1, n):
            if not is_connected_after_removal(adj, n, (1 << i) | (1 << j)):
                return False
    return True


def is_3connected(g):
    return is_3connected_adj(g.adj, g.n)


def automorphism_perms(g):
    n = g.n
    adj = g.adj
    out = []
    for perm in itertools.permutations(range(n)):
        ok = True
        for i in range(n):
            ai = adj[i]
            pi = adj[perm[i]]
            for j in range(n):
                if (ai >> j) & 1 != (pi >> perm[j]) & 1:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            out.append(perm)
    return out


def gen_splits(g):
    """All 3-connected vertex splits of g, one per automorphism orbit of
    (vertex v, assignment f: N(v)->{0,1,2}); 0: neighbor stays on v,
    1: moves to the new vertex w, 2: attaches to both; edge v-w is added.
    Assignments all-0 / all-1 are skipped (the isolated side vertex has
    degree 1, never 3-connected); all-2 is kept: it is a legitimate
    reverse edge-contraction (contracting v-w returns g)."""
    n = g.n
    autos = automorphism_perms(g)
    gn = Graph(n + 1, 0)
    out = {}
    for v in range(n):
        N = [u for u in range(n) if g.adj[v] >> u & 1]
        d = len(N)
        permN = [[perm[u] for u in N] for perm in autos]
        permv = [perm[v] for perm in autos]
        processed = set()
        for assign in itertools.product((0, 1, 2), repeat=d):
            if all(a == 0 for a in assign) or all(a == 1 for a in assign):
                continue
            if (v, assign) in processed:
                continue
            for pi in range(len(autos)):
                pn = permN[pi]
                inv = {pn[i]: i for i in range(d)}
                srt = sorted(pn)
                fa = tuple(assign[inv[w]] for w in srt)
                processed.add((permv[pi], fa))
            m2 = 0
            for k, (i, j) in enumerate(g.edges):
                if g.mask >> k & 1:
                    if i == v or j == v:
                        continue
                    m2 |= 1 << gn.eidx[(i, j)]
            m2 |= gn.bit(v, n)
            for idx, u in enumerate(N):
                if assign[idx] in (0, 2):
                    m2 |= gn.bit(v, u)
                if assign[idx] in (1, 2):
                    m2 |= gn.bit(n, u)
            gg = Graph(n + 1, m2)
            if is_3connected(gg):
                out[m2] = True
    return list(out.keys())


def kuratowski_free(g):
    """Exact for n<=7: True iff no subdivision of K5 or K3,3."""
    n = g.n
    has = g.has
    verts = list(range(n))
    for six in itertools.combinations(verts, 6):
        rest = [v for v in verts if v not in six]
        for Apart in itertools.combinations(six, 3):
            A = list(Apart)
            B = [v for v in six if v not in Apart]
            if all(has(a, b) for a in A for b in B):
                return False
            if rest:
                s = rest[0]
                for ai in range(3):
                    for bi in range(3):
                        a, b = A[ai], B[bi]
                        if has(a, s) and has(s, b):
                            ok = True
                            for ai2 in range(3):
                                for bi2 in range(3):
                                    if (ai2, bi2) == (ai, bi):
                                        continue
                                    if not has(A[ai2], B[bi2]):
                                        ok = False
                                        break
                                if not ok:
                                    break
                            if ok:
                                return False
    for five in itertools.combinations(verts, 5):
        rest = [v for v in verts if v not in five]
        pairs = list(itertools.combinations(five, 2))
        if all(has(*p) for p in pairs):
            return False
        if not rest:
            continue
        for pi, (a, b) in enumerate(pairs):
            others = [p for k, p in enumerate(pairs) if k != pi]
            oth_ok = all(has(*p) for p in others)
            if oth_ok:
                for s in rest:
                    if has(a, s) and has(s, b):
                        return False
        if len(rest) >= 2:
            s1, s2 = rest
            for pi, pj in itertools.combinations(range(len(pairs)), 2):
                a1, b1 = pairs[pi]
                a2, b2 = pairs[pj]
                others = [p for k, p in enumerate(pairs)
                          if k not in (pi, pj)]
                if not all(has(*p) for p in others):
                    continue
                for (t1, t2) in ((s1, s2), (s2, s1)):
                    if (has(a1, t1) and has(t1, b1) and has(a2, t2)
                            and has(t2, b2)):
                        return False
            for pi, (a, b) in enumerate(pairs):
                others = [p for k, p in enumerate(pairs) if k != pi]
                if not all(has(*p) for p in others):
                    continue
                for (t1, t2) in ((s1, s2), (s2, s1)):
                    if has(a, t1) and has(t1, t2) and has(t2, b):
                        return False
    return True


def all_simple_cycles(g, maxlen):
    """All simple cycles (canonical rotation/reflection), length 3..maxlen."""
    n = g.n
    adj = g.adj
    cycles = set()

    def dfs(path, used):
        u = path[-1]
        s = path[0]
        if len(path) >= 3 and (adj[u] >> s) & 1:
            cyc = tuple(path)
            mi = min(cyc)
            i = cyc.index(mi)
            r = cyc[i:] + cyc[:i]
            if r[1] > r[-1]:
                r = (r[0],) + tuple(reversed(r[1:]))
            cycles.add(r)
        if len(path) >= maxlen:
            return
        nb = adj[u]
        while nb:
            b = nb & -nb
            v = b.bit_length() - 1
            nb ^= b
            if (used >> v) & 1 or v < s:
                continue
            if len(path) >= 2 and v == path[-2]:
                continue
            dfs(path + [v], used | (1 << v))

    for s in range(n):
        dfs([s], 1 << s)
    return sorted(cycles)


def face_lattice(g):
    """Face lattice of a 3-connected planar graph via Tutte's peripheral
    cycle theorem: a cycle is a face boundary iff it is induced and
    non-separating (G - V(C) connected).  Returns the list of faces, or
    None if the peripheral cycles do NOT form a spherical 2-cover (which
    would contradict kuratowski_free for a 3-connected graph)."""
    n = g.n
    cycles = all_simple_cycles(g, min(n - 1, 6))
    faces = []
    for c in cycles:
        m = len(c)
        cs = set(c)
        ok = True
        for i in range(m):
            u = c[i]
            pv = c[(i - 1) % m]
            nx = c[(i + 1) % m]
            nb = g.adj[u]
            while nb:
                b = nb & -nb
                w = b.bit_length() - 1
                nb ^= b
                if w in cs and w != pv and w != nx:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        S = 0
        for v in c:
            S |= 1 << v
        rest = ~S & ((1 << n) - 1)
        if rest == 0:
            continue
        if not is_connected_after_removal(g.adj, n, S):
            continue
        faces.append(c)
    # --- validation: exact edge 2-cover, Euler, single-cycle links ---
    cnt = defaultdict(int)
    for c in faces:
        m = len(c)
        for i in range(m):
            cnt[tuple(sorted((c[i], c[(i + 1) % m])))] += 1
    graph_edges = [tuple(sorted(g.edges[k])) for k in g.bits]
    for e in graph_edges:
        if cnt[e] != 2:
            return None
    if n - len(graph_edges) + len(faces) != 2:
        return None
    for v in range(n):
        at = []
        for c in faces:
            m = len(c)
            for i in range(m):
                if c[i] == v:
                    at.append((c, c[(i - 1) % m], c[(i + 1) % m]))
        if not at:
            return None
        byedge = defaultdict(list)
        for (f, a, b) in at:
            byedge[a].append(f)
            byedge[b].append(f)
        for u, fl in byedge.items():
            if len(fl) != 2:
                return None
        fstart = at[0][0]
        cur, prev = fstart, None
        seen = set()
        while True:
            if cur in seen:
                return None
            seen.add(cur)
            entry = next((a, b) for (f, a, b) in at if f == cur)
            a, b = entry
            nxt = None
            for u in (a, b):
                fl = byedge[u]
                others = [f for f in fl if f != cur]
                if len(fl) == 2 and others[0] != prev:
                    nxt = others[0]
            if nxt is None:
                return None
            if nxt == fstart:
                break
            prev, cur = cur, nxt
        if len(seen) != len(at):
            return None
    return faces


def dual_3connected(cover):
    """Dual graph of the cover must be simple and 3-connected (unique
    embedding of a 3-connected planar graph)."""
    F = len(cover)
    edged = defaultdict(list)
    for i, c in enumerate(cover):
        m = len(c)
        for k in range(m):
            e = tuple(sorted((c[k], c[(k + 1) % m])))
            edged[e].append(i)
    adjm = [0] * F
    for e, fl in edged.items():
        if len(fl) != 2:
            return False
        a, b = fl
        if a == b:
            return False
        adjm[a] |= 1 << b
        adjm[b] |= 1 << a
    return is_3connected_adj(adjm, F)


def brute_force_3connected_types(n):
    NE = len(EDGES[n])
    found = {}
    for E in range((3 * n) // 2, NE + 1):
        for combo in itertools.combinations(range(NE), E):
            mask = 0
            for k in combo:
                mask |= 1 << k
            g = Graph(n, mask)
            if not is_3connected(g):
                continue
            found[canonical_form(g)] = True
    return sorted(found.keys())


def main():
    log = {}
    checks = 0
    failures = []

    def chk(cond, msg):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append(msg)
            print("FAIL: " + msg, flush=True)

    # ---------- A: split generation 4 -> 5 -> 6 -> 7 ----------
    K4 = (1 << len(EDGES[4])) - 1
    types = {4: [K4]}
    for n in (5, 6, 7):
        cand = set()
        for mask in types[n - 1]:
            for m2 in gen_splits(Graph(n - 1, mask)):
                cand.add(m2)
        tset = set()
        for m2 in cand:
            tset.add(canonical_form(Graph(n, m2)))
        types[n] = sorted(tset)
        print(f"n={n}: 3-connected types by splitting: {len(types[n])} "
              f"", flush=True)
        log[f"types_3conn_{n}"] = len(types[n])

    for n in (5, 6):
        bf = brute_force_3connected_types(n)
        chk(bf == types[n],
            f"n={n}: brute force {len(bf)} types != split {len(types[n])}")
        print(f"n={n}: brute-force 3-connected types: {len(bf)} "
              f"match={bf == types[n]}", flush=True)

    # ---------- B: planarity ----------
    planar = {}
    kfree = {}
    for n in (5, 6, 7):
        pl = []
        for mask in types[n]:
            g = Graph(n, mask)
            kf = kuratowski_free(g)
            kfree[(n, mask)] = kf
            if kf:
                pl.append(mask)
        planar[n] = pl
        print(f"n={n}: planar (polytope) types: {len(pl)} "
              f"", flush=True)
    chk(len(planar[5]) == 2, f"n=5 planar {len(planar[5])} != 2 A000944")
    chk(len(planar[6]) == 7, f"n=6 planar {len(planar[6])} != 7 A000944")
    chk(len(planar[7]) == 34, f"n=7 planar {len(planar[7])} != 34 A000944")

    # ---------- C: face lattices (planar types only; Kuratowski is exact
    # for non-planar ones, and the A000944 count check covers false
    # results) ----------
    covers = {}
    for n in (5, 6, 7):
        for mask in planar[n]:
            g = Graph(n, mask)
            cover = face_lattice(g)
            chk(cover is not None,
                f"n={n} kuratowski-free but peripheral cycles fail as cover")
            if cover is not None:
                chk(dual_3connected(cover),
                    f"n={n} dual not 3-connected")
                covers[(n, mask)] = cover
        print(f"n={n}: face lattices done",
              flush=True)

    # ---------- D: classification ----------
    simplicial = {}
    trirect = {}
    for n in (5, 6, 7):
        simp = 0
        tr = []
        for mask in planar[n]:
            cover = covers[(n, mask)]
            g = Graph(n, mask)
            sizes = sorted(len(c) for c in cover)
            E = g.nedges()
            chk(n - E + len(cover) == 2, f"n={n} Euler")
            chk(all(3 <= s <= n - 1 for s in sizes), f"n={n} face sizes")
            if all(s == 3 for s in sizes):
                simp += 1
            if all(s in (3, 4) for s in sizes):
                F3 = sum(1 for s in sizes if s == 3)
                F4 = sum(1 for s in sizes if s == 4)
                chk(F3 + 2 * F4 == 2 * n - 4, f"n={n} F3+2F4 identity")
                tr.append({
                    "mask": mask, "E": E, "F3": F3, "F4": F4,
                    "degrees": sorted(g.degree(v) for v in range(n)),
                    "faces": [list(c) for c in cover],
                })
        simplicial[n] = simp
        trirect[n] = tr
        print(f"n={n}: simplicial={simp} tri/rect={len(tr)} "
              f"", flush=True)
    chk(simplicial[5] == 1, "n=5 simplicial != 1 A000109")
    chk(simplicial[6] == 2, "n=6 simplicial != 2 A000109")
    chk(simplicial[7] == 5, "n=7 simplicial != 5 A000109")

    tr7 = trirect[7]
    tr7.sort(key=lambda d: (d["F4"], d["degrees"]))
    print("\n7-vertex tri/rect types:", flush=True)
    for t in tr7:
        print(f"  (F3,F4)=({t['F3']},{t['F4']}) deg={t['degrees']}",
              flush=True)

    # ---------- E: K2382 cross-checks (graphs) ----------
    def find_in_tr7(edge_list):
        m = 0
        g7 = Graph(7, 0)
        for (i, j) in edge_list:
            m |= g7.bit(i, j)
        cf = canonical_form(Graph(7, m))
        for t in tr7:
            if t["mask"] == cf:
                return t
        return None

    cc_edges = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 3), (1, 5), (2, 4),
                (2, 5), (3, 6), (4, 6), (5, 6)]
    t = find_in_tr7(cc_edges)
    chk(t is not None, "contracted cube graph not among tri/rect types")
    if t:
        chk(t["F3"] == 2 and t["F4"] == 4, "contracted cube (F3,F4)")
        chk(t["degrees"] == [3, 3, 3, 3, 3, 3, 4], "contracted cube degrees")
    bmc_edges = [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (0, 4), (2, 4),
                 (1, 5), (2, 5), (3, 6), (4, 6), (5, 6)]
    t = find_in_tr7(bmc_edges)
    chk(t is not None, "box-minus-corner graph not among tri/rect types")
    if t:
        chk(t["F3"] == 4 and t["F4"] == 3, "box-minus-corner (F3,F4)")
        chk(t["degrees"] == [3, 3, 3, 3, 4, 4, 4], "box-minus-corner degrees")

    log["types_planar"] = {n: len(planar[n]) for n in (5, 6, 7)}
    log["simplicial"] = simplicial
    log["trirect_7"] = tr7
    log["trirect_6"] = trirect[6]
    log["trirect_5"] = trirect[5]
    log["checks"] = checks
    log["failures"] = failures
    with open("polytope7-log.json", "w") as f:
        json.dump(log, f, indent=1, sort_keys=True)
    print(f"\nchecks={checks} failures={len(failures)} "
          f"", flush=True)
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
