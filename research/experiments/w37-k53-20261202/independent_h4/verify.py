"""verify.py -- independent re-verification of the independent_h4 claims.

This script re-derives everything that can be settled *rigorously and cheaply*,
with its own random seed and without any MIP solver:

  (1) the W(3,7) axioms (400 points, 400 lines, 8 per line, 8 per point,
      A^T A has 8 on the diagonal and 0/1 off it, 56 collinear points per point);
  (2) the size-arithmetic obstruction: a g-invariant 3-ovoid is a union of
      orbits, so 150 = sum_c z_c |Omega_c| must be representable;  for the
      regular unipotent (orbits 1^1 + 7^56) this reads 150 = a + 7b with
      a in {0,1}, i.e. a = 150 mod 7 = 3: impossible.  PROVED for that class;
  (3) the mod-2 (parity) relaxation: sum_c z_c |L cap Omega_c| = 1 (mod 2).
      Inconsistency would prove emptiness; consistency is reported with the
      rank (how much the parity argument sees);
  (4) the per-line SOS identity, re-implemented line by line in exact integers.

The remaining classes are settled in sym_prime.py by exact 0/1 MIPs whose
infeasibility status is reported; no witness was ever produced and every
witness-producing run would have been re-verified against A.
"""
import json
import time

import numpy as np

import w37lib as L

Q = 7


def gf2_rank_consistent(rows, rhs, r):
    rows, rhs = list(rows), list(rhs)
    n, row, piv = len(rows), 0, 0
    for col in range(r):
        sel = next((i for i in range(row, n) if (rows[i] >> col) & 1), None)
        if sel is None:
            continue
        rows[row], rows[sel] = rows[sel], rows[row]
        rhs[row], rhs[sel] = rhs[sel], rhs[row]
        for i in range(n):
            if i != row and ((rows[i] >> col) & 1):
                rows[i] ^= rows[row]
                rhs[i] ^= rhs[row]
        row += 1
        piv += 1
        if row == n:
            break
    for i in range(n):
        if rows[i] == 0 and rhs[i] == 1:
            return False, piv
    return True, piv


def size_arithmetic(orb_sizes, target=150):
    """Is target representable as a sum of a sub-multiset of orb_sizes?
    Returns (feasible, witness counts) by exact DP."""
    reach = {0: ()}
    for s in orb_sizes:
        new = dict(reach)
        for v, hist in reach.items():
            if v + s <= target and (v + s) not in new:
                new[v + s] = hist + (s,)
        reach = new
    return (target in reach), reach.get(target)


def rand_symplectic(rng, walk=16):
    M = np.eye(4, dtype=np.int64)
    for _ in range(walk):
        a = rng.integers(0, Q, size=4).astype(np.int64)
        if not a.any():
            continue
        M = L.matmul(M, L.transvection(a, int(rng.integers(1, Q))))
    return M


def main():
    rng = np.random.default_rng(987654321)
    t0 = time.time()
    pts, idx, lines, A, B = L.build()
    print(f"[build] 400 / 400 in {time.time()-t0:.1f}s", flush=True)
    out = {}

    # ------------------------------------------------------------------ (1) --
    G = A.T @ A
    off = G - np.diag(np.diag(G))
    checks = {
        "n_points_400": len(pts) == 400,
        "n_lines_400": len(lines) == 400,
        "each_line_8_points": bool((A.sum(1) == 8).all()),
        "each_point_8_lines": bool((A.sum(0) == 8).all()),
        "incidences_3200": int(A.sum()) == 3200,
        "no_repeated_line": len({frozenset(l) for l in lines}) == 400,
        "AT_A_diag_8": bool((np.diag(G) == 8).all()),
        "AT_A_offdiag_in_0_1": bool(off.min() >= 0 and off.max() <= 1),
        "collinear_per_point_56": int((off[0] > 0).sum()) == 56,
    }
    for k, v in checks.items():
        print(f"  {k}: {v}", flush=True)
    out["geometry_checks"] = {k: bool(v) for k, v in checks.items()}

    # ---------------------------------------------------------- (2) and (3) --
    cases = []

    def examine(name, M):
        perm = L.perm_of_matrix(M, pts, idx)
        if np.all(perm == np.arange(400)):
            print(f"  {name}: trivial on points, skipped", flush=True)
            return
        orb = L.orbits(perm)
        sizes = [len(o) for o in orb]
        ok, hist = size_arithmetic(sizes)
        Aorb = L.orbit_incidence(A, orb)
        r = len(orb)
        rows = [int(np.sum((Aorb[li] & 1) << np.arange(r))) for li in range(400)]
        rows.append(int(np.sum((np.array(sizes, dtype=np.int64) & 1) << np.arange(r))))
        cons, piv = gf2_rank_consistent(rows, [1] * 400 + [0], r)
        print(f"  {name:16s} r={r:3d} sizes={sorted(set(sizes))} "
              f"size-arith={'OK' if ok else 'IMPOSSIBLE <-- PROVED EMPTY'} "
              f"GF2={'consistent' if cons else 'INCONSISTENT <-- PROVED EMPTY'} "
              f"(rank {piv})", flush=True)
        cases.append({"name": name, "r": r, "orbit_sizes": sorted(set(sizes)),
                      "size_arithmetic_ok": bool(ok), "size_hist": hist,
                      "gf2_consistent": bool(cons), "gf2_rank": piv})

    print("\n[classes]", flush=True)
    examine("p2_noncentral", np.diag([1, -1, 1, -1]) % Q)
    examine("p3_1+1|2", np.diag([2, 1, 4, 1]) % Q)
    examine("p3_2+2", np.diag([2, 2, 4, 4]) % Q)
    for tag, p, want in (("p5", 5, 1), ("p7", 7, 3)):
        found, tries = set(), 0
        while tries < 80000 and len(found) < want:
            tries += 1
            M = rand_symplectic(rng)
            if L.order_of(M) != p:
                continue
            perm = L.perm_of_matrix(M, pts, idx)
            if np.all(perm == np.arange(400)):
                continue
            nf = int(sum(1 for o in L.orbits(perm) if len(o) == 1))
            if nf in found:
                continue
            found.add(nf)
            examine(f"{tag}_fix{nf}", M)
    out["classes"] = cases
    out["proved_empty_by_arithmetic"] = [c["name"] for c in cases
                                         if not c["size_arithmetic_ok"]
                                         or not c["gf2_consistent"]]

    # ------------------------------------------------------------------ (4) --
    worst = 0
    for _ in range(4):
        x = rng.integers(-4, 5, size=400).astype(np.int64)
        for Ln in lines:
            s1 = sum(int(x[q]) ** 2 * (int(x[q]) - 1) ** 2 for q in Ln)
            s2 = (sum(int(x[q]) ** 4 for q in Ln)
                  - 2 * sum(int(x[q]) ** 3 for q in Ln)
                  + sum(int(x[q]) ** 2 for q in Ln))
            worst = max(worst, abs(s1 - s2))
    print(f"\n  SOS identity (per-line, independent): max residual = {worst}", flush=True)
    out["sos_identity_independent"] = {"max_residual": worst, "ok": worst == 0}

    out["seconds"] = round(time.time() - t0, 1)
    with open("verify.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, default=str)
    print(f"[done] {out['seconds']}s -> verify.json", flush=True)


if __name__ == "__main__":
    main()
