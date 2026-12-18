"""W76: independent reimplementation of the W58 local relaxation LP_W(d).

V = {h-W..h} (pair indices).  d = h-k is forced B; every other pair of V gets
one label in {L,H,N}, with at most 3 N's.  For each kept forbidden quadruple Q
that, after dropping 0 and +-d, has all remaining points inside +-V, the clause
"at least one remaining point is not selected" is imposed.  N pairs are unselected
on both sides, so a literal is satisfied by N; otherwise "not selected" means the
opposite side label (H for a low point, L for a high point).

We enumerate every N-set of size <= 3 and solve the remaining clauses as a plain
CNF over the binary choice x_v = (label(v) == H).  UNSAT for all N-sets means
LP_W(d) is UNSAT.  This is an independent port of W58's 3-label DFS.
"""
from __future__ import annotations
import array
import itertools
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def load_kept(path: Path, p: int):
    data = path.read_text().split()
    nums = array.array("q", map(int, data))
    kept = []
    for i in range(0, len(nums), 4):
        q = (nums[i], nums[i + 1], nums[i + 2], nums[i + 3])
        if len({min(t, p - t) for t in q}) == 4:
            kept.append(q)
    return kept, len(nums) // 4


def window_clauses(p, k, W, kept):
    h = (p - 1) // 2
    d = h - k
    V = set(range(h - W, h + 1)) - {d}
    out = []
    for q in kept:
        req = {}
        ok = True
        for t in q:
            if t == 0 or min(t, p - t) == d:
                continue
            v = min(t, p - t)
            if v not in V:
                ok = False
                break
            sign = t > h  # high side
            if v in req and req[v] != sign:
                ok = False
                break
            req[v] = sign
        if not ok or not req:
            continue
        # literal x_v if the point must become unselected by taking the other side:
        # low point unselected <=> label H <=> x_v ; high point <=> label L <=> not x_v
        out.append(tuple((v, not s) for v, s in req.items()))
    return V, out


def dpll(cls, ASSIGN):
    # cls: list of tuples of (var, sign) with sign=True meaning x_var
    while True:
        rem = []
        unit = None
        for c in cls:
            r = []
            sat = False
            for v, s in c:
                if v in ASSIGN:
                    if ASSIGN[v] == s:
                        sat = True
                        break
                else:
                    r.append((v, s))
            if sat:
                continue
            if not r:
                return False
            rem.append(tuple(r))
            if len(r) == 1:
                unit = r[0]
        if not rem:
            return True
        if unit is not None:
            v, s = unit
            if v in ASSIGN and ASSIGN[v] != s:
                return False
            ASSIGN[v] = s
            cls = rem
            continue
        counts = {}
        for c in rem:
            for v, s in c:
                counts[v] = counts.get(v, 0) + 1
        v = max(counts, key=counts.get)
        for s in (False, True):
            old = ASSIGN.copy()
            ASSIGN[v] = s
            if dpll(rem, ASSIGN):
                ASSIGN.clear(); ASSIGN.update(old)
                return True
            ASSIGN.clear(); ASSIGN.update(old)
        return False


def lp_unsat(p, k, W, kept):
    V, clauses = window_clauses(p, k, W, kept)
    vals = sorted(V)
    n = len(vals)
    for size in range(0, 4):
        for N in itertools.combinations(vals, size):
            Ns = set(N)
            # pre-check: a clause made only of N points is satisfied; drop N literals
            cls = []
            for c in clauses:
                if any(v in Ns for v, s in c):
                    continue  # an N pair is unselected on both sides -> clause satisfied
                cls.append(c)
            if dpll(cls, {}):
                return False
    return True


def w_star(p, k, kept, wmax=24):
    for W in range(1, wmax + 1):
        if lp_unsat(p, k, W, kept):
            return W
    return None


def witness_test():
    """Every known SAT witness must project to a model of LP_W for every W."""
    p = 2207
    kept, _ = load_kept(ROOT / "research/experiments/w64-c4-encoding-independence-omp-20261213/edges_2207.txt", p)
    srcs = {
        7: "research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/final-k7-d1096-cadical195-b1000000/witness_points.txt",
        8: "research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/w74fresh-k8-d1095-cadical195-b1000000/witness_points.txt",
        9: "research/experiments/w65-c4-unknown-1m-complete-20261215/scratch/witness_d1094.txt",
        41: "research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/w74fresh-k41-d1062-cadical195-b1000000/witness_points.txt",
        42: "research/experiments/w65-c4-unknown-1m-complete-20261215/scratch/witness_d1061.txt",
        43: "research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/w74fresh-k43-d1060-cadical195-b1000000/witness_points.txt",
        44: "research/experiments/w74-c4-k44-sat-repro-omp-20261216/output/final-k44-d1059-cadical195-b1000000/witness_points.txt",
    }
    h = (p - 1) // 2
    for k, rel in srcs.items():
        pts = set(map(int, (ROOT / rel).read_text().split()))
        labels = {}
        for i in range(1, h + 1):
            lo, hi = i in pts, (p - i) in pts
            labels[i] = "B" if lo and hi else "N" if not lo and not hi else "L" if lo else "H"
        for W in (1, 3, 5, 6, 8, 10, 12, 15, 20):
            V, clauses = window_clauses(p, k, W, kept)
            bad = 0
            for c in clauses:
                if not any(labels[v] == "N" or (labels[v] == "H") == s for v, s in c):
                    bad += 1
            if bad:
                print("WITNESS VIOLATION", k, W, bad)
                return False
    print("witness projection check: OK")
    return True


if __name__ == "__main__":
    import sys, time
    if "--witness-test" in sys.argv:
        raise SystemExit(0 if witness_test() else 1)
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 2207
    paths = {
        2207: ROOT / "research/experiments/w64-c4-encoding-independence-omp-20261213/edges_2207.txt",
        2531: Path("/home/hatch/workspace/kyouen-omp/bin/kyouen-parabola/edges_2531.txt"),
        2647: ROOT / "research/experiments/w47-conjectures-omp-20261119/edges_2647.txt",
        3251: Path("/home/hatch/workspace/kyouen-omp/bin/p3251_drat/edges_3251.txt"),
    }
    kept, nraw = load_kept(paths[p], p)
    print(f"p={p} edges={nraw} kept={len(kept)}", flush=True)
    for k in [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 39, 40, 41, 42, 43, 44, 48]:
        if k >= (p - 1) // 2:
            continue
        t = time.time()
        w = w_star(p, k, kept, 24)
        print(f"k={k} tau_B={w} secs={time.time()-t:.2f}", flush=True)
