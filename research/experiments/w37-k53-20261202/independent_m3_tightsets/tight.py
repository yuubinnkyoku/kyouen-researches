"""Tight-set filters for the 3-ovoid problem of W(3,7).

Board = canonical ordering of research/experiments/tau-q7-and-w35-census-20261202/
w37_board.txt (points = canonical F7^4 vectors, sorted; lines = 400 tuples).

Tightness definition used (derived, then checked on the board):
  T is i-tight  <=>  |T| = i(q+1)  and  |T cap P^perp| = i + q*[P in T] for all P.
Equivalently  (A + (q+1)) v_T = 2q v_T + i*1  (A = collinearity matrix of the point graph).
This normalisation is exactly the one that reproduces BLP 2009 Thm 4.3 (|O cap T| = m i).

Everything printed in the JSON files is computed, not assumed.
"""
import itertools, json, random, time
from pathlib import Path

import numpy as np

Q = 7
N = 400
HERE = Path(__file__).resolve().parent
BOARD = HERE.parent.parent / "tau-q7-and-w35-census-20261202" / "w37_board.txt"


# ---------------------------------------------------------------- board
def canon(v):
    for x in v:
        if x % Q:
            inv = pow(int(x), -1, Q)
            return tuple((inv * y) % Q for y in v)
    raise ValueError


POINTS = sorted({canon(v) for v in itertools.product(range(Q), repeat=4) if any(v)})
assert len(POINTS) == N
IDX = {p: i for i, p in enumerate(POINTS)}


def Bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def load_lines():
    toks = BOARD.read_text().split()
    assert toks[0] == "400" and toks[1] == "400"
    v = list(map(int, toks[2:]))
    return [tuple(v[i * 8:(i + 1) * 8]) for i in range(400)]


LINES = load_lines()
assert len(LINES) == 400 and all(len(L) == 8 for L in LINES)
assert all(len(set(L)) == 8 for L in LINES)
PERP = [tuple(q for q in range(N) if Bform(POINTS[p], POINTS[q]) == 0) for p in range(N)]
assert all(len(P) == 57 for P in PERP)
PERPSET = [frozenset(P) for P in PERP]

A = np.zeros((N, N), dtype=np.int64)
for p in range(N):
    for q in PERP[p]:
        if q != p:
            A[p, q] = 1
assert (A == A.T).all() and (A.sum(1) == 56).all()

INC = [[] for _ in range(N)]
for li, L in enumerate(LINES):
    for p in L:
        INC[p].append(li)


# ---------------------------------------------------------------- tightness
def tight_index(T):
    """i if T is i-tight under the definition above, else None. Exhaustive."""
    if len(T) % (Q + 1):
        return None
    i = len(T) // (Q + 1)
    Ts = set(T)
    for p in range(N):
        c = len(Ts & PERPSET[p])
        if c != i + (Q if p in Ts else 0):
            return None
    return i


def ovoid_m(O):
    Os = set(O)
    ms = {len(Os & set(L)) for L in LINES}
    return ms.pop() if len(ms) == 1 else None


def line_counts(O):
    Os = set(O)
    return np.array([len(Os & set(L)) for L in LINES])


def is_partial_spread(T):
    """True iff T is a disjoint union of lines (greedy, valid because they are disjoint).
    NB: T may additionally contain 'transversal' lines made of one point from each
    of several classes -- the count of full lines inside T can exceed |T|/8."""
    Ts = set(T)
    if len(Ts) % 8:
        return False
    while Ts:
        L = next((L for L in LINES if set(L) <= Ts), None)
        if L is None:
            return False
        Ts -= set(L)
    return True


# ---------------------------------------------------------------- spread
SPREADFILE = (HERE.parent.parent / "tau-q7-and-w35-census-20261202" /
              "independent_q7_machinery" / "spread_w37.txt")


def check_spread(chosen):
    if len(chosen) != 50:
        return False
    used = set()
    for li in chosen:
        L = set(LINES[li])
        if len(L) != 8 or not used.isdisjoint(L):
            return False
        used |= L
    return len(used) == 400


def make_spread(seed=0):
    """Greedy, with many random restarts, else the archived spread of the canonical board."""
    for s in range(seed, seed + 400):
        rnd = random.Random(s)
        order = list(range(400))
        rnd.shuffle(order)
        used, chosen = set(), []
        for li in order:
            L = LINES[li]
            if used.isdisjoint(L):
                used |= set(L)
                chosen.append(li)
        if len(chosen) == 50 and check_spread(chosen):
            return chosen
    if SPREADFILE.exists():
        chosen = [int(x) for x in SPREADFILE.read_text().split()]
        assert check_spread(chosen), "archived spread is not a spread of this board"
        return chosen
    return None


def main():
    t0 = time.time()
    out = {}
    print(f"[board] points={N} lines={len(LINES)} |P^perp|={len(PERP[0])} deg={A[0].sum()}")

    # ---- 1. spreads / partial spreads are tight -------------------------
    spreads = []
    for s in range(8):
        sp = make_spread(s)
        if sp and sp not in spreads:
            spreads.append(sp)
        if len(spreads) >= 3:
            break
    print(f"[spread] {len(spreads)} full spreads (greedy, seeds 0..)")

    ps_test, rnd = {}, random.Random(7)
    for i in (1, 2, 3, 5, 10, 15, 20, 30, 35, 45, 50):
        idxs = rnd.sample(spreads[0], i)
        T = sorted(p for li in idxs for p in LINES[li])
        ps_test[i] = dict(n=len(T), tight_i=tight_index(T), partial_spread=True)
    print("[tight] random partial spreads i -> tight_index:",
          {k: v["tight_i"] for k, v in ps_test.items()})
    assert all(v["tight_i"] == i for i, v in ps_test.items()), ps_test
    line_tight = all(tight_index(list(L)) == 1 for L in LINES)
    print("[tight] all 400 lines are 1-tight:", line_tight)
    assert line_tight
    # control: perturb a 4-line partial spread by one point -> same size, not tight
    base = sorted(p for li in sp[:4] for p in LINES[li])
    outside = [p for p in range(N) if p not in set(base)]
    nontight = 0
    for s in range(20):
        r2 = random.Random(s)
        p_out = base[r2.randrange(len(base))]
        T = sorted((set(base) - {p_out}) | {r2.choice(outside)})
        if len(T) == 32 and tight_index(T) is None:
            nontight += 1
    print(f"[tight] control: 32-point one-point perturbations of a 4-line spread are NOT tight "
          f"in {nontight}/20 (definition is sharp)")

    # ---- 2. known m-ovoids ---------------------------------------------
    srcs = {"m2": HERE.parent / "independent_m3" / "m2_32.json",
            "m4": HERE.parent / "independent_m3" / "m4_41.json"}
    OV = {}
    ovoids = {}
    for tag, fn in srcs.items():
        d = json.loads(fn.read_text())
        pts = sorted(d["points"])
        m = ovoid_m(pts)
        assert m is not None and len(pts) == m * 50, (tag, m, len(pts))
        OV[tag] = pts
        OV[tag + "_comp"] = sorted(set(range(N)) - set(pts))
        ovoids[tag] = dict(m=m, n=len(pts), hist=d.get("hist"), source=fn.name)
        ovoids[tag + "_comp"] = dict(m=8 - m, n=N - len(pts), hist=None,
                                     source=fn.name + " (complement)")
        print(f"[ovoid] {tag}: |O|={len(pts)} measured m={m} hist={d.get('hist')}")
    assert all(ovoid_m(O) == o["m"] for tag, O in OV.items() for o in [ovoids[tag]])
    print("[ovoid] complements verified: m ->", {k: v["m"] for k, v in ovoids.items()})

    # ---- 3. forced intersection table ----------------------------------
    sp = spreads[0]
    Tdefs = {
        "line(i=1)": [p for p in LINES[sp[0]]],
        "5-tight(40=5 lines)": sorted(p for li in sp[:5] for p in LINES[li]),
        "15-tight(120=15 lines)": sorted(p for li in sp[:15] for p in LINES[li]),
        "30-tight(240=30 lines)": sorted(p for li in sp[:30] for p in LINES[li]),
        "35-tight(280=35 lines)": sorted(p for li in sp[:35] for p in LINES[li]),
        "50-tight(400=full spread)": sorted(p for li in sp for p in LINES[li]),
    }
    tab = []
    for name, T in Tdefs.items():
        i = tight_index(T)
        wit_lines = sorted(li for li in sp if set(LINES[li]) <= set(T))
        assert i is not None and len(T) == 8 * len(wit_lines), name
        Ts = set(T)
        row = dict(T=name, size=len(T), i=i, forced_3ovoid=3 * i)
        for tag, O in OV.items():
            row[tag] = len(Ts & set(O))
            assert row[tag] == ovoids[tag]["m"] * i, (name, tag, row[tag])
        tab.append(row)
        print(f"[forced] {name:27s} i={i:3d} forced=3i={3*i:4d}  "
              + "  ".join(f"{t}:{row[t]}={ovoids[t]['m']}*{i}" for t in OV))
    out["forced_intersections"] = tab
    out["ovoids"] = ovoids

    # ---- 4. the theorem: tight cuts are implied by the perp system ------
    M = (A + 8 * np.eye(N)).astype(float)
    rhs = 24.0 * np.ones(N)
    xs, *_ = np.linalg.lstsq(M, rhs, rcond=None)
    res = float(np.abs(M @ xs - rhs).max())
    u, sv, vt = np.linalg.svd(M)
    ker = [vt[k] for k in range(N) if sv[k] < 1e-8]
    check = {name: dict(i=tight_index(T), sum_x=float(xs[T].sum()),
                        forced=3 * tight_index(T),
                        err=float(abs(xs[T].sum() - 3 * tight_index(T))))
             for name, T in Tdefs.items()}
    print(f"[lp] lstsq residual={res:.2e} |x|={xs.sum():.6f} rank={int((sv>1e-8).sum())} nullity={len(ker)}")
    print("[lp] tight-set sums on a REAL solution (must equal 3i):",
          {k: round(v["err"], 12) for k, v in check.items()})
    devs = []
    for s in range(20):
        y = xs.copy()
        r2 = random.Random(s)
        for v in ker:
            y = y + r2.uniform(-2, 2) * v
        devs.append(max(abs(y[T].sum() - 3 * tight_index(T)) for T in Tdefs.values()))
    print(f"[lp] max tight-set deviation over 20 kernel shifts = {max(devs):.2e}")
    # same on the known m=2 and m=4 ovoid vectors (rhs = 8m): |O^T| must be m*i
    ev = {}
    for tag, O in OV.items():
        v = np.zeros(N)
        v[O] = 1
        r = np.abs(M @ v - 8 * ovoids[tag]["m"]).max()
        ev[tag] = dict(perp_rhs_err=float(r),
                       sums={name: int(v[T].sum()) for name, T in Tdefs.items()})
        assert r == 0
    print("[lp] known ovoids satisfy (A+8)v = 8m*1 exactly:", {k: v["perp_rhs_err"] for k, v in ev.items()})
    out["lp_implication"] = dict(residual=res, total=float(xs.sum()),
                                 rank=int((sv > 1e-8).sum()), nullity=len(ker),
                                 per_T=check, max_kernel_deviation=float(max(devs)),
                                 ovoid_rhs=ev)

    # ---- 5. near-solution analysis (incremental, fast) ------------------
    classes = [LINES[li] for li in sp]
    li_of = [[li for li in INC[p] if li in set(sp)] for p in range(N)]
    cid = {}
    for c, li in enumerate(sp):
        for j, p in enumerate(LINES[li]):
            cid[p] = (c, j)

    def run_sa(seed, iters, T0=4.0):
        r2 = random.Random(seed)
        choice = [sorted(r2.sample(range(8), 3)) for _ in range(50)]
        cnt = np.zeros(400, dtype=np.int64)
        for c in range(50):
            for j in choice[c]:
                for li in INC[classes[c][j]]:
                    cnt[li] += 1
        def defect():
            return int(np.abs(cnt - 3).sum())
        d = defect()
        hist = d
        for it in range(iters):
            c = r2.randrange(50)
            k = r2.randrange(3)
            p_old = classes[c][choice[c][k]]
            j = r2.randrange(8)
            p_new = classes[c][j]
            if p_new in [classes[c][x] for x in choice[c]]:
                continue
            for li in INC[p_old]:
                cnt[li] -= 1
            for li in INC[p_new]:
                cnt[li] += 1
            d2 = defect()
            Temp = T0 * (1 - it / iters) + 1e-3
            if d2 <= d or r2.random() < np.exp(-(d2 - d) / Temp):
                choice[c][k] = j
                d = d2
                hist = min(hist, d)
            else:
                for li in INC[p_old]:
                    cnt[li] += 1
                for li in INC[p_new]:
                    cnt[li] -= 1
            if hist == 0:
                break
        S = set(classes[c][choice[c][k]] for c in range(50) for k in range(3))
        return hist, sorted(S), cnt.copy()

    t2 = time.time()
    near_d, near_S, near_cnt = run_sa(5, 20000)
    near_Ts = set(near_S)
    rows = []
    for name, T in Tdefs.items():
        i = tight_index(T)
        sel = {li for li in sp if set(LINES[li]) <= set(T)}
        rows.append(dict(T=name, i=i, O_cap_T=len(near_Ts & set(T)), forced=3 * i,
                         gap=len(near_Ts & set(T)) - 3 * i,
                         partial_objective=int(sum(abs(near_cnt[li] - 3) for li in sel)),
                         outer_objective=int(sum(abs(near_cnt[li] - 3) for li in range(400) if li not in sel))))
    print(f"[near] SA {time.time()-t2:.0f}s -> best line-defect={near_d}, |S|={len(near_S)}")
    print("[near] (gap |O^T|-3i) vs (partial objective sum_{L in T}||O^L|-3|):")
    for r in rows:
        print("   ", r)
    ok = all(r["gap"] <= r["partial_objective"] for r in rows)
    print("[near] gap <= partial objective for every T:", ok)
    out["near_solution"] = dict(line_defect=near_d, rows=rows, gap_le_objective=ok)

    # ---- 6. honest witness search (time-boxed) -------------------------
    t3 = time.time()
    best = 10 ** 9
    wit = None
    for seed in (99, 123, 2024):
        d, S, _ = run_sa(seed, 60000)
        best = min(best, d)
        if d == 0:
            assert ovoid_m(S) == 3 and len(S) == 150
            wit = S
            break
    print(f"[search] {time.time()-t3:.0f}s spread/triple SA: best defect={best}; witness={bool(wit)}")
    out["search"] = dict(formulation="50 classes x C(8,3), SA on sum_L ||O^L|-3|",
                         seconds=round(time.time() - t3, 1), best_line_defect=int(best),
                         witness=wit)

    # ---- 7. explicit tight sets ----------------------------------------
    out["tight_sets"] = {name: dict(i=tight_index(T), size=len(T),
                                    spread_lines=sorted(li for li in sp if set(LINES[li]) <= set(T)),
                                    full_lines_contained=sum(1 for L in LINES if set(L) <= set(T)),
                                    partial_spread=True, points=T)
                         for name, T in Tdefs.items()}
    print("[sets] full lines contained in each T:",
          {k: v["full_lines_contained"] for k, v in out["tight_sets"].items()})
    out["spread"] = sp
    out["board"] = dict(points=N, lines=len(LINES), perp_size=len(PERP[0]),
                        degree=int(A[0].sum()), source=BOARD.name,
                        point_order="sorted canon(F7^4), cf. tau-q7-and-w35-census-20261202/build_w37.py")
    out["partial_spread_tightness"] = ps_test
    out["runtime_s"] = round(time.time() - t0, 1)
    (HERE / "tight_results.json").write_text(json.dumps(out, indent=1))
    print(f"[done] {time.time()-t0:.1f}s -> tight_results.json")


if __name__ == "__main__":
    main()
