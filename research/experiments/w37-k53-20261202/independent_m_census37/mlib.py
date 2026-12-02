"""Core library for the m-ovoid census of W(3,7).

Conventions (identical to independent_ladder37/board.py):
  * points are canonical representatives of the 1-dim subspaces of F_7^4,
    sorted lexicographically (so the index of a point is reproducible);
  * the symplectic form is B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 7);
  * the lines of W(3,7) are the totally isotropic 2-spaces (400 of them,
    8 points each); the board file gives exactly these, in some order.

Everything is done with 400-bit integers (`int`), which makes
  |S cap L| = popcount(S & linemask[L])
cheap, and makes disjointness / union tests trivial.
"""
from __future__ import annotations

import itertools
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = 7
NPOINTS = 400
NISO = 400  # isotropic lines
NNONISO = 2450  # lines of PG(3,7) that are not totally isotropic
NALL = NISO + NNONISO  # 2850

BOARD_PATH = (
    HERE.parents[0]
    / "independent_ladder37"
    / "w37_board.txt"
)
PARTITION_PATH = HERE.parents[0] / "independent_m3_partitions" / "partition_2ovoids.txt"

INV = [0] + [pow(a, -1, Q) for a in range(1, Q)]


def canon(v):
    for x in v:
        if x % Q:
            f = INV[x % Q]
            return tuple((f * y) % Q for y in v)
    raise ValueError("zero vector")


def bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def build_points():
    return sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})


def build_lines_from_coords(points):
    """Rebuild the 400 isotropic lines from the form alone (no board file)."""
    index = {p: i for i, p in enumerate(points)}
    lines = set()
    n = len(points)
    for i in range(n):
        pi = points[i]
        for j in range(i + 1, n):
            if bform(pi, points[j]) != 0:
                continue
            span = set()
            for a in range(Q):
                for b in range(Q):
                    if a == 0 and b == 0:
                        continue
                    w = tuple((a * pi[k] + b * points[j][k]) % Q for k in range(4))
                    span.add(index[canon(w)])
            if len(span) == Q + 1:
                lines.add(tuple(sorted(span)))
    return sorted(lines)


def load_board_lines(path=BOARD_PATH):
    vals = list(map(int, Path(path).read_text().split()))
    n, m = vals[0], vals[1]
    width = len(vals[2:]) // m
    body = vals[2:]
    assert n == NPOINTS and m == NISO, (n, m)
    return [tuple(body[i * width:(i + 1) * width]) for i in range(m)]


def point_lines(npoints, lines):
    pl = [[] for _ in range(npoints)]
    for li, L in enumerate(lines):
        for p in L:
            pl[p].append(li)
    return pl


def non_isotropic_lines(points, iso_set, cache=None):
    """All 2450 non-isotropic lines of PG(3,7) as sorted 8-tuples."""
    if cache is not None and Path(cache).exists():
        data = json.loads(Path(cache).read_text())
        return [tuple(L) for L in data]
    index = {p: i for i, p in enumerate(points)}
    out = []
    n = len(points)
    for i in range(n):
        pi = points[i]
        used = set()
        for j in range(i + 1, n):
            if j in used:
                continue
            pj = points[j]
            if bform(pi, pj) == 0:
                continue
            span = set()
            for a in range(Q):
                for b in range(Q):
                    if a == 0 and b == 0:
                        continue
                    w = tuple((a * pi[k] + b * pj[k]) % Q for k in range(4))
                    span.add(index[canon(w)])
            L = tuple(sorted(span))
            assert len(L) == Q + 1
            for x in L:
                used.add(x)
            if L[0] != i:
                continue
            if L not in iso_set:
                out.append(L)
    out.sort()
    if cache is not None:
        Path(cache).write_text(json.dumps([list(L) for L in out]))
    return out


# --------------------------------------------------------------------------
# spread
# --------------------------------------------------------------------------

def build_spread(lines, point_lines_, seed=0, attempts=400):
    """Greedy (most-constrained-point-first) spread: partition the 400 points
    into 50 pairwise disjoint lines.  Restarts with different tie-breaking."""
    for att in range(attempts):
        rng = random.Random(seed * 10007 + att)
        used = [False] * NPOINTS
        spread = []
        ok = True
        for _ in range(50):
            best_cands = None
            best_p = -1
            for p in range(NPOINTS):
                if used[p]:
                    continue
                cands = [li for li in point_lines_[p] if all(not used[q] for q in lines[li])]
                if not cands:
                    ok = False
                    break
                if best_cands is None or len(cands) < len(best_cands):
                    best_cands = cands
                    best_p = p
                    if len(cands) == 1:
                        break
            if not ok:
                break
            li = best_cands[rng.randrange(len(best_cands))]
            spread.append(lines[li])
            for q in lines[li]:
                used[q] = True
        if ok and all(used) and len(spread) == 50:
            return spread, att
    return None, -1


class Setup:
    """All static data needed by the tabu search, for one fixed spread."""

    def __init__(self, lines, spread, m):
        self.lines = lines
        self.spread = spread
        self.m = m
        self.spread_set = {tuple(sorted(L)) for L in spread}
        self.linemask = [sum(1 << p for p in L) for L in lines]
        self.iso_linemask = list(self.linemask)
        self.class_of = [0] * NPOINTS
        for k, L in enumerate(spread):
            for p in L:
                self.class_of[p] = k
        # non-spread lines through each point, grouped per spread class
        pl = point_lines(NPOINTS, lines)
        self.pl = pl
        self.nonspread = [
            li for li, L in enumerate(lines) if tuple(sorted(L)) not in self.spread_set
        ]
        self.is_nonspread = [False] * len(lines)
        for li in self.nonspread:
            self.is_nonspread[li] = True
        # L7[k][i] = lines (ids) through local point i of class k, non-spread
        self.L7 = [[[li for li in pl[p] if self.is_nonspread[li]] for p in L] for L in spread]
        for k in range(50):
            for i in range(8):
                assert len(self.L7[k][i]) == 7
        # full-line masks of the *non-isotropic* lines are added later
        self.iso_ids = [li for li in range(len(lines)) if not self.is_nonspread[li]]
        assert len(self.iso_ids) == 50


def popcount(x):
    return bin(x).count("1")


def histogram(S, linemasks):
    return [sum(1 for M in linemasks if popcount(S & M) == j) for j in range(Q + 1)]


# --------------------------------------------------------------------------
# tabu / min-conflicts search on the spread CSP
# --------------------------------------------------------------------------

def tabu_search(setup, deadline, rng, n_max=200, seeds=(), patience=400, log=None):
    """Search for m-ovoids.  Returns list of (bitmask, iteration) found.

    Energy  E = sum over the 350 non-spread lines of (c_L - m)^2.
    A move picks one spread class and replaces its m points by another m-subset.
    Because a non-spread line meets each spread class in at most one point, the
    energy change of a move is an additive function of the chosen point set:
        delta(B) = sum_{i in B} w_i + sum_{i not in B} Sr_i
    so the optimal subset of a class is simply the m smallest w_i.
    """
    m = setup.m
    ADD = [0] * 9
    REM = [0] * 9
    for c in range(9):
        ADD[c] = (c + 1 - m) ** 2 - (c - m) ** 2
        REM[c] = (c - 1 - m) ** 2 - (c - m) ** 2
    L7 = setup.L7
    spread = setup.spread
    nonspread = setup.nonspread
    lines = setup.lines

    masks = [mm for mm in range(256) if popcount(mm) == m]
    popc = [popcount(mm) for mm in range(256)]

    n = 400
    c = [0] * n
    x = [0] * 50
    for k in range(50):
        x[k] = masks[rng.randrange(len(masks))]
        for i in range(8):
            if (x[k] >> i) & 1:
                for li in L7[k][i]:
                    c[li] += 1
    E = 0
    for li in nonspread:
        E += (c[li] - m) ** 2

    found = []
    seen = set()
    tabu = [0] * 50
    best_E = E
    last_improve = 0
    step = 0

    # seeded configurations
    seed_list = list(seeds)
    if seed_list:
        _apply_seed(setup, c, x, seed_list[rng.randrange(len(seed_list))], rng)
        E = sum((c[li] - m) ** 2 for li in nonspread)
        best_E = E

    while step < 10 ** 9:
        step += 1
        if (step & 31) == 0:
            import time
            if time.time() > deadline:
                break
        best = None
        bestk = -1
        for k in range(50):
            Lk = L7[k]
            Sa = [0] * 8
            Sr = [0] * 8
            for i in range(8):
                s = 0
                r = 0
                for li in Lk[i]:
                    ci = c[li]
                    s += ADD[ci]
                    r += REM[ci]
                Sa[i] = s
                Sr[i] = r
            base = Sr[0] + Sr[1] + Sr[2] + Sr[3] + Sr[4] + Sr[5] + Sr[6] + Sr[7]
            w = [Sa[i] - Sr[i] for i in range(8)]
            order = sorted(range(8), key=lambda i: w[i])
            take = order[:m]
            delta = base
            for i in take:
                delta += w[i]
            if tabu[k] > step and delta >= 0:
                continue
            if best is None or delta < best or (delta == best and rng.random() < 0.3):
                best = delta
                bestk = k
        if bestk < 0:
            bestk = rng.randrange(50)
            best = 0
        k = bestk
        Lk = L7[k]
        w = []
        for i in range(8):
            s = sum(ADD[c[li]] for li in Lk[i])
            r = sum(REM[c[li]] for li in Lk[i])
            w.append(s - r)
        order = sorted(range(8), key=lambda i: w[i])
        take = order[:m]
        newmask = 0
        for i in take:
            newmask |= 1 << i
        old = x[k]
        if newmask != old:
            removed = old & ~newmask
            added = newmask & ~old
            for i in range(8):
                if (removed >> i) & 1:
                    for li in Lk[i]:
                        c[li] -= 1
                elif (added >> i) & 1:
                    for li in Lk[i]:
                        c[li] += 1
            x[k] = newmask
            tabu[k] = step + 5 + rng.randrange(8)
        E = sum((c[li] - m) ** 2 for li in nonspread)
        if E == 0:
            S = 0
            for kk in range(50):
                for i in range(8):
                    if (x[kk] >> i) & 1:
                        S |= 1 << spread[kk][i]
            if S not in seen:
                seen.add(S)
                found.append((S, step))
                if len(found) >= n_max:
                    break
            # perturb and continue: random kicks on a few classes
            nk = 3 + rng.randrange(6)
            for _ in range(nk):
                kk = rng.randrange(50)
                newm = masks[rng.randrange(len(masks))]
                oldm = x[kk]
                if newm == oldm:
                    continue
                for i in range(8):
                    if ((oldm >> i) & 1) and not ((newm >> i) & 1):
                        for li in L7[kk][i]:
                            c[li] -= 1
                    elif ((newm >> i) & 1) and not ((oldm >> i) & 1):
                        for li in L7[kk][i]:
                            c[li] += 1
                x[kk] = newm
            E = sum((c[li] - m) ** 2 for li in nonspread)
            best_E = E
            last_improve = step
            continue
        if E < best_E:
            best_E = E
            last_improve = step
        elif step - last_improve > patience:
            # kick
            nk = 4 + rng.randrange(8)
            for _ in range(nk):
                kk = rng.randrange(50)
                newm = masks[rng.randrange(len(masks))]
                oldm = x[kk]
                if newm == oldm:
                    continue
                for i in range(8):
                    if ((oldm >> i) & 1) and not ((newm >> i) & 1):
                        for li in L7[kk][i]:
                            c[li] -= 1
                    elif ((newm >> i) & 1) and not ((oldm >> i) & 1):
                        for li in L7[kk][i]:
                            c[li] += 1
                x[kk] = newm
            E = sum((c[li] - m) ** 2 for li in nonspread)
            best_E = E
            last_improve = step
    return found


def _apply_seed(setup, c, x, S, rng):
    """Overwrite the configuration x by the m-ovoid S, restricted to the spread."""
    m = setup.m
    spread = setup.spread
    for k in range(50):
        members = [i for i in range(8) if (S >> spread[k][i]) & 1]
        assert len(members) == m, (k, len(members), m)
        nm = 0
        for i in members:
            nm |= 1 << i
        old = x[k]
        if nm == old:
            continue
        for i in range(8):
            if ((old >> i) & 1) and not ((nm >> i) & 1):
                for li in setup.L7[k][i]:
                    c[li] -= 1
            elif ((nm >> i) & 1) and not ((old >> i) & 1):
                for li in setup.L7[k][i]:
                    c[li] += 1
        x[k] = nm


# --------------------------------------------------------------------------
# group action
# --------------------------------------------------------------------------

def point_perm(points, a):
    """Permutation of the point set induced by the symplectic transvection tau_a."""
    index = {p: i for i, p in enumerate(points)}
    perm = [0] * NPOINTS
    for i, p in enumerate(points):
        b = bform(p, a)
        w = tuple((p[j] + b * a[j]) % Q for j in range(4))
        perm[i] = index[canon(w)]
    return perm


def apply_perm(S, perm):
    out = 0
    i = 0
    T = S
    while T:
        if T & 1:
            out |= 1 << perm[i]
        T >>= 1
        i += 1
    return out


def check_perm_preserves_lines(perm, lines):
    line_set = {sum(1 << p for p in L) for L in lines}
    return all(apply_perm(L, perm) in line_set for L in line_set)
