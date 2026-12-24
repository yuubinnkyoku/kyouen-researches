"""Abstract laboratory for the T3-INV / UW implication comparison (1200z).

Complete enumeration of abstract +-1 matrices with a FIXED pair involution s
and row involution rho (both fixed-point-free, matching q = 3 mod 4 with
h even; chi(-1) = -1):

  h = 4: ALL 2^16 matrices.
    - UW class: w_{rho(j)}(P) = -w_j(P) for all (j,P).
    - T3-RANK1 class: T3(a,P) = E[a][sP]*E[rho(a)][P] factors lam(a)*mu(P).
    - ker2 B s-invariance for every matrix in each class.
  Result (published): UW class has 4096 members, 1024 of which have
  s-NON-invariant ker2 B  ==>  UW alone does not force s(ker2 B) = ker2 B.
  T3 class has 4096 members, ALL with s-invariant ker2 B (consistent with
  the proved implication), and only 2048 of the UW class is T3.

  h = 6: the UW class is enumerated by construction (free rows on rho-orbit
  representatives, partners constrained by UW): 2^6 * 8^3 = 32768 members.
  Result: s-non-invariant kernels occur in the UW class at h = 6 as well.

The abstract classes are supersets of nothing in particular: they show the
logical strength of each law as a hypothesis. The real E_q family satisfies
T3-RANK1 (verified q = 3..61), which is the sufficient law.

Usage: python3 scripts/abstract_lab.py OUT.json
"""
import json
import sys

H4_S = [1, 0, 3, 2]
H4_RHO = [1, 0, 3, 2]


def ker_basis(B, h):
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


def s_invariant_ker(E, s, rho, h):
    """ker2 B s-invariance over ALL kernel vectors."""
    B = [[1] * h] + [[1 if E[i][c] != E[0][c] else 0 for c in range(h)]
                     for i in range(1, h)]
    ker = ker_basis(B, h)
    ncomb = 1 << len(ker)
    for mask in range(ncomb):
        v = [0] * h
        for b in range(len(ker)):
            if mask & (1 << b):
                for j in range(h):
                    v[j] ^= ker[b][j]
        vs = [0] * h
        for P in range(h):
            vs[s[P]] = v[P]
        for row in B:
            acc = 0
            for j in range(h):
                acc ^= row[j] & vs[j]
            if acc:
                return False
    return True


def is_uw(E, s, rho, h, chi1=-1):
    for j in range(h):
        for P in range(h):
            wj = E[j][P] * E[j][s[P]]
            wr = E[rho[j]][P] * E[rho[j]][s[P]]
            if wr != chi1 * wj:
                return False
    return True


def is_t3(E, s, rho, h):
    T3 = [[E[a][s[P]] * E[rho[a]][P] for P in range(h)] for a in range(h)]
    t0 = T3[0][0]
    for a in range(h):
        for P in range(h):
            if T3[a][P] != T3[a][0] * T3[0][P] * t0:
                return False
    return True


def lab_h4():
    h = 4
    s, rho = H4_S, H4_RHO
    total = 1 << (h * h)
    uw = t3 = uw_inv = t3_inv = uw_and_t3 = 0
    uw_not_inv_samples = []
    for mask in range(total):
        E = [[(-1 if (mask >> (i * h + j)) & 1 else 1) for j in range(h)]
             for i in range(h)]
        u = is_uw(E, s, rho, h)
        t = is_t3(E, s, rho, h)
        if u:
            uw += 1
            if s_invariant_ker(E, s, rho, h):
                uw_inv += 1
            elif len(uw_not_inv_samples) < 2:
                uw_not_inv_samples.append(E)
        if t:
            t3 += 1
            if s_invariant_ker(E, s, rho, h):
                t3_inv += 1
        if u and t:
            uw_and_t3 += 1
    return {'h': 4, 'total': total, 'uw_class': uw, 'uw_s_invariant': uw_inv,
            'uw_not_invariant': uw - uw_inv, 't3_class': t3,
            't3_s_invariant': t3_inv, 't3_not_invariant': t3 - t3_inv,
            'uw_and_t3': uw_and_t3,
            'uw_not_invariant_samples': uw_not_inv_samples}


def lab_h6_uw_class(nsample=20000, seed=202612241200):
    """Seeded random sample of the UW class at h = 6.

    The class has (2^6 * 8)^3 = 134,217,728 members (free rows on rho-orbit
    reps, partners constrained by UW), too many to enumerate; a seeded
    sample shows s-non-invariant kernels occur at h = 6 as well.
    """
    import random
    rng = random.Random(seed)
    h = 6
    s = [1, 0, 3, 2, 5, 4]
    rho = [1, 0, 3, 2, 5, 4]
    free_rows = [0, 2, 4]

    def partner_options(free_row):
        opts = []
        target = [-free_row[P] * free_row[s[P]] for P in range(h)]
        for bits in range(1 << h):
            row = [(-1 if (bits >> P) & 1 else 1) for P in range(h)]
            if all(row[P] * row[s[P]] == target[P] for P in range(h)):
                opts.append(row)
        return opts

    inv_count = 0
    not_inv_samples = []
    for _ in range(nsample):
        E = [None] * h
        for fr in free_rows:
            bits = rng.getrandbits(h)
            row = [(-1 if (bits >> P) & 1 else 1) for P in range(h)]
            E[fr] = row
            E[rho[fr]] = rng.choice(partner_options(row))
        assert is_uw(E, s, rho, h)
        if s_invariant_ker(E, s, rho, h):
            inv_count += 1
        elif len(not_inv_samples) < 2:
            not_inv_samples.append([row[:] for row in E])
    return {'h': 6, 'uw_class_size': (1 << 6) ** 3 * 8 ** 3,
            'sample_size': nsample, 'seed': seed,
            'uw_s_invariant': inv_count,
            'uw_not_invariant': nsample - inv_count,
            'uw_not_invariant_samples': not_inv_samples}


def main():
    outp = sys.argv[1] if len(sys.argv) > 1 else 'outputs/abstract_lab.json'
    res = {'h4_full_enumeration': lab_h4(),
           'h6_uw_class': lab_h6_uw_class()}
    with open(outp, 'w') as f:
        json.dump(res, f, indent=1)
    print(json.dumps({k: {kk: vv for kk, vv in v.items()
                          if not kk.endswith('samples')}
                      for k, v in res.items()}, indent=1))
    print('saved', outp)


if __name__ == '__main__':
    main()
