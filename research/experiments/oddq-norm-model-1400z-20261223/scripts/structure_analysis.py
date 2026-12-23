"""Structure analysis of the odd-q norm model:
(1) quadric classes: orbits pair by labels {i, i+q+1}; each class should be
    an elliptic quadric (zero set of Tr_{K/GF(q)}(c^{-1} N_{E/K}(x))).
(2) quadric pairing: fixed-point-free involution j on Z_{q+1} with
    Q_i u Q_{j(i)} a 2-ovoid; find j and its pattern.
(3) point-side solutions are unions of complete quadric pairs (V-family).
(4) line-side m=(q+1)/2 solutions: orbit composition.
"""
import sys
from itertools import combinations
from oddq_norm_model import build_geometry, labels_and_nmat, census_mitm, verify_cmat
from math import comb


def analyze(q):
    print(f"===== q={q} =====")
    G = build_geometry(q, verbose=False)
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    n_po = 2 * (q + 1)
    # map label -> orbit index
    lab2orb = {lab: o for o, lab in enumerate(orb_label)}
    # quadric classes: i in Z_{q+1}, class = {label i, label i+q+1}
    # incidence of quadric class i on line orbit j:
    def qinc(i, j):
        return nmat[lab2orb[i]][j] + nmat[lab2orb[i + q + 1]][j]
    # (1) check quadric is elliptic: all line incidences in {0,1,2}
    for i in range(q + 1):
        vals = set(qinc(i, j) for j in range(n_po))
        assert vals <= {0, 1, 2}, (i, vals)
    print("quadric classes: all line incidences in {0,1,2} OK")
    # total incidence check: sum over all classes of |Q_i| = (q+1)(q^2+1)
    # each class has 2 orbits of size (q^2+1)/2 -> q^2+1 points OK (automatic)
    # (1b) verify quadric = zero set of a quadratic form: check via c search
    F = G['M']['F']; M = G['M']
    g2 = M['g2']
    # compute zero sets for c = g2^u, u in range(2(q+1)) -> projective zero sets
    # as sets of point orbits? finer: as sets of points.
    point_list = G['point_list']; point_orbit = G['point_orbit']
    P = G['P']
    # quadric class point sets (as orbit pairs)
    cls_orbits = {i: (lab2orb[i], lab2orb[i + q + 1]) for i in range(q + 1)}
    # zero sets: for each c-label u, compute set of points with Tr(c^{-1}N(x))=0
    # c = g2^u; c^{-1} = g2^{-u}
    def trace_K(x):
        return M['trace_K'](x)
    # find u for each class
    match = {}
    for u in range(2 * (q + 1)):
        cinv = F._pow(g2, (-(u)) % (q * q - 1))  # g2^{-u}
        zpts = set()
        for pi in range(P):
            x = point_list[pi]
            Nx = F._pow(x, q * q + 1)
            w = F.mul(cinv, Nx)
            if trace_K(w) == 0:
                zpts.add(pi)
        if len(zpts) != q * q + 1:
            print(f"  u={u}: zero set size {len(zpts)} != q^2+1, skip")
            continue
        # which class?
        orbset = set(point_orbit[p] for p in zpts)
        if len(orbset) == 2:
            labs = sorted(orb_label[o] for o in orbset)
            if labs[1] - labs[0] == q + 1:
                i = labs[0] % (q + 1)
                if i not in match:
                    match[i] = u
    print(f"quadric classes matched to quadratic forms: {len(match)}/{q+1}")
    assert len(match) == q + 1, match
    # (2) quadric pairing into 2-ovoids
    # find fixed-point-free involution j on Z_{q+1} with qinc(i,.)+qinc(j,.) == 2
    pair_of = {}
    for i in range(q + 1):
        cands = []
        for j2 in range(q + 1):
            if j2 == i:
                continue
            ok = all(qinc(i, jj) + qinc(j2, jj) == 2 for jj in range(n_po))
            if ok:
                cands.append(j2)
        pair_of[i] = cands
    # check it's a perfect matching
    for i in range(q + 1):
        assert len(pair_of[i]) == 1, (i, pair_of[i])
    j_of = {i: pair_of[i][0] for i in range(q + 1)}
    assert all(j_of[j_of[i]] == i for i in range(q + 1))
    assert all(j_of[i] != i for i in range(q + 1))
    blocks = sorted(tuple(sorted((i, j_of[i]))) for i in range(q + 1))
    nblk = len(set(blocks))
    assert nblk == (q + 1) // 2, (nblk, (q + 1) // 2)
    print(f"quadric pairing (2-ovoid blocks): {sorted(set(blocks))}")
    # describe pairing in terms of labels: is j_of[i] expressible?
    print("j_of:", [j_of[i] for i in range(q + 1)])
    # (3) point-side solutions are unions of complete blocks
    # recompute census with block structure check for a few m
    # enumerate solutions for m=2 (blocks) and m=4 (pairs of blocks)
    # condition: subset S of orbits, |S|=2m, sum_i nmat[i][j] = m for all j
    # do it via orbit-level enumeration for small q only
    if q <= 13:
        sols = {}
        for m in range(0, q + 2):
            found = []
            for S in combinations(range(n_po), 2 * m):
                ok = True
                for j in range(n_po):
                    s = 0
                    for i in S:
                        s += nmat[i][j]
                    if s != m:
                        ok = False; break
                if ok:
                    found.append(S)
            sols[m] = found
        # check each solution is a union of complete quadric pairs
        # block at orbit level: orbits (lab2orb[i], lab2orb[j_of[i]])
        orb_blocks = []
        for i in range(q + 1):
            if j_of[i] > i:
                orb_blocks.append(frozenset([lab2orb[i], lab2orb[i + q + 1],
                                              lab2orb[j_of[i]], lab2orb[j_of[i] + q + 1]]))
        assert len(orb_blocks) == (q + 1) // 2
        for m, fs in sols.items():
            for S in fs:
                Sf = frozenset(S)
                # union of complete blocks?
                covered = set()
                used = 0
                for b in orb_blocks:
                    if b & Sf:
                        if b <= Sf:
                            covered |= b
                            used += 1
                        else:
                            covered = None; break
                if covered is None or covered != Sf:
                    print(f"  m={m}: solution NOT a union of blocks: {S}")
                    return None
        print("point-side: all solutions are unions of complete quadric-pair blocks OK")
        # counts
        counts = {m: len(sols[m]) for m in sols}
        print("point-side exact counts:", counts)
        pred = {m: (comb((q + 1) // 2, m // 2) if m % 2 == 0 else 0) for m in range(q + 2)}
        assert counts == pred, (counts, pred)
        print("counts == C((q+1)/2, m/2) OK")
        # (4) line-side m=(q+1)/2 solutions: composition
        mh = (q + 1) // 2
        line_sols = []
        for T in combinations(range(n_po), 2 * mh):
            ok = True
            for i in range(n_po):
                s = 0
                for j in T:
                    s += nmat[i][j]
                if s != mh:
                    ok = False; break
            if ok:
                line_sols.append(T)
        print(f"line-side m={mh}: {len(line_sols)} solutions (pred {2*(q-1)})")
        assert len(line_sols) == 2 * (q - 1)
        # composition analysis: complement symmetry T -> complement
        comp = {T: tuple(sorted(set(range(n_po)) - set(T))) for T in line_sols}
        # is complement also a solution? m-cover complement is (q+1-m)-cover = m-cover here (m=(q+1)/2)
        for T in line_sols:
            assert comp[T] in line_sols
        # structure: for each solution, look at orbit labels? line orbits have no labels;
        # look at whether T is a union of "line blocks" under some pairing
        # report a few
        print("  sample solutions (orbit ids):", line_sols[:6])
    return j_of


if __name__ == '__main__':
    for q in [int(x) for x in sys.argv[1:]] or [3, 5, 7]:
        analyze(q)
