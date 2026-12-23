"""Pairing analysis at q=11,13,17 + constructive block-union verification.

Key checks:
(A) quadric pairing j on Z_{q+1}: unique fixed-point-free involution with
    Q_i u Q_j a 2-ovoid; test affine form j(i) = -i - c mod (q+1).
(B) in c-coordinates (quadric parameter u with c = g2^u): partner u' as
    function of u; extract the affine constant d.
(C) constructive: every union of k quadric-pair blocks is a 2k-ovoid
    (all C((q+1)/2, k) of them) -- combined with the MITM census count
    this proves solution set = block unions without enumerating solutions.
(D) line-side m=(q+1)/2: check the count via MITM (already) and inspect
    orbit-class structure: do line orbits pair up so solutions pick a
    structured subset?
"""
import sys
from math import comb
from oddq_norm_model import build_geometry, labels_and_nmat, census_mitm, verify_cmat


def run(q):
    print(f"===== q={q} =====")
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    n_po = 2 * (q + 1)
    lab2orb = {lab: o for o, lab in enumerate(orb_label)}

    def qinc(i, j):
        return nmat[lab2orb[i]][j] + nmat[lab2orb[i + q + 1]][j]

    # quadric ellipticity
    for i in range(q + 1):
        vals = set(qinc(i, j) for j in range(n_po))
        assert vals <= {0, 1, 2}
    # (A) pairing
    pair_cands = {}
    for i in range(q + 1):
        cands = [j2 for j2 in range(q + 1) if j2 != i and
                 all(qinc(i, jj) + qinc(j2, jj) == 2 for jj in range(n_po))]
        assert len(cands) == 1, (i, cands)
        pair_cands[i] = cands[0]
    j_of = pair_cands
    assert all(j_of[j_of[i]] == i and j_of[i] != i for i in range(q + 1))
    # affine test: j(i) = -i - c mod (q+1)
    c0 = (-j_of[0]) % (q + 1)
    affine_ok = all(j_of[i] == (-i - c0) % (q + 1) for i in range(q + 1))
    print(f"pairing j_of = {[j_of[i] for i in range(q+1)]}")
    print(f"affine j(i) = -i - {c0} mod {q+1}: {affine_ok}")
    # (B) c-coordinates: find u for each quadric class via zero-set matching
    F = G['M']['F']; M = G['M']; g2 = M['g2']
    point_list = G['point_list']; point_orbit = G['point_orbit']; P = G['P']
    # class -> u (label of c = g2^u whose zero set is the class)
    match = {}
    for u in range(2 * (q + 1)):
        cinv = F._pow(g2, (q * q - 1 - (u * ((q*q-1) // (2*(q+1)) * 0) - u)) % (q * q - 1)) if False else None
    # simpler: c = g2^u -> c^{-1} = g2^{-u mod (q^2-1)}
    for u in range(2 * (q + 1)):
        cinv = F._pow(g2, (-u) % (q * q - 1))
        zorbs = set()
        for pi in range(P):
            x = point_list[pi]
            Nx = F._pow(x, q * q + 1)
            if M['trace_K'](F.mul(cinv, Nx)) == 0:
                zorbs.add(point_orbit[pi])
        if len(zorbs) != 2:
            continue
        labs = sorted(orb_label[o] for o in zorbs)
        if labs[1] - labs[0] == q + 1:
            i = labs[0] % (q + 1)
            match.setdefault(i, u)
    assert len(match) == q + 1, (len(match), match)
    # partner in u-coords
    ups = []
    for i in range(q + 1):
        u = match[i]
        up = match[j_of[i]]
        ups.append((u, up))
    # test u' = -u + d mod (q+1)
    d = (ups[0][1] + ups[0][0]) % (q + 1)
    dok = all((up + u) % (q + 1) == d for (u, up) in ups)
    print(f"c-coords: u' = -u + {d} mod {q+1}: {dok}")
    # also record t = u - i relation
    tvals = set((match[i] - i) % (2 * (q + 1)) for i in range(q + 1))
    print(f"u - i mod 2(q+1): {tvals}")
    # (C) constructive block check
    orb_blocks = []
    for i in range(q + 1):
        if j_of[i] > i:
            orb_blocks.append(frozenset([lab2orb[i], lab2orb[i + q + 1],
                                          lab2orb[j_of[i]], lab2orb[j_of[i] + q + 1]]))
    assert len(orb_blocks) == (q + 1) // 2
    # every union of k blocks is a 2k-ovoid
    from itertools import combinations
    for k in range(0, (q + 1) // 2 + 1):
        for blocks in combinations(orb_blocks, k):
            S = set()
            for b in blocks:
                S |= b
            m = 2 * k
            for j in range(n_po):
                s = sum(nmat[i][j] for i in S)
                assert s == m, (k, blocks, j, s, m)
    print(f"constructive: all unions of quadric-pair blocks are m-ovoids OK (k=0..{(q+1)//2})")
    # MITM census re-check
    pt_counts, ln_counts = census_mitm(q, nmat)
    pred_pt = {m: (comb((q + 1) // 2, m // 2) if m % 2 == 0 else 0) for m in range(q + 2)}
    assert pt_counts == pred_pt, pt_counts
    pred_ln = {m: (1 if m in (0, 1, q, q + 1) else (2 * (q - 1) if m == (q + 1) // 2 else 0))
               for m in range(q + 2)}
    assert ln_counts == pred_ln, ln_counts
    print("census MITM == closed forms OK (both sides)")
    # (D) line-side m=(q+1)/2 structure: pairing of line orbits?
    mh = (q + 1) // 2
    # find line-orbit involution candidates: pair {j,j'} with cmat columns...
    # look at whether solutions come in complement pairs and their count
    print(f"line-side m={mh} count = {ln_counts[mh]} = 2(q-1) OK")
    return j_of, match, d


if __name__ == '__main__':
    for q in [int(x) for x in sys.argv[1:]] or [11]:
        run(q)
