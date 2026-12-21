"""W(3,9) fixed-m energy search (independent implementation).

Geometry: V = F_9^4, F_9 = F_3[t]/(t^2+1), B(x,y) = x0y1-x1y0+x2y3-x3y2.
Points  = projective points of V (820).
Lines   = projective lines that are totally isotropic (820, 10 points each).

Search: fix a spread S (82 lines).  Every m-ovoid meets each spread line in
exactly m points, so every m-ovoid is a state of the "m points per spread
class" representation.  Energy

    E(O) = sum over all 820 lines L of | |O cap L| - m |

is 0 iff O is an m-ovoid.  Spread lines always contribute 0, so only the 738
non-spread lines matter.  A single exchange (remove x, add y, same class)
touches only the 9+9 non-spread lines through x and y, so deltas are cheap.

Commands:
  build                 build + verify geometry, save w39.npz
  spread                find/verify a spread
  calib M               run the search for target m (calibration: m=2,5)
  search M --seconds T --seed S --method tabu|ils|walk [--lock]
  verify FILE.json      verify a claimed m-ovoid against all 820 lines
"""
import sys, os, json, time, random
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
NPZ = os.path.join(HERE, "w39.npz")

# ---------------- F_9 = F_3[t]/(t^2+1) ----------------
def _e_add(x, y):
    return (x % 3 + y % 3) % 3 + 3 * ((x // 3 + y // 3) % 3)

def _e_mul(x, y):
    a, b = x % 3, x // 3
    c, d = y % 3, y // 3
    return (a * c - b * d) % 3 + 3 * ((a * d + b * c) % 3)

def _e_neg(x):
    return (3 - x % 3) % 3 + 3 * ((3 - x // 3) % 3)

ADD = np.array([[_e_add(x, y) for y in range(9)] for x in range(9)], np.int8)
MUL = np.array([[_e_mul(x, y) for y in range(9)] for x in range(9)], np.int8)
NEG = np.array([_e_neg(x) for x in range(9)], np.int8)
INV = np.zeros(9, np.int8)
for _x in range(1, 9):
    for _y in range(1, 9):
        if MUL[_x, _y] == 1:
            INV[_x] = _y
assert INV[1] == 1 and MUL[1][INV[1]] == 1
# sanity: t^2 = -1  (t = 3)
assert MUL[3, 3] == NEG[1]

def norm_vec(v):
    """v: sequence of 4 ints. Return canonical rep (first nonzero coord = 1)."""
    for i in range(4):
        if v[i]:
            f = INV[v[i]]
            return tuple(int(MUL[f][v[k]]) for k in range(4))
    raise ValueError("zero vector")

def build_geometry():
    pts = []
    pidx = {}
    for code in range(9 ** 4):
        v = []
        c = code
        for _ in range(4):
            v.append(c % 9)
            c //= 9
        if not any(v):
            continue
        w = norm_vec(v)
        if w not in pidx:
            pidx[w] = len(pts)
            pts.append(w)
    pts = np.array(pts, np.int16)
    N = len(pts)
    assert N == 820, N

    # B matrix
    P = pts.astype(np.int8)
    x0 = P[:, 0][:, None]; x1 = P[:, 1][:, None]; x2 = P[:, 2][:, None]; x3 = P[:, 3][:, None]
    y0 = P[:, 0][None, :]; y1 = P[:, 1][None, :]; y2 = P[:, 2][None, :]; y3 = P[:, 3][None, :]
    t1 = MUL[x0, y1]; t2 = NEG[MUL[x1, y0]]
    t3 = MUL[x2, y3]; t4 = NEG[MUL[x3, y2]]
    B = ADD[ADD[t1, t2], ADD[t3, t4]]
    assert np.all(B == NEG[B.T])          # alternating
    assert np.all(np.diagonal(B) == 0)

    # lines
    lines = {}
    for i in range(N):
        js = np.nonzero(B[i] == 0)[0]
        js = js[js > i]
        pi = pts[i]
        for j in js:
            pj = pts[j]
            s = set()
            for lam in range(9):
                w = [int(ADD[pi[k], MUL[lam][pj[k]]]) for k in range(4)]
                s.add(norm_vec(w))
            s.add(tuple(int(x) for x in pj))
            key = tuple(sorted(pidx[x] for x in s))
            lines[key] = None
    keys = sorted(lines.keys())
    line_arr = np.array(keys, np.int16)
    return pts, line_arr

def verify_geometry(pts, lines):
    N = len(pts); NL = len(lines)
    ok = True
    assert NL == 820, NL
    pl = [[] for _ in range(N)]
    for li in range(NL):
        lp = lines[li]
        assert len(set(lp.tolist())) == 10, ("line size", li)
        for p in lp:
            pl[int(p)].append(li)
    deg = [len(v) for v in pl]
    assert min(deg) == 10 and max(deg) == 10, (min(deg), max(deg))
    # every pair of points on a common line must have B = 0, and conversely
    print(f"  points={N}  lines={NL}  |line|=10  |lines through point|=10  OK")
    return pl

def load_or_build():
    if os.path.exists(NPZ):
        d = np.load(NPZ)
        return d["pts"], d["lines"]
    pts, lines = build_geometry()
    np.savez_compressed(NPZ, pts=pts, lines=lines)
    return pts, lines

# ---------------- spread ----------------
def find_spread(pts, lines, pl, seed=0):
    N = len(pts)
    line_sets = [set(int(x) for x in lp) for lp in lines]
    rng = random.Random(seed)
    for attempt in range(400):
        cover = np.zeros(N, np.int8)
        chosen = []
        order = list(range(N))
        ok = True
        while len(chosen) < 82:
            # pick uncovered point with fewest feasible lines
            best_p = None; best_opts = None
            unc = np.nonzero(cover == 0)[0]
            if len(unc) == 0:
                break
            cand = unc if len(unc) <= 60 else rng.sample(list(unc), 60)
            for p in cand:
                opts = []
                for li in pl[int(p)]:
                    if all(cover[q] == 0 for q in line_sets[li]):
                        opts.append(li)
                if best_opts is None or len(opts) < len(best_opts):
                    best_p, best_opts = int(p), opts
                    if len(opts) == 0:
                        break
            if not best_opts:
                ok = False
                break
            li = rng.choice(best_opts)
            chosen.append(li)
            for q in line_sets[li]:
                cover[q] = 1
        if ok and len(chosen) == 82 and np.all(cover == 1):
            return chosen
    raise RuntimeError("no spread found")

def check_spread(lines, spread):
    s = set(spread)
    assert len(s) == 82, len(s)
    seen = set()
    for li in spread:
        lp = set(int(x) for x in lines[li])
        assert not (lp & seen), "spread lines intersect"
        seen |= lp
    assert len(seen) == 820, len(seen)
    return True

# ---------------- search engine ----------------
class Engine:
    def __init__(self, m, pts, lines, pl, spread):
        self.m = m
        self.qobj = False
        N = len(pts)
        self.N = N
        sset = set(spread)
        nonspread = [li for li in range(len(lines)) if li not in sset]
        comp = {li: k for k, li in enumerate(nonspread)}
        self.NL_ns = len(nonspread)
        self.class_pts = np.array([sorted(int(x) for x in lines[li]) for li in spread], np.int32)
        self.ncls = len(spread)
        idx = np.zeros((self.ncls, 90), np.int32)
        for i in range(self.ncls):
            k = 0
            for x in range(10):
                p = int(self.class_pts[i, x])
                for li in pl[p]:
                    if li in sset:
                        continue
                    idx[i, k] = comp[li]
                    k += 1
            assert k == 90, k
        self.idx = idx                     # (82,90) non-spread line ids, block-ordered by class point
        self.sel = np.zeros((self.ncls, 10), bool)
        self.c = np.zeros(self.NL_ns, np.int32)
        self.E = 0
        self.lock = np.zeros((self.ncls, 10), bool)
        self.spread = list(spread)

    def random_state(self, rng):
        m = self.m
        self.sel[:] = False
        for i in range(self.ncls):
            if self.lock[i].any():
                free = np.nonzero(~self.lock[i])[0]
                pick = rng.choice(free, m - int(self.lock[i].sum()), replace=False)
                self.sel[i, pick] = True
                self.sel[i, self.lock[i]] = True
            else:
                pick = rng.choice(10, m, replace=False)
                self.sel[i, pick] = True
        self.recount()

    def lock_point(self, p):
        for i in range(self.ncls):
            for x in range(10):
                if self.class_pts[i, x] == p:
                    self.lock[i, x] = True
                    return
        raise ValueError("point not in spread cover")

    def load_state(self, point_ids):
        s = set(int(x) for x in point_ids)
        self.sel[:] = False
        for i in range(self.ncls):
            for x in range(10):
                if int(self.class_pts[i, x]) in s:
                    self.sel[i, x] = True
        per = self.sel.sum(axis=1)
        if per.min() != self.m or per.max() != self.m:
            raise ValueError(f"state is not m-per-class: {per.min()}..{per.max()}")
        self.recount()

    def recount(self):
        c = np.zeros(self.NL_ns, np.int32)
        contrib = np.repeat(self.sel, 9, axis=1).astype(np.int32)
        np.add.at(c, self.idx, contrib)
        self.c = c
        self.E = self.energy()

    def delta_matrix(self):
        m = self.m
        d = self.c[self.idx].reshape(self.ncls, 10, 9) - m
        if self.qobj:
            fm = (-2 * d + 1)            # Q = sum (c-m)^2 : remove x,  c -> c-1
            fp = (2 * d + 1)             #                  add    y,  c -> c+1
        else:
            fm = np.abs(d - 1) - np.abs(d)
            fp = np.abs(d + 1) - np.abs(d)
        dr = fm.sum(axis=2)
        da = fp.sum(axis=2)
        D = dr[:, :, None] + da[:, None, :]
        allowed = self.sel[:, :, None] & (~self.sel[:, None, :]) & (~self.lock[:, :, None])
        return D, allowed

    def energy(self):
        if self.qobj:
            return int(((self.c - self.m).astype(np.int64) ** 2).sum())
        return int(np.abs(self.c - self.m).sum())

    def apply(self, i, x, y, dv):
        self.sel[i, x] = False
        self.sel[i, y] = True
        self.c[self.idx[i, 9 * x:9 * x + 9]] -= 1
        self.c[self.idx[i, 9 * y:9 * y + 9]] += 1
        self.E += int(dv)

    def state_points(self):
        out = []
        for i in range(self.ncls):
            for x in range(10):
                if self.sel[i, x]:
                    out.append(int(self.class_pts[i, x]))
        return out

    # ---- class-local delta (for walk) ----
    def class_deltas(self, i):
        m = self.m
        d = self.c[self.idx[i]].reshape(10, 9) - m
        if self.qobj:
            fm = (-2 * d + 1).sum(axis=1)
            fp = (2 * d + 1).sum(axis=1)
        else:
            fm = (np.abs(d - 1) - np.abs(d)).sum(axis=1)
            fp = (np.abs(d + 1) - np.abs(d)).sum(axis=1)
        D = fm[:, None] + fp[None, :]
        allowed = self.sel[i][:, None] & (~self.sel[i][None, :]) & (~self.lock[i][:, None])
        return D, allowed

def run_tabu(eng, seconds, seed, verbose=True, restarts_after=None, random_start=True):
    rng = np.random.default_rng(seed)
    ncls = eng.ncls
    best_E = 10 ** 9
    best_state = None
    t0 = time.time()
    it = 0
    if random_start:
        eng.random_state(rng)
    if eng.E < best_E:
        best_E, best_state = eng.E, eng.sel.copy()
    tabu = np.zeros((ncls, 10), np.int32)
    tenure_base = 7 + int(rng.integers(0, 6))
    cur = eng.E
    last_best = time.time()
    while time.time() - t0 < seconds:
        it += 1
        D, allowed = eng.delta_matrix()
        score = np.where(allowed, D, 10 ** 6)
        # aspiration: a tabu move is allowed if it would beat the best E
        aspire = (D + cur) < best_E
        score = np.where((tabu <= it)[:, :, None] | aspire, score, 10 ** 6 + 1)
        flat = score.ravel()
        k = int(np.argmin(flat))
        if flat[k] >= 10 ** 6:
            eng.random_state(rng)          # fully tabu: restart
            cur = eng.E
            tabu[:] = 0
            continue
        i, x, y = np.unravel_index(k, score.shape)
        i = int(i); x = int(x); y = int(y)
        dv = int(D[i, x, y])
        eng.apply(i, x, y, dv)
        cur = eng.E
        tabu[i, y] = it + tenure_base + int(rng.integers(0, 5))
        if cur < best_E:
            best_E, best_state = cur, eng.sel.copy()
            eng.best_sel, eng.best_E = best_state, best_E
            last_best = time.time()
            if verbose:
                print(f"  [tabu s={seed}] it={it} new best E={best_E}", flush=True)
            if best_E == 0:
                break
        # restart if no progress for a long time
        if restarts_after and time.time() - last_best > restarts_after:
            eng.random_state(rng)
            cur = eng.E
            tabu[:] = 0
            last_best = time.time()
    return best_E, best_state, it

def run_ils(eng, seconds, seed, verbose=True, kick=4):
    rng = np.random.default_rng(seed)
    best_E = 10 ** 9
    best_state = None
    t0 = time.time()
    it = 0
    eng.random_state(rng)
    cur = eng.E
    while time.time() - t0 < seconds:
        it += 1
        # steepest descent to local min
        while True:
            D, allowed = eng.delta_matrix()
            score = np.where(allowed, D, 10 ** 6)
            k = int(np.argmin(score))
            if score.ravel()[k] >= 0:
                break
            i, x, y = np.unravel_index(k, score.shape)
            eng.apply(int(i), int(x), int(y), int(D[i, x, y]))
        cur = eng.E
        if cur < best_E:
            best_E, best_state = cur, eng.sel.copy()
            eng.best_sel, eng.best_E = best_state, best_E
            if verbose:
                print(f"  [ils s={seed}] it={it} new best E={best_E}", flush=True)
            if best_E == 0:
                break
        # perturb: a few greedy uphill moves out of the local minimum
        for _ in range(kick):
            D, allowed = eng.delta_matrix()
            sc = np.where(allowed, D, 10 ** 6)
            i, x, y = np.unravel_index(int(np.argmin(sc)), sc.shape)
            if sc[i, x, y] >= 10 ** 6:
                break
            eng.apply(int(i), int(x), int(y), int(D[i, x, y]))
        # random kick of 1-3 random moves too
        for _ in range(int(rng.integers(1, 4))):
            i = int(rng.integers(0, eng.ncls))
            outs = np.nonzero(eng.sel[i] & ~eng.lock[i])[0]
            ins = np.nonzero(~eng.sel[i])[0]
            if len(outs) == 0 or len(ins) == 0:
                continue
            x = int(rng.choice(outs)); y = int(rng.choice(ins))
            D, allowed = eng.class_deltas(i)
            eng.apply(i, x, y, int(D[x, y]))
    return best_E, best_state, it

def run_walk(eng, seconds, seed, verbose=True):
    """WalkSAT-like: pick a bad line, pick a class through it, take best move there."""
    rng = np.random.default_rng(seed)
    ncls = eng.ncls
    # line -> classes meeting it (each non-spread line meets 10 classes)
    line_classes = [[] for _ in range(eng.NL_ns)]
    for i in range(ncls):
        for k in range(90):
            line_classes[int(eng.idx[i, k])].append((i, k // 9))
    bad_lines = [[] for _ in range(eng.NL_ns)]
    eng.random_state(rng)
    best_E = eng.E
    best_state = eng.sel.copy()
    t0 = time.time(); it = 0
    cur = eng.E
    while time.time() - t0 < seconds:
        it += 1
        bad = np.nonzero(eng.c != eng.m)[0]
        if len(bad) == 0:
            best_E, best_state = 0, eng.sel.copy()
            break
        L = int(rng.choice(bad))
        cands = [c for c in line_classes[L]]
        rng.shuffle(cands)
        moved = False
        for (i, xpos) in cands[:4]:
            D, allowed = eng.class_deltas(i)
            # prefer moves that fix line L: adding a point of class i at L (if c< m) etc.
            sc = np.where(allowed, D, 10 ** 6)
            k = int(np.argmin(sc))
            if sc.ravel()[k] < 10 ** 6:
                xi, yi = np.unravel_index(k, sc.shape)
                dv = int(D[xi, yi])
                if dv < 0 or rng.random() < 0.02:
                    eng.apply(i, int(xi), int(yi), dv)
                    moved = True
                    break
        if not moved:
            i = int(rng.integers(0, ncls))
            outs = np.nonzero(eng.sel[i] & ~eng.lock[i])[0]
            ins = np.nonzero(~eng.sel[i])[0]
            if len(outs) and len(ins):
                x = int(rng.choice(outs)); y = int(rng.choice(ins))
                D, _ = eng.class_deltas(i)
                eng.apply(i, x, y, int(D[x, y]))
        cur = eng.E
        if cur < best_E:
            best_E, best_state = cur, eng.sel.copy()
            eng.best_sel, eng.best_E = best_state, best_E
            if verbose:
                print(f"  [walk s={seed}] it={it} new best E={best_E}", flush=True)
    return best_E, best_state, it

# ---------------- verification of a claimed ovoid ----------------
def verify_ovoid(pts, lines, pl, point_ids, m):
    s = set(int(x) for x in point_ids)
    assert len(s) == len(point_ids), "repeated point"
    counts = np.zeros(len(lines), np.int32)
    for li in range(len(lines)):
        counts[li] = sum(1 for q in lines[li] if int(q) in s)
    bad = np.nonzero(counts != m)[0]
    return len(s), len(bad), (counts.min(), counts.max())

def main():
    args = sys.argv[1:]
    cmd = args[0] if args else "build"
    if cmd == "build":
        t0 = time.time()
        pts, lines = build_geometry()
        np.savez_compressed(NPZ, pts=pts, lines=lines)
        print(f"built in {time.time()-t0:.1f}s")
        pl = verify_geometry(pts, lines)
        sp = find_spread(pts, lines, pl, seed=1)
        check_spread(lines, sp)
        print(f"  spread: 82 lines, disjoint, cover all 820 points  OK")
        json.dump(sp, open(os.path.join(HERE, "spread.json"), "w"))
        # nonspread line stat check
        sset = set(sp)
        print(f"  spread lines {len(sset)}  non-spread {len(lines)-len(sset)}")
        cnt = np.zeros(820, int)
        for li in range(len(lines)):
            for q in lines[li]:
                pass
        print("  done")
    elif cmd == "calib":
        m = int(args[1]) if len(args) > 1 else 2
        secs = float(args[2]) if len(args) > 2 else 20.0
        pts, lines = load_or_build()
        pl = verify_geometry(pts, lines)
        sp = json.load(open(os.path.join(HERE, "spread.json")))
        eng = Engine(m, pts, lines, pl, sp)
        for meth in ("ils", "tabu", "walk"):
            eng2 = Engine(m, pts, lines, pl, sp)
            t0 = time.time()
            if meth == "tabu":
                E, st, it = run_tabu(eng2, secs, 1)
            elif meth == "ils":
                E, st, it = run_ils(eng2, secs, 1)
            else:
                E, st, it = run_walk(eng2, secs, 1)
            print(f"m={m} method={meth}: best E={E} iters={it} time={time.time()-t0:.1f}s", flush=True)
            if E == 0:
                sl = eng2.state_points()
                n, bad, rng_ = verify_ovoid(pts, lines, pl, sl, m)
                print(f"  -> {m}-OVOID FOUND: {n} points, bad lines={bad}, counts in [{rng_[0]},{rng_[1]}]", flush=True)
                json.dump({"m": m, "points": sl}, open(os.path.join(HERE, f"ovoid_m{m}.json"), "w"))
    elif cmd == "search":
        m = int(args[1])
        opts = {}
        seed = 0; seconds = 60.0; method = "tabu"; lock = None; out = None
        i = 2
        while i < len(args):
            if args[i] == "--seed": seed = int(args[i+1]); i += 2
            elif args[i] == "--seconds": seconds = float(args[i+1]); i += 2
            elif args[i] == "--method": method = args[i+1]; i += 2
            elif args[i] == "--lock": lock = args[i+1]; i += 2
            elif args[i] == "--out": out = args[i+1]; i += 2
            elif args[i] == "--restart": opts["restarts_after"] = float(args[i+1]); i += 2
            elif args[i] == "--obj": opts["qobj"] = (args[i+1] in ("q", "l2")); i += 2
            elif args[i] == "--init": opts["init"] = args[i+1]; i += 2
            else: i += 1
        pts, lines = load_or_build()
        pl = verify_geometry(pts, lines)
        sp = json.load(open(os.path.join(HERE, "spread.json")))
        eng = Engine(m, pts, lines, pl, sp)
        eng.qobj = opts.get("qobj", False)
        if opts.get("init"):
            d0 = json.load(open(opts["init"]))
            eng.load_state(d0["points"] if "points" in d0 else d0["state"])
            print(f"  warm start from {opts['init']}: E={eng.E}", flush=True)
        if eng.qobj:
            print("  objective: Q = sum (c_L - m)^2", flush=True)
        if lock is not None:
            lp = 0 if lock == "0" else int(lock)
            eng.lock_point(lp)
            print(f"  locked point {lp} into the set", flush=True)
        t0 = time.time()
        if method == "tabu":
            E, st, it = run_tabu(eng, seconds, seed, restarts_after=opts.get("restarts_after"),
                                 random_start=not opts.get("init"))
        elif method == "ils":
            E, st, it = run_ils(eng, seconds, seed)
        else:
            E, st, it = run_walk(eng, seconds, seed)
        dt = time.time() - t0
        res = {"m": m, "seed": seed, "method": method, "lock": lock,
               "best_E": int(E), "iters": int(it), "seconds": dt}
        if getattr(eng, "best_sel", None) is not None:
            eng.sel = eng.best_sel.copy()
        if E == 0:
            sl = eng.state_points()
            n, bad, rngv = verify_ovoid(pts, lines, pl, sl, m)
            res.update({"points": sl, "n": n, "bad_lines": int(bad), "counts": [int(rngv[0]), int(rngv[1])]})
            print(f"*** m={m} OVOID FOUND: n={n} bad={bad} counts={rngv} ***", flush=True)
        else:
            res["state"] = eng.state_points()
        print(f"RESULT {json.dumps(res)[:400]}", flush=True)
        if out:
            json.dump(res, open(out, "w"))
    elif cmd == "verify":
        f = args[1]
        d = json.load(open(f))
        m = d["m"]
        pts, lines = load_or_build()
        pl = verify_geometry(pts, lines)
        n, bad, rngv = verify_ovoid(pts, lines, pl, d["points"], m)
        print(f"verify {f}: m={m} n={n} expected={82*m} bad_lines={bad} counts={rngv}")
    else:
        print(__doc__)

if __name__ == "__main__":
    main()
