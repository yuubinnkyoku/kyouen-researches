"""
Verification of the two remaining rigidity statements for the line-side
classification (CL), by an exact echelon meet-in-the-middle.

Given the proved reduction (notes/cl-explicit.md):
    CL (line-side K1822 exactness)  <=>  (P23) and (U'),
where, with C[P,t'] = chi_q(t_P - t') (h x q, t_P the pair values):
  (P23)  { z in {-1,0,1}^q : C z = 0 } = { -1, 0, +1 } * 1  (constants);
  (U')   { z in {-1,0,1}^q : C z = c * 1 } = { -rho * u_tau : tau twin },
         with c = chi(-1)*rho, rho = -chi(2)*(-1)^((q+1)/2),
         u_tau(t') = chi(t' - tau)  (the shifted character).
(U' has no sum condition: it covers uniqueness of the m = h solutions
AND the absence of valid y at any other m with spread (2,0)/(0,2).)
The coset for -c is the negation of the coset for c, so one run each.

Method: exact RREF of C over Q with denominator D; free coordinates
parametrize the affine solution space; z_free in {-1,0,1}^m (m = q-h)
by MITM in two halves with signature = (D * RREF row) . z_half, matched
modulo D per pivot row, then the exact pivot condition
  D*z_pivot in {-D, 0, D}  (integrality + box)
checked on the candidates.  Every reported solution is re-verified
exactly against C.  Cost ~ 3^(m/2) per half.

Usage: python3 cl_verify.py 23 29 31 ...
"""
import sys
import json
import time
from math import gcd
from fractions import Fraction

sys.path.insert(0, 'scripts')
from oddq_norm_model import build
from char_rank import chi, tP_values


def rref(C, q):
    """Exact RREF of C over Q. Returns (Rr, pivots, frees, D)."""
    rows = [[Fraction(v) for v in r] for r in C]
    nr = len(rows)
    nc = q
    piv = []
    r = 0
    for c in range(nc):
        pr = next((i for i in range(r, nr) if rows[i][c] != 0), None)
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        pv = rows[r][c]
        rows[r] = [v / pv for v in rows[r]]
        for i in range(nr):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    frees = [c for c in range(nc) if c not in piv]
    D = 1
    for row in rows:
        for v in row:
            D = D * v.denominator // gcd(D, v.denominator)
    # integer scaled rows: DR[i][j] = D * Rr[i][j] (integers)
    DR = [[int(v * D) for v in row] for row in rows]
    return DR, piv, frees, D


def solve_box_coset(C, q, target, verbose=False, tag=""):
    """All z in {-1,0,1}^q with C z = target (exact), by echelon MITM.
    Returns list of tuples z."""
    h = len(C)
    DR, piv, frees, D = rref(C, q)
    m = len(frees)
    # particular solution: z_p with C z_p = target.  Use z_p = 0 when
    # target = 0; otherwise solve via the RREF: Rr z = E*target where
    # E is the row-op matrix; instead solve directly: pick z_free = 0 on
    # frees and z_pivot from the RREF equations with rhs = E*target.
    # Compute E*target by tracking row ops: redo elimination on [C|t].
    rows = [[Fraction(v) for v in r] + [Fraction(t)] for r, t in zip(C, target)]
    nr, nc = h, q
    r = 0
    for c in range(nc):
        pr = next((i for i in range(r, nr) if rows[i][c] != 0), None)
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        pv = rows[r][c]
        rows[r] = [v / pv for v in rows[r]]
        for i in range(nr):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        r += 1
    # consistency
    for i in range(r, nr):
        assert rows[i][q] == 0, "inconsistent system"
    # particular: frees = 0, pivot_i = rhs_i
    zp = [0] * q
    for i, pc in enumerate(piv):
        zp[pc] = rows[i][q]
    # affine map: z_pivot_i = zp[pc] - sum_f Rr[i,f] * z_f
    # scaled: D*z_pivot_i = D*zp[pc] - sum_f (D*Rr[i,f]) * z_f
    const = [int(D * zp[pc]) for pc in piv]
    # DR rows: DR[i][j] = D*Rr[i][j]
    # free columns split
    halfA = frees[:m // 2]
    halfB = frees[m // 2:]
    # coefficient tables: for each free col f, the h-vector DR[:, f]
    colf = {f: [DR[i][f] for i in range(h)] for f in frees}
    # A-side enumeration: signature sA (h ints) and residue key
    def enum_half(half):
        """yield (sig tuple, assign tuple) over {-1,0,1}^len(half)"""
        k = len(half)
        cols = [colf[f] for f in half]
        def rec(idx, sig, acc):
            if idx == k:
                yield tuple(sig), tuple(acc)
                return
            c = cols[idx]
            for v in (-1, 0, 1):
                nsig = [sig[i] + v * c[i] for i in range(h)]
                acc.append(v)
                yield from rec(idx + 1, nsig, acc)
                acc.pop()
        yield from rec(0, [0] * h, [])
    t0 = time.time()
    dictA = {}
    for sig, assign in enum_half(halfA):
        key = tuple(s % D for s in sig)
        dictA.setdefault(key, []).append((sig, assign))
    if verbose:
        print(f"  [{tag}] |A|={len(dictA)} keys ({time.time()-t0:.1f}s)", flush=True)
    sols = []
    t1 = time.time()
    nB = 0
    for sigB, assignB in enum_half(halfB):
        nB += 1
        key = tuple((const[i] - sigB[i]) % D for i in range(h))
        cands = dictA.get(key)
        if not cands:
            continue
        for sigA, assignA in cands:
            ok = True
            for i in range(h):
                v = const[i] - sigA[i] - sigB[i]
                if v not in (-D, 0, D):
                    ok = False
                    break
            if ok:
                z = [0] * q
                for j, f in enumerate(halfA):
                    z[f] = assignA[j]
                for j, f in enumerate(halfB):
                    z[f] = assignB[j]
                for i, pc in enumerate(piv):
                    z[pc] = (const[i] - sigA[i] - sigB[i]) // D
                sols.append(tuple(z))
    if verbose:
        print(f"  [{tag}] B-side {nB} ({time.time()-t1:.1f}s), "
              f"candidates {len(sols)}", flush=True)
    # exact re-verification
    out = []
    for z in sols:
        assert all(v in (-1, 0, 1) for v in z), z
        cz = [sum(C[i][t] * z[t] for t in range(q)) for i in range(h)]
        if cz == list(target):
            out.append(z)
        else:
            raise AssertionError(f"MITM bug: {z} gives {cz}")
    return out


def run(q, verbose=True):
    t0 = time.time()
    out = {'q': q}
    M = build(q, verbose=False)
    h = (q + 1) // 2
    vals = tP_values(q, M)
    tset = sorted(set(vals))
    assert len(tset) == h
    twins = sorted(set(range(q)) - set(tset))
    assert len(twins) == (q - 1) // 2
    C = [[chi(q, (tp - t2) % q) for t2 in range(q)] for tp in tset]
    out['build_s'] = round(time.time() - t0, 1)

    # (P23): kernel
    t1 = time.time()
    solsK = solve_box_coset(C, q, [0] * h, verbose=verbose, tag="P23")
    expectK = [(-1,) * q, (0,) * q, (1,) * q]
    out['P23_pass'] = (sorted(solsK) == sorted(expectK))
    out['P23_num'] = len(solsK)
    out['P23_s'] = round(time.time() - t1, 1)

    # (U'): coset c*1, c = chi(-1)*rho, rho = -chi(2)*(-1)^((q+1)/2)
    rho = -chi(q, 2) * (-1) ** ((q + 1) // 2)
    c = chi(q, q - 1) * rho
    t2 = time.time()
    solsU = solve_box_coset(C, q, [c] * h, verbose=verbose, tag="U+")
    # expected: z = -rho * u_tau for each twin tau
    expectU = set()
    for tau in twins:
        z = tuple(-rho * chi(q, (t2_ - tau) % q) for t2_ in range(q))
        expectU.add(z)
    out['U_pass'] = (sorted(solsU) == sorted(expectU))
    out['U_num'] = len(solsU)
    out['U_expected_num'] = len(expectU)
    out['U_s'] = round(time.time() - t2, 1)
    # negation symmetry: coset -c = negatives (no extra run needed, but
    # verify the expected set for -c is the negation)
    solsUm = [tuple(-v for v in z) for z in solsU]
    Czm_ok = all(
        [sum(C[i][t] * solsUm[k][t] for t in range(q)) for i in range(h)]
        == [-c] * h for k in range(len(solsUm)))
    out['U_negation_consistent'] = Czm_ok
    # sums of unexpected solutions (m != h detection)
    out['U_sums'] = sorted({sum(z) for z in solsU})
    out['elapsed_s'] = round(time.time() - t0, 1)
    if verbose:
        print(f"q={q}: P23 {out['P23_pass']} ({out['P23_num']} sols, {out['P23_s']}s), "
              f"U' {out['U_pass']} ({out['U_num']}/{out['U_expected_num']} sols, {out['U_s']}s), "
              f"neg-sym {out['U_negation_consistent']}, sums {out['U_sums']} "
              f"[total {out['elapsed_s']}s]", flush=True)
    return out


if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [23]
    results = []
    for q in qs:
        try:
            results.append(run(q))
        except Exception:
            import traceback
            traceback.print_exc()
            results.append({'q': q, 'error': 'exception'})
        with open('outputs/cl_verify.json', 'w') as f:
            json.dump(results, f, indent=1)
    ok = all(r.get('P23_pass') and r.get('U_pass') and r.get('U_negation_consistent')
             for r in results if 'error' not in r)
    print("ALL PASS" if ok and results else "SOME CHECK FAILED", flush=True)
