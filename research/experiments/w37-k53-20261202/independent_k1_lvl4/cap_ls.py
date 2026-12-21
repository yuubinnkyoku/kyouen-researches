"""Min-conflicts CSP search for the cap configuration (one point per direction per level).

An independent set of size (q+1)|A| in the union of the levels A must take exactly one
point in every (level, direction) cell, because within one level each direction class is
a clique of size q.  Writing the chosen point in cell (t,d) as c * e_d with c in F_q^*,
the cross-level condition "t - s + w(u,v) != 0" becomes the product constraint

        c_t(d) * c_s(d') != (s - t) / w(e_d, e_d')      (t != s, d != d').

So the cap question is a finite CSP: (q+1)|A| variables over F_q^*, |A|(|A|-1)/2 * (q+1)q
"product != forbidden" constraints.  This script solves it by min-conflicts with random
restarts.  Finding cost 0 certifies f(A) = (q+1)|A| (the cap is also a proof).
"""
import sys
import random
import time
from lvl4lib import direction_table, wform, inv_mod

q = 7
DIRS = direction_table(q)
ND = len(DIRS)


def build(A, dropped=()):
    """cells (t,d) with (t,d) not in dropped; values 1..q-1."""
    cells = [(t, d) for t in A for d in range(ND) if (t, d) not in dropped]
    idx = {c: i for i, c in enumerate(cells)}
    cons = []          # (i, j, kappa) :  c_i * c_j != kappa
    for i, (t, d) in enumerate(cells):
        for j, (s, dd) in enumerate(cells):
            if j <= i or t == s or d == dd:
                continue
            wv = wform(DIRS[d], DIRS[dd], q)
            kappa = ((s - t) * inv_mod(wv, q)) % q
            cons.append((i, j, kappa))
    return cells, cons


def min_conflicts(cells, cons, seconds=10.0, seed=0, target_cost=0):
    rng = random.Random(seed)
    nv = len(cells)
    if nv == 0:
        return 0, []
    inc = [[] for _ in range(nv)]
    for ci, (i, j, k) in enumerate(cons):
        inc[i].append(ci)
        inc[j].append(ci)
    val = [rng.randrange(1, q) for _ in range(nv)]
    t_end = time.time() + seconds
    best = None
    while time.time() < t_end:
        # current cost
        def conflicted(ci):
            i, j, k = cons[ci]
            return (val[i] * val[j]) % q == k
        violated = [ci for ci in range(len(cons)) if conflicted(ci)]
        cost = len(violated)
        steps = 0
        while violated and steps < 200000 and time.time() < t_end:
            ci = violated[rng.randrange(len(violated))]
            i, j, k = cons[ci]
            vi = i if rng.random() < 0.5 else j
            bestv, bestc = None, None
            for cand in range(1, q):
                val[vi] = cand
                c = 0
                for cj in inc[vi]:
                    a, b, kk = cons[cj]
                    if (val[a] * val[b]) % q == kk:
                        c += 1
                if bestc is None or c < bestc:
                    bestc, bestv = c, cand
            # noise: sometimes take a random value instead
            if rng.random() < 0.15:
                bestv = rng.randrange(1, q)
            val[vi] = bestv
            violated = [cj for cj in range(len(cons)) if conflicted(cj)]
            cost = len(violated)
            steps += 1
        if cost == 0:
            return 0, val[:]
        if best is None or cost < best[0]:
            best = (cost, val[:])
    return best[0], best[1]


if __name__ == "__main__":
    A = tuple(int(x) for x in sys.argv[1].split(","))
    secs = float(sys.argv[2]) if len(sys.argv) > 2 else 15.0
    cells, cons = build(A)
    print(f"A={A}: {len(cells)} cells, {len(cons)} product constraints, cap={len(cells)}")
    t0 = time.time()
    found = False
    for trial in range(200):
        cost, val = min_conflicts(cells, cons, seconds=min(3.0, secs), seed=trial)
        if cost == 0:
            print(f"  CAP ATTAINED after {time.time()-t0:.1f}s (trial {trial}): "
                  f"one point per (level,direction) with no conflict -> "
                  f"f(A) = {len(cells)}")
            found = True
            break
        if time.time() - t0 > secs:
            break
    if not found:
        print(f"  no cap configuration found in {time.time()-t0:.1f}s "
              f"(best residual violation count {cost})")
