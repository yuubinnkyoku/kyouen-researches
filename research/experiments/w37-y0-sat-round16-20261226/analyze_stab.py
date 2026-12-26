"""Extract Y0's order-16 stabilizer from tracked frame-orbit audit output and
compute its action on the 300 free lines, on point-0 pairs, and candidate
symmetry-breaking/cube reductions.  Reads tracked files only; writes JSON here.
"""
from __future__ import annotations
import json, sys, time
from pathlib import Path
from itertools import combinations
from collections import Counter, defaultdict

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane

q = 7
def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) % q for j in range(4)] for i in range(4)]

def main():
    t0 = time.time()
    geo = wplane.build(7)
    pts = geo["pts"]; idx = {p: i for i, p in enumerate(pts)}
    lines = geo["iso_lines"]; through = geo["lines_through"]; n = geo["n"]
    line_set = {frozenset(L): i for i, L in enumerate(lines)}
    inst = json.loads((HERE / "instance.json").read_text())
    y0 = set(inst["y0"]); free = inst["free_lines"]; loc = {L: i for i, L in enumerate(free)}
    assert len(lines) == 400 and len(line_set) == 400
    y0check = json.loads((REPO / "research/experiments/w37-frame-pgl-orbit-20261225/input/dual_q7_m2.json").read_text())["solution"]
    assert sorted(y0) == sorted(y0check)

    smallp = REPO / "research/experiments/w37-frame-pgl-orbit-20261225/output/gsp_orbit_histogram.txt.small"
    mats = []
    for line in smallp.read_text().splitlines():
        if line.startswith("#") or not line.strip(): continue
        nums = list(map(int, line.split()))
        if nums[0] != 100: continue
        vals = nums[2:]
        assert len(vals) == 16
        mats.append([[vals[4*a+b] % q for b in range(4)] for a in range(4)])
    assert len(mats) == 16

    ident = [[int(i == j) for j in range(4)] for i in range(4)]
    def proj_key(A):
        A = [[x % q for x in row] for row in A]
        for row in A:
            for x in row:
                if x:
                    inv = pow(x, -1, q)
                    return tuple(tuple(y * inv % q for y in r) for r in A)
        raise ValueError
    H = {}
    point_perms = []
    line_perms = []
    for M in mats:
        # point action
        pp = []
        for p in pts:
            x = [sum(M[r][k] * p[k] for k in range(4)) % q for r in range(4)]
            img = idx.get(wplane.canon(x, q))
            assert img is not None
            pp.append(img)
        assert len(set(pp)) == n
        lp = []
        for L in lines:
            imgL = frozenset(pp[p] for p in L)
            li = line_set.get(imgL)
            assert li is not None, "M did not map isotropic line to isotropic line"
            lp.append(li)
        assert len(set(lp)) == 400
        assert frozenset(lp[L] for L in y0) == frozenset(y0), "M not a stabilizer of Y0"
        key = proj_key(M)
        assert key not in H, "duplicate stabilizer element"
        H[key] = pp
        point_perms.append(pp); line_perms.append(lp)
    assert len(H) == 16 and proj_key(ident) in H
    # closure in permutation representation (and matrix rep)
    pkeys = {tuple(pp) for pp in point_perms}
    assert len(pkeys) == 16
    for a in point_perms:
        for b in point_perms:
            assert tuple(a[b[p]] for p in range(n)) in pkeys
    # identify identity index
    ei = next(i for i, pp in enumerate(point_perms) if all(pp[p] == p for p in range(n)))
    assert point_perms[ei] == list(range(n))
    # element orders in permutation action
    orders = []
    for i in range(16):
        cur = list(range(n)); k = 0
        while True:
            cur = [point_perms[i][p] for p in cur]; k += 1
            if cur == list(range(n)): break
        orders.append(k)
    # free-line permutation for each element (as mapping local i -> local j)
    free_perms = []
    for lp in line_perms:
        fp = [loc[lp[L]] for L in free]
        assert sorted(fp) == list(range(300))
        free_perms.append(fp)

    # point orbits
    seen = set(); point_orbits = []
    for p in range(n):
        if p in seen: continue
        orb = sorted({pp[p] for pp in point_perms})
        seen |= set(orb); point_orbits.append(orb)
    # free-line orbits under full H
    seen = set(); line_orbits = []
    for i in range(300):
        if i in seen: continue
        orb = sorted({fp[i] for fp in free_perms})
        seen |= set(orb); line_orbits.append(orb)
    orbit_sizes = Counter(len(o) for o in line_orbits)

    # point stabilizer and its action on pairs of free lines through p
    def pair_orbits_at(p):
        row = inst["point_rows"][p]  # six local free-line ids
        stab_idx = [i for i, pp in enumerate(point_perms) if pp[p] == p]
        pairs = list(combinations(range(6), 2))
        pos = {r: a for a, r in enumerate(row)}
        seen = set(); orbs = []
        for pr in pairs:
            if pr in seen: continue
            orb = set()
            for hi in stab_idx:
                fp = free_perms[hi]
                img = tuple(sorted((pos[fp[row[pr[0]]]], pos[fp[row[pr[1]]]])))
                orb.add(img)
            seen |= orb; orbs.append(sorted(orb))
        return len(stab_idx), orbs
    pair_info = {}
    stabsz = Counter()
    best = []
    for p in range(n):
        sz, orbs = pair_orbits_at(p)
        stabsz[sz] += 1
        pair_info[p] = {"stab_size": sz, "orbit_sizes": Counter(len(o) for o in orbs)}
        best.append((len(orbs), p, sz, [sorted(o) for o in orbs]))
    best.sort(key=lambda t: (t[0], t[2], t[1]))
    # For p=0 detailed
    sz0, orbs0 = pair_orbits_at(0)
    row0 = inst["point_rows"][0]
    pair_orbits0_labels = []
    for o in orbs0:
        reps = [tuple(row0[x] for x in pr) for pr in o]
        pair_orbits0_labels.append({"size": len(o), "pairs_index": [list(pr) for pr in o],
                                    "local_pairs": [list(r) for r in reps]})

    # regular free-line orbits (size 16) for lex-leader-on-orbit option
    reg = [o for o in line_orbits if len(o) == 16]

    # identity action check + moved vars per nonidentity
    moved = [sum(1 for i in range(300) if free_perms[hi][i] != i) for hi in range(16)]

    out = {
        "group_order": 16, "projective_orders_from_perm_action": dict(Counter(orders)),
        "n_point_orbits": len(point_orbits), "point_orbit_sizes": dict(Counter(len(o) for o in point_orbits)),
        "n_free_line_orbits": len(line_orbits), "free_line_orbit_sizes": {str(k): v for k, v in sorted(orbit_sizes.items())},
        "regular_free_line_orbit_first5": reg[:5],
        "point_stabilizer_size_hist": {str(k): v for k, v in sorted(stabsz.items())},
        "pair_orbit_count_at_point0": len(orbs0), "point0_stab_size": sz0,
        "point0_pair_orbits": pair_orbits0_labels,
        "min_pair_orbit_count_all_points": best[0][0],
        "points_with_min_pair_orbits": [t[1] for t in best if t[0] == best[0][0]][:20],
        "best_point_detail": {"point": best[0][1], "n_orbits": best[0][0], "stab_size": best[0][2], "orbits_local_pairs": best[0][3]},
        "n_distinct_top_pair_orbit_patterns": len({tuple(sorted(map(len, t[3]))) for t in best}),
        "top_patterns": {str(k): v for k, v in Counter(tuple(sorted(map(len, t[3]))) for t in best).items()},
        "moved_vars_per_nonid": moved,
        # store permutations for downstream
        "free_perms": free_perms, "point_perms": point_perms,
        "point0_pair_orbits_reps_local": [sorted(o)[0] for o in orbs0],
        "point0_row": row0,
        "free_orbits": line_orbits,
    }
    (HERE / "stab_analysis.json").write_text(json.dumps(out, indent=1) + "\n")
    for k in ["group_order", "projective_orders_from_perm_action", "n_point_orbits", "point_orbit_sizes",
              "n_free_line_orbits", "free_line_orbit_sizes", "point_stabilizer_size_hist",
              "pair_orbit_count_at_point0", "point0_stab_size", "min_pair_orbit_count_all_points",
              "points_with_min_pair_orbits", "best_point_detail", "top_patterns", "moved_vars_per_nonid"]:
        print(k, "=", out[k])
    print("point0 pair orbits:")
    for o in pair_orbits0_labels: print(" ", o)
    print("first regular free-line orbits:", reg[:3])
    print("elapsed", round(time.time() - t0, 2))

if __name__ == "__main__":
    main()
