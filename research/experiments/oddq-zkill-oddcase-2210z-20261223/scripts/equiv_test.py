"""
Direct numerical test of the K* equivariance claim:
  k = g2^u acts on points x -> kx, labels shift by +2u mod 2(q+1),
  classes shift by +2u mod (q+1), pairs by p -> p+u mod h,
  line orbits j -> k*j with tau shifting, Delta equivariant.
"""
import sys
from collections import defaultdict

sys.path.insert(0, 'scripts')
from oddq_norm_model import labels_and_nmat, verify_cmat, GF4
from oddq_norm_model_fast import build_geometry_fast as build_geometry
from oddq_census_q19 import apply_patch, structure


def main(q, u=1):
    F0 = GF4(q)
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    st = structure(q, G, orb_label, nmat, Klog, do_B5=False, verbose=False)
    M = G['M']; F = M['F']
    g2 = M['g2']
    n_po = 2 * (q + 1)
    d = st['d']
    point_list = G['point_list']; line_list = G['line_list']
    point_orbit = G['point_orbit']; line_orbit = G['line_orbit']
    point_reps = G['point_reps']

    def canonf(x):
        c = [(x // q ** i) % q for i in range(4)]
        for i in range(4):
            if c[i] != 0:
                ci = pow(c[i], q - 2, q)
                y = 0
                for j in range(4):
                    y += (c[j] * ci) % q * q ** j
                return y
        raise ValueError

    def pio(y):
        return point_reps[canonf(y)]

    k = F._pow(g2, u)
    pimg = [pio(F.mul(k, point_list[p])) for p in range(len(point_list))]
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    shift_ok = True
    for p in range(len(point_list)):
        o1 = point_orbit[p]; o2 = point_orbit[pimg[p]]
        want = (orb_label[o1] + 2 * u) % n_po
        if orb_label[o2] != want:
            shift_ok = False
            print(f"  LABEL SHIFT FAIL: p={p} lab {orb_label[o1]} -> {orb_label[o2]} want {want}")
            break
    print(f"q={q} u={u}: label shift +{2*u} mod {n_po}: {'OK' if shift_ok else 'FAIL'}")
    if not shift_ok:
        return

    pt2lines = defaultdict(list)
    for li in range(len(line_list)):
        for p in line_list[li]:
            pt2lines[p].append(li)

    def line_img(li):
        i0 = pimg[line_list[li][0]]; i1 = pimg[line_list[li][1]]
        c = set(pt2lines[i0]) & set(pt2lines[i1])
        assert len(c) == 1
        return c.pop()

    orb_img = {}
    for li in range(len(line_list)):
        j = line_orbit[li]
        if j not in orb_img:
            orb_img[j] = line_orbit[line_img(li)]
    for li in range(len(line_list)):
        j = line_orbit[li]
        assert orb_img[j] == line_orbit[line_img(li)]

    # Delta equivariance: Delta_{k*j}(i+2u) == Delta_j(i)
    asym = [a for (a, b) in st['asym_pairs']]

    def Delta(j, i):
        return (nmat[lab2orb[i]][j] - nmat[lab2orb[(i + q + 1) % n_po]][j])

    ok = True
    for j in asym:
        jj = orb_img[j]
        for i in range(q + 1):
            i2 = (i + 2 * u) % (q + 1)
            if Delta(jj, i2) != Delta(j, i):
                ok = False
                print(f"  DELTA EQUIV FAIL: j={j}->{jj} i={i}->{i2} "
                      f"{Delta(j, i)} vs {Delta(jj, i2)}")
                break
        if not ok:
            break
    print(f"q={q} u={u}: Delta equivariance: {'OK' if ok else 'FAIL'}")

    # tau equivariance: tau pair index shifts by +u
    def pair_of_class(i):
        return min(i, (d - i) % (q + 1))

    def pidx(P):
        o = (d - P) % (q + 1)
        e = P if P % 2 == 0 else o
        return e // 2

    h = (q + 1) // 2
    tang = {}

    def tau_of(j):
        if j not in tang:
            ones = [i for i in range(q + 1)
                    if nmat[lab2orb[i]][j] + nmat[lab2orb[(i + q + 1) % n_po]][j] == 1]
            tang[j] = pair_of_class(ones[0])
        return tang[j]

    ok2 = True
    for j in asym:
        jj = orb_img[j]
        r1 = pidx(tau_of(j)); r2 = pidx(tau_of(jj))
        if (r2 - r1) % h != u % h:
            ok2 = False
            print(f"  TAU SHIFT FAIL: j={j}->{jj} tau {tau_of(j)}(r={r1}) -> {tau_of(jj)}(r={r2}) want +{u % h}")
    print(f"q={q} u={u}: tau pair-index shift +{u % h}: {'OK' if ok2 else 'FAIL'}")


if __name__ == '__main__':
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    us = [int(x) for x in sys.argv[2:]] or [1, 2, 3]
    for u in us:
        main(q, u)
