"""Lambda-level probe of the UW (universal w-law) structure (0930z). v2

Line profile facts (from the model): on line j, the tangent pair P_tau(j) has a single
point in EACH of its two classes (i1 = tau_j: the tangent point; i2: one more point),
every other pair P has 2 points in exactly one class c_P(j) and none in the other.
Full labels lambda(j, class) in {c, c+(q+1)} give the halfbit dl = (-1)^[lambda != c].

E[j][P] = (-1)^lbit(j,P) * u_P^[P != P_tau(j)]*[c_P(j) = i2_P]   (secant cols)
E[j][P_tau(j)] = (-1)^lbit(tangent point)                        (tangent col, no u)

UW: w_{rho j}(P) = chi(-1) w_j(P),  w_j(P) = E[j][P] E[j][s(P)].

This probe records lambda-level data and searches for the transformation laws of
lbit, c_P(j), and u_P under the row involution rho and the pair involution s.

Outputs: outputs/lambda_probe.json
"""
import json
import time
import sys
sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure


def probe(q):
    t0 = time.time()
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    ncls = q + 1
    n_po = 2 * (q + 1)
    h = ncls // 2
    d = st['d']
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']; point_orbit = G['point_orbit']
    rep_line = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li
    asym_pairs = st['asym_pairs']
    pair_of = {i: min(i, (d - i) % ncls) for i in range(ncls)}
    pair_reps = sorted({pair_of[i] for i in range(ncls)})

    def s_pair(P):
        return pair_of[(P + h) % ncls]

    rows_j = [a for (a, b) in asym_pairs]
    tan_cls = {}
    lam = {}      # (j, class) -> full label of the point(s) in that class
    prof = {}     # (j, class) -> point count
    for (a, b) in asym_pairs:
        j = a
        li = rep_line[j]
        lp = line_list[li]
        ones = [i for i in range(ncls)
                if nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j] == 1]
        assert len(ones) == 2
        i1, i2 = ones
        tan_cls[j] = (i1, i2)
        for i in range(ncls):
            pts = [p for p in lp if orb_label[point_orbit[p]] % ncls == i]
            prof[(j, i)] = len(pts)
            if len(pts) >= 1:
                labs = [orb_label[point_orbit[p]] for p in pts]
                assert len(set(labs)) == 1
                lam[(j, i)] = labs[0]
    row_by_pair = {pair_of[tan_cls[j][0]]: j for j in rows_j}
    rho = {j: row_by_pair[s_pair(pair_of[tan_cls[j][0]])] for j in rows_j}
    # class + label per (j, P)
    def cls_jP(j, P):
        if P == pair_of[tan_cls[j][0]]:
            return tan_cls[j][0]
        cands = [i for i in (P, (d - P) % ncls) if prof.get((j, i), 0) == 2]
        assert len(cands) == 1, (j, P, cands)
        return cands[0]
    def lam_jP(j, P):
        return lam[(j, cls_jP(j, P))]
    def lbit(j, P):
        L = lam_jP(j, P); c = cls_jP(j, P)
        return 0 if L == c else 1
    # u_P from the tangent row of P
    u_P = {}
    for P in pair_reps:
        jP = row_by_pair[P]
        i1, i2 = tan_cls[jP]
        D1 = nmat[lab2orb[i1]][jP] - nmat[lab2orb[(i1 + q + 1) % n_po]][jP]
        D2 = nmat[lab2orb[i2]][jP] - nmat[lab2orb[(i2 + q + 1) % n_po]][jP]
        u_P[P] = D1 * D2
    # E reconstruction + UW check at the lambda level
    def E_jP(j, P):
        v = (-1) ** lbit(j, P)
        if P != pair_of[tan_cls[j][0]]:
            if cls_jP(j, P) == (d - P) % ncls:
                v *= u_P[P]
        return v
    uw_ok = 0; uw_tot = 0; uw_fails = []
    chim1 = 1 if q % 4 == 1 else -1
    for j in rows_j:
        rj = rho[j]
        for P in pair_reps:
            wj = E_jP(j, P) * E_jP(j, s_pair(P))
            wr = E_jP(rj, P) * E_jP(rj, s_pair(P))
            uw_tot += 1
            if wr == chim1 * wj:
                uw_ok += 1
            else:
                uw_fails.append((j, P))
    rec = {'q': q, 'h': h, 'd': d, 'rows': len(rows_j),
           'uw_tot': uw_tot, 'uw_ok': uw_ok, 'uw_fails': uw_fails[:5]}
    # law search: per (j,P) off-tangent in both rows, compare classes and labels
    law = {'c_align': 0, 'c_flip': 0, 'tot': 0,
           'lam_c_align_same': 0, 'lam_c_align_flip': 0,
           'lam_c_align_other': 0,
           'u_sP_eq_uP': 0, 'u_sP_tot': 0}
    sumLR = {}
    for j in rows_j:
        rj = rho[j]
        for P in pair_reps:
            sP = s_pair(P)
            if P == pair_of[tan_cls[j][0]] or P == pair_of[tan_cls[rj][0]]:
                continue
            if sP == pair_of[tan_cls[j][0]] or sP == pair_of[tan_cls[rj][0]]:
                continue
            law['tot'] += 1
            cj = cls_jP(j, P); cr = cls_jP(rj, P)
            if cj == cr:
                law['c_align'] += 1
                Lj = lam_jP(j, P); Lr = lam_jP(rj, P)
                if Lj == Lr: law['lam_c_align_same'] += 1
                elif (Lj + (q + 1)) % n_po == Lr: law['lam_c_align_flip'] += 1
                else: law['lam_c_align_other'] += 1
            else:
                law['c_flip'] += 1
            # label sums
            s = (lam_jP(j, P) + lam_jP(rj, P)) % n_po
            sumLR[s] = sumLR.get(s, 0) + 1
            if u_P[sP] == u_P[P]:
                law['u_sP_eq_uP'] += 1
            law['u_sP_tot'] += 1
    rec['law'] = law
    rec['lam_sum_LR_hist'] = dict(sorted(sumLR.items()))
    # s-shift label law: lam(j, sP) vs lam(j, P) full labels
    s_lam = {}
    for j in rows_j:
        for P in pair_reps:
            sP = s_pair(P)
            if P == pair_of[tan_cls[j][0]] or sP == pair_of[tan_cls[j][0]]:
                continue
            key = (lam_jP(j, sP) - lam_jP(j, P)) % n_po
            s_lam[key] = s_lam.get(key, 0) + 1
    rec['lam_s_shift_hist'] = dict(sorted(s_lam.items()))
    # joint tabulation: alignment bits (a for P, b for sP) vs lambda-bit sum s4 vs u-factor
    from collections import Counter
    joint = Counter()
    for j in rows_j:
        rj = rho[j]
        for P in pair_reps:
            sP = s_pair(P)
            if P in (pair_of[tan_cls[j][0]], pair_of[tan_cls[rj][0]]):
                continue
            if sP in (pair_of[tan_cls[j][0]], pair_of[tan_cls[rj][0]]):
                continue
            a = 1 if cls_jP(rj, P) == cls_jP(j, P) else 0
            b = 1 if cls_jP(rj, sP) == cls_jP(j, sP) else 0
            s4 = (lbit(rj, P) + lbit(rj, sP) + lbit(j, P) + lbit(j, sP)) % 2
            dselP = ((0 if cls_jP(rj, P) == (d - P) % ncls else 1)
                     - (0 if cls_jP(j, P) == (d - P) % ncls else 1))
            dselsP = ((0 if cls_jP(rj, sP) == (d - sP) % ncls else 1)
                      - (0 if cls_jP(j, sP) == (d - sP) % ncls else 1))
            ufac = (u_P[P] if dselP % 2 else 1) * (u_P[sP] if dselsP % 2 else 1)
            joint[f'a={a},b={b},s4={s4},ufac={ufac}'] += 1
    rec['joint_table'] = dict(sorted(joint.items()))
    # per-row lambda bit pattern vs rho-row
    rec['time'] = round(time.time() - t0, 1)
    return rec


def main():
    out = []
    for q in [5, 7, 11, 13, 17, 19]:
        rec = probe(q)
        out.append(rec)
        print(f"q={q}: UW {rec['uw_ok']}/{rec['uw_tot']} law={rec['law']} "
              f"sumLR={rec['lam_sum_LR_hist']} t={rec['time']}s")
        json.dump(out, open('outputs/lambda_probe.json', 'w'), indent=1)
    print('saved outputs/lambda_probe.json')


if __name__ == '__main__':
    main()
