"""Class-collapse of the line-side census at m=(q+1)/2 (addendum to K3052).

New proved statements (all odd q; proofs in notes/class-collapse.md):

(CC1) Spread columns are parity indicators: a spread line wK has q+1
     points with labels u_0 + 2 dlog(k) (k over K*/GF(q)*), i.e. one
     point in each point orbit of one label parity; so the spread
     column has entry 1 in every point orbit of one parity.
(CC2) Twin members have identical columns: col(Mj) = swap(col(j))
     (Cor 6.5) and col(j) = swap(col(j)) for twins, so col(Mj) = col(j).
     Hence the member choice of a halved twin pair is free.
(CC3) Class-collapse: for an M-structured line-side m-cover T at
     m=(q+1)/2 (one spread orbit, one halved twin member, other M-pairs
     full), the two per-orbit census equations of each quadric class i
     are identical, and both equal the class equation
       m = [par(i) = par(spread)] + h_i + 2 F_i + sum_{a in FA} profile_a(i)
     where h_i = [i in 2-support of the halved twin], F = full twins,
     FA = full asymmetric pairs. In particular the forced rest (F, FA)
     is constrained by a system depending only on (spread parity,
     halved twin), and |F| + |FA| = m - 1 (orbit-count budget).

Machine checks per q (this script):
- CC1, CC2, CC0 (per-piece equal contributions to the two orbits of
  each class) on all line orbits;
- for every census solution at m=(q+1)/2 (complete enumeration):
  the decomposition exists (1 spread + 1 halved twin + full rest) and
  satisfies the class equations; budget identity;
- uniqueness of the forced rest: solutions with the same
  (spread parity, halved twin) have the same (F, FA); the map is
  tabulated.
"""
import sys
from collections import defaultdict
sys.path.insert(0, 'scripts')
from oddq_norm_model import build_geometry, labels_and_nmat


def run(q, verbose=True, table=False):
    G = build_geometry(q, verbose=False)
    M = G['M']; F = M['F']
    tau = M['tau']; g2 = M['g2']
    n_po = 2 * (q + 1)
    orb_label, nmat, Klog = labels_and_nmat(G)
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    orb2lab = {o: l for o, l in enumerate(orb_label)}
    point_list = G['point_list']
    line_list = G['line_list']; line_orbit = G['line_orbit']
    tau_K = F._pow(g2, (q + 1) // 2)
    m = (q + 1) // 2

    def profile(j):
        return tuple(nmat[lab2orb[i]][j] + nmat[lab2orb[i + q + 1]][j]
                     for i in range(q + 1))
    def col(j):
        return tuple(nmat[i][j] for i in range(n_po))
    def swapcol(c):
        out = [0] * n_po
        for o in range(n_po):
            u = orb2lab[o]
            out[lab2orb[(u + q + 1) % (2 * (q + 1))]] = c[o]
        return tuple(out)

    # spread detection + parity
    spread = []
    spar = {}
    for j in range(n_po):
        labs = [orb2lab[i] for i in range(n_po) if nmat[i][j]]
        is_sp = len(labs) == q + 1 and len({l % 2 for l in labs}) == 1
        spread.append(is_sp)
        if is_sp:
            spar[j] = labs[0] % 2
    assert sum(spread) == 2

    # (CC1) spread column = indicator of one label parity, entries 1
    for j in range(n_po):
        if spread[j]:
            want = {o for o in range(n_po) if orb2lab[o] % 2 == spar[j]}
            got = {o for o in range(n_po) if nmat[o][j] == 1}
            assert got == want and all(nmat[o][j] in (0, 1) for o in range(n_po)), (q, j)

    # tau_K line-orbit action (geometric identification)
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
    point_reps = G['point_reps']
    def pio(y):
        return point_reps[canonf(y)]
    pt2lines = defaultdict(list)
    for li in range(len(line_list)):
        for p in line_list[li]:
            pt2lines[p].append(li)
    def tlo(j):
        li = next(l for l in range(len(line_list)) if line_orbit[l] == j)
        i0 = pio(F.mul(tau_K, point_list[line_list[li][0]]))
        i1 = pio(F.mul(tau_K, point_list[line_list[li][1]]))
        c = set(pt2lines[i0]) & set(pt2lines[i1])
        assert len(c) == 1
        return line_orbit[c.pop()]
    line_img = {j: tlo(j) for j in range(n_po)}
    twin = {j: col(j) == swapcol(col(j)) for j in range(n_po)}

    # (CC2) twin members have identical columns
    for j in range(n_po):
        if not spread[j] and twin[j]:
            assert col(j) == col(line_img[j]), (q, j)

    # (CC0) equal contributions to the two orbits of each class
    for j in range(n_po):
        if spread[j]:
            continue
        jj = line_img[j]
        for i in range(q + 1):
            u = lab2orb[i]; up = lab2orb[i + q + 1]
            assert nmat[u][j] + nmat[u][jj] == nmat[up][j] + nmat[up][jj] == profile(j)[i], (q, j, i)
        if twin[j]:
            for i in range(q + 1):
                u = lab2orb[i]; up = lab2orb[i + q + 1]
                assert nmat[u][j] == nmat[up][j] == profile(j)[i] // 2, (q, j, i)

    mpairs = sorted(tuple(sorted((j, line_img[j]))) for j in range(n_po)
                    if not spread[j] and j < line_img[j])
    twin_pairs = [p for p in mpairs if twin[p[0]]]
    asym_pairs = [p for p in mpairs if not twin[p[0]]]
    assert len(twin_pairs) == (q - 1) // 2 and len(asym_pairs) == (q + 1) // 2
    tinfo = {tp: frozenset(i for i in range(q + 1) if profile(tp[0])[i] == 2) for tp in twin_pairs}
    aproj = {ap: profile(ap[0]) for ap in asym_pairs}

    # census at m=(q+1)/2
    half = n_po // 2
    def enum_half(lo, hi):
        dd = defaultdict(list)
        idxs = list(range(lo, hi))
        cv = [[nmat[i2][j] for i2 in range(n_po)] for j in idxs]
        def rec(k, vec, size, ch):
            if k == len(idxs):
                dd[(tuple(vec), size)].append(frozenset(ch))
                return
            rec(k + 1, vec, size, ch)
            v = cv[k]
            for i2 in range(n_po):
                vec[i2] += v[i2]
            ch.append(idxs[k])
            rec(k + 1, vec, size + 1, ch)
            ch.pop()
            for i2 in range(n_po):
                vec[i2] -= v[i2]
        rec(0, [0] * n_po, 0, [])
        return dd
    A = enum_half(0, half)
    B = enum_half(half, n_po)
    sols = []
    for (vec, size), subs in B.items():
        need = tuple(m - v for v in vec)
        key = (need, 2 * m - size)
        if key in A:
            for sa in A[key]:
                for sb in subs:
                    sols.append(frozenset(sa) | sb)
    assert len(sols) == 2 * (q - 1), (q, len(sols))

    # decomposition + class equations + uniqueness of forced rest
    forced = {}
    n_sigs = set()
    for T in sols:
        sp = [j for j in T if spread[j]]
        assert len(sp) == 1
        s = sp[0]
        htw = [tp for tp in twin_pairs if (tp[0] in T) != (tp[1] in T)]
        assert len(htw) == 1
        t = htw[0]
        FT = frozenset(tp for tp in twin_pairs if tp[0] in T and tp[1] in T)
        FA = frozenset(ap for ap in asym_pairs if ap[0] in T and ap[1] in T)
        # every other M-pair full or absent (asym: proved; twin: part of C)
        # budget
        assert len(FT) + len(FA) == m - 1, (q, sorted(T), len(FT), len(FA))
        # class equations
        for i in range(q + 1):
            rhs = (1 if i % 2 == spar[s] else 0) + (1 if i in tinfo[t] else 0)
            rhs += 2 * sum(1 for tp in FT if i in tinfo[tp])
            rhs += sum(aproj[a][i] for a in FA)
            assert rhs == m, (q, sorted(T), i, rhs)
        n_sigs.add((spar[s], t))
        key = (spar[s], t)
        if key in forced:
            assert forced[key] == (FT, FA), (q, key, forced[key], (FT, FA))
        else:
            forced[key] = (FT, FA)
    assert len(n_sigs) == 2 * (q - 1) // 2, (q, len(n_sigs))
    if verbose:
        print(f"q={q}: CC0-CC3 PASS ({len(sols)} solutions, "
              f"{len(n_sigs)} (parity,twin) signatures, forced rest unique)")
    if table:
        for (p, t), (FT, FA) in sorted(forced.items(), key=lambda x: (x[0][0], sorted(x[0][1]))):
            fa = sorted((tuple(i for i in range(q + 1) if aproj[x][i] == 1),
                         tuple(i for i in range(q + 1) if aproj[x][i] == 2)) for x in FA)
            print(f"  par={p} halved={sorted(tinfo[t])} -> "
                  f"FT={sorted(sorted(tinfo[x]) for x in FT)} FA={fa}")
    return {'q': q, 'forced': {k: (v[0], v[1]) for k, v in forced.items()}}


if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [3, 5, 7]
    for q in qs:
        run(q)
    print("ALL PASS")
