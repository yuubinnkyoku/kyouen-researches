"""Independent structural toolkit for W(3,5) = GQ(5,5).

Board: points = 156 one-dimensional subspaces of F_5^4 with alternating form
    B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod 5),
lines = the 156 totally isotropic 2-spaces (6 points each).

Written from scratch for this experiment (no repo code imported).  The point
labelling reproduces the canonical lexicographic labelling used by the stored
artifact research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json
(first nonzero coordinate scaled to 1, representatives sorted).
"""
import itertools
import json
import os
import time

Q = 5
RUN = os.path.dirname(os.path.abspath(__file__))


# ------------------------------------------------------------------ the form
def canon(v):
    """Canonical representative of the 1-space spanned by nonzero v."""
    for i in range(4):
        if v[i] % Q:
            inv = pow(v[i] % Q, -1, Q)
            return tuple((x * inv) % Q for x in v)
    raise ValueError("zero vector")


def Bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def build_board():
    reps = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
    idx = {r: i for i, r in enumerate(reps)}
    n = len(reps)
    lines = set()
    for i in range(n):
        u = reps[i]
        for j in range(i + 1, n):
            w = reps[j]
            if Bform(u, w):
                continue
            pts = frozenset(
                idx[canon(tuple((a * u[t] + b * w[t]) % Q for t in range(4)))]
                for a in range(Q) for b in range(Q) if a or b)
            if len(pts) == Q + 1:
                lines.add(pts)
    lines = sorted(lines, key=lambda s: sorted(s))
    bop = [[] for _ in range(n)]
    for bi, b in enumerate(lines):
        for p in b:
            bop[p].append(bi)
    return dict(reps=reps, lines=lines, bop=bop, npts=n, nb=len(lines))


BOARD = build_board()
NPTS = BOARD["npts"]
NLINES = BOARD["nb"]
REPS = BOARD["reps"]
LINES = BOARD["lines"]
BOP = BOARD["bop"]


# ------------------------------------------------------------------ helpers
def line_counts(S):
    """histogram {k: number of lines meeting S in k points}"""
    S = set(S)
    h = {}
    for L in LINES:
        k = len(S & L)
        h[k] = h.get(k, 0) + 1
    return h


def is_t_ovoid(S, t):
    S = set(S)
    return len(S) == t * NLINES // (Q + 1) and all(len(S & L) == t for L in LINES)


def survey(S):
    """summary dict for a candidate point set"""
    S = set(S)
    h = line_counts(S)
    return dict(size=len(S), line_hist={str(k): h[k] for k in sorted(h)},
                is_2ovoid=(len(S) == 52 and h == {2: 156}),
                is_3ovoid=(len(S) == 78 and h == {3: 156}),
                is_4ovoid=(len(S) == 104 and h == {4: 156}))


# ------------------------------------------------------------------ exact CIS search
def solve_cis(t, forced=(), forbidden=(), max_solutions=1, time_cap=30.0,
              node_cap=None, exclude=frozenset(), max_count=None):
    """Find 0/1 vectors x with |x cap L| = t for every line L (exact).

    Block-driven DFS with full propagation.  forced/forbidden pin points.
    Returns dict(count found, solutions, complete, nodes, timeout).
    """
    npts, nb = NPTS, NLINES
    assign = [-1] * npts
    c1 = [0] * nb
    und = [set(b) for b in LINES]
    size = [len(b) for b in LINES]
    buckets = {}
    for bi in range(nb):
        buckets.setdefault(size[bi], set()).add(bi)
    trail = []
    st = dict(count=0, solutions=[], nodes=0, complete=False, timeout=False,
              hit_node_cap=False, hit_count_cap=False, forced_conflict=False)
    t0 = time.time()
    stop = [False]

    def note(bi):
        o, nw = size[bi], len(und[bi])
        if o != nw:
            buckets[o].discard(bi)
            buckets.setdefault(nw, set()).add(bi)
            size[bi] = nw

    def setv(p, val, q):
        if assign[p] != -1:
            return assign[p] == val
        assign[p] = val
        trail.append(p)
        for bi in BOP[p]:
            if val == 1:
                c1[bi] += 1
            und[bi].discard(p)
            note(bi)
            q.append(bi)
        return True

    def prop(q):
        while q:
            bi = q.pop()
            ones, u = c1[bi], und[bi]
            if ones > t or ones + len(u) < t:
                return False
            if not u:
                continue
            if ones == t:
                for p in list(u):
                    if not setv(p, 0, q):
                        return False
            elif ones + len(u) == t:
                for p in list(u):
                    if not setv(p, 1, q):
                        return False
        return True

    def record():
        S = frozenset(i for i in range(npts) if assign[i] == 1)
        st["count"] += 1
        if S != exclude and len(st["solutions"]) < max_solutions:
            st["solutions"].append(S)
        if max_count is not None and st["count"] >= max_count:
            st["hit_count_cap"] = True
            stop[0] = True

    def dfs():
        if stop[0]:
            return
        if time.time() - t0 > time_cap:
            st["timeout"] = True
            return
        st["nodes"] += 1
        if node_cap is not None and st["nodes"] > node_cap:
            st["hit_node_cap"] = True
            return
        cur = 1
        while cur <= Q + 1 and not buckets.get(cur):
            cur += 1
        if cur > Q + 1:
            record()
            return
        bi = next(iter(buckets[cur]))
        need = t - c1[bi]
        cand = sorted(und[bi])
        mark = len(trail)
        for chosen in itertools.combinations(cand, need):
            ch = set(chosen)
            q = []
            ok = True
            for p in cand:
                if not setv(p, 1 if p in ch else 0, q):
                    ok = False
                    break
            if ok and prop(q):
                dfs()
            while len(trail) > mark:
                p = trail.pop()
                val = assign[p]
                assign[p] = -1
                for bj in BOP[p]:
                    if val == 1:
                        c1[bj] -= 1
                    und[bj].add(p)
                    note(bj)
            if stop[0] or st["timeout"] or st["hit_node_cap"]:
                return

    q0 = []
    ok = True
    for p in forced:
        if p in forbidden or not setv(p, 1, q0):
            ok = False
            break
    if ok:
        for p in forbidden:
            if not setv(p, 0, q0):
                ok = False
                break
    if ok:
        ok = prop(q0)
    if not ok:
        st["forced_conflict"] = True
        st["complete"] = True
        return st
    dfs()
    st["complete"] = (not st["timeout"] and not st["hit_node_cap"]
                      and not st["hit_count_cap"])
    st["seconds"] = round(time.time() - t0, 3)
    return st


def write_json(name, obj):
    path = os.path.join(RUN, name)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=False)
        fh.write("\n")
    return path


def load_ovoid():
    path = os.path.join(RUN, "..", "..", "cis-constant-intersection-20261201",
                        "output", "w35_ovoid.json")
    path = os.path.normpath(path)
    with open(path, "r", encoding="utf-8") as fh:
        d = json.load(fh)
    return sorted(d["points"])
