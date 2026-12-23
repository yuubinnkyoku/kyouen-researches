"""
Correct single-row solvability test for the z-system rows.

Row j (asym rep): sum_{P in S} (z1*Delta_j(i_P) + z2*Delta_j(i'_P)) = 0
with INDEPENDENT signs per class. Secant pairs contribute +-2*z on the
secant class; the tangent pair (if in S) contributes +-z1 +-z2.

Claims to verify (q <= 19):
  (P1) row j alone is unsolvable  <=>  tau_j notin S and |S| odd.
  (P2) every nonempty S is killed by the full system (recheck C').
  (P3) for even |S|, no single row kills (the kill is system-wide).
  (P4) the tangent-pair map tau is a bijection onto the pairs.
"""
import sys
import json
from itertools import combinations, product

sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure


def build(q):
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    ncls = q + 1
    d = st['d']
    n_po = 2 * (q + 1)
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    asym_pairs = st['asym_pairs']
    pair_reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
    Delta = {}
    tang = {}
    for (a, b) in asym_pairs:
        j = a
        ones = []
        for i in range(ncls):
            Delta[(j, i)] = nmat[lab2orb[i]][j] - nmat[lab2orb[(i + q + 1) % n_po]][j]
            if nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j] == 1:
                ones.append(i)
        tang[j] = min(ones[0], (d - ones[0]) % ncls)
    # row value per (j, pair) under signs (z1, z2)
    def rowvals(j, i):
        i2 = (d - i) % ncls
        return (Delta[(j, i)], Delta[(j, i2)])
    return {'q': q, 'd': d, 'pair_reps': pair_reps, 'asym_rep': [a for a, b in asym_pairs],
            'rowvals': rowvals, 'tang': tang}


def check(q):
    B = build(q)
    pair_reps = B['pair_reps']; rowvals = B['rowvals']; tang = B['tang']
    reps = B['asym_rep']
    h = len(pair_reps)
    p1_ok = True; p2_ok = True; p3_ok = True
    p4_ok = (len(set(tang.values())) == h) and set(tang.values()) == set(pair_reps)
    n_even = 0
    for k in range(1, h + 1):
        for S in combinations(pair_reps, k):
            Sset = list(S)
            # per-row solvability with independent signs
            row_solvable = {}
            for j in reps:
                vals = [rowvals(j, i) for i in Sset]
                sums = set()
                for signs in product((1, -1), repeat=2 * len(Sset)):
                    s = 0
                    for idx, (d1, d2) in enumerate(vals):
                        s += signs[2 * idx] * d1 + signs[2 * idx + 1] * d2
                    sums.add(s)
                row_solvable[j] = (0 in sums)
            # P1: unsolvable <=> tau_j notin S and |S| odd
            for j in reps:
                want_unsolvable = (tang[j] not in Sset) and (k % 2 == 1)
                if row_solvable[j] == (not want_unsolvable):
                    continue
                p1_ok = False
            # P2: system solvability
            sys_solvable = False
            for signs in product((1, -1), repeat=2 * len(Sset)):
                ok = True
                for j in reps:
                    s = 0
                    for idx, i in enumerate(Sset):
                        d1, d2 = rowvals(j, i)
                        s += signs[2 * idx] * d1 + signs[2 * idx + 1] * d2
                    if s != 0:
                        ok = False
                        break
                if ok:
                    sys_solvable = True
                    break
            if sys_solvable:
                p2_ok = False
                print(f"  q={q} S={Sset}: SYSTEM SOLVABLE (!!)")
            # P3: even |S| -> no single row kills
            if k % 2 == 0:
                n_even += 1
                if any(not row_solvable[j] for j in reps):
                    p3_ok = False
                    print(f"  q={q} S={Sset}: even but a single row kills")
    print(f"q={q}: h={h} P1(row-solvability law)={p1_ok} P2(C' all killed)={p2_ok} "
          f"P3(even=multi-row)={p3_ok} P4(tau bijection)={p4_ok}")
    return {'q': q, 'P1': p1_ok, 'P2': p2_ok, 'P3': p3_ok, 'P4': p4_ok}


def main():
    qs = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13]
    res = [check(q) for q in qs]
    json.dump(res, open('outputs/parity_check.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
