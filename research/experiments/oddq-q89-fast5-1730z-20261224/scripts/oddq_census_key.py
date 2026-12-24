"""oddq_census_key: structure() with key2li line recovery (q89 fastlane).

Byte-faithful copy of oddq_census_lowmem.structure (0830z/1550z
fastlane) with the SINGLE substitution of the tlo() line-recovery
path: instead of intersecting the point->lines transpose
(G['point_lines'], removed in build_geometry_fast5), the unique line
through the two image points is recovered as

    key2li[line_key(coords(point_list[i0]), coords(point_list[i1]))]

(build_geometry_fast5 key fact: RREF key of the spanning 2-dim
subspace determines the line; verified exhaustively by
verify_fast5.py V1b: for EVERY line li, key2li[line_key of its first
two points] == li).

Everything else (B1-B4 checks, spread/twin/asym classification,
tangent bijection) is unchanged. Output equality against
oddq_census_lowmem.structure is verified by verify_fast5.py V1c at
q = 7, 11, 13 (deep-equal structure() returns).
"""
import sys
from collections import defaultdict

sys.path.insert(0, 'scripts')


def structure(q, G, orb_label, nmat, Klog, do_B5=True, verbose=True):
    """Theorem-B checks (B1-B4 always, B5 optionally) + twin/asym data."""
    M = G['M']; F = M['F']
    tau = M['tau']; g2 = M['g2']
    n_po = 2 * (q + 1)
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    orb2lab = {o: l for o, l in enumerate(orb_label)}
    point_list = G['point_list']; line_list = G['line_list']
    line_orbit = G['line_orbit']
    tau_K = F._pow(g2, (q + 1) // 2)
    fsub = M['fsub']
    assert fsub(0, F.frob(tau_K)) == tau_K  # tau_K^q = -tau_K
    tau2 = F.mul(tau, tau)
    d = Klog[tau2] % (q + 1)
    t = (q + 1) // 2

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

    # spread classification + parity
    spread = []
    spar = {}
    for j in range(n_po):
        labs = [orb2lab[i] for i in range(n_po) if nmat[i][j]]
        is_sp = (len(labs) == q + 1 and len({l % 2 for l in labs}) == 1
                 and all(nmat[i][j] == 1 for i in range(n_po) if nmat[i][j]))
        spread.append(is_sp)
        if is_sp:
            spar[j] = labs[0] % 2
    assert sum(spread) == 2, sum(spread)
    # (CC1) spread column = indicator of one parity
    for j in range(n_po):
        if spread[j]:
            want = {o for o in range(n_po) if orb2lab[o] % 2 == spar[j]}
            got = {o for o in range(n_po) if nmat[o][j] == 1}
            assert got == want, (q, j)

    # tau_K line-orbit action (geometric)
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
    # fast5: key-based line recovery (no point->lines transpose)
    key2li = G['key2li']
    line_key = G['line_key']
    def tlo(j):
        li = next(l for l in range(len(line_list)) if line_orbit[l] == j)
        i0 = pio(F.mul(tau_K, point_list[line_list[li][0]]))
        i1 = pio(F.mul(tau_K, point_list[line_list[li][1]]))
        c = key2li[line_key(
            [(point_list[i0] // q ** i) % q for i in range(4)],
            [(point_list[i1] // q ** i) % q for i in range(4)])]
        return line_orbit[c]
    line_img = {j: tlo(j) for j in range(n_po)}
    for j in range(n_po):  # (B1) involution, spread fixed, others free
        assert line_img[line_img[j]] == j
        if spread[j]:
            assert line_img[j] == j
        else:
            assert line_img[j] != j
    twin = {j: col(j) == swapcol(col(j)) for j in range(n_po)}
    for j in range(n_po):  # (B2)
        assert col(line_img[j]) == swapcol(col(j)), (q, j)
        assert profile(line_img[j]) == profile(j)
    for j in range(n_po):
        assert twin[j] == (sum(1 for v in profile(j) if v == 1) == 0)
        if not spread[j] and twin[j]:
            assert col(j) == col(line_img[j])  # (CC2)
    mpairs = sorted(tuple(sorted((j, line_img[j]))) for j in range(n_po)
                    if not spread[j] and j < line_img[j])
    twin_pairs = [p for p in mpairs if twin[p[0]]]
    asym_pairs = [p for p in mpairs if not twin[p[0]]]
    assert len(twin_pairs) == (q - 1) // 2 and len(asym_pairs) == (q + 1) // 2
    # (B3) 1-entries of profiles are {i, d-i}
    for j in range(n_po):
        ones = [i for i in range(q + 1) if profile(j)[i] == 1]
        assert len(ones) in (0, 2)
        if ones:
            assert ones[1] == (d - ones[0]) % (q + 1), (q, j, ones)
    # (B4) tangent-pair bijection
    tang_of = {}
    for j in range(n_po):
        if not spread[j] and not twin[j] and j < line_img[j]:
            ones = [i for i in range(q + 1) if profile(j)[i] == 1]
            tang_of[(j, line_img[j])] = frozenset(ones)
    seen = set()
    for k in tang_of.values():
        assert k not in seen
        seen.add(k)
    allpairs = {frozenset([i, (d - i) % (q + 1)]) for i in range(q + 1)}
    assert seen == allpairs, (q, seen ^ allpairs)
    # (B5) tangent line counts per quadric
    B5 = None
    if do_B5:
        trace_K = M['trace_K']
        quad_zs = {}
        for i in range(q + 1):
            u = (i + t) % (q + 1)
            c = F._pow(g2, u)
            zpts = set()
            for pi in range(len(point_list)):
                x = point_list[pi]
                Nx = F._pow(x, q * q + 1)
                w = F.mul(F.inv(c), Nx)
                if trace_K(w) == 0:
                    zpts.add(pi)
            assert len(zpts) == q * q + 1
            quad_zs[i] = zpts
        for i in range(q + 1):
            zpts = quad_zs[i]
            tang = [li for li in range(len(line_list))
                    if len(set(line_list[li]) & zpts) == 1]
            assert len(tang) == q * q + 1, (q, i, len(tang))
            cnt = defaultdict(int)
            for li in tang:
                p = (set(line_list[li]) & zpts).pop()
                cnt[p] += 1
            assert set(cnt) == zpts and all(v == 1 for v in cnt.values())
            orbs = {line_orbit[li] for li in tang}
            assert len(orbs) == 2, (q, i, orbs)
            for j in orbs:
                assert not spread[j] and not twin[j]
                rep = min(j, line_img[j])
                assert tang_of.get((rep, line_img[rep])) == frozenset([i, (d - i) % (q + 1)])
        B5 = True
    tinfo = {tp: frozenset(i for i in range(q + 1) if profile(tp[0])[i] == 2)
             for tp in twin_pairs}
    aproj = {ap: profile(ap[0]) for ap in asym_pairs}
    res = dict(q=q, d=d, spread=spread, spar=spar, line_img=line_img,
               twin=twin, twin_pairs=twin_pairs, asym_pairs=asym_pairs,
               tinfo=tinfo, aproj=aproj, tang_of=tang_of, B5=B5,
               tau_K=int(tau_K))
    if verbose:
        print(f"  structure: d={d}, twin_pairs={len(twin_pairs)}, "
              f"asym_pairs={len(asym_pairs)}, B1-B4 PASS"
              + (", B5 PASS" if B5 else ""), flush=True)
    return res
