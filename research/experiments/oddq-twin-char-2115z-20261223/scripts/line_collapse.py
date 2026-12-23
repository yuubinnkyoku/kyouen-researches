"""
Line-side class collapse (the dual of K3067 Thm A) and the line-side census.

Dual collapse: for a sigma-invariant line-side m-cover
x in {0,1}^{2(q+1)} (line orbits; every point orbit lies on exactly m of
the chosen lines), group the point orbits into classes {P_i, P_{i+q+1}}
(the M-pairs of point orbits, M = multiplication by tau_K).  Per line
M-pair {j, Mj} (non-spread): y_j = x_j + x_{Mj} in {0,1,2},
z_j = x_j - x_{Mj} in {-1,0,1}; spread orbits are M-fixed:
y_s = 2 x_s in {0,2}, z_s = 0.  Then x is an m-cover iff for every
class i in Z_{q+1} (a_i = the point orbit of label i):

  (Sy_i)  sum_{non-spread reps j} y_j * profile_j(i)
          + y_{s0} * [i even] + y_{s1} * [i odd]  =  2m
  (Sz_i)  sum_{non-spread reps j} z_j * Delta_j(i)  =  0

with coupling (y_j, z_j) in {(0,0), (1,1), (1,-1), (2,0)} per
non-spread pair, where
  profile_j(i) = nmat[a_i][j] + nmat[a_{i+q+1}][j]   (the point-side
              profile: sum over the class of the column of j),
  Delta_j(i)   = nmat[a_i][j] - nmat[a_i][Mj]
               = nmat[a_i][j] - nmat[a_{i+q+1}][j]  (point-side Delta).
The identity nmat[MP][j] = nmat[P][Mj] (from B2: col(Mj) = swap(col(j)))
makes (Sy_i) well defined (both orbits of the class give the same value
on symmetric y), and twin pairs have Delta = 0 identically (CC2), so
mixed twin pairs contribute a free factor 2 each.

Consequences checked here:
  * census[m] = sum over valid y of signcount(y), where
      signcount(y) = 2^{#mixed twin pairs}
                     * #{z in {+-1}^{mixed asym pairs} : (Sz) holds},
    matching the direct 2^{q+1}-subset line-side MITM at every q tested;
  * per-m valid-y counts and the mixed/non-mixed split are reported;
  * the exact rank of the class x asym-pair Delta matrix (transpose of
    the point-side z-matrix) is reported.

Outputs: outputs/line_collapse.json (+ stdout log).
"""
import sys
import json
import time
from collections import defaultdict
from fractions import Fraction

sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure


def exact_rank(rows, ncol):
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


def run(q, verbose=True, enumerate_ys=True, max_total_y=2_000_000):
    out = {'q': q}
    t0 = time.time()
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    n_po = 2 * (q + 1)
    ncls = q + 1
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    line_img = st['line_img']
    spread = st['spread']
    twin = st['twin']
    mpairs = st['twin_pairs'] + st['asym_pairs']
    asym_pairs = st['asym_pairs']
    h = ncls // 2
    assert len(mpairs) == q and len(asym_pairs) == h
    spread_orbs = [j for j in range(n_po) if spread[j]]
    assert len(spread_orbs) == 2
    spar = st['spar']
    # variable list: non-spread M-pair reps (first element), then spread
    NS = [p[0] for p in mpairs]
    SP = sorted(spread_orbs)
    # (D1) explicit: nmat[MP][j] == nmat[P][Mj] for all point orbits P, j
    for i in range(ncls):
        a = lab2orb[i]
        b = lab2orb[(i + q + 1) % n_po]
        for j in range(n_po):
            assert nmat[b][j] == nmat[a][line_img[j]], (q, i, j)
    # rows of (Sy): class i -> coefficient vector over NS + SP
    def profile(j, i):
        return nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j]
    def delta(j, i):
        return nmat[lab2orb[i]][j] - nmat[lab2orb[i]][line_img[j]]
    # sanity: delta via the class difference equals the same
    for j in NS[:3]:
        for i in range(0, ncls, max(1, ncls // 4)):
            assert delta(j, i) == nmat[lab2orb[i]][j] - nmat[lab2orb[(i + q + 1) % n_po]][j]
    # twin rows vanish
    for p in st['twin_pairs']:
        assert all(delta(p[0], i) == 0 for i in range(ncls))
    nrow = ncls
    def colvec(var, i):
        # coefficient of variable var (index into NS+SP) in class row i
        if var < q:
            return profile(NS[var], i)
        s = SP[var - q]
        return 1 if i % 2 == spar[s] else 0
    cols = [[colvec(v, i) for i in range(ncls)] for v in range(q + 2)]
    # z-rank of the class x asym Delta matrix (transpose of point-side)
    dmat = [[delta(p[0], i) for p in asym_pairs] for i in range(ncls)]
    zrank = exact_rank(dmat, h)
    out['z_matrix_shape'] = [ncls, h]
    out['z_matrix_rank'] = zrank
    if verbose:
        print(f"q={q}: {q} non-spread M-pairs ({len(st['twin_pairs'])} twin, "
              f"{h} asym) + 2 spread; class rows = {ncls}; "
              f"z-rank = {zrank} ({time.time()-t0:.1f}s)", flush=True)

    # ---- y-MITM (count-only first) ----
    NROW = nrow
    def pack(vec):
        v = 0
        for r, x in enumerate(vec):
            v |= x << (8 * r)
        return v
    packed_cols = [pack(c) for c in cols]
    def build_half(varlist):
        # varlist: list of (col_index, domain)
        d = {0: 1}
        for vi, dom in varlist:
            cv = packed_cols[vi]
            nd = defaultdict(int)
            for vec, cnt in d.items():
                for v in dom:
                    nd[vec + v * cv] += cnt
            d = dict(nd)
        return d
    half = (q + 1) // 2  # split of the q non-spread vars: half / q-half
    varsA = [(v, (0, 1, 2)) for v in range(h)] + [(q, (0, 2))]
    varsB = [(v, (0, 1, 2)) for v in range(h, q)] + [(q + 1, (0, 2))]
    tA = time.time()
    A = build_half(varsA)
    B = build_half(varsB)
    if verbose:
        print(f"  y-halves: |A|={len(A)} |B|={len(B)} "
              f"({time.time()-tA:.1f}s)", flush=True)
    out['half_sizes'] = [len(A), len(B)]
    counts = [0] * (n_po + 1)
    for m in range(n_po + 1):
        tgt = pack([2 * m] * NROW)
        for vecB, cB in B.items():
            cA = A.get(tgt - vecB)
            if cA:
                counts[m] += cA * cB
    out['valid_y_counts'] = counts
    if verbose:
        print(f"  valid y per m: {counts} (total {sum(counts)})", flush=True)

    if not enumerate_ys or sum(counts) > max_total_y:
        if verbose and enumerate_ys:
            print(f"  skipping sign counting: {sum(counts)} valid y > "
                  f"{max_total_y}", flush=True)
        return out, []

    # ---- sign counting via hit-driven pruned DFS ----
    # Only a handful of (vecA, vecB) pairs match (q+3 valid y in total),
    # so for each hit we reconstruct the A-half assignments by a pruned
    # DFS instead of storing all 3^((q+1)/2)*2 assignments in memory.
    half = (q + 1) // 2
    varsA = list(range(half)) + [q]        # NS[0..half-1], SP[0]
    varsB = list(range(half, q)) + [q + 1]  # NS[half..q-1], SP[1]
    domsA = [(0, 1, 2)] * half + [(0, 2)]
    domsB = [(0, 1, 2)] * (q - half) + [(0, 2)]
    colA = [cols[v] for v in varsA]
    colB = [cols[v] for v in varsB]
    # suffix max-add bounds for the A half
    maxaddA = [[0] * NROW for _ in range(len(varsA) + 1)]
    for k in range(len(varsA) - 1, -1, -1):
        mx = max(domsA[k])
        maxaddA[k] = [maxaddA[k + 1][r] + mx * colA[k][r]
                      for r in range(NROW)]

    def dfs_a(k, vec, need, acc, found):
        # assignments of varsA[k:] with current partial vec; append full
        # assignments (prefix acc) whose total vec == need
        if k == len(varsA):
            found.append(tuple(acc))
            return
        for r in range(NROW):
            rem = need[r] - vec[r]
            if rem < 0 or rem > maxaddA[k][r]:
                return
        for v in domsA[k]:
            nvec = tuple(vec[r] + v * colA[k][r] for r in range(NROW))
            ok = True
            for r in range(NROW):
                rem = need[r] - nvec[r]
                if rem < 0 or rem > maxaddA[k + 1][r]:
                    ok = False
                    break
            if ok:
                dfs_a(k + 1, nvec, need, acc + [v], found)

    def enum_b(k, vec, acc, out_list):
        # enumerate all B-half assignments (no pruning needed: 2*3^(q-half))
        if k == len(varsB):
            out_list.append((tuple(vec), tuple(acc)))
            return
        for v in domsB[k]:
            nvec = tuple(vec[r] + v * colB[k][r] for r in range(NROW))
            enum_b(k + 1, nvec, acc + [v], out_list)

    tE = time.time()
    Bassign = []
    enum_b(0, tuple([0] * NROW), [], Bassign)
    # pack the B-half partial vectors for fast integer lookups
    Bassign = [(pack(vb), yb) for vb, yb in Bassign]
    if verbose:
        print(f"  B-half assignments: {len(Bassign)} ({time.time()-tE:.1f}s)",
              flush=True)
    census = [0] * (n_po + 1)
    mixed_counts = [0] * (n_po + 1)
    nmixed_y = 0
    nsign_pat = 0
    valid_ys = []  # (m, yns tuple, ysp tuple) for classification checks
    for m in range(n_po + 1):
        tgtP = pack([2 * m] * NROW)
        for vecBP, yb in Bassign:
            needP = tgtP - vecBP
            if not A.get(needP):
                continue
            need = [(needP >> (8 * r)) & 255 for r in range(NROW)]
            found = []
            dfs_a(0, tuple([0] * NROW), tuple(need), [], found)
            for ya in found:
                yns = ya[:half] + yb[:q - half]
                ysp = (ya[half], yb[q - half])
                valid_ys.append((m, yns, ysp))
                # mixed sets
                Kasym = []
                ntw = 0
                for k in range(q):
                    if yns[k] != 1:
                        continue
                    pair = mpairs[k]
                    if twin[pair[0]]:
                        ntw += 1
                    else:
                        Kasym.append(pair[0])
                sc = (1 << ntw)
                if Kasym:
                    k = len(Kasym)
                    # rows over classes restricted to Kasym
                    rows = [[delta(j, i) for j in Kasym]
                            for i in range(ncls)]
                    cnt = 0
                    if k <= 12:
                        for bits in range(1 << k):
                            ok = True
                            for r in rows:
                                v = 0
                                for t, j in enumerate(Kasym):
                                    if r[t]:
                                        v += (1 if (bits >> t) & 1 else -1) * r[t]
                                if v != 0:
                                    ok = False
                                    break
                            if ok:
                                cnt += 1
                    else:
                        k1 = k // 2
                        da = defaultdict(int)
                        for bits in range(1 << k1):
                            pa = tuple(sum((1 if (bits >> t) & 1 else -1) * rows[r][t]
                                           for t in range(k1) if rows[r][t])
                                       for r in range(ncls))
                            da[pa] += 1
                        for bits in range(1 << (k - k1)):
                            pb = tuple(sum((1 if (bits >> (k1 + t)) & 1 else -1) * rows[r][k1 + t]
                                           for t in range(k - k1) if rows[r][k1 + t])
                                       for r in range(ncls))
                            cnt += da.get(tuple(-v for v in pb), 0)
                    sc *= cnt
                census[m] += sc
                if Kasym or ntw:
                    mixed_counts[m] += 1
                    nmixed_y += 1
                    nsign_pat += sc
    out['census'] = census
    out['mixed_y_counts'] = mixed_counts
    out['total_mixed_y'] = nmixed_y
    # ---- classification checks (empirical conjecture CL1-CL3) ----
    h = ncls // 2
    cl = {}
    cl['CL1_counts'] = (counts[0] == 1 and counts[1] == 1 and counts[q] == 1
                        and counts[q + 1] == 1 and counts[h] == q - 1
                        and all(counts[m] == 0 for m in range(n_po + 1)
                                if m not in (0, 1, h, q, q + 1)))
    cl['CL2_mh_structure'] = True
    combos = set()
    for (m, yns, ysp) in valid_ys:
        if m != h:
            continue
        mixed = [k for k in range(q) if yns[k] == 1]
        ok = (len(mixed) == 1 and twin[mpairs[mixed[0]][0]]
              and sum(ysp) == 2
              and all(yns[k] in (0, 2) for k in range(q) if k != mixed[0]))
        if not ok:
            cl['CL2_mh_structure'] = False
        combos.add((mixed[0] if mixed else -1, ysp))
    cl['CL2_mh_combos_distinct'] = (len(combos) == q - 1)
    cl['CL3_trivial'] = True
    for (m, yns, ysp) in valid_ys:
        if m in (0, 1, q, q + 1):
            ns_set = set(yns)
            ok = (ns_set <= {0} or ns_set <= {2}) and ysp in ((0, 0), (2, 2))
            if not ok:
                cl['CL3_trivial'] = False
    out['classification'] = cl
    if verbose:
        print(f"  collapse census: {census}", flush=True)
        print(f"  mixed y: {mixed_counts} (total {nmixed_y}, "
              f"total sign patterns {nsign_pat})", flush=True)
        print(f"  classification: {cl}", flush=True)
    return out, valid_ys


if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [3, 5, 7, 11, 13, 17, 19]
    results = []
    for q in qs:
        print(f"--- q={q} ---", flush=True)
        try:
            out, _ = run(q)
            # direct line-side census cross-check (MITM over line orbits)
            if q <= 19:
                from oddq_census_q19 import census_counts
                n_po = 2 * (q + 1)
                # rebuild nmat (cheap with the fast builder; a few seconds
                # at q=19) -- keeps run() return value small
                G = build_geometry(q, verbose=False)
                orb_label, nmat, Klog = labels_and_nmat(G)
                direct = census_counts(nmat, n_po, q + 1, 'line')
                out['direct_line_census'] = direct
                match = (out['census'][:q + 2] == direct[:q + 2])
                out['direct_match'] = match
                print(f"  direct line census: {direct[:q+2]} "
                      f"match={match}", flush=True)
            results.append(out)
        except AssertionError:
            import traceback
            traceback.print_exc()
            results.append({'q': q, 'error': 'assertion'})
    with open('outputs/line_collapse.json', 'w') as f:
        json.dump(results, f, indent=1)
    # expected line-side census (K1822): m in {0,1,h,q,q+1} -> {1,1,2(q-1),1,1}
    ok = True
    for r in results:
        if 'census' not in r:
            ok = False
            continue
        q = r['q']
        pred = [0] * (q + 2)
        pred[0] = pred[1] = pred[q] = pred[q + 1] = 1
        pred[(q + 1) // 2] = 2 * (q - 1)
        if r['census'][:q + 2] != pred:
            ok = False
            print(f"q={q}: MISMATCH census {r['census'][:q+2]} vs pred {pred}")
        if not r.get('classification', {}).get('CL1_counts', False):
            ok = False
            print(f"q={q}: CL1 classification FAILED")
        if not r.get('classification', {}).get('CL2_mh_structure', False) \
                or not r.get('classification', {}).get('CL2_mh_combos_distinct', False):
            ok = False
            print(f"q={q}: CL2 classification FAILED")
        if not r.get('classification', {}).get('CL3_trivial', False):
            ok = False
            print(f"q={q}: CL3 classification FAILED")
        if 'direct_match' in r and not r['direct_match']:
            ok = False
            print(f"q={q}: direct cross-check FAILED")
    print("ALL PASS" if ok else "SOME CHECK FAILED")
