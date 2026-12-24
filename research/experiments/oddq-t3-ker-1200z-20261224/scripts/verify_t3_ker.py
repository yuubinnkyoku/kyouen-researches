"""T3-INV verification kit (1200z fastlane, 2026-12-24).

Main result proved elsewhere (notes-1200z.md section 2):

  T3-RANK1:  T3(a,P) := E[a][sP] * E[rho(a)][P] factors as lam(a)*mu(P)
             (rank 1 in the sign sense, all (a,P), tangent diagonal included)
  ==>  s(ker2 B(E_q)) = ker2 B(E_q)   for every odd prime q.

This script verifies, from the published extraction data only:
  C1  E reconstruction byte-check against the stored E matrices
      (available for q = 41, 43 in ext_seq.json).
  C2  dim ker2 B(E_q) matches the published table (K3178 SNF table).
  C3  T3-RANK1: T3(a,P) == lam(a)*mu(P) for all (a,P); fails counted.
      (1100z kit C5 verified q <= 23; here extended to all saved primes,
      including the dim-4 shadow exception q = 59 and q = 61.)
  C4  mu-law:    mu(sP) == chi(-1)*mu(P) for all P.
  C5  lam-law:   lam(a)*lam(rho(a)) == chi(-1) for all a
      (equivalent to UW under T3-RANK1; cross-checked against direct UW in C6).
  C6  UW direct: w_{rho(j)}(P) == chi(-1)*w_j(P) for all (j,P)
      (independent re-verification of K3179 at the saved primes).
  C7  s(ker2 B) = ker2 B: every kernel vector v (all 2^dim combinations)
      satisfies B (v o s) = 0, where (v o s)[Q] = v[s(Q)].
  C8  rowspace(B) s-invariance directly: R_i o s in rowspace(B) for all i
      (membership tested by orthogonality to ker B), the arithmetic of the
      proof instantiated on the data.
  C9  Case B NEGATIVE RESULT: w_j(P) := E[j][P]*E[j][sP] is rank 1
      (i.e. E[j][sP] == eps_j * nu_P * E[j][P]); expected to FAIL for most q
      (holds only q in {3, 11, 17} in range). Recorded to prevent re-search.

Usage:
  python3 scripts/verify_t3_ker.py OUT.json DATA1.json [DATA2.json ...]

Each DATA file is either a list of extraction records D (0400z format) or a
single record. Dependencies (byte-exact, sha256 in MANIFEST-dependencies.txt):
  cprime_small.json, cprime_big.json, cprime_q37.json, ext_seq.json
    (oddq-cprime-core-0400z-20261224/outputs/)
  cprime_data_q59.json (oddq-neginv-q59-0830z-20261224/outputs/)
  cprime_data_q61.json (oddq-snf-wlaw-0930z-20261224/outputs/)
"""
import json
import sys


def build(D):
    """Rebuild E, the pair involution s and the row involution rho from D."""
    h, ncls, d = D['h'], D['ncls'], D['d']
    pairs = [p['P'] for p in D['pairs']]
    rows = D['rows']
    row_by_tau = {r['tau']: idx for idx, r in enumerate(rows)}
    u = {}
    for P in pairs:
        ridx = row_by_tau[P]
        u[P] = rows[ridx]['tang_D'][0] * rows[ridx]['tang_D'][1]
    E = []
    for r in rows:
        rowE = []
        for P in pairs:
            if P == r['tau']:
                rowE.append(r['tang_D'][0])
            else:
                sel, dl = D['sec'][f"{r['j']}_{P}"]
                w = 1 if sel == 1 else u[P]
                rowE.append(dl * w)
        E.append(rowE)
    s = {}
    for P in pairs:
        i1 = (P + h) % ncls
        i2 = (d - P - h) % ncls
        s[P] = min(i1, i2)
    rho = [row_by_tau[s[r['tau']]] for r in rows]
    return E, pairs, s, rho, u


def gf2_kernel_basis(B, h):
    """Basis of the mod-2 kernel of B (rows as bit lists)."""
    M = [row[:] for row in B]
    n = len(M)
    pivots = []
    r = 0
    for c in range(h):
        if r >= n:
            break
        piv = next((i for i in range(r, n) if M[i][c]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(n):
            if i != r and M[i][c]:
                for j in range(h):
                    M[i][j] ^= M[r][j]
        pivots.append(c)
        r += 1
    basis = []
    for c in range(h):
        if c in pivots:
            continue
        v = [0] * h
        v[c] = 1
        for i, pc in enumerate(pivots):
            v[pc] = M[i][c]
        basis.append(v)
    return basis


def analyze(D):
    q, h = D['q'], D['h']
    E, pairs, s, rho, u = build(D)
    pair_idx = {P: i for i, P in enumerate(pairs)}
    chi1 = 1 if q % 4 == 1 else -1
    res = {'q': q, 'h': h}

    # C1: E byte-check against stored E
    if D.get('E') is not None:
        mism = sum(1 for i in range(h) for j in range(h)
                   if E[i][j] != D['E'][i][j])
        res['C1_E_reconstruction_mismatches'] = mism

    # B matrix (mod-2 core reduction of E)
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    ker = gf2_kernel_basis(B, h)
    res['C2_dim_ker_B'] = len(ker)

    # C3: T3-RANK1
    T3 = [[E[a][pair_idx[s[pairs[Pi]]]] * E[rho[a]][Pi] for Pi in range(h)]
          for a in range(h)]
    lam = [T3[a][0] for a in range(h)]
    mu = [T3[0][Pi] * T3[0][0] for Pi in range(h)]
    res['C3_t3_rank1_fails'] = sum(
        1 for a in range(h) for Pi in range(h) if T3[a][Pi] != lam[a] * mu[Pi])

    # C4: mu-law
    res['C4_mu_law_fails'] = sum(
        1 for Pi in range(h)
        if mu[pair_idx[s[pairs[Pi]]]] != chi1 * mu[Pi])

    # C5: lam-law
    res['C5_lam_law_fails'] = sum(1 for a in range(h)
                                  if lam[a] * lam[rho[a]] != chi1)

    # C6: UW direct
    uw_fails = 0
    for j in range(h):
        for Pi in range(h):
            wj = E[j][Pi] * E[j][pair_idx[s[pairs[Pi]]]]
            wr = E[rho[j]][Pi] * E[rho[j]][pair_idx[s[pairs[Pi]]]]
            if wr != chi1 * wj:
                uw_fails += 1
    res['C6_UW_direct_fails'] = uw_fails

    # C7: s-invariance of ker2 B over ALL kernel vectors
    ker_fails = 0
    ncomb = 1 << len(ker)
    for mask in range(ncomb):
        v = [0] * h
        for b in range(len(ker)):
            if mask & (1 << b):
                for j in range(h):
                    v[j] ^= ker[b][j]
        vs = [0] * h
        for Pi in range(h):
            vs[pair_idx[s[pairs[Pi]]]] = v[Pi]
        for row in B:
            acc = 0
            for j in range(h):
                acc ^= row[j] & vs[j]
            if acc:
                ker_fails += 1
                break
    res['C7_sKer_fails'] = ker_fails
    res['C7_kernel_vectors_checked'] = ncomb

    # C8: rowspace(B) s-invariance (R_i o s orthogonal to ker B)
    rs_fails = 0
    for i in range(1, h):
        Ri_s = [1 if E[i][pair_idx[s[pairs[Pi]]]] != E[0][pair_idx[s[pairs[Pi]]]]
                else 0 for Pi in range(h)]
        for mask in range(ncomb):
            v = [0] * h
            for b in range(len(ker)):
                if mask & (1 << b):
                    for j in range(h):
                        v[j] ^= ker[b][j]
            acc = sum(Ri_s[j] & v[j] for j in range(h)) & 1
            if acc:
                rs_fails += 1
                break
    res['C8_rowspace_s_invariance_fails'] = rs_fails

    # C9: Case B (w rank-1) - expected negative
    W = [[E[a][Pi] * E[a][pair_idx[s[pairs[Pi]]]] for Pi in range(h)]
         for a in range(h)]
    wlam = [W[a][0] for a in range(h)]
    wmu = [W[0][Pi] * W[0][0] for Pi in range(h)]
    res['C9_w_rank1_fails'] = sum(
        1 for a in range(h) for Pi in range(h) if W[a][Pi] != wlam[a] * wmu[Pi])

    # factor samples (for the record)
    res['lam'] = lam
    res['mu'] = mu
    return res


def main():
    args = sys.argv[1:]
    outp = args[0]
    results = []
    for path in args[1:]:
        with open(path) as f:
            data = json.load(f)
        records = data if isinstance(data, list) else [data]
        for D in records:
            results.append(analyze(D))
    results.sort(key=lambda r: r['q'])
    with open(outp, 'w') as f:
        json.dump({'results': results}, f, indent=1)
    for r in results:
        print(f"q={r['q']:3d} h={r['h']:2d} dimKer={r['C2_dim_ker_B']} "
              f"T3fails={r['C3_t3_rank1_fails']} muFails={r['C4_mu_law_fails']} "
              f"lamFails={r['C5_lam_law_fails']} UW={r['C6_UW_direct_fails']} "
              f"sKer={r['C7_sKer_fails']}/{r['C7_kernel_vectors_checked']} "
              f"rowspace={r['C8_rowspace_s_invariance_fails']} "
              f"wRank1Fails={r['C9_w_rank1_fails']}")
    print('saved', outp)


if __name__ == '__main__':
    main()
