"""sym_prime.py -- symmetry test for 3-ovoids (hence for H_4) in W(3,7).

MAIN LOGICAL POINT
------------------
If a 3-ovoid S is invariant under a subgroup H <= Sp(4,7), H != 1, then by Cauchy H
has an element g of prime order p in {2,3,5,7}.  -I is in the kernel of the action on
points and every S is invariant under it, so the effective group is
PSp(4,7) = Sp(4,7)/{+-I}.  Hence

    (no nontrivial prime-order element of PSp(4,7) has an invariant 3-ovoid)
      ==> every 3-ovoid has trivial stabiliser in PSp(4,7)
      ==> no 3-ovoid is constant on the orbits of ANY nontrivial subgroup.

So six elements (one per prime-order class) dominate ALL subgroup enumerations
(spread stabiliser, Sylow subgroups, point stabilisers, ...).

Prime-order classes of Sp(4,7) (symplectic rational canonical form):
  p=2 : x^2=1, semisimple (char 7 odd): types by dim V_+ in {0,2,4};
        V_+ = V (identity) and V_+ = 0 (-I, trivial on points) are excluded.
        Nondegenerate 2-spaces are hyperbolic planes, both isotropic lines
        nondegenerate => P(V_+), P(V_-) are PG-lines but NOT W-lines.  1 class.
  p=3 : 3 | q-1, split; eigenvalues 1,w,w^2 with dim V_w = dim V_{w^2} in {0,1,2},
        V_1 nondegenerate.                                             2 classes.
  p=5 : 5 | q^2+1, 5 nmid q-1: non-split (Singer); all elements of order 5 are
        conjugate (Frobenius x->x^7 permutes them).                     1 class.
  p=7 : unipotent.  Nilpotent types of N=g-I in sp(4,7) are the partitions of 4 in
        which the multiplicity of every ODD part is even: [4], [1^4], [2,2], [2,1,1].
        Trivial [1^4]; the rest are distinguished by #fixed points on points:
        [4] -> 1, [2,2] -> 8, [2,1,1] -> 57.                            3 classes.

For every representative we solve the EXACT 0/1 problem on the orbit partition
    z in {0,1}^r,   sum_c z_c |L cap Omega_c| = 3  for all 400 lines L
by a MIP (HiGHS) plus the global cardinality equation sum |Omega_c| z_c = 150, and
in addition we test the REAL relaxation exactly by Gaussian elimination over F_p
(inconsistency over F_p proves inconsistency over Q).  Every witness is re-verified
against A directly.
"""
import json
import time

import numpy as np

import w37lib as L

Q = 7
BIGP = 2_147_483_647  # 2^31-1, prime
OUT = {}


# ---------------------------------------------------------------- exact tools --
def rank_mod(M, p):
    """Rank of an integer matrix over F_p (p prime), Gaussian elimination."""
    A = (np.asarray(M, dtype=np.int64) % p).astype(np.int64).copy()
    m, n = A.shape
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if A[i, c] % p:
                piv = i
                break
        if piv is None:
            continue
        A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        col = A[:, c].copy()
        col[r] = 0
        A = (A - np.outer(col, A[r])) % p
        r += 1
        if r == m:
            break
    return r


def lin_inconsistent_modp(M, b, p=BIGP):
    """True iff M z = b has NO solution over Q (proved if inconsistent over F_p)."""
    M = np.asarray(M, dtype=np.int64)
    aug = np.hstack([M, np.asarray(b, dtype=np.int64).reshape(-1, 1)])
    return rank_mod(aug, p) > rank_mod(M, p)


def nilpotent_type(M):
    """(rank N, rank N^2, rank N^3) over F_7, N = M-I.  Identifies the Jordan type."""
    N = (np.asarray(M, dtype=np.int64) - np.eye(4, dtype=np.int64)) % Q
    ranks, X = [], N.copy()
    for _ in range(3):
        ranks.append(rank_mod(X, Q))
        X = (X @ N) % Q
    return tuple(ranks)


def jordan_name(nt):
    return {(3, 2, 1): "[4]", (2, 1, 0): "[3,1]", (2, 0, 0): "[2,2]",
            (1, 0, 0): "[2,1,1]", (0, 0, 0): "[1^4]"}.get(tuple(nt), str(nt))


# ---------------------------------------------------------------- description --
def describe(name, M, pts, idx, A, lines, note=""):
    t0 = time.time()
    assert L.is_symplectic(M), f"{name}: not symplectic"
    o = L.order_of(M)
    perm = L.perm_of_matrix(M, pts, idx)
    trivial = bool(np.all(perm == np.arange(len(pts))))
    orb = L.orbits(perm)
    sizes = sorted({len(x) for x in orb})
    Aorb = L.orbit_incidence(A, orb)
    sizes_v = np.array([len(x) for x in orb], dtype=np.int64)
    nfixed = int(sum(1 for x in orb if len(x) == 1))
    # exact real-relaxation test (mod-p inconsistency => no rational/real solution)
    rows = np.vstack([Aorb, sizes_v.reshape(1, -1)])
    rhs = np.concatenate([np.full(A.shape[0], 3, dtype=np.int64),
                          np.array([3 * A.shape[0] // 8], dtype=np.int64)])
    real_infeasible = lin_inconsistent_modp(rows, rhs)
    feas, z, info = L.orbit01_feasible(A, orb)
    rec = {"name": name, "note": note, "order": o, "trivial_on_points": trivial,
           "n_orbits": len(orb), "orbit_sizes": sizes, "n_fixed": nfixed,
           "real_relaxation_infeasible_proved": bool(real_infeasible),
           "orbit01_feasible": bool(feas),
           "solver_status": info.get("status"), "solver_message": info.get("message"),
           "seconds": round(time.time() - t0, 2)}
    if order_is_nilpotent(M):
        rec["nilpotent_type"] = jordan_name(nilpotent_type(M))
    if feas:
        S = L.union_of_orbits(orb, z)
        rec["witness_size"] = len(S)
        rec["witness_ok"] = L.is_nd_ovoid(A, S)
        np.save(f"witness_{name}.npy", np.array(sorted(S), dtype=np.int64))
    print(f"  {name:20s} ord={o} r={len(orb):3d} fixed={nfixed:3d} "
          f"realInf={str(real_infeasible):5s} 01feas={str(feas):5s} "
          f"st={info.get('status')} {rec['seconds']}s")
    return rec


def order_is_nilpotent(M):
    N = (np.asarray(M, dtype=np.int64) - np.eye(4, dtype=np.int64)) % Q
    return bool(np.all((N @ N @ N @ N) % Q == 0))


# --------------------------------------------------------------- random walk --
def rand_symplectic(rng, walk=18):
    M = np.eye(4, dtype=np.int64)
    for _ in range(walk):
        a = rng.integers(0, Q, size=4).astype(np.int64)
        if not a.any():
            continue
        M = L.matmul(M, L.transvection(a, int(rng.integers(1, Q))))
    return M


def collect(rng, target_order, predicate, tries=20000, walk=16):
    """Random walk in Sp(4,7); return the first element of the given order
    satisfying predicate(M, perm) (predicate gets the point permutation)."""
    for _ in range(tries):
        M = rand_symplectic(rng, walk)
        if L.order_of(M) != target_order:
            continue
        yield M


def main():
    rng = np.random.default_rng(20261203)
    t0 = time.time()
    pts, idx, lines, A, B = L.build()
    print(f"[build] {len(pts)} points, {len(lines)} lines, {time.time()-t0:.1f}s")
    assert A.shape == (400, 400) and (A.sum(1) == 8).all() and (A.sum(0) == 8).all()
    OUT["geometry"] = {"n_points": len(pts), "n_lines": len(lines), "per_line": 8,
                       "per_point": 8, "incidences": int(A.sum())}

    cases = []

    # ---------------------------------------------------------------- p = 2 ----
    print("\n[p=2] involutions  (semisimple, char != 2)")
    M2 = np.diag([1, -1, 1, -1]) % Q
    cases.append(describe("p2_noncentral", M2, pts, idx, A, lines,
                          note="V_+ = <e1,f1>, V_- = <e2,f2>, both hyperbolic planes"))
    cases.append(describe("p2_minusI", (-np.eye(4, dtype=np.int64)) % Q, pts, idx, A, lines,
                          note="central: acts trivially on points, no information"))

    # ---------------------------------------------------------------- p = 3 ----
    print("\n[p=3] split semisimple, eigenvalues 1,w,w^2 (w=2)")
    cases.append(describe("p3_1+1|2", np.diag([2, 1, 4, 1]) % Q, pts, idx, A, lines,
                          note="V_w=<e1>, V_w2=<f1>, V_1=<e2,f2> nondegenerate"))
    cases.append(describe("p3_2+2", np.diag([2, 2, 4, 4]) % Q, pts, idx, A, lines,
                          note="V_w=<e1,e2>, V_w2=<f1,f2>, V_1=0"))

    # ---------------------------------------------------------------- p = 5 ----
    print("\n[p=5] non-split (Singer), one class")
    M5 = None
    for M in collect(rng, 5, None, tries=20000):
        M5 = M
        break
    assert M5 is not None, "no order-5 element found"
    cases.append(describe("p5_singer", M5, pts, idx, A, lines, note="orbit size 5, no fixed points"))

    # ---------------------------------------------------------------- p = 7 ----
    print("\n[p=7] unipotent; three nontrivial nilpotent types [4],[2,2],[2,1,1]")
    found = {}
    for M in collect(rng, 7, None, tries=60000):
        perm = L.perm_of_matrix(M, pts, idx)
        nf = int((perm == np.arange(400)).sum())
        key = (jordan_name(nilpotent_type(M)), nf)
        if key not in found:
            found[key] = M.copy()
            print(f"    found type {key}")
        if len({k[1] for k in found}) >= 3:
            break
    for (jname, nf), M in sorted(found.items()):
        cases.append(describe(f"p7_{jname.replace('^','').replace('[','').replace(']','').replace(',','_')}",
                              M, pts, idx, A, lines,
                              note=f"nilpotent type {jname}, {nf} fixed points"))
    # explicit transvection (type [2,1,1]) as a cross-check on the random walk
    cases.append(describe("p7_transvection", L.transvection(pts[3]), pts, idx, A, lines,
                          note="explicit elation tau_a; fixes the 57 points of a^perp"))

    OUT["prime_order_classes"] = cases
    nontriv = [c for c in cases if not c["trivial_on_points"]]
    OUT["nontrivial_classes"] = len(nontriv)
    OUT["all_nontrivial_infeasible"] = all(not c["orbit01_feasible"] for c in nontriv)
    OUT["all_nontrivial_real_infeasible_proved"] = all(
        c["real_relaxation_infeasible_proved"] for c in nontriv)
    OUT["covered_fixed_point_counts"] = sorted({c["n_fixed"] for c in nontriv})

    # -------------------------------------------------------------- spread -----
    print("\n[spread] exact cover of the 400 points by 50 lines (ILP on A^T)")
    from scipy.optimize import milp, LinearConstraint, Bounds
    AT = A.T.astype(float)  # 400 points x 400 lines
    res = milp(c=np.ones(400), constraints=LinearConstraint(AT, np.ones(400), np.ones(400)),
               integrality=np.ones(400), bounds=Bounds(np.zeros(400), np.ones(400)),
               options={"time_limit": 120})
    if res.x is not None and res.status == 0:
        sp = [int(i) for i in np.flatnonzero(np.round(res.x).astype(int))]
        cover = set()
        for i in sp:
            cover |= set(lines[i])
        print(f"  spread: {len(sp)} lines, |covered|={len(cover)}")
        OUT["spread"] = {"n_lines": len(sp), "covers_all": len(cover) == 400, "lines": sp}
        orb = [lines[i] for i in sp]                      # 50 classes x 8 points
        feas, z, info = L.orbit01_feasible(A, orb)
        Msp = L.orbit_incidence(A, orb)
        lam = np.linalg.lstsq(Msp.astype(float), np.full(400, 3.0), rcond=None)[0]
        print(f"  union of spread lines (0/1 on classes): feasible={feas}")
        print(f"  real solution constant on classes: lambda={lam[0]:.6f} "
              f"(spread {np.ptp(lam):.1e}), |A x - 3|={np.abs(Msp @ lam - 3).max():.1e}")
        OUT["spread_classes"] = {
            "orbit01_feasible": bool(feas),
            "lambda": float(lam[0]), "lambda_spread": float(np.ptp(lam)),
            "residual_H1": float(np.abs(Msp @ lam - 3).max()),
            "rank": int(rank_mod(Msp, BIGP)),
            "H2_residual": float(np.abs(Msp @ (lam ** 2) - 3).max())}
    else:
        print("  spread ILP failed:", res.message)
        OUT["spread"] = None

    # -------------------------------------------------- involution structure ---
    print("\n[involution structure] (the parity lemma, machine-checked)")
    perm = L.perm_of_matrix(M2, pts, idx)
    fixed = [i for i in range(400) if perm[i] == i]
    Vp = [i for i in fixed if pts[i][1] == 0 and pts[i][3] == 0]   # b = d = 0
    Vm = [i for i in fixed if not (pts[i][1] == 0 and pts[i][3] == 0)]
    inv_lines = [li for li, Ln in enumerate(lines) if set(perm[list(Ln)]) == set(Ln)]
    # all 8 lines through a point of P(V_+) are sigma-invariant and meet P(V_-) once
    a0 = Vp[0]
    thru = [li for li, Ln in enumerate(lines) if a0 in Ln]
    allinv = all(li in inv_lines for li in thru)
    meet_once = all(len(set(lines[li]) & set(Vm)) == 1 for li in thru)
    pairs = [(x, y) for x in Vp for y in Vm if any(set(lines[li]) >= {x, y} for li in thru)]
    print(f"  |Fix|={len(fixed)} = {len(Vp)} + {len(Vm)}; sigma-invariant lines={len(inv_lines)}")
    print(f"  all {len(thru)} lines through a fixed point are invariant: {allinv}; "
          f"each meets P(V_-) in 1 point: {meet_once}")
    OUT["involution_structure"] = {
        "n_fixed": len(fixed), "n_V_plus": len(Vp), "n_V_minus": len(Vm),
        "n_invariant_lines": len(inv_lines), "lines_through_point": len(thru),
        "all_through_point_invariant": bool(allinv),
        "each_meets_V_minus_once": bool(meet_once)}

    OUT["total_seconds"] = round(time.time() - t0, 1)
    with open("sym_prime.json", "w", encoding="utf-8") as f:
        json.dump(OUT, f, indent=1, default=str)
    print(f"\n[done] {OUT['total_seconds']}s -> sym_prime.json")
    print("nontrivial prime-order classes tested:", OUT["nontrivial_classes"])
    print("all infeasible (0/1 MIP):", OUT["all_nontrivial_infeasible"])
    print("all infeasible already over R (proved mod p):",
          OUT["all_nontrivial_real_infeasible_proved"])
    print("fixed-point counts covered:", OUT["covered_fixed_point_counts"])


if __name__ == "__main__":
    main()
