"""
The polynomial/character proof of (P23) and (U') -- engine validation.

With the reduction (notes/cl-explicit.md Sec. 5), CL -- and hence the
line-side half of K1822 for every odd prime q -- reduces to:

  (P23)  { z in {-1,0,1}^q : C z = 0 }            = { -1,0,1 } * 1;
  (U')   { z in {-1,0,1}^q : C z = chi(-1) rho 1 } = { -rho u_tau : twin tau }.

PROOF (universal, notes/cl-explicit.md Sec. 9): let n = (q-1)/2 and
  W(X) = sum_{t'} z(t') (t' - X)^n  in GF(q)[X],  deg W <= n.
Since chi(x) = x^n in GF(q) and the h = n+1 pair values t_P are
distinct, C z = c*1 (integers, c = 0 or +-1) implies
  W(t_P) = (-1)^n c  at n+1 > deg W points, so W is the constant c'.
Extracting coefficients (binom(n,k) != 0 mod q by Lucas):
  (P23)  c = 0  =>  S_j := sum z(t') t'^j = 0 in GF(q) for j <= n;
  (U')   c != 0 =>  S_j = 0 for j <= n-1 and S_n = c' != 0.
Then, writing z = 1_{A+} - 1_{A-}:
  S_0 = |A+| - |A-| in {-q,0,q}; the cases +-q force z = +-1 constant
  (killed by S_n != 0 for (U'), consistent for (P23)); the case 0
  with n_pairs <= n-1 is killed by Newton's identities (z = 0, killed
  by S_n != 0), so |A+| = |A-| = n and z vanishes at exactly one
  point t_0.  Shifting t' = t_0 + y and expanding (t_0+y)^j
  (triangular), the conditions become M_i := sum_{y != 0} z(t_0+y) y^i
  = 0 for i <= n-1.  Expanding z(t_0+.) on the cyclic group GF(q)* in
  the basis y^i and using sum_{y != 0} y^m = 0 unless (q-1) | m
  (then -1), the pairing is antidiagonal, so z(t_0+y) = R(y) for a
  polynomial R = sum_{j=1}^n b_j y^j with R(0) = 0.  R = +-1 on
  GF(q)* gives R^2 - 1 = lambda (y^{q-1} - 1); R(0) = 0 forces
  lambda = 1, so R^2 = y^{q-1} and R = +- y^n: z = +- u_{t_0}.
The integer coset condition then pins the sign and forces t_0 to be
a twin (the q chi(-1) delta term must vanish).

This script validates every computational engine of the proof,
MODEL-FREE (only GF(q) appears):
  L  Lucas: binom(n,k) != 0 mod q for all 0 <= k <= n.
  C  character sums: sum_{y in GF(q)*} y^m = 0 unless (q-1)|m (then
     q-1 = -1), for all m < 2q.
  E  complete enumeration of the box {-1,0,1}^q at q <= 13:
       (P23m) S_j = 0 for all j <= n        ==> z in {-1,0,1} const;
       (U'm)  S_j = 0 for j <= n-1, S_n != 0 ==> z = +-u_tau, any tau.
  M  the same classification by GF(q)-MITM at q in {17,19,23}
     (split the coordinates, match the (S_j)_{j<=n-1} signatures
     mod q, then classify by S_n).  (q = 29 omitted: the A-side
     dictionary of the naive signature store exceeds the sandbox
     memory; the universal proof carries the result.)
  U  the +-u_tau satisfy (U'm) and the constants satisfy (P23m)
     (necessary direction), all q tested.

Usage: python3 scripts/cl_close.py 3 5 7 11 13 17 19 23
"""
import sys
import json
import time
import itertools
import math


def chi(q, x):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def power_sums(q, z):
    """S_j = sum_t z(t) t^j in GF(q), j = 0..n."""
    n = (q - 1) // 2
    return [sum(z[t] * pow(t, j, q) for t in range(q)) % q
            for j in range(n + 1)]


def enum_box(q):
    """Complete enumeration: classify box z by the mod-q conditions."""
    n = (q - 1) // 2
    p23, up = [], []
    for z in itertools.product((-1, 0, 1), repeat=q):
        S = power_sums(q, z)
        if all(s == 0 for s in S):
            p23.append(z)
        elif all(s == 0 for s in S[:n]) and S[n] != 0:
            up.append(z)
    return p23, up


def expected_sets(q):
    consts = {tuple((v,) * q) for v in (-1, 0, 1)}
    utaus = set()
    for tau in range(q):
        for e in (1, -1):
            utaus.add(tuple(e * chi(q, (t - tau) % q) for t in range(q)))
    return consts, utaus


def mitm_box(q, verbose=False):
    """All z in {-1,0,1}^q with S_j = 0 (mod q) for j <= n-1, by MITM.
    Returns (all_sols, S_n values)."""
    n = (q - 1) // 2
    ncond = n  # conditions S_0..S_{n-1}
    half = q // 2
    dom = (-1, 0, 1)

    def sigs(cols):
        """enumerate assignments over cols; yield (sig tuple, assign)"""
        k = len(cols)

        def rec(idx, sig, acc):
            if idx == k:
                yield tuple(sig), tuple(acc)
                return
            c = cols[idx]
            for v in dom:
                nsig = [sig[j] + v * c[j] for j in range(ncond)]
                acc.append(v)
                yield from rec(idx + 1, nsig, acc)
                acc.pop()
        yield from rec(0, [0] * ncond, [])

    colsA = [[pow(t, j, q) for j in range(ncond)] for t in range(half)]
    colsB = [[pow(t, j, q) for j in range(ncond)] for t in range(half, q)]
    t0 = time.time()
    dictA = {}
    for sig, assign in sigs(colsA):
        key = tuple(-s % q for s in sig)
        dictA.setdefault(key, []).append((sig, assign))
    if verbose:
        print(f"  [M q={q}] |A| keys {len(dictA)} ({time.time()-t0:.1f}s)",
              flush=True)
    sols = []
    t1 = time.time()
    for sigB, assignB in sigs(colsB):
        cands = dictA.get(tuple(s % q for s in sigB))
        if not cands:
            continue
        for sigA, assignA in cands:
            ok = all((sigA[j] + sigB[j]) % q == 0 for j in range(ncond))
            if ok:
                sols.append(assignA + assignB)
    if verbose:
        print(f"  [M q={q}] B done, total {len(sols)} ({time.time()-t1:.1f}s)",
              flush=True)
    return sols


def run(q, do_enum=True, do_mitm=True, verbose=True):
    out = {'q': q}
    t0 = time.time()
    n = (q - 1) // 2
    # L: Lucas
    out['L_lucas'] = all(math.comb(n, k) % q != 0 for k in range(n + 1))
    # C: character sums
    okC = True
    for m in range(2 * q):
        s = sum(pow(y, m, q) for y in range(1, q)) % q
        exp = (q - 1) % q if m % (q - 1) == 0 else 0
        if s != exp:
            okC = False
    out['C_charsums'] = okC
    # U: necessary direction
    consts, utaus = expected_sets(q)
    out['U_constants_p23m'] = all(
        all(s == 0 for s in power_sums(q, z)) for z in consts)
    out['U_utaus_um'] = all(
        all(s == 0 for s in power_sums(q, z)[:n]) and power_sums(q, z)[n] != 0
        for z in utaus)
    # E: complete enumeration
    if do_enum:
        p23, up = enum_box(q)
        out['E_p23m_only_constants'] = (set(p23) == consts)
        out['E_p23m_num'] = len(p23)
        out['E_um_only_utaus'] = (set(up) == utaus)
        out['E_um_num'] = len(up)
    # M: MITM classification
    if do_mitm:
        sols = mitm_box(q, verbose=verbose)
        p23m = []
        um = []
        for z in sols:
            S = power_sums(q, z)
            if all(s == 0 for s in S):
                p23m.append(z)
            elif S[n] != 0:
                um.append(z)
            else:
                um.append(('BAD', z))  # S_n = 0 but not all S vanish
        out['M_p23m_only_constants'] = (set(p23m) == consts)
        out['M_p23m_num'] = len(p23m)
        bad = [z for z in um if isinstance(z, tuple) and z and z[0] == 'BAD']
        out['M_no_bad'] = (len(bad) == 0)
        out['M_um_only_utaus'] = (set(z for z in um
                                      if not (isinstance(z, tuple) and z and z[0] == 'BAD')) == utaus)
        out['M_um_num'] = len([z for z in um
                               if not (isinstance(z, tuple) and z and z[0] == 'BAD')])
    out['elapsed_s'] = round(time.time() - t0, 1)
    keys = [k for k in out if k not in ('q', 'elapsed_s')]
    ok = all(out[k] is True for k in keys if k.endswith(
        ('_p23m_only_constants', '_um_only_utaus', '_constants_p23m',
         '_utaus_um', '_lucas', '_charsums', '_no_bad')))
    if verbose:
        print(f"q={q}: " + ", ".join(f"{k}={out[k]}" for k in keys
                                    if not k.endswith('_num'))
              + f"  [{out['elapsed_s']}s]", flush=True)
    out['all_pass'] = ok
    return out


if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [3, 5, 7, 11, 13]
    enum_max = 13
    mitm_qs = {17, 19, 23}
    results = []
    for q in qs:
        results.append(run(q, do_enum=(q <= enum_max),
                          do_mitm=(q in mitm_qs)))
        with open('outputs/cl_close.json', 'w') as f:
            json.dump(results, f, indent=1)
    ok = all(r.get('all_pass') for r in results)
    print("ALL PASS" if ok else "SOME CHECK FAILED", flush=True)
