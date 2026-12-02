"""gf2_orbit.py -- RIGOROUS, solver-free infeasibility certificates for the
orbit-constant 0/1 problem, via reduction mod 2.

For a g-invariant 3-ovoid S = union of the orbits Omega_c (z_c in {0,1}):

      |S cap L| = 3  ==>   sum_c z_c |L cap Omega_c| = 3
                        ==>   sum_c z_c |L cap Omega_c| = 1   (mod 2).

The mod-2 system is a *necessary* condition, i.e. a relaxation.  If it is
INCONSISTENT as a GF(2) linear system, then no g-invariant 3-ovoid exists —
a rigorous proof with no floating point and no search.  If it is consistent we
report the affine solution space (dimension) and fall back to search.

Gaussian elimination over GF(2) with Python integers as bit rows.
"""
import json
import time

import numpy as np

import w37lib as L

Q = 7


def gf2_solve(rows, rhs, r):
    """Solve the GF(2) system  rows . z = rhs  (rows: list of int bitmasks).
    Returns (consistent, rank, particular solution bitmask, free columns)."""
    rows = list(rows)
    rhs = list(rhs)
    n = len(rows)
    pivots = []
    row = 0
    for col in range(r):
        sel = None
        for i in range(row, n):
            if (rows[i] >> col) & 1:
                sel = i
                break
        if sel is None:
            continue
        rows[row], rows[sel] = rows[sel], rows[row]
        rhs[row], rhs[sel] = rhs[sel], rhs[row]
        for i in range(n):
            if i != row and ((rows[i] >> col) & 1):
                rows[i] ^= rows[row]
                rhs[i] ^= rhs[row]
        pivots.append(col)
        row += 1
        if row == n:
            break
    # inconsistency: 0 = 1
    for i in range(n):
        if rows[i] == 0 and rhs[i] == 1:
            return False, len(pivots), None, None
    x = 0
    for k, col in enumerate(pivots):
        if rhs[k]:
            x |= (1 << col)
    free = [c for c in range(r) if c not in set(pivots)]
    return True, len(pivots), x, free


def rand_symplectic(rng, walk=16):
    M = np.eye(4, dtype=np.int64)
    for _ in range(walk):
        a = rng.integers(0, Q, size=4).astype(np.int64)
        if not a.any():
            continue
        M = L.matmul(M, L.transvection(a, int(rng.integers(1, Q))))
    return M


def gf2_certificate(A, orb, name, out):
    Aorb = L.orbit_incidence(A, orb)
    r = Aorb.shape[1]
    rows = [int(np.sum((Aorb[li] & 1) << np.arange(r))) for li in range(A.shape[0])]
    # the cardinality equation |S| = 150 must also hold:  sum z_c |Omega_c| = 150
    sizes = np.array([len(o) for o in orb], dtype=np.int64)
    rows.append(int(np.sum((sizes & 1) << np.arange(r))))
    rhs = [1] * A.shape[0] + [150 & 1]
    t0 = time.time()
    ok, rank, x, free = gf2_solve(rows, rhs, r)
    dt = round(time.time() - t0, 3)
    if not ok:
        print(f"  {name:16s} r={r:3d}  GF(2): INCONSISTENT  -> no g-invariant 3-ovoid "
              f"(PROVED)  [{dt}s]")
        out.append({"name": name, "r": r, "gf2": "INCONSISTENT", "rank": rank})
        return False
    # count solutions of the GF(2) relaxation
    print(f"  {name:16s} r={r:3d}  GF(2): consistent, rank={rank}, "
          f"dim={r - rank} ({2**(r-rank)} solutions)  [{dt}s]")
    out.append({"name": name, "r": r, "gf2": "CONSISTENT", "rank": rank, "dim": r - rank})
    return True


def main():
    rng = np.random.default_rng(20261203)
    t0 = time.time()
    pts, idx, lines, A, B = L.build()
    print(f"[build] in {time.time()-t0:.1f}s")
    out = []
    print("\n[GF(2) certificates]  sum_c z_c |L cap Omega_c| = 1 (mod 2)")

    def add(name, M):
        perm = L.perm_of_matrix(M, pts, idx)
        if np.all(perm == np.arange(400)):
            return False
        gf2_certificate(A, L.orbits(perm), name, out)
        return True

    add("p2_noncentral", np.diag([1, -1, 1, -1]) % Q)
    add("p3_1+1|2", np.diag([2, 1, 4, 1]) % Q)
    add("p3_2+2", np.diag([2, 2, 4, 4]) % Q)

    want = {"p5": 1, "p7": 3}
    for tag, p in (("p5", 5), ("p7", 7)):
        found, tries = {}, 0
        while tries < 80000 and len(found) < want[tag]:
            tries += 1
            M = rand_symplectic(rng)
            if L.order_of(M) != p:
                continue
            perm = L.perm_of_matrix(M, pts, idx)
            if np.all(perm == np.arange(400)):
                continue
            orb = L.orbits(perm)
            nf = int(sum(1 for o in orb if len(o) == 1))
            if nf in found:
                continue
            found[nf] = True
            gf2_certificate(A, orb, f"{tag}_fix{nf}", out)

    with open("gf2_orbit.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    n_inc = sum(1 for o in out if o["gf2"] == "INCONSISTENT")
    print(f"\n[summary] {n_inc}/{len(out)} classes proved empty by the GF(2) relaxation alone")
    print(f"[done] {round(time.time()-t0,1)}s -> gf2_orbit.json")


if __name__ == "__main__":
    main()
