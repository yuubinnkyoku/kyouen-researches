"""Two-sided sharpness test for the involution parity theorem.

The theorem says a sigma-invariant m-ovoid of W(3,q) (q odd) must have
    m in {0, q+1}                 always,
    m = (q+1)/2  additionally     when q = 1 (mod 4).

q = 5 (q = 1 mod 4):  m = 3 is allowed.  We ask the ILP for a 3-ovoid of
                      W(3,5) invariant under one involution.  A hit is a
                      certificate that the exception is real, and the theorem
                      forces its shape (exactly one of A, C; one pair per
                      A-C line).

q = 3 (q = 3 mod 4):  m = 2 is forbidden.  We enumerate *all* 2-ovoids of
                      W(3,3) by DFS and check that none is fixed by any of the
                      90 involutions.  This also re-derives the 432 count of
                      K1695 by a second implementation.
"""

import json
import os

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

from w37 import W3q

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def main():
    report = {}

    # ---------------- q = 5 : allowed case -----------------------------
    G = W3q(5)
    q = 5
    sigma, A, C = G.involution(G.hyp_lines[0])
    perm = G.sigma_perm(sigma)
    Aidx = sorted(G.pidx[p] for p in A)
    Cidx = sorted(G.pidx[p] for p in C)
    orbs = G.orbits(perm)
    print(f"q=5: {len(orbs)} orbits under one involution "
          f"(sizes {sorted({len(o) for o in orbs})})", flush=True)

    K = len(orbs)
    inc = np.zeros((K, len(G.iso_lines)), dtype=float)
    through = [[] for _ in range(len(G.points))]
    for li, L in enumerate(G.iso_pt_lines):
        for p in L:
            through[p].append(li)
    for oi, orb in enumerate(orbs):
        for p in orb:
            for li in through[p]:
                inc[oi, li] += 1
    sizes = np.array([len(o) for o in orbs], dtype=float)

    Aub = np.vstack([inc.T, sizes[None, :]])
    bub = np.concatenate([np.full(len(G.iso_lines), 3.0), [78.0]])
    res = milp(c=np.zeros(K),
               constraints=LinearConstraint(Aub, bub, bub),
               integrality=np.ones(K), bounds=Bounds(0, 1),
               options={"time_limit": 120.0, "presolve": True})
    out = {"orbits": K, "status": int(res.status), "message": str(res.message)}
    if res.x is not None:
        sel = [oi for oi in range(K) if res.x[oi] > 0.5]
        pts = sorted(p for oi in sel for p in orbs[oi])
        out["solution"] = pts
        out["size"] = len(pts)
        out["line_histogram"] = _hist(G, pts)
        out["fixed_points_in_S"] = sorted(set(pts) & (set(Aidx) | set(Cidx)))
        out["A_hits"] = len(set(pts) & set(Aidx))
        out["C_hits"] = len(set(pts) & set(Cidx))
        # the theorem forces exactly one of A, C and one pair per A-C line
        abcover = _ab_pairs(G, Aidx, Cidx, pts)
        out["pairs_per_ab_line"] = abcover
        out["is_involution_invariant"] = _invariant(perm, pts)
    report["q5_sigma_invariant_m3"] = out
    print("q=5 ILP:", json.dumps({k: v for k, v in out.items() if k != "solution"}),
          flush=True)

    # ---------------- q = 3 : forbidden case --------------------------
    G3 = W3q(3)
    solutions = enumerate_two_ovoids(G3)
    print(f"q=3: {len(solutions)} two-ovoids", flush=True)
    perms = []
    for W in G3.hyp_lines:
        sg, A3, C3 = G3.involution(W)
        perms.append(G3.sigma_perm(sg))
    uniq = sorted({tuple(p) for p in perms})
    fixed_any = 0
    for S in solutions:
        Sset = np.array(sorted(S), dtype=np.int16)
        for pr in uniq:
            if np.array_equal(np.sort(np.array(pr, dtype=np.int16)[Sset]), Sset):
                fixed_any += 1
                break
    report["q3_two_ovoids"] = {
        "count": len(solutions),
        "distinct_projective_involutions": len(uniq),
        "two_ovoids_fixed_by_some_involution": fixed_any,
        "line_histogram_check": sorted({tuple(sorted(_hist(G3, S).items())) for S in solutions})[:2],
    }
    print("q=3:", json.dumps(report["q3_two_ovoids"]), flush=True)

    with open(os.path.join(OUT, "small_q.json"), "w") as f:
        json.dump(report, f, indent=1)


def _hist(G, pts):
    s = set(pts)
    h = {}
    for L in G.iso_pt_lines:
        k = sum(1 for p in L if p in s)
        h[k] = h.get(k, 0) + 1
    return {str(k): v for k, v in sorted(h.items())}


def _invariant(perm, pts):
    s = set(pts)
    return {perm[p] for p in s} == s


def _ab_pairs(G, Aidx, Cidx, pts):
    """How many of the (q+1)^2 A-C lines carry how many S-pairs."""
    s = set(pts)
    count, per = 0, {}
    fixed = set(Aidx) | set(Cidx)
    ablines = set()
    for a in Aidx:
        for b in Cidx:
            for li, L in enumerate(G.iso_pt_lines):
                if a in L and b in L:
                    ablines.add(li)
    triples = 0
    for li in ablines:
        L = G.iso_pt_lines[li]
        others = [p for p in L if p not in fixed]
        k = sum(1 for p in others if p in s) // 2
        per[str(k)] = per.get(str(k), 0) + 1
        triples += k
    return {"lines": len(ablines), "pair_multiset": per, "total_pairs": triples}


def enumerate_two_ovoids(G):
    """All 2-ovoids of a small W(3,q) by DFS with exactly-m propagation."""
    q = G.q
    m = 2
    n = len(G.points)
    lines = G.iso_pt_lines
    through = [[] for _ in range(n)]
    for li, L in enumerate(lines):
        for p in L:
            through[p].append(li)
    target = m * (q * q + 1)
    sols = []
    state = [0] * n            # 0 unknown, 1 selected, -1 excluded

    def propagate(st, lt):
        changed = True
        while changed:
            changed = False
            for li, L in lt:
                sel = sum(1 for p in L if st[p] == 1)
                unk = [p for p in L if st[p] == 0]
                if sel > m or sel + len(unk) < m:
                    return False
                if sel == m and unk:
                    for p in unk:
                        st[p] = -1
                    changed = True
                elif sel + len(unk) == m and unk:
                    for p in unk:
                        st[p] = 1
                    changed = True
            tot = sum(1 for x in st if x == 1)
            if tot > target:
                return False
        return True

    lt = list(enumerate(lines))

    def rec(st, start):
        st = st[:]
        if not propagate(st, lt):
            return
        cnt = sum(1 for x in st if x == 1)
        if cnt == target:
            if all(sum(1 for p in L if st[p] == 1) == m for L in lines):
                sols.append([i for i, x in enumerate(st) if x == 1])
            return
        nxt = next((i for i in range(start, n) if st[i] == 0), None)
        if nxt is None:
            return
        for v in (1, -1):
            st2 = st[:]
            st2[nxt] = v
            rec(st2, nxt + 1)

    rec(state, 0)
    return sols


if __name__ == "__main__":
    main()
