"""Modular linear algebra + aggregate identity discovery over Q (via large prime + reconstruction).
A: 400x372 exact point-incidence matrix (h1+h2). Sound identity: c^T x = const on all solutions Ax=b.
"""
import sys, os, json, time, itertools
from fractions import Fraction
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M

P_MOD = 1000000007

def modinv(a, p=P_MOD):
    return pow(int(a), p - 2, p)

def rref_mod(mat, p=P_MOD, ncols=None):
    """RREF of integer matrix mod p. Returns (R, pivots) where R rows numpy int64 mod p."""
    R = np.array(mat, dtype=np.int64) % p
    if R.ndim == 1: R = R.reshape(1, -1)
    rows, cols = R.shape
    pivots = []
    r = 0
    for c in range(cols):
        if r >= rows: break
        nz = np.nonzero(R[r:, c])[0]
        if len(nz) == 0: continue
        i = r + int(nz[0])
        if i != r: R[[r, i]] = R[[i, r]]
        inv = modinv(R[r, c], p)
        R[r] = (R[r] * inv) % p
        # eliminate this col from all other rows
        col = R[:, c].copy()
        factors = col.copy(); factors[r] = 0
        nzr = np.nonzero(factors)[0]
        if len(nzr):
            R[nzr] = (R[nzr] - np.outer(factors[nzr], R[r])) % p
        pivots.append(c); r += 1
    return R[:r], pivots

def nullspace_mod(mat, p=P_MOD):
    """Right nullspace basis over F_p of matrix with rows=equations. Returns list of numpy arrays length ncols."""
    R, piv = rref_mod(mat, p)
    ncols = np.array(mat).shape[1]
    pivset = set(piv)
    free = [c for c in range(ncols) if c not in pivset]
    basis = []
    for f in free:
        v = np.zeros(ncols, dtype=np.int64)
        v[f] = 1
        for ri, pc in enumerate(piv):
            v[pc] = (-R[ri, f]) % p
        basis.append(v)
    return basis

def rat_recon(r, p=P_MOD, B=22360):
    """Modular rational reconstruction via extended Euclid: find small n,d with n = r*d mod p."""
    r = int(r) % p
    if r == 0: return Fraction(0)
    a, b = p, r
    x0, x1 = 0, 1
    while b > B:
        q = a // b
        a, b = b, a - q * b
        x0, x1 = x1, x0 - q * x1
    n, d = b, x1
    if d == 0 or abs(n) > B or abs(d) > B: return None
    if d < 0: n, d = -n, -d
    if (n - r * d) % p != 0: return None
    return Fraction(n, d)

def build_A():
    A = np.zeros((400, 372), dtype=np.int64)
    for j in range(372):
        pts = set(M.h1[j]) | set(M.h2[j])
        for p in pts: A[p, j] += 1
    b = np.array(M.dem, dtype=np.int64)
    return A, b

def aggregate_vectors():
    """Return list (name, indicator vector length372)."""
    V = json.load(open(os.path.join(HERE, 'newcuts_validation.json')))
    Z_SA = set(V['Z_SA_lines']); Z_SB = set(j for j in M.ZVars if j not in Z_SA)
    aggs = []; names = []
    def add(name, js):
        v = np.zeros(372, dtype=np.int64)
        for j in js: v[j] += 1
        aggs.append(v); names.append(name)
    for q in range(12): add('pair_%d' % q, [M.pvar[q]])
    for pr in sorted(M.E_var): add('E_%d%d' % pr, M.E_var[pr])
    add('zA', Z_SA); add('zB', Z_SB)
    for (own, t) in sorted(M.OT): add('s_%d_%d' % (own, t), M.OT[(own, t)])
    for ab in sorted(M.MM_var): add('MM_%d%d_%d%d' % (ab[0][0], ab[0][1], ab[1][0], ab[1][1]), [M.MM_var[ab]])
    return names, aggs

def main():
    t0 = time.time()
    A, b = build_A()
    ns = nullspace_mod(A)
    print('rank A mod p', 372 - len(ns), 'null dim', len(ns), 'time', round(time.time() - t0, 2))
    NS = np.array(ns, dtype=np.int64)
    names, aggs = aggregate_vectors()
    Agg = np.array(aggs, dtype=np.int64)
    # Mmat[k,i] = dot(ns[k], agg_i) mod p
    Mmat = (NS @ Agg.T) % P_MOD
    print('Mmat shape', Mmat.shape, 'time', round(time.time() - t0, 2))
    nb = nullspace_mod(Mmat)
    print('aggregate identity nullity', len(nb), 'time', round(time.time() - t0, 2))
    # Try rational reconstruction of each basis vector
    for t, v in enumerate(nb):
        rr = [rat_recon(x) for x in v]
        ok = all(x is not None for x in rr)
        if not ok:
            print('BASIS', t, 'non-reconstructible'); continue
        den = 1
        for x in rr: den = den * x.denominator // np.gcd(den, x.denominator) if False else den  # placeholder
        import math
        den = 1
        for x in rr: den = den * x.denominator // math.gcd(den, x.denominator)
        ints = [int(x * den) for x in rr]
        g = 0
        for a in ints: g = math.gcd(g, abs(a))
        if g: ints = [a // g for a in ints]
        nz = [(names[i], ints[i]) for i in range(len(names)) if ints[i] != 0]
        print('BASIS', t, nz)
    json.dump({'n_agg': len(names), 'nullity': len(nb)}, open(os.path.join(HERE, 'agg_nullsum.json'), 'w'))

if __name__ == '__main__':
    main()
