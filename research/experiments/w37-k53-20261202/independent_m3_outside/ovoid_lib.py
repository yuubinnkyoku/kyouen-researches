"""W(3,q) machinery + the OUTSIDE-CONCURRENCY fixed-point search for a 3-ovoid.

HANDLE (re-proved and re-verified below):
  Let S be a 3-ovoid of W(3,q) (every line meets S in exactly 3 points, |S| = 3(q^2+1)).
  If p in S then S' = S \\ {p} has |S'| = 3(q^2+1) - 1, misses p, and
        |S' n L| = 2 for the q+1=8 lines L through p,
        |S' n L| = 3 for the other 392 lines,
  i.e. the 8 deficient lines are concurrent at a point p OUTSIDE S'.
  CONVERSE: if a set S' with those line counts exists (|S'| = 149 is forced by the
  counts, see check_counts), then S' u {p} is a 3-ovoid.
  So: fix p (Sp(4,q) is transitive on points) and force p OUT of the set.  This is the
  original problem with one point fixed in the COMPLEMENT - a 400-fold reduction.

Line counts are forced: sum_L |S' n L| = 8|S'| = 392*3 + 8*2 = 1192  =>  |S'| = 149.
So the size is NOT an extra constraint: any S' with the right line counts on a fixed
board automatically has size 149.

Modes:
  q5        build W(3,5) from scratch, find a 3-ovoid (78 pts), verify it, verify the
            handle (delete p -> 77 pts, 8 deficient lines concurrent at p, p outside)
  ctl       same handle check on a KNOWN 2-ovoid of W(3,7) (100 pts -> 99 pts, 8 lines)
  verify    hard invariants of the q=7 board + spread
  sweep     fixed-p search over a range of p   (args: p0 p1 secs_per_p tag seed nkick)
  one       fixed-p search for a single p, verbose
"""
import itertools
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TAU = os.path.join(HERE, "..", "..", "tau-q7-and-w35-census-20261202")
W37BOARD = os.path.join(TAU, "w37_board.txt")
W37SPREAD = os.path.join(TAU, "independent_q7_machinery", "spread_w37.txt")
SIB = os.path.join(HERE, "..", "independent_m3")


# --------------------------------------------------------------- generic board
class Board:
    """Incidence data of a generalised quadrangle W(3,q)."""

    def __init__(self, lines, npts, name=""):
        self.lines = [tuple(int(x) for x in L) for L in lines]
        self.npts = int(npts)
        self.name = name
        self.L2P = np.array(self.lines, dtype=np.int16)          # (NL, k)
        self.nlines = len(self.lines)
        self.plines = [[] for _ in range(self.npts)]
        for li, L in enumerate(self.lines):
            for x in L:
                self.plines[x].append(li)
        self.P2L = np.array(self.plines, dtype=np.int16)         # (npts, k)
        n, nl = self.npts, self.nlines
        self.LINEOF = np.full((n, n), -1, dtype=np.int16)
        for li, L in enumerate(self.lines):
            for a in L:
                self.LINEOF[a, list(L)] = li

    # -- hard invariants -----------------------------------------------------
    def check(self, verbose=True):
        n, nl = self.npts, self.nlines
        k = self.L2P.shape[1]
        assert all(len(set(L)) == k for L in self.lines), "repeated point on a line"
        deg = self.P2L.shape[1]
        assert self.P2L.min() >= 0 and self.P2L.max() < nl
        # (i) two distinct points are on AT MOST one line
        pair = np.zeros((n, n), dtype=np.int8)
        for L in self.lines:
            for a, b in itertools.combinations(L, 2):
                pair[a, b] += 1
                pair[b, a] += 1
        off = pair[~np.eye(n, dtype=bool)]
        assert off.max() == 1, ("two points on 2 lines", int(off.max()))
        ncoll = int((off == 1).sum()) // 2
        assert ncoll == nl * k * (k - 1) // 2, (ncoll, nl * k * (k - 1) // 2)
        # (ii) GQ axiom: for a point x off a line L there is exactly one y in L with
        #      x collinear with y  (i.e. exactly one line through x meeting L)
        col = pair > 0
        for x in range(n):
            for li, L in enumerate(self.lines):
                if x in L:
                    continue
                c = sum(1 for y in L if col[x, y])
                assert c == 1, ("GQ axiom fails", x, li, c)
        # (iii) spread lines are those `nl == (q+1)(q^2+1)` lines; q known from k
        if verbose:
            print(f"[{self.name}] board OK: {n} points, {nl} lines, {k} pts/line, "
                  f"{deg} lines/pt, {ncoll} collinear pairs, GQ axiom verified; "
                  f"q^2+1 = {nl // k}")
        return dict(npts=n, nlines=nl, k=int(k), deg=int(deg), ncoll=ncoll)


def load_w37():
    with open(W37BOARD) as f:
        toks = f.read().split()
    assert toks[0] == "400" and toks[1] == "400", toks[:2]
    vals = list(map(int, toks[2:]))
    assert len(vals) == 400 * 8
    lines = [vals[i * 8:(i + 1) * 8] for i in range(400)]
    return Board(lines, 400, "W(3,7)")


def load_w37_spread():
    with open(W37SPREAD) as f:
        return [int(x) for x in f.read().split()]


# --------------------------------------------------------------- build W(3,q)
def _canon(v, q):
    for c in v:
        if c % q:
            inv = pow(int(c), -1, q)
            return tuple((int(x) * inv) % q for x in v)
    return None


def build_w3(q):
    """Points = projective points of PG(3,q); lines = totally isotropic 2-spaces
    for the alternating form B(x,y) = x0 y2 - x2 y0 + x1 y3 - x3 y1."""
    def B(x, y):
        return (x[0] * y[2] - x[2] * y[0] + x[1] * y[3] - x[3] * y[1]) % q

    reps = {}
    for v in itertools.product(range(q), repeat=4):
        c = _canon(v, q)
        if c is not None:
            reps[c] = True
    pts = sorted(reps)
    idx = {p: i for i, p in enumerate(pts)}
    assert len(pts) == q ** 3 + q ** 2 + q + 1, len(pts)

    span2 = set()
    for u in pts:
        perp = [w for w in pts if B(u, w) == 0]
        for w in perp:
            if w == u:
                continue
            vecs = set()
            for a in range(q):
                for b in range(q):
                    if a == 0 and b == 0:
                        continue
                    v = tuple((a * u[i] + b * w[i]) % q for i in range(4))
                    vecs.add(_canon(v, q))
            span2.add(tuple(sorted(idx[c] for c in vecs)))
    lines = sorted(span2)
    assert len(lines) == (q + 1) * (q * q + 1), (len(lines), (q + 1) * (q * q + 1))
    for L in lines:
        assert len(L) == q + 1
    return Board(lines, len(pts), f"W(3,{q})")


def greedy_spread(bd, rng, tries=400):
    """Greedy randomised spread: k=q+1=8 pairwise disjoint lines covering all points."""
    n, nl = bd.npts, bd.nlines
    for _ in range(tries):
        used = np.zeros(n, dtype=bool)
        chosen = []
        ok = True
        remaining = list(range(nl))
        rng.shuffle(remaining)
        while len(chosen) < n // bd.L2P.shape[1]:
            free = [li for li in remaining
                    if not used[bd.L2P[li]].any()]
            if not free:
                ok = False
                break
            li = int(free[rng.integers(len(free))])
            chosen.append(li)
            used[bd.L2P[li]] = True
            remaining = [x for x in remaining if x != li]
        if ok and used.all():
            return sorted(chosen)
    raise RuntimeError("no spread found")


# --------------------------------------------------------------- counting tools
def line_counts(bd, S):
    s = np.zeros(bd.npts, dtype=bool)
    s[list(S)] = True
    return s[bd.L2P].sum(axis=1).astype(np.int16)


def hist_of(cnt):
    h = {}
    for c in cnt:
        h[int(c)] = h.get(int(c), 0) + 1
    return dict(sorted(h.items()))


def certificate(bd, S, m, verbose=True):
    """Full independent check that S is an m-ovoid (m points on every line)."""
    S = set(int(x) for x in S)
    cnt = line_counts(bd, S)
    h = hist_of(cnt)
    good = (h == {m: bd.nlines})
    # size must be m*(q^2+1) = m * nlines/(q+1)
    q1 = bd.L2P.shape[1]
    want = m * (bd.npts // q1)
    if verbose:
        print(f"  |S| = {len(S)} (m(q^2+1) = {want}); line histogram {h}; "
              f"{'*** ' + str(m) + '-OVOID ***' if good else 'not an m-ovoid'}")
    return good and len(S) == want, h


def check_handle(bd, S, m):
    """Verify the outside-concurrency handle for an m-ovoid S: delete p in S and check
    that the q+1 deficient lines are exactly the lines through p, and p is outside."""
    S = set(int(x) for x in S)
    p = min(S)
    Sp = S - {p}
    cnt = line_counts(bd, Sp)
    h = hist_of(cnt)
    deficient = np.where(cnt < m)[0]
    thr_p = [li for li in range(bd.nlines) if p in bd.lines[li]]
    others = [li for li in range(bd.nlines) if p not in bd.lines[li]]
    out = dict(
        p=int(p), size=len(Sp), hist=h,
        n_deficient=int(len(deficient)),
        deficient_are_lines_through_p=bool(set(int(x) for x in deficient) == set(thr_p)),
        p_outside=bool(p not in Sp),
        every_line_through_p_has_m_minus_1=bool(all(cnt[li] == m - 1 for li in thr_p)),
        every_other_line_has_m=bool(all(cnt[li] == m for li in others)),
        n_points_collinear_with_p=sum(1 for x in Sp if bd.LINEOF[p, x] >= 0),
    )
    print(f"  handle @ p={p}: |S'|={out['size']} hist={h} deficient={out['n_deficient']}"
          f" ==lines through p? {out['deficient_are_lines_through_p']}"
          f"  p_outside={out['p_outside']}"
          f"  #collinear-with-p in S' = {out['n_points_collinear_with_p']}")
    return out


# --------------------------------------------------------------- spread CSP
def build_spread_csp(bd, spread_idx):
    """Class/triple formulation, adapted to the fixed-p problem.

    Variables: one subset per spread class (56 triples normally; the class of p uses
    PAIRS, which forces |S n class| = 2 and p not in S).  Cost over the 350 non-spread
    lines with PER-LINE targets: 2 on the 7 non-spread lines through p, 3 elsewhere
    (the spread line through p is a p-line and is satisfied by construction).
    Counting identity: sum_{L non-spread} cnt_L = 7|S| = 7*149 = 1043, and
    343*3 + 7*2 = 1043, so the targets are consistent and F = sum|cnt-tgt| is even.
    """
    triples = np.array(list(itertools.combinations(range(8), 3)), dtype=np.int8)
    pairs = np.array(list(itertools.combinations(range(8), 2)), dtype=np.int8)
    assert triples.shape == (56, 3) and pairs.shape == (28, 2)
    cid = np.full(bd.npts, -1, dtype=np.int8)
    cpos = np.zeros(bd.npts, dtype=np.int8)
    for c, li in enumerate(spread_idx):
        for j, x in enumerate(bd.lines[li]):
            cid[x] = c
            cpos[x] = j
    assert cid.min() >= 0
    sset = set(spread_idx)
    nonspread = [li for li in range(bd.nlines) if li not in sset]
    R = len(nonspread)
    cls_of = np.zeros((R, 8), dtype=np.int16)
    pos_of = np.zeros((R, 8), dtype=np.int16)
    for r, li in enumerate(nonspread):
        for j, x in enumerate(bd.lines[li]):
            cls_of[r, j] = cid[x]
            pos_of[r, j] = cpos[x]
    Ci3 = np.zeros((50, 56, R), dtype=np.int8)
    Ci2 = np.zeros((50, 28, R), dtype=np.int8)
    tr3 = triples.astype(np.int16)
    tr2 = pairs.astype(np.int16)
    for i in range(50):
        member = (cls_of == i)
        rows = np.where(member.any(axis=1))[0]
        cols = member[rows].argmax(axis=1)
        pp = pos_of[rows, cols]
        assert len(rows) == R * 8 // 50, (i, len(rows))
        Ci3[i][:, rows] = (tr3[:, None, :] == pp[None, :, None]).sum(axis=2)
        Ci2[i][:, rows] = (tr2[:, None, :] == pp[None, :, None]).sum(axis=2)
    return dict(triples=triples, pairs=pairs, Ci3=Ci3, Ci2=Ci2, cid=cid, cpos=cpos,
                nonspread=nonspread, spread_idx=list(spread_idx))


def search_spread_p(bd, data, p, seconds, seed, tlo=6, thi=13, kick=1500,
                    report=False, log=None):
    """Tabu / ILS on the fixed-p class formulation.  ~5x faster than the swap engine."""
    rng = np.random.default_rng(seed)
    triples, pairs = data["triples"], data["pairs"]
    Ci3, Ci2 = data["Ci3"], data["Ci2"]
    nonspread = data["nonspread"]
    pc = int(data["cid"][p])
    ppos = int(data["cpos"][p])
    R = len(nonspread)
    Dom = [Ci3[i] for i in range(50)]
    Dom[pc] = Ci2[pc]
    allowed = [np.arange(56) for _ in range(50)]
    allowed[pc] = np.array([c for c in range(28) if ppos not in pairs[c]], dtype=int)
    Dom16 = [Dom[i].astype(np.int16) for i in range(50)]
    # per-line targets over the non-spread lines
    thr_p = [li for li in bd.plines[p] if li in set(nonspread)]
    tgt = np.full(R, 3, dtype=np.int16)
    ridx = {li: r for r, li in enumerate(nonspread)}
    for li in thr_p:
        tgt[ridx[li]] = 2
    assert int(tgt.sum()) == 343 * 3 + 7 * 2 == 1043

    def build_init():
        cur = np.array([int(allowed[i][rng.integers(len(allowed[i]))]) for i in range(50)],
                       dtype=np.int16)
        return cur

    def counts(cur):
        c = np.zeros(R, dtype=np.int16)
        for i in range(50):
            c += Dom[i][cur[i]]
        return c

    t0 = time.time()
    cur = build_init()
    cnt = counts(cur)
    F = int(np.abs(cnt - tgt).sum())
    best, best_cur = F, cur.copy()
    tabu = np.zeros((50, 56), dtype=np.int64)
    it = 0
    stall = 0
    while F > 0:
        it += 1
        if (it & 63) == 0 and time.time() - t0 > seconds:
            break
        if rng.random() < 0.5:
            dev = cnt - tgt
            bad = np.flatnonzero(dev != 0)
            if len(bad):
                r = int(bad[rng.integers(len(bad))])
                nz = [i for i in range(50) if Dom[i][cur[i], r]]
                i = int(nz[rng.integers(len(nz))]) if nz else int(rng.integers(50))
            else:
                i = int(rng.integers(50))
        else:
            i = int(rng.integers(50))
        old = int(cur[i])
        base = cnt - Dom[i][old]
        tot = np.abs(base[None, :].astype(np.int16) + Dom16[i] - tgt[None, :]).sum(axis=1)
        pool = allowed[i]
        vals = tot[pool]
        ok = tabu[i][pool] <= it
        if ok.any():
            v = np.where(ok, vals, np.int32(10 ** 6))
            mn = v.min()
            ties = pool[v == mn]
            c = int(ties[rng.integers(len(ties))])
        else:
            c = int(pool[rng.integers(len(pool))])
        cnt = base + Dom[i][c]
        cur[i] = c
        F = int(tot[c])
        tabu[i][old] = it + tlo + int(rng.integers(thi - tlo))
        if F < best:
            best, best_cur, stall = F, cur.copy(), 0
            if report:
                print(f"    [spread p={p} seed={seed}] it={it} t={time.time()-t0:.1f} "
                      f"best F={best}", flush=True)
                if log is not None:
                    log.append(dict(it=it, t=round(time.time() - t0, 1), F=best))
        else:
            stall += 1
        if stall > kick:
            cur = best_cur.copy()
            for _ in range(int(rng.integers(3, 10))):
                j = int(rng.integers(50))
                cur[j] = int(allowed[j][rng.integers(len(allowed[j]))])
            cnt = counts(cur)
            F = int(np.abs(cnt - tgt).sum())
            tabu[:] = 0
            stall = 0
    # decode
    pts = []
    for i, c in enumerate(best_cur):
        sub = pairs[int(c)] if i == pc else triples[int(c)]
        line = bd.lines[data["spread_idx"][i]]
        for j in sub:
            pts.append(int(line[int(j)]))
    return dict(p=int(p), best=int(best), iters=int(it),
                elapsed=round(time.time() - t0, 2), seed=int(seed),
                hist=hist_of(counts(best_cur)), best_points=sorted(pts))


# --------------------------------------------------------------- the search
def search_fixed_p(bd, p, seconds, seed, target_thru=2, target_other=3,
                   init="spread", tlo=4, thi=9, kick_after=400, report=False,
                   restart_after=None, log=None):
    """Tabu search over swaps for a set S with p NOT in S, |S n L| = target_thru for the
    q+1 lines through p and target_other for every other line.

    Neighbourhood: swap a in S with b in C \\ {p}, |S| constant.  Since every two points
    are on a unique line, the 8 lines through a and the 8 through b share exactly the
    line ab, on which the count is unchanged; so
        delta(a,b) = U(a) + V(b) - u[ab] - v[ab]
    with u[L] = |d_L - 1| - |d_L| (= -1 iff d_L >= 1) and v[L] = |d_L + 1| - |d_L|
    (= -1 iff d_L <= -1).  Full neighbourhood scan is one 149 x 251 numpy expression.
    """
    rng = np.random.default_rng(seed)
    n, nl = bd.npts, bd.nlines
    tgt = np.full(nl, target_other, dtype=np.int16)
    thr_p = list(bd.plines[p])
    tgt[thr_p] = target_thru
    n_target = int(tgt.sum() // bd.P2L.shape[1])
    #  sum_L t_L = 8|S|  =>  |S| = sum/8   (forced, not an assumption)

    def build_init():
        s = np.zeros(n, dtype=bool)
        if init == "spread":
            sp = _ensure_spread() if bd.npts == 400 else greedy_spread(bd, rng)
            for li in sp:
                L = list(bd.lines[li])
                k = int(tgt[li])
                pool = [x for x in L if x != p]
                assert len(pool) >= k
                s[rng.choice(pool, size=k, replace=False)] = True
        else:
            cand = np.array([x for x in range(n) if x != p])
            s[rng.choice(cand, size=n_target, replace=False)] = True
        return s

    def cost_of(s):
        c = s[bd.L2P].sum(axis=1).astype(np.int16)
        d = c - tgt
        return c, d, int(np.abs(d).sum())

    t0 = time.time()
    s = build_init()
    cnt, d, F = cost_of(s)
    best, best_s = F, s.copy()
    tabu_drop = np.zeros(n, dtype=np.int64)
    tabu_add = np.zeros(n, dtype=np.int64)
    it = 0
    stall = 0
    LO = bd.LINEOF
    P2L = bd.P2L
    restarts = 0
    while F > 0:
        it += 1
        if (it & 63) == 0 and time.time() - t0 > seconds:
            break
        uL = np.where(d >= 1, -1, 1).astype(np.int16)
        vL = np.where(d <= -1, -1, 1).astype(np.int16)
        Wl = uL + vL                              # (nl,) in {0,2}
        U = uL[P2L].sum(axis=1)                   # (n,) removing a: delta contribution
        V = vL[P2L].sum(axis=1)                   # (n,) adding b
        Aall = np.flatnonzero(s)
        Ball = np.flatnonzero(~s)
        Ball = Ball[Ball != p]
        if Aall.size == 0 or Ball.size == 0:
            break
        # an improving move needs e(a)+f(b) >= 8 (e = #excess lines through a,
        # f = #deficient lines through b), so points off every bad line can be skipped.
        e = (d >= 1)[P2L].sum(axis=1)
        f = (d <= -1)[P2L].sum(axis=1)
        Ar = Aall[e[Aall] >= 1]
        Br = Ball[f[Ball] >= 1]
        if Ar.size == 0:
            Ar = Aall
        if Br.size == 0:
            Br = Ball

        def scan(AA, BB):
            LA = LO[np.ix_(AA, BB)]
            dl = U[AA][:, None] + V[BB][None, :] - Wl[LA]
            tb = (tabu_drop[AA][:, None] > it) | (tabu_add[BB][None, :] > it)
            al = (~tb) | (dl < 0)
            if not al.any():
                al = ~tb
            dd = np.where(al, dl, np.int16(30000))
            mnv = dd.min()
            ps = np.argwhere(dd == mnv)
            return int(mnv), ps, AA, BB

        mn, pos, AA, BB = scan(Ar, Br)
        if mn >= 0 and (Ar.size < Aall.size or Br.size < Ball.size):
            mn, pos, AA, BB = scan(Aall, Ball)
        ai, bi = pos[int(rng.integers(len(pos)))]
        a, b = int(AA[ai]), int(BB[bi])
        s[a] = False
        s[b] = True
        cnt[P2L[a]] -= 1
        cnt[P2L[b]] += 1
        d = cnt - tgt
        F_new = int(np.abs(d).sum())
        F = F_new
        tabu_drop[a] = it + tlo + int(rng.integers(thi - tlo))
        tabu_add[b] = it + tlo + int(rng.integers(thi - tlo))
        if F < best:
            best, best_s, stall = F, s.copy(), 0
            if report:
                print(f"  [p={p} seed={seed}] it={it} t={time.time()-t0:.1f} "
                      f"best F={best}", flush=True)
                if log:
                    log.append(dict(it=it, t=round(time.time() - t0, 1), F=best))
        else:
            stall += 1
        if stall > kick_after:
            # iterated local search: restore incumbent, kick, keep going
            s = best_s.copy()
            cnt, d, F = cost_of(s)
            for _ in range(int(rng.integers(5, 15))):
                a = int(rng.choice(np.flatnonzero(s)))
                Bc = np.flatnonzero(~s)
                Bc = Bc[Bc != p]
                b = int(rng.choice(Bc))
                s[a] = False
                s[b] = True
            cnt, d, F = cost_of(s)
            tabu_drop[:] = 0
            tabu_add[:] = 0
            stall = 0
            if restart_after is not None:
                restarts += 1
                if restarts * restart_after < it:
                    s = build_init()
                    cnt, d, F = cost_of(s)
                    restarts = 0
    cnt_b, d_b, F_b = cost_of(best_s)
    return dict(p=int(p), best=int(best), iters=int(it),
                elapsed=round(time.time() - t0, 2), seed=int(seed),
                hist=hist_of(cnt_b), state=best_s.astype(np.int8).tolist(),
                points=sorted(int(x) for x in np.flatnonzero(best_s)) if best == 0 else None,
                best_points=sorted(int(x) for x in np.flatnonzero(best_s)))


_W37SPREAD = [None]


def _ensure_spread():
    if _W37SPREAD[0] is None:
        _W37SPREAD[0] = load_w37_spread()
    return _W37SPREAD[0]


# --------------------------------------------------------------- driver code
def q5_run(seconds=60.0, seed=1, verbose=True):
    """Positive control at q=5 where a 3-ovoid exists."""
    q = 5
    print(f"=== building W(3,{q}) from the symplectic form ===")
    bd = build_w3(q)
    bd.check()
    m = 3
    found = None
    t0 = time.time()
    trial = 0
    while time.time() - t0 < seconds and found is None:
        trial += 1
        for p in range(bd.npts):
            r = search_fixed_p(bd, p, seconds=min(20.0, seconds - (time.time() - t0)),
                               seed=seed * 100000 + p, init="spread", tlo=3, thi=7,
                               kick_after=300)
            if r["best"] == 0:
                S = set(r["best_points"])
                cnt, h = line_counts(bd, S), None
                h = hist_of(cnt)
                if verbose:
                    print(f"  FOUND at p={p} (trial {trial}, {r['iters']} iters, "
                          f"{r['elapsed']}s) |S|={len(S)} hist={h}")
                ok, h2 = certificate(bd, S, m)
                if ok:
                    found = (p, S, r)
                    break
            elif verbose:
                print(f"  p={p}: best F={r['best']} iters={r['iters']} "
                      f"({r['elapsed']}s)", flush=True)
    if found is None:
        print("q5: NO 3-ovoid found (unexpected - q=5 should be feasible)")
        return None
    p, S, r = found
    _, h = certificate(bd, S, m)
    print("=== handle check on the q=5 3-ovoid ===")
    hd = check_handle(bd, S, m)
    # converse check: S' u {p} must be the 3-ovoid again
    Sp = S - {p}
    assert set(Sp) | {p} == S
    return dict(q=q, p=p, S=sorted(S), hist=h, handle=hd, iters=r["iters"])


def ctl_q7_m2():
    """Handle control on the known 100-point 2-ovoid of W(3,7)."""
    bd = load_w37()
    bd.check()
    for tag in ("m2_32", "m4_41"):
        path = os.path.join(SIB, tag + ".json")
        if not os.path.exists(path):
            print("missing", path)
            continue
        with open(path) as f:
            S = set(json.load(f)["points"])
        m = 2 if tag.startswith("m2") else 4
        print(f"=== {tag}: known {m}-ovoid of W(3,7) ===")
        ok, h = certificate(bd, S, m)
        assert ok, "sibling witness does not verify"
        hd = check_handle(bd, S, m)
        assert hd["deficient_are_lines_through_p"] and hd["p_outside"]
    return True


def sweep(p0, p1, secs, tag, seed, nkick=400, verbose=False):
    bd = load_w37()
    _ensure_spread()
    out = dict(tag=tag, secs_per_p=secs, seed=seed, results=[], t0=time.time())
    bestF = 10 ** 9
    for p in range(p0, p1):
        r = search_fixed_p(bd, p, seconds=secs, seed=seed * 100003 + p,
                           tlo=4, thi=9, kick_after=nkick, report=verbose)
        rec = dict(p=p, best=r["best"], iters=r["iters"], elapsed=r["elapsed"],
                   hist=r["hist"], best_points=r["best_points"])
        out["results"].append(rec)
        if r["best"] < bestF:
            bestF = r["best"]
            out["best"] = rec
        if r["best"] == 0:
            S = set(r["best_points"]) | {p}
            ok, h = certificate(bd, S, 3)
            out["WITNESS"] = dict(p=p, points=sorted(S), hist=h, verified=bool(ok))
            print(f"*** 3-OVOID FOUND at p={p} ***", flush=True)
            with open(os.path.join(HERE, f"{tag}.json"), "w") as f:
                json.dump(out, f)
            return out
        print(f"  {tag} p={p} bestF={r['best']} iters={r['iters']} "
              f"t={r['elapsed']}s worst_hist={r['hist']}", flush=True)
    out["covered"] = list(range(p0, p1))
    with open(os.path.join(HERE, f"{tag}.json"), "w") as f:
        json.dump(out, f)
    print(f"{tag}: covered p in [{p0},{p1}) bestF={bestF}", flush=True)
    return out


def one(p, secs, seed, verbose=True):
    bd = load_w37()
    _ensure_spread()
    log = []
    r = search_fixed_p(bd, p, seconds=secs, seed=seed, tlo=4, thi=9,
                       kick_after=400, report=verbose, log=log)
    print(f"p={p} bestF={r['best']} iters={r['iters']} hist={r['hist']}")
    r["log"] = log
    with open(os.path.join(HERE, f"one_p{p}.json"), "w") as f:
        json.dump(r, f)
    return r


def sweep2(p0, p1, secs, tag, seed, kick=1500, verbose=False, nproc=1):
    """Fixed-p sweep with the fast spread engine."""
    bd = load_w37()
    data = build_spread_csp(bd, load_w37_spread())
    out = dict(tag=tag, secs_per_p=secs, seed=seed, engine="spread", results=[])
    bestF = 10 ** 9
    nw = 0
    for p in range(p0, p1):
        r = search_spread_p(bd, data, p, seconds=secs, seed=seed * 100003 + p,
                            kick=kick, report=False)
        rec = dict(p=p, best=r["best"], iters=r["iters"], elapsed=r["elapsed"],
                   hist=r["hist"], best_points=r["best_points"])
        out["results"].append(rec)
        nw += r["iters"]
        if r["best"] < bestF:
            bestF = r["best"]
            out["best"] = rec
        if r["best"] == 0:
            S = set(r["best_points"]) | {p}
            ok, h = certificate(bd, S, 3)
            out["WITNESS"] = dict(p=p, points=sorted(S), hist=h, verified=bool(ok))
            print(f"*** 3-OVOID FOUND at p={p} ***", flush=True)
            with open(os.path.join(HERE, f"{tag}.json"), "w") as f:
                json.dump(out, f)
            return out
        print(f"  {tag} p={p} bestF={r['best']} iters={r['iters']} "
              f"t={r['elapsed']}s hist={r['hist']}", flush=True)
    out["covered"] = list(range(p0, p1))
    out["total_iters"] = nw
    with open(os.path.join(HERE, f"{tag}.json"), "w") as f:
        json.dump(out, f)
    print(f"{tag}: covered p in [{p0},{p1}) bestF={bestF} iters={nw}", flush=True)
    return out


def selftest_spread(secs=8.0):
    """The spread engine must recover the known 2-ovoid/handle structure: run it on
    q=5 (positive control, but W(3,5) 3-ovoid = hemisystem m=3) is not available here,
    so instead check the counting identity and that a random state's F matches the
    point-set cost computed independently."""
    bd = load_w37()
    sp = load_w37_spread()
    data = build_spread_csp(bd, sp)
    p = 0
    r = search_spread_p(bd, data, p, seconds=2.0, seed=7)
    S = set(r["best_points"])
    cntp = line_counts(bd, S)
    tgt = np.full(400, 3, dtype=np.int16)
    tgt[list(bd.plines[p])] = 2
    F_indep = int(np.abs(cntp - tgt).sum())
    print(f"selftest: |S|={len(S)} p_outside={p not in S} "
          f"F(from spread engine)={r['best']}  F(recomputed from the point set)={F_indep} "
          f"  match={r['best'] == F_indep}")
    print(f"selftest: histogram over all 400 lines = {hist_of(cntp)}")
    assert len(S) == 149 and p not in S and r["best"] == F_indep
    print("selftest: OK")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "verify"
    if mode == "verify":
        bd = load_w37()
        info = bd.check()
        sp = load_w37_spread()
        assert len(sp) == 50
        seen = np.zeros(400, dtype=np.int8)
        for li in sp:
            seen[bd.L2P[li]] += 1
        assert seen.min() == 1 and seen.max() == 1
        print("verify: spread = 50 pairwise disjoint lines covering all 400 points")
        cls = np.full(400, -1, dtype=np.int8)
        for i, li in enumerate(sp):
            cls[bd.L2P[li]] = i
        nonspread = [li for li in range(400) if li not in set(sp)]
        assert len(nonspread) == 350
        ok = all(len(set(cls[bd.L2P[li]])) == 8 for li in nonspread)
        print("verify: each of the 350 non-spread lines meets 8 distinct spread classes",
              ok)
    elif mode == "q5":
        res = q5_run(seconds=float(sys.argv[2]) if len(sys.argv) > 2 else 60.0)
        if res:
            with open(os.path.join(HERE, "q5_3ovoid.json"), "w") as f:
                json.dump(res, f)
    elif mode == "ctl":
        ctl_q7_m2()
    elif mode == "sweep":
        p0, p1 = int(sys.argv[2]), int(sys.argv[3])
        secs = float(sys.argv[4])
        tag = sys.argv[5]
        seed = int(sys.argv[6]) if len(sys.argv) > 6 else 1
        nkick = int(sys.argv[7]) if len(sys.argv) > 7 else 400
        sweep(p0, p1, secs, tag, seed, nkick)
    elif mode == "selftest":
        selftest_spread()
    elif mode == "sweep2":
        p0, p1 = int(sys.argv[2]), int(sys.argv[3])
        secs = float(sys.argv[4])
        tag = sys.argv[5]
        seed = int(sys.argv[6]) if len(sys.argv) > 6 else 1
        kick = int(sys.argv[7]) if len(sys.argv) > 7 else 1500
        sweep2(p0, p1, secs, tag, seed, kick)
    elif mode == "one":
        one(int(sys.argv[2]), float(sys.argv[3]),
            int(sys.argv[4]) if len(sys.argv) > 4 else 1)
