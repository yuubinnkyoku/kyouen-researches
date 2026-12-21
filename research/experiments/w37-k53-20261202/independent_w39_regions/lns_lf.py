"""Local search on LINE-FREE sets of W(3,9).

Find C with no line fully inside C, minimising the number of violated lines
for a fixed |C| = k.   tau <= 820-k  iff such a C exists with 0 violations.

Moves: swap (p out of C, q into C).  Exact O(1) delta per candidate:
  delta = -#{lines through p with cnt==10} + #{lines through q with cnt==9}
          + [line(p,q) exists and cnt(line(p,q))==10]      (correction)
usage: python lns_lf.py <k> <seconds> <seed> <out.json>
"""
import sys, json, time, random
import numpy as np

D = np.load("w39.npz")
LINES = np.array(D["lines"], dtype=np.int16)
N = 820
ML = 820

pt_lines = np.zeros((N, 10), dtype=np.int16)
cnt_pt = np.zeros(N, dtype=np.int8)
for li in range(ML):
    for p in LINES[li]:
        pt_lines[p, cnt_pt[p]] = li
        cnt_pt[p] += 1
assert (cnt_pt == 10).all()

lineid = np.full((N, N), -1, dtype=np.int16)
for li in range(ML):
    L = LINES[li]
    for a in range(10):
        for b in range(10):
            if a != b:
                lineid[L[a], L[b]] = li

PERPG = [set() for _ in range(N)]
for li in range(ML):
    for p in LINES[li]:
        for q in LINES[li]:
            PERPG[int(p)].add(int(q))

# --- seed blocking set of size 89 (double plane, exact ILP) ----------------
def double_plane_89(rng=None):
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import csr_matrix
    if rng is None:
        x, y = int(LINES[0][0]), int(LINES[0][1])
    else:
        x = rng.randrange(N)
        nb = [q for q in PERPG[x] if q != x]
        y = int(rng.choice(nb))
    perp = [set() for _ in range(N)]
    for li in range(ML):
        L = LINES[li]
        for p in L:
            for q in L:
                perp[int(p)].add(int(q))
    R = sorted(perp[x] | perp[y])
    idx = {p: i for i, p in enumerate(R)}
    rows, cols = [], []
    for li in range(ML):
        a = [idx[int(p)] for p in LINES[li] if int(p) in idx]
        if not a:
            return set(), False, None
        for c0 in a:
            rows.append(li); cols.append(c0)
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(ML, len(R)))
    res = milp(c=np.ones(len(R)), constraints=LinearConstraint(A, lb=np.ones(ML), ub=np.full(ML, np.inf)),
               integrality=np.ones(len(R)), bounds=Bounds(0, 1),
               options=dict(time_limit=120, mip_rel_gap=0.0, disp=False))
    S = {p for p, v in zip(R, res.x) if v > 0.5}
    ok = all(any(int(p) in S for p in LINES[li]) for li in range(ML))
    return S, ok, res.fun


def violations(Cmask):
    cnt = Cmask[LINES].sum(axis=1).astype(np.int32)   # cnt[line] = |line cap C|
    return int((cnt == 10).sum()), cnt


def run(k, seconds, seed, outf):
    rng = random.Random(seed)
    S, ok, val = double_plane_89(rng)
    if len(S) != 89:
        S, ok, val = double_plane_89(None)
    assert ok and len(S) == 89, (len(S), ok)
    base = [p for p in range(N) if p not in S]      # 731 line-free
    assert len(base) == 731
    C = set(base)
    need = k - len(C)
    if need > 0:
        C |= set(rng.sample(sorted(S), need))
    elif need < 0:
        C -= set(rng.sample(sorted(C), -need))
    Cmask = np.zeros(N, dtype=bool)
    for p in C:
        Cmask[p] = True
    viol, cnt = violations(Cmask)
    best = viol
    t0 = time.time()
    it = 0
    tabu_out = {}   # point -> iteration until which it may not re-enter
    tabu_in = {}
    print(f"start k={k} viol={viol} |C|={len(C)}", flush=True)
    while time.time() - t0 < seconds and best > 0:
        it += 1
        Ci = np.array(sorted(C), dtype=np.int16)
        Ni = np.array([p for p in range(N) if p not in C], dtype=np.int16)
        loss = (cnt[pt_lines[Ci]] == 10).sum(axis=1)          # violating lines killed
        gain = (cnt[pt_lines[Ni]] == 9).sum(axis=1)           # violating lines created
        delta = gain[None, :] - loss[:, None]
        L = lineid[np.ix_(Ci, Ni)]
        m = (L >= 0)
        if m.any():
            lv = np.where(m, cnt[np.maximum(L, 0)], -1)
            delta += ((lv == 10) & m).astype(np.int32)
        # tabu
        ti = np.array([tabu_out.get(int(p), -1) for p in Ci])
        tn = np.array([tabu_in.get(int(p), -1) for p in Ni])
        mask = (delta < 0) | ((ti[:, None] < it) & (tn[None, :] < it))
        if not mask.any():
            mask = np.ones_like(delta, dtype=bool)
        d = np.where(mask, delta, 10 ** 6)
        flat = int(np.argmin(d))
        i, j = divmod(flat, len(Ni))
        p, q = int(Ci[i]), int(Ni[j])
        # apply
        for li in pt_lines[p]:
            cnt[li] -= 1
        C.discard(p)
        C.add(q)
        for li in pt_lines[q]:
            cnt[li] += 1
        viol += int(d[i, j])
        tabu_in[p] = it + rng.randint(4, 12)
        tabu_out[q] = it + rng.randint(4, 12)
        if viol <= best:
            best = viol
            if viol == 0:
                print(f"HIT k={k} viol=0 after {it} iters", flush=True)
                break
        if it % 400 == 0:
            viol, cnt = violations(np.array([x in C for x in range(N)]))
            print(f"it={it} viol={viol} best={best} t={time.time()-t0:.0f}s", flush=True)
        if it % 3000 == 0:   # kick
            for _ in range(rng.randint(2, 5)):
                a = rng.choice(sorted(C)); b = rng.choice([x for x in range(N) if x not in C])
                for li in pt_lines[a]:
                    cnt[li] -= 1
                C.discard(a); C.add(b)
                for li in pt_lines[b]:
                    cnt[li] += 1
            viol, cnt = violations(np.array([x in C for x in range(N)]))
    Cmask = np.array([x in C for x in range(N)])
    viol, cnt = violations(Cmask)
    res = dict(k=k, seconds=round(time.time() - t0, 1), iters=it, best_violations=best,
               final_violations=viol, C_size=len(C), seed=seed)
    if viol == 0:
        Sset = sorted(set(range(N)) - C)
        res["S"] = Sset
        res["covers_all"] = all(any(int(p) in set(Sset) for p in LINES[li]) for li in range(ML))
        res["S_size"] = len(Sset)
        print("*** ZERO VIOLATIONS: blocking set of size", len(Sset), "verified:", res["covers_all"], flush=True)
    print(json.dumps({k2: v for k2, v in res.items() if k2 != "S"}), flush=True)
    with open(outf, "w") as f:
        json.dump(res, f)


if __name__ == "__main__":
    k, secs, seed, outf = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    run(k, secs, seed, outf)
