"""Point-side class collapse of the odd-q norm-model census (new, this kit).

THEOREM (proved for all odd q, all m; proof in notes/pointside-collapse.md,
machine-checked here at q in {3,5,7,11,13,17,19}).

Let x in {0,1}^{2(q+1)} be the indicator of a sigma-invariant point set
(union of point orbits), m >= 0. Put, per quadric class i in Z_{q+1}
(point orbits P_i, P_{i+q+1} swapped by tau_K):

    y_i = x_{P_i} + x_{P_{i+q+1}} in {0,1,2}
    z_i = x_{P_i} - x_{P_{i+q+1}} in {-1,0,1}.

Then x is an m-ovoid (every line orbit meets it in exactly m points) iff

  (a) y-equations:
        sum_{i = p mod 2} y_i = m   for p in {0,1}   (the two spread orbits)
        sum_i y_i * profile_j(i) = 2m
          for one representative j of every non-spread M-pair {j, Mj}
          (twin or asymmetric; profile_j(i) = nmat[P_i][j]+nmat[P_{i+q+1}][j]);
  (b) z-equations:
        sum_i z_i * Delta_j(i) = 0,  Delta_j(i) = nmat[P_i][j]-nmat[P_{i+q+1}][j],
          for one representative j of every asymmetric M-pair
          (twin pairs give Delta = 0 identically, spread rows contain no z);
  (c) coupling: y_i = z_i = 0 or y_i in {1,2}, z_i in {-1,0,1},
        y_i + z_i even, |z_i| <= y_i <= 2 - |z_i|
        (equivalently x = (y+-z)/2 in {0,1}).

Proof: substitute x = (y+-z)/2 into the per-line-orbit equations, group the
line orbits into M-pairs, use CC1 (spread columns are parity indicators),
Cor 6.5 (col(Mj) = swap(col(j)), profile_{Mj} = profile_j) and the twin
column symmetry (CC2); sum and difference of the two equations of an M-pair
give (a) and (b). All ingredients are proved for all odd q in K3052/K3053.

Consequences checked here:
  * the collapsed system re-derives the point-side census counts by a
    completely different algorithm (y-MITM over {0,1,2}^{(q+1)/2} halves +
    sign-pattern counting for z), matching the direct 2^{q+1}-subset MITM
    at every q tested, per m;
  * the z-matrix (asym Delta rows) is reported with its exact rank;
  * valid y with y_i = 1 somewhere ("mixed y") are reported: at every q
    tested the y-system alone already forces y in {0,2}^{q+1} (V family).
"""
import sys
import json
import time
from fractions import Fraction
from collections import defaultdict

sys.path.insert(0, 'scripts')
from oddq_norm_model import build_geometry, labels_and_nmat, verify_cmat, GF4
from oddq_census_q19 import (apply_patch, census_counts, structure, pack,
                             _orig_pow_slow)


def rows_for(q, st, nmat, orb_label):
    """Build the collapse rows: (spread rows, profile rows, Delta rows).

    Returns (srows, prows, drows, lab2orb) where
      srows[p][i] = [i = p mod 2]  (i in Z_{q+1}), p in {0,1}
      prows[j][i] = profile_j(i) for each non-spread M-pair rep j
      drows[j][i] = Delta_j(i) for each asymmetric M-pair rep j
    """
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    n_po = 2 * (q + 1)
    srows = [[1 if i % 2 == p else 0 for i in range(q + 1)] for p in (0, 1)]
    prows = {}
    drows = {}
    for j in range(n_po):
        if st['spread'][j]:
            continue
        if j > st['line_img'][j]:
            continue  # one rep per M-pair
        prof = [nmat[lab2orb[i]][j] + nmat[lab2orb[i + q + 1]][j]
                for i in range(q + 1)]
        prows[j] = prof
        if not st['twin'][j]:
            drows[j] = [nmat[lab2orb[i]][j] - nmat[lab2orb[i + q + 1]][j]
                        for i in range(q + 1)]
    return srows, prows, drows, lab2orb


def exact_rank(rows, ncol):
    """Exact rank over Q of the given integer rows."""
    m = [[Fraction(v) for v in r] for r in rows]
    rank = 0
    for c in range(ncol):
        piv = None
        for r in range(rank, len(m)):
            if m[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        m[rank], m[piv] = m[piv], m[rank]
        pv = m[rank][c]
        m[rank] = [v / pv for v in m[rank]]
        for r in range(len(m)):
            if r != rank and m[r][c] != 0:
                f = m[r][c]
                m[r] = [a - f * b for a, b in zip(m[r], m[rank])]
        rank += 1
        if rank == len(m):
            break
    return rank


def collapse_census(q, srows, prows, drows, mmax, verbose=True):
    """Point-side census via the collapsed (y, z) system.

    Returns (counts[m] for m in 0..mmax, mixed_y, z_rank).
    """
    ncls = q + 1
    half = ncls // 2
    # row list: 2 spread rows + profile rows (order fixed)
    jkeys = sorted(prows)
    all_ = [tuple(r) for r in srows] + [tuple(prows[j]) for j in jkeys]
    nrow = len(all_)

    def enum_yhalf(lo, hi):
        """dict: partial row-sum tuple -> list of y-tuples."""
        d = {tuple([0] * nrow): [()]}
        for i in range(lo, hi):
            nd = defaultdict(list)
            for vec, ys in d.items():
                for v in (0, 1, 2):
                    nv = tuple(vec[r] + all_[r][i] * v for r in range(nrow))
                    nd[nv].extend(y + (v,) for y in ys)
            d = dict(nd)
        return d

    t0 = time.time()
    A = enum_yhalf(0, half)
    B = enum_yhalf(half, ncls)
    if verbose:
        print(f"  y-halves: {len(A)} + {len(B)} distinct partial rows "
              f"({time.time()-t0:.1f}s)")
    # Delta rows for sign counting
    djkeys = sorted(drows)
    dmat = [drows[j] for j in djkeys]
    counts = [0] * (mmax + 1)
    mixed_y = []
    total_y = 0
    for m in range(mmax + 1):
        target = tuple([m, m] + [2 * m] * (nrow - 2))
        for vecB, ysB in B.items():
            need = tuple(target[r] - vecB[r] for r in range(nrow))
            ysA = A.get(need)
            if not ysA:
                continue
            for ya in ysA:
                for yb in ysB:
                    y = ya + yb
                    total_y += 1
                    K = [i for i in range(ncls) if y[i] == 1]
                    if not K:
                        counts[m] += 1  # z = 0, all z-rows trivially OK
                        continue
                    mixed_y.append((m, y))
                    # count sign patterns sigma in {+-1}^K with
                    # sum_i sigma_i * dmat[r][i] = 0 for all Delta rows
                    cnt = 0
                    k = len(K)
                    # small-k direct enumeration; MITP for larger k
                    if k <= 12:
                        for bits in range(1 << k):
                            s = [1 if (bits >> t) & 1 else -1 for t in range(k)]
                            ok = True
                            for r in dmat:
                                v = 0
                                for t, i in enumerate(K):
                                    if r[i]:
                                        v += s[t] * r[i]
                                if v != 0:
                                    ok = False
                                    break
                            if ok:
                                cnt += 1
                    else:
                        # split-sign MITM on the Delta rows
                        k1 = k // 2
                        K1, K2 = K[:k1], K[k1:]
                        da = defaultdict(int)
                        for bits in range(1 << k1):
                            s = [1 if (bits >> t) & 1 else -1 for t in range(k1)]
                            pa = tuple(sum(s[t] * r[i] for t, i in enumerate(K1)
                                           if r[i]) for r in dmat)
                            da[pa] += 1
                        for bits in range(1 << (k - k1)):
                            s = [1 if (bits >> t) & 1 else -1 for t in range(k - k1)]
                            pb = tuple(sum(s[t] * r[i] for t, i in enumerate(K2)
                                           if r[i]) for r in dmat)
                            need = tuple(-v for v in pb)
                            cnt += da.get(need, 0)
                    counts[m] += cnt
    return counts, mixed_y, total_y


def run(q, verbose=True):
    out = {'q': q}
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    n_po = 2 * (q + 1)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    srows, prows, drows, lab2orb = rows_for(q, st, nmat, orb_label)
    assert len(prows) == q and len(drows) == (q + 1) // 2, (len(prows), len(drows))
    # z-matrix rank
    zrank = exact_rank(list(drows.values()), q + 1)
    out['z_matrix_rows'] = len(drows)
    out['z_matrix_rank'] = zrank
    if verbose:
        print(f"q={q}: collapse rows = 2 spread + {len(prows)} profile "
              f"+ {len(drows)} Delta; z-matrix rank = {zrank}")
    # direct census (reference)
    pt_counts, _ = census_counts(nmat, n_po, q + 1, 'point')
    # collapsed census
    t0 = time.time()
    ccounts, mixed_y, total_y = collapse_census(q, srows, prows, drows, q + 1,
                                                verbose=verbose)
    out['collapse_seconds'] = round(time.time() - t0, 1)
    out['collapse_point'] = ccounts
    out['direct_point'] = pt_counts
    out['collapse_match'] = ccounts == pt_counts
    out['total_valid_y'] = total_y
    out['n_mixed_y'] = len(mixed_y)
    if verbose:
        print(f"  collapsed census: {ccounts}")
        print(f"  direct   census: {pt_counts}")
        print(f"  {'MATCH' if out['collapse_match'] else 'MISMATCH'}; "
              f"valid y = {total_y}, mixed y (some y_i=1) = {len(mixed_y)}")
    return out


if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [19]
    results = []
    for q in qs:
        print(f"--- q={q} ---", flush=True)
        try:
            out = run(q)
            out['status'] = 'PASS' if out['collapse_match'] else 'MISMATCH'
        except AssertionError as e:
            import traceback
            traceback.print_exc()
            out = {'q': q, 'status': 'ASSERTION FAILED: ' + str(e)[:300]}
        results.append(out)
        with open('outputs/pointside_collapse.json', 'w') as f:
            json.dump(results, f, indent=1)
    print("ALL MATCH" if all(r.get('status') == 'PASS' for r in results)
          else "CHECK RESULTS")
