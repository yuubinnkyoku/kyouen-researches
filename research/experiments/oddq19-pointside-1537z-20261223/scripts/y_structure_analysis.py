"""Structure analysis of the point-side y-system (t-family + rank + Gram).

Facts established in this kit (see notes/pointside-collapse.md):
  (P1) [proved via K3051 Thm 2.1 + Lem 1.2] every pair-supported y
       (y_i = y_{d-i} for all i, i.e. S-symmetric with S(i) = d-i) solves
       the y-system with m = sum over pairs of t_P;
  (P2) [verified q=3..19] the box solution count is exactly 3^((q+1)/2),
       hence (with P1) the box solution set IS the t-family;
  (P3) [conjecture, verified q=3..19] the rational kernel of the
       homogeneous y-system matrix equals the t-subspace.

This script verifies per q:
  T1  profile_j(i) + profile_j(d-i) = 2 for all non-spread reps j, all i
      (the 2-ovoid theorem in profile form; q=19 is a new data point);
  T2  d is odd (K3051 Lem 1.2 re-check);
  T3  every valid y is S-symmetric, and every S-symmetric box y is valid
      (set equality, direct);
  T4  exact rational rank of the homogeneous system matrix
      A' = [[spread rows, -1], [profile rows, -2]] and kernel basis ==
      t-subspace (P3);
  T5  Gram structure of the S-antisymmetric profile parts
      r-_j = (profile_j - S*profile_j)/2: G = sum_j r-_j (r-_j)^T equals
      mu * P_antisym + (rank-one terms); report mu and the residual rank.
  T6  z-matrix (asym Delta rows) exact rank.
"""
import sys
import json
from fractions import Fraction
from collections import defaultdict

sys.path.insert(0, 'scripts')
from oddq_norm_model import build_geometry, labels_and_nmat, verify_cmat, GF4
from oddq_census_q19 import apply_patch, structure
from pointside_collapse import rows_for, exact_rank, collapse_census


def rref(rows, ncol):
    """Exact rational RREF; returns (rank, pivot cols, rows)."""
    m = [[Fraction(v) for v in r] for r in rows]
    piv = []
    r = 0
    for c in range(ncol):
        pr = None
        for rr in range(r, len(m)):
            if m[rr][c] != 0:
                pr = rr
                break
        if pr is None:
            continue
        m[r], m[pr] = m[pr], m[r]
        pv = m[r][c]
        m[r] = [v / pv for v in m[r]]
        for rr in range(len(m)):
            if rr != r and m[rr][c] != 0:
                f = m[rr][c]
                m[rr] = [a - f * b for a, b in zip(m[rr], m[r])]
        piv.append(c)
        r += 1
        if r == len(m):
            break
    return r, piv, m


def kernel_basis(rows, ncol):
    """Exact rational kernel basis of the integer row system."""
    rank, piv, m = rref(rows, ncol)
    free = [c for c in range(ncol) if c not in piv]
    basis = []
    for f in free:
        v = [Fraction(0)] * ncol
        v[f] = Fraction(1)
        for i, pc in enumerate(piv):
            v[pc] = -m[i][f]
        basis.append(v)
    return rank, basis


def in_span(v, basis, n):
    """Is v (rational) in the span of basis? RREF of basis + [v]; v is in
    the span iff the last row reduces to zero and the rank equals the
    rank of the basis alone."""
    if not basis:
        return all(x == 0 for x in v)
    r0, _, _ = rref([list(b) for b in basis], n)
    rows = [list(b) for b in basis] + [list(v)]
    r, piv, m = rref(rows, n)
    return r == r0 and all(x == 0 for x in m[-1])


def analyze(q, verbose=True):
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    srows, prows, drows, lab2orb = rows_for(q, st, nmat, orb_label)
    d = st['d']
    ncls = q + 1
    h = ncls // 2
    out = {'q': q, 'd': d}

    # T1: 2-ovoid in profile form
    t1 = True
    for j, prof in prows.items():
        for i in range(ncls):
            if prof[i] + prof[(d - i) % ncls] != 2:
                t1 = False
                break
    out['T1_profile_pairing_2ovoid'] = t1
    # T2: d odd
    out['T2_d_odd'] = (d % 2 == 1)
    # T3: set equality of the valid-y set with the t-family
    #     (independent of the census: enumerate S-symmetric y and check
    #     validity; enumerate all valid y via halves and check symmetry)
    jkeys = sorted(prows)
    all_ = [tuple(r) for r in srows] + [tuple(prows[j]) for j in jkeys]
    nrow = len(all_)

    def enum(lo, hi):
        dd = {tuple([0] * nrow): [()]}
        for i in range(lo, hi):
            nd = defaultdict(list)
            for vec, ys in dd.items():
                for v in (0, 1, 2):
                    nv = tuple(vec[r] + all_[r][i] * v for r in range(nrow))
                    nd[nv].extend(y + (v,) for y in ys)
            dd = dict(nd)
        return dd
    A = enum(0, h)
    B = enum(h, ncls)
    valid = []
    for m in range(q + 2):
        target = tuple([m, m] + [2 * m] * (nrow - 2))
        for vecB, ysB in B.items():
            need = tuple(target[r] - vecB[r] for r in range(nrow))
            ysA = A.get(need)
            if not ysA:
                continue
            for ya in ysA:
                for yb in ysB:
                    valid.append((ya + yb, m))
    out['n_valid_y'] = len(valid)
    sym = all(y[(d - i) % ncls] == y[i] for y, m in valid for i in range(ncls))
    out['T3_valid_y_all_S_symmetric'] = sym
    # conversely: all S-symmetric y valid (proved; spot check numerically)
    import random
    rnd = random.Random(4242 + q)
    conv = True
    for _ in range(min(200, 3 ** h)):
        t = [rnd.randrange(3) for _ in range(h)]
        y = [0] * ncls
        for i in range(ncls):
            p = (i, (d - i) % ncls)
            # pair representative: smaller index
            rep = min(p)
            # find pair id: pairs are {i, d-i}; enumerate
            y[i] = None
        # build y from t: pair of i is identified by rep = min(i, d-i mod ncls)
        def pair_rep(i):
            j = (d - i) % ncls
            return min(i, j)
        reps = sorted({pair_rep(i) for i in range(ncls)})
        assert len(reps) == h
        tmap = {rep: t[k] for k, rep in enumerate(reps)}
        y = [tmap[pair_rep(i)] for i in range(ncls)]
        m = sum(t)
        # check all rows
        ok = (sum(y[i] for i in range(ncls) if i % 2 == 0) == m and
              sum(y[i] for i in range(ncls) if i % 2 == 1) == m)
        for j in jkeys:
            if sum(y[i] * prows[j][i] for i in range(ncls)) != 2 * m:
                ok = False
                break
        if not ok:
            conv = False
            break
    out['T3_tfamily_valid_sampled'] = conv

    # T4: rational kernel of the homogeneous system
    #     variables (y_0..y_{q}, m); rows: spread: e_p.y - m; profile: r.y - 2m
    hrows = []
    for p in (0, 1):
        hrows.append([Fraction(srows[p][i]) for i in range(ncls)] + [Fraction(-1)])
    for j in jkeys:
        hrows.append([Fraction(prows[j][i]) for i in range(ncls)] + [Fraction(-2)])
    rank, kb = kernel_basis(hrows, ncls + 1)
    out['T4_rank'] = rank
    out['T4_kernel_dim'] = len(kb)
    # t-subspace basis: for each pair rep, indicator vector + m = 1
    tbasis = []
    for rep in reps:
        v = [Fraction(0)] * (ncls + 1)
        v[rep] = Fraction(1)
        v[(d - rep) % ncls] = Fraction(1)
        v[ncls] = Fraction(1)  # m = sum t
        tbasis.append(v)
    # check kernel == span(tbasis): each kb vector in span(tbasis) and vice versa
    ok4 = True
    for v in kb:
        if not in_span(v, tbasis, ncls + 1):
            ok4 = False
            break
    if ok4:
        for v in tbasis:
            if not in_span(v, kb, ncls + 1):
                ok4 = False
                break
    out['T4_kernel_is_tsubspace'] = ok4

    # T5: Gram of the antisymmetric profile parts
    #     r-_j(i) = (profile_j(i) - profile_j((d-i)%ncls)) / 2
    rminus = {}
    for j in jkeys:
        rminus[j] = [(prows[j][i] - prows[j][(d - i) % ncls]) / 2
                     for i in range(ncls)]
    # antisymmetric projector basis: e_i - e_{d-i} for pair reps
    abasis = []
    for rep in reps:
        v = [0] * ncls
        v[rep] = 1
        v[(d - rep) % ncls] = -1
        abasis.append(v)
    # Gram on the antisymmetric basis: G[a][b] = sum_j (r-_j . a)(r-_j . b)
    hh = len(abasis)
    Gm = [[0] * hh for _ in range(hh)]
    for j in jkeys:
        rv = rminus[j]
        ca = [sum(rv[i] * abasis[a][i] for i in range(ncls)) for a in range(hh)]
        for a in range(hh):
            for b in range(a, hh):
                Gm[a][b] += ca[a] * ca[b]
    for a in range(hh):
        for b in range(a):
            Gm[a][b] = Gm[b][a]
    # structure: is G = mu*I + nu*J (J = all-ones)?
    diag = {Gm[a][a] for a in range(hh)}
    offd = {Gm[a][b] for a in range(hh) for b in range(hh) if a != b}
    out['T5_gram_diag_set'] = sorted(diag)
    out['T5_gram_offdiag_set'] = sorted(offd)
    # spanning claim: G invertible on the antisymmetric space
    rG, _, _ = rref([[Fraction(x) for x in row] for row in Gm], hh)
    mu = Gm[0][0]
    rows2 = [[Fraction(Gm[a][b] - (mu if a == b else 0)) for b in range(hh)]
             for a in range(hh)]
    r2, _, _ = rref(rows2, hh)
    out['T5_gram'] = {'diag': sorted(diag), 'offdiag': sorted(offd),
                      'rank_G': rG, 'h': hh, 'rank_minus_muI': r2}
    # T6: z-matrix rank
    out['T6_z_rank'] = exact_rank(list(drows.values()), ncls)
    out['T6_z_rows'] = len(drows)
    if verbose:
        print(f"q={q}: d={d} (odd={out['T2_d_odd']}), valid y={len(valid)}, "
              f"S-symmetric={sym}, t-family sampled valid={conv}")
        print(f"  T1 profile pairing (2-ovoid): {t1}")
        print(f"  T4 rank={rank} kernel_dim={len(kb)} kernel==t-subspace: {ok4}")
        print(f"  T5 Gram: diag={sorted(diag)}, offdiag={sorted(offd)}, "
              f"rank(G)={rG}/{hh}, rank(G-mu I)={r2}")
        print(f"  T6 z-matrix rank {out['T6_z_rank']}/{len(drows)}")
    return out


if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [3, 5, 7]
    results = []
    for q in qs:
        print(f"--- q={q} ---", flush=True)
        try:
            results.append(analyze(q))
        except AssertionError as e:
            import traceback
            traceback.print_exc()
            results.append({'q': q, 'error': str(e)[:300]})
        with open('outputs/y_structure.json', 'w') as f:
            json.dump(results, f, indent=1)
    print("DONE")
