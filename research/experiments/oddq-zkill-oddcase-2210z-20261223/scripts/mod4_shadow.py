"""
Mod-4 shadow approach to C'_even.

For even |S| = 2m, each row equation (over the integers) implies a GF(2)-linear
condition on the sign bits u_i (z_i = (-1)^{u_i}):

  SS row j (tau_j not in S):
      sum_{P in S} u_{c_P(j)}  =  m  XOR  #{P in S : delta_{P,j} = -1}   (mod 2)
    where c_P(j) is the secant class of P at row j, delta = Delta/2.
    [Derivation: sum_P delta_P z_{c_P} = 0 with 2m terms +-1 => exactly m
     negatives; parity of #negatives is linear in the u bits.]

  Tangent row j (tau_j = P_t in S), classes a,b of P_t, Delta_a,Delta_b = +-1:
    (same-side)  u_a + u_b = [Delta_a=-1] XOR [Delta_b=-1]
    (main)       u_a + sum_{P != P_t} u_{c_P(j)}
                   = m XOR [Delta_a=-1] XOR #{P != P_t : delta_{P,j} = -1}
    [Derivation: z_a Delta_a + z_b Delta_b = -2 W with W = sum_{P!=P_t}
     delta_P z_{c_P} odd in {-(2m-1)..2m-1} and LHS in {-2,0,2} forces
     W = +-1 and z_a Delta_a = z_b Delta_b = -W; then among the 2m values
     {z_a Delta_a} u {delta_P z_{c_P}} exactly m are -1.]

The mod-4 shadow system (h + |S| equations, 2|S| unknowns) is a NECESSARY
condition for the exact integer system. If the GF(2) system is inconsistent,
S is killed (a "mod-4 certificate": exhibit a left-kernel vector v with
v^T A = 0 but v^T b = 1).

This script tests: for all even |S| (up to a size cap) and the full set,
whether the shadow is inconsistent, and cross-checks against exact kills
(brute force for small |S|).
"""
import sys, json
from itertools import combinations

sys.path.insert(0, 'scripts')
from even_kill_analysis import build_system


def shadow_system(sysd, S):
    """GF(2) system for even |S|. Returns (A, b) with rows = h + |S|."""
    q = sysd['q']; d = sysd['d']; ncls = sysd['ncls']
    Delta = sysd['Delta']; tang = sysd['tang_pair']
    asym = sysd['asym']
    m = len(S) // 2
    assert 2 * m == len(S)
    # classes of S: index them
    cls = []
    for P in S:
        cls.append((P, (d - P) % ncls))
    cidx = {}
    for k, (c1, c2) in enumerate(cls):
        cidx[c1] = 2 * k
        cidx[c2] = 2 * k + 1
    n = 2 * len(S)
    A = []; b = []
    for j in asym:
        tj = tang[j]
        row = [0] * n
        rhs = m & 1
        if tj in S:
            # tangent row
            a, bb = cls[S.index(tj)]
            Da = Delta[(j, a)]; Db = Delta[(j, bb)]
            assert abs(Da) == 1 and abs(Db) == 1, (j, Da, Db)
            # same-side equation
            r1 = [0] * n
            r1[cidx[a]] = 1; r1[cidx[bb]] = 1
            A.append(r1)
            b.append((1 if Da == -1 else 0) ^ (1 if Db == -1 else 0))
            # main equation uses class a
            row[cidx[a]] = 1
            rhs ^= (1 if Da == -1 else 0)
        for P in S:
            if P == tj:
                continue
            c1, c2 = cls[S.index(P)]
            d1 = Delta[(j, c1)]; d2 = Delta[(j, c2)]
            assert abs(d1) + abs(d2) == 2 and (d1 == 0 or d2 == 0)
            if d1 != 0:
                row[cidx[c1]] = 1
                if d1 < 0:
                    rhs ^= 1
            else:
                row[cidx[c2]] = 1
                if d2 < 0:
                    rhs ^= 1
        A.append(row)
        b.append(rhs)
    return A, b


def gf2_solve(A, b):
    """Return (consistent, rank, certificate or None).
    Certificate: a left-kernel vector v (over rows) with v^T A = 0, v^T b = 1."""
    nr = len(A); nc = len(A[0]) if A else 0
    M = [A[i][:] + [b[i]] for i in range(nr)]
    # Gaussian elimination on rows; track row combinations
    piv = []
    r = 0
    where = [-1] * nc
    combo = []
    for i in range(nr):
        combo.append([1 if k == i else 0 for k in range(nr)])
    for c in range(nc):
        pr = None
        for i in range(r, nr):
            if M[i][c]:
                pr = i
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        combo[r], combo[pr] = combo[pr], combo[r]
        for i in range(nr):
            if i != r and M[i][c]:
                M[i] = [(x ^ y) for x, y in zip(M[i], M[r])]
                combo[i] = [(x ^ y) for x, y in zip(combo[i], combo[r])]
        where[c] = r
        r += 1
    # inconsistency: row with all-zero A-part but b = 1
    for i in range(nr):
        if all(M[i][c] == 0 for c in range(nc)) and M[i][nc] == 1:
            return False, r, combo[i]
    return True, r, None


def exact_kill(sysd, S, cap=20):
    """Brute-force exact kill check (True = killed). Cap on 2^|classes|."""
    import itertools
    q = sysd['q']; d = sysd['d']; ncls = sysd['ncls']
    Delta = sysd['Delta']; asym = sysd['asym']
    cls = []
    for P in S:
        cls.append(P); cls.append((d - P) % ncls)
    n = len(cls)
    if 2 ** n > 2 ** cap:
        return None
    for z in itertools.product((1, -1), repeat=n):
        ok = True
        for j in asym:
            v = sum(z[k] * Delta[(j, cls[k])] for k in range(n))
            if v != 0:
                ok = False
                break
        if ok:
            return False  # solvable -> not killed
    return True


def main():
    qs = [int(x) for x in sys.argv[1:]] or [7, 11, 13]
    for q in qs:
        sysd = build_system(q)
        h = sysd['h']; d = sysd['d']; ncls = sysd['ncls']
        preps = sysd['pair_reps']
        res = {'q': q, 'h': h}
        # |S| = 2: all
        tot = 0; unsolv = 0; cert_sizes = []
        mismatch = 0
        for S in combinations(preps, 2):
            A, b = shadow_system(sysd, list(S))
            ok, rank, cert = gf2_solve(A, b)
            tot += 1
            if not ok:
                unsolv += 1
                cert_sizes.append(sum(cert))
            else:
                # shadow solvable: exact check must also be solvable?
                ek = exact_kill(sysd, list(S))
                if ek is True:
                    mismatch += 1
        res['S2_total'] = tot
        res['S2_shadow_unsolvable'] = unsolv
        res['S2_mismatch'] = mismatch
        res['S2_cert_sizes_hist'] = {}
        for cs in cert_sizes:
            res['S2_cert_sizes_hist'][cs] = res['S2_cert_sizes_hist'].get(cs, 0) + 1
        # full set
        Sfull = list(preps)
        if len(Sfull) % 2 == 0:
            A, b = shadow_system(sysd, Sfull)
            ok, rank, cert = gf2_solve(A, b)
            res['full_shadow_solvable'] = ok
            res['full_rank'] = rank
            if not ok:
                res['full_cert_size'] = sum(cert)
        else:
            res['full_note'] = 'odd size (h odd), covered by Theorem OK'
        # |S| = 4: all for small h, sample otherwise
        import random
        random.seed(12345)
        c4 = list(combinations(preps, 4))
        if len(c4) > 400:
            c4 = random.sample(c4, 400)
        tot4 = 0; uns4 = 0; mm4 = 0
        for S in c4:
            A, b = shadow_system(sysd, list(S))
            ok, rank, cert = gf2_solve(A, b)
            tot4 += 1
            if not ok:
                uns4 += 1
            else:
                ek = exact_kill(sysd, list(S), cap=16)
                if ek is True:
                    mm4 += 1
        res['S4_tested'] = tot4
        res['S4_shadow_unsolvable'] = uns4
        res['S4_mismatch'] = mm4
        print(json.dumps(res))


if __name__ == '__main__':
    main()
