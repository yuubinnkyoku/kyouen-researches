"""What separates the two Sp(4,3)-orbits of 2-covers of W(3,3)?

`orbits.py` finds 324 two-covers split as 162 + 162.  This script asks what the
difference is, using invariants that are computable from a single representative:

  * the derived graph H (vertices = the chosen lines, one edge per point), its
    spectrum, its number of 4- and 5-cycles;
  * whether the complement of a 2-cover lies in the same orbit (q+1-2 = 2, so
    complementation is an involution of the family);
  * the number of 2-covers sharing k lines with a fixed one, which compares the two
    orbits without choosing an invariant.

Everything is computed on the exact solution family, which is complete (the
enumeration is asserted uncapped).
"""

import json
from collections import Counter
from pathlib import Path

import numpy as np

import spectrum_mip as S
from enumerate_exact import enumerate_side
from orbits import generators, orbits

OUT = Path(__file__).parent / "output"


def h_of(chosen, point_sets, n):
    """Derived graph H: vertices = chosen lines, one edge per point."""
    pos = {l: i for i, l in enumerate(sorted(chosen))}
    adj = np.zeros((len(pos), len(pos)), dtype=np.int64)
    for p in range(n):
        through = [pos[l] for l in point_sets[p] if l in pos]
        assert len(through) == 2
        a, b = through
        adj[a][b] = adj[b][a] = 1
    return adj


def cycles(adj):
    """(number of 4-cycles, number of 5-cycles) of a triangle-free simple graph.

    Both counts use identities that need no enumeration:
      4-cycles: sum over unordered pairs {a,b} of C(|N(a) cap N(b)|, 2) counts every
                4-cycle once per diagonal, and a 4-cycle has two diagonals.
      5-cycles: in a triangle-free graph every closed 5-walk is a genuine 5-cycle
                (a repeated vertex would give a triangle), and each 5-cycle yields
                10 such walks (5 starts x 2 directions), so trace(A^5)/10.
    An earlier brute-force walker in this file reported 13/41 and 15/44; these
    identities give 10/32 for both orbits, so the walker was wrong and was removed.
    """
    deg = adj.sum(1)
    assert set(deg.tolist()) == {int(deg[0])}, deg
    # triangle-free check: no vertex has an edge inside its neighbourhood
    a2 = adj.astype(np.int64) @ adj.astype(np.int64)
    a3 = a2 @ adj.astype(np.int64)
    assert int(np.trace(a3)) == 0, "graph has triangles"
    assert np.all(np.diag(a2) == adj.sum(1)), "A^2 diagonal is the degree"
    v = adj.shape[0]
    four = sum(int(a2[a][b] * (a2[a][b] - 1) // 2)
               for a in range(v) for b in range(a + 1, v)) // 2
    a5 = np.linalg.matrix_power(adj.astype(np.int64), 5)
    five = int(np.trace(a5)) // 10
    return four, five


def wl_hash(adj, rounds=5):
    """1-dimensional Weisfeiler-Leman stable colour histogram (an isomorphism invariant)."""
    v = adj.shape[0]
    colour = [1] * v
    for _ in range(rounds):
        newc = []
        table = {}
        for i in range(v):
            key = (colour[i], tuple(sorted(colour[j] for j in range(v) if adj[i][j])))
            if key not in table:
                table[key] = len(table)
            newc.append(table[key])
        colour = newc
    hist = {}
    for c in colour:
        hist[c] = hist.get(c, 0) + 1
    return tuple(sorted(hist.values()))


def adjacent_common_multiset(adj):
    a2 = adj.astype(np.int64) @ adj.astype(np.int64)
    v = adj.shape[0]
    return tuple(sorted(int(a2[a][b]) for a in range(v) for b in range(a + 1, v)))


def isomorphic(A, B, limit=2 * 10 ** 6):
    """Backtracking isomorphism test for two small graphs of equal degree."""
    v = A.shape[0]
    nA = [set(np.nonzero(A[i])[0].tolist()) for i in range(v)]
    nB = [set(np.nonzero(B[i])[0].tolist()) for i in range(v)]
    if sorted(len(x) for x in nA) != sorted(len(x) for x in nB):
        return False, None
    order = sorted(range(v), key=lambda i: -len(nA[i]))
    mapping, used, steps = {}, set(), [0]

    def rec(k):
        steps[0] += 1
        if steps[0] > limit:
            raise RuntimeError("step limit")
        if k == v:
            return True
        a = order[k]
        for b in range(v):
            if b in used or len(nB[b]) != len(nA[a]):
                continue
            if any((a2 in nA[a]) != (b2 in nB[b]) for a2, b2 in mapping.items()):
                continue
            mapping[a] = b
            used.add(b)
            if rec(k + 1):
                return True
            del mapping[a]
            used.discard(b)
        return False

    try:
        return (True, dict(mapping)) if rec(0) else (False, None)
    except RuntimeError:
        return (None, None)


def main():
    q = 3
    pts, lines, N = S.build(q)
    n = N.shape[0]
    point_sets = [set(np.nonzero(N[:, p])[0].tolist()) for p in range(n)]
    _, line_perms = generators(q, pts, lines)

    found, total, capped, nodes = enumerate_side(q, N, 2, "line", 3 * 10 ** 6,
                                                 max_store=10 ** 9)
    assert not capped and len(found) == total == 324

    # label each solution by its orbit
    fam = set(found)
    label = {}
    unseen = set(fam)
    reps = []
    while unseen:
        seed = next(iter(unseen))
        seen = {seed}
        stack = [seed]
        while stack:
            cur = stack.pop()
            for perm in line_perms:
                nxt = frozenset(perm[o] for o in cur)
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        for s in seen:
            label[s] = len(reps)
        reps.append(seed)
        unseen -= seen
    print(f"{total} two-covers, {len(reps)} orbits, sizes "
          f"{[sum(1 for v in label.values() if v == i) for i in range(len(reps))]}",
          flush=True)

    # complement action
    comp_orbit = Counter()
    for s in fam:
        c = frozenset(range(n)) - s
        assert c in fam
        comp_orbit[(label[s], label[c])] += 1
    print(f"complement orbit map: {dict(comp_orbit)}", flush=True)

    # invariants per orbit
    info = {}
    for i, rep in enumerate(reps):
        adj = h_of(rep, point_sets, n)
        spec = np.round(np.linalg.eigvalsh(adj.astype(float)), 6).tolist()
        cyc = cycles(adj)
        info[f"orbit{i}"] = {
            "size": sum(1 for v in label.values() if v == i),
            "H_vertices": int(adj.shape[0]),
            "H_regular": sorted({int(adj[i].sum()) for i in range(adj.shape[0])}),
            "H_spectrum": sorted(spec, reverse=True),
            "H_4_cycles": cyc[0],
            "H_5_cycles": cyc[1],
            "H_wl_histogram": list(wl_hash(adj)),
            "H_pair_common_multiset": list(adjacent_common_multiset(adj)),
        }
        print(f"orbit{i}: size={info[f'orbit{i}']['size']} "
              f"C4={cyc[0]} C5={cyc[1]} WL={list(wl_hash(adj))}", flush=True)

    # are the two derived graphs isomorphic?
    if len(reps) == 2:
        adj0 = h_of(reps[0], point_sets, n)
        adj1 = h_of(reps[1], point_sets, n)
        same, witness = isomorphic(adj0, adj1)
        info["H_isomorphic_between_orbits"] = same
        print(f"H(orbit0) isomorphic to H(orbit1): {same}", flush=True)

    # does the intersection size mod 3 decide the orbit, for ALL pairs?
    sols = sorted(fam, key=sorted)
    V = np.zeros((len(sols), n), dtype=np.int64)
    for i, sol in enumerate(sols):
        for o in sol:
            V[i, o] = 1
    lab = np.array([label[sol] for sol in sols])
    M = V @ V.T
    same = lab[:, None] == lab[None, :]
    mask = ~np.eye(len(sols), dtype=bool)
    mod = M % 3
    crit_all = bool(((mod == 2) == same)[mask].all())
    info["criterion_all_pairs"] = {
        "pairs": int(mask.sum()),
        "mod3_on_same_orbit": sorted({int(x) for x in mod[same & mask]}),
        "mod3_on_cross_orbit": sorted({int(x) for x in mod[~same & mask]}),
        "intersection_mod3_2_iff_same_orbit": crit_all,
    }
    print(f"all-pairs criterion |Y cap Y'| == 2 mod 3 iff same orbit: {crit_all}", flush=True)

    # relative position: intersections with a fixed representative
    rep0 = reps[0]
    dist = {0: Counter(), 1: Counter()}
    for s in fam:
        dist[label[s]][len(s & rep0)] += 1
    info["intersection_with_rep0"] = {str(k): dict(sorted(v.items()))
                                      for k, v in dist.items()}
    print(f"intersections with orbit0 representative: {info['intersection_with_rep0']}",
          flush=True)

    OUT.mkdir(exist_ok=True)
    (OUT / "orbit_invariants_q3.json").write_text(json.dumps(info, indent=1))
    print(json.dumps({k: v for k, v in info.items() if k.startswith("orbit")}, indent=1))


if __name__ == "__main__":
    main()
