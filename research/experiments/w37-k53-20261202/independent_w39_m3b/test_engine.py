"""Correctness tests for the W(3,9) engine: delta arithmetic + known E=0 objects."""
import json, os, sys
import numpy as np
import w39

HERE = os.path.dirname(os.path.abspath(__file__))

pts, lines = w39.load_or_build()
pl = w39.verify_geometry(pts, lines)
sp = json.load(open(os.path.join(HERE, "spread.json")))

# ---- 1. a 1-ovoid (ovoid) = 82 points pairwise non-collinear (B != 0) ----
# independent of the search: build a random cap greedily, then require E = 0.
N = len(pts)
Bm = np.zeros((N, N), np.int8)
for a in range(N):
    Bm[a] = (w39.ADD[w39.ADD[w39.MUL[pts[a, 0], pts[:, 1]],
                          w39.NEG[w39.MUL[pts[a, 1], pts[:, 0]]]] ,
                    w39.ADD[w39.MUL[pts[a, 2], pts[:, 3]],
                            w39.NEG[w39.MUL[pts[a, 3], pts[:, 2]]]]])
assert np.all(Bm == w39.NEG[Bm.T]) and np.all(np.diagonal(Bm) == 0)
collinear = (Bm == 0)

def build_cap(rng):
    chosen = []
    for p in rng.permutation(N):
        if not any(collinear[p, c] for c in chosen):
            chosen.append(int(p))
    return chosen

rng0 = np.random.default_rng(5)
cap = None
for trial in range(300):
    c = build_cap(rng0)
    if len(c) == 82:
        cap = c
        break
print(f"TEST1 random cap search: best cap size {len(c)} (target 82 = q^2+1)")
assert cap is not None, "no ovoid found by greedy cap"
# a 1-ovoid meets every line exactly once
cnts = np.array([sum(1 for q in lines[li] if int(q) in set(cap)) for li in range(len(lines))])
print(f"TEST1 ovoid: {len(cap)} points, line counts min={cnts.min()} max={cnts.max()} (expect 1/1)")
assert cnts.min() == 1 and cnts.max() == 1

eng = w39.Engine(1, pts, lines, pl, sp)
eng.sel[:] = False
mapping_ok = True
for i in range(eng.ncls):
    hits = [x for x in range(10) if int(eng.class_pts[i, x]) in set(cap)]
    if len(hits) != 1:
        mapping_ok = False
        print("class", i, "holds", len(hits), "ovoid points")
        break
    eng.sel[i, hits[0]] = True
eng.recount()
print(f"TEST1 ovoid as m=1 state: |O|={int(eng.sel.sum())} E={eng.E} (expect 0) one-per-class={mapping_ok}")
assert eng.E == 0 and mapping_ok

# ---- 2. delta consistency: E + dv must equal recomputed E ----
for m in (3, 5, 2):
    e = w39.Engine(m, pts, lines, pl, sp)
    rng = np.random.default_rng(7)
    e.random_state(rng)
    ok = True
    for t in range(400):
        D, allowed = e.delta_matrix()
        idxs = np.nonzero(allowed)
        k = int(rng.integers(0, len(idxs[0])))
        i, x, y = int(idxs[0][k]), int(idxs[1][k]), int(idxs[2][k])
        old = e.E
        e.apply(i, x, y, int(D[i, x, y]))
        e2 = np.abs(e.c - m).sum()
        if e.E != e2 or e.E - old != int(D[i, x, y]):
            ok = False
            print("DELTA MISMATCH", m, t, e.E, e2, old, D[i, x, y])
            break
    print(f"TEST2 m={m} delta arithmetic over 400 random moves: {'OK' if ok else 'FAIL'}")
    assert ok

# ---- 3. recompute-from-scratch vs incremental after many moves ----
for m in (3,):
    e = w39.Engine(m, pts, lines, pl, sp)
    rng = np.random.default_rng(11)
    e.random_state(rng)
    for t in range(3000):
        D, allowed = e.delta_matrix()
        sc = np.where(allowed, D, 10**6)
        i, x, y = np.unravel_index(int(np.argmin(sc)), sc.shape)
        if sc[i, x, y] >= 10**6:
            break
        e.apply(int(i), int(x), int(y), int(D[i, x, y]))
    c2 = np.zeros(e.NL_ns, np.int32)
    np.add.at(c2, e.idx, np.repeat(e.sel, 9, axis=1).astype(np.int32))
    print(f"TEST3 m={m} after greedy descent: incremental E={e.E} recomputed={np.abs(c2-m).sum()} c_equal={np.array_equal(c2, e.c)}")
    assert e.E == int(np.abs(c2 - m).sum()) and np.array_equal(c2, e.c)

# ---- 4. m=3 state has exactly 246 points, 3 per class ----
e = w39.Engine(3, pts, lines, pl, sp)
e.random_state(np.random.default_rng(3))
print("TEST4 m=3 state size", int(e.sel.sum()), "->", int(e.sel.sum()) * 1, "| 82*3 =", 82 * 3)
assert int(e.sel.sum()) == 246
print("ALL ENGINE TESTS PASSED")
