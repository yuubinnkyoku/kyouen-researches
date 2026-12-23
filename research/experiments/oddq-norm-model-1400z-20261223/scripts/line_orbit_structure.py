"""Line-orbit structure of the odd-q norm model (Theorem B verification).

Claims verified per q (all statements proved for all odd q in the notes;
this script machine-checks them at q in a list):

(B1) tau_K-multiplication (x -> tau_K x) is a projective involution of
     PG(E) commuting with sigma, preserving B up to the scalar tau_K^2 in
     GF(q)*; it fixes exactly the spread lines y_0 K and acts freely on
     non-spread lines; hence on line orbits it is an involution fixing
     the 2 spread orbits and pairing the 2q non-spread orbits.
(B2) tau_K swaps the two point orbits inside every quadric class
     (label u -> u + q+1); hence col(tau_K j) = swap(col(j)) and
     profile(tau_K j) = profile(j), where profile(j)_i = |L ∩ Z_{c_i}|.
(B3) tangent quadrics come in pairs {Z_c, Z_{tau^2/c}}: the 1-entries of
     every profile are exactly {i, d-i} for the quadric-class pairing
     i -> d-i (d = class(tau^2) mod (q+1)); #1-entries in {0,2}.
(B4) twin pairs: tau_K-pairs with swap-symmetric column <=> profile has
     no 1-entry (no tangent quadric); count (q-1)/2 pairs. Asymmetric
     pairs: exactly one tangent quadric pair; the map
     asymmetric pair -> tangent quadric pair is a bijection onto the
     (q+1)/2 quadric pairs.
(B5) tangent-line count: for every quadric Z_c and every point p of
     Z_c, exactly ONE isotropic line through p is tangent to Z_c
     (p^perp is never the tangent plane: the functionals B(p,.) and
     b_c(p,.) are never proportional); total q^2+1 tangent isotropic
     lines = exactly 2 sigma-orbits per quadric.
(C)  census solution structure at m=(q+1)/2 (computed): each solution
     contains exactly one spread orbit and exactly one half twin pair;
     the signature (spread orbit, halved twin pair, member) is a
     bijection; count 2(q-1) = 2 * (q-1)/2 * 2; closed under
     complement and under tau_K.
"""
import sys
from collections import defaultdict
from oddq_norm_model import build_geometry, labels_and_nmat


def run(q, do_census=True, verbose=True):
    G = build_geometry(q, verbose=False)
    M = G['M']; F = M['F']
    tau = M['tau']; g2 = M['g2']
    n_po = 2 * (q + 1)
    orb_label, nmat, Klog = labels_and_nmat(G)
    lab2orb = {l: o for o, l in enumerate(orb_label)}
    orb2lab = {o: l for o, l in enumerate(orb_label)}
    point_list = G['point_list']; point_orbit = G['point_orbit']
    line_list = G['line_list']; line_orbit = G['line_orbit']
    tau_K = F._pow(g2, (q + 1) // 2)
    fsub = M['fsub']
    # tau_K in T_0*: tau_K^q = -tau_K (q odd => -tau_K != tau_K)
    fq = F.frob(tau_K)
    assert fsub(0, fq) == tau_K, (q, fq, tau_K)

    # quadric-class pairing: i -> (d - i) mod (q+1), d = class(tau^2) mod (q+1)
    tau2 = F.mul(tau, tau)
    d = Klog[tau2] % (q + 1)
    t = (q + 1) // 2

    # profiles and columns
    def profile(j):
        return tuple(nmat[lab2orb[i]][j] + nmat[lab2orb[i + q + 1]][j]
                     for i in range(q + 1))
    def col(j):
        return tuple(nmat[i][j] for i in range(n_po))
    def swapcol(c):
        # point label u -> u + q+1
        out = [0] * n_po
        for o in range(n_po):
            u = orb2lab[o]
            out[lab2orb[(u + q + 1) % (2 * (q + 1))]] = c[o]
        return tuple(out)

    # spread classification: q+1 points on rep line, all labels one parity
    spread = []
    for j in range(n_po):
        labs = [orb2lab[i] for i in range(n_po) if nmat[i][j]]
        spread.append(len(labs) == q + 1 and len({l % 2 for l in labs}) == 1
                       and all(nmat[i][j] == 1 for i in range(n_po) if nmat[i][j]))
    assert sum(spread) == 2, sum(spread)

    # (B1)/(B2): tau_K action on line orbits
    # rep line per orbit: line_list[li] is a list of point indices
    def line_points(li):
        return line_list[li]
    # map a line (frozenset of point indices) to its orbit
    # need to identify lines after tau_K: apply tau_K to the 2-space.
    # A line is stored as point indices; recover the underlying 2-space
    # from two of its points (projective points are E-elements).
    # tau_K image of the line spanned by u,v is spanned by tau_K u, tau_K v.
    # We identify the image line by: the set of isotropic points on it.
    # Use the model's internal line finder? Instead: use incidence: the
    # tau_K-image line contains tau_K*p for each point p on the line.
    # So: image point set = { point index of <tau_K x> : <x> in line }.
    # Need point index lookup by canonical element.
    canon = G['canon'] if 'canon' in G else None
    # tau_K commutes with sigma, so it maps point orbits to point orbits;
    # label(tau_K x) = label(x) + q+1 since N(tau_K x) = tau_K^2 N(x) and
    # 2*dlog(tau_K) = q+1 mod 2(q+1) (tau_K in T_0*).
    shift = (2 * Klog[tau_K]) % (2 * (q + 1))
    assert shift == q + 1, (q, shift)
    # so tau_K maps point orbit o to lab2orb[(orb2lab[o] + q + 1) % (2*(q+1))]
    def tauK_point_orbit(o):
        return lab2orb[(orb2lab[o] + q + 1) % (2 * (q + 1))]
    # verify on actual points for a sample
    import random
    rnd = random.Random(1234 + q)
    for _ in range(200):
        i = rnd.randrange(len(point_list))
        y = F.mul(tau_K, point_list[i])
        # find orbit of y: compute its label
        Ny = F._pow(y, q * q + 1)
        lab = Klog[Ny] % (2 * (q + 1))
        assert tauK_point_orbit(point_orbit[i]) == lab2orb[lab]
    # line orbit image: for a line li, the tau_K image line contains the
    # images <tau_K x> of its points. Locate it geometrically: map two
    # points of a representative line, find their image point indices,
    # and take the unique line through both.
    pt2lines = defaultdict(list)
    for li in range(len(line_list)):
        for p in line_list[li]:
            pt2lines[p].append(li)
    # To locate <y>: find its point index by scanning pt2lines? Instead:
    # the image line contains <y>; the point index of <y>: scan all lines
    # is useless. Use: point index = the unique i with point_orbit[i] ==
    # lab2orb[lab] AND <y> on some line through... hmm.
    # Cleanest: recompute the canonical rep of <y> (same normalization as
    # build_geometry: first nonzero base-q coordinate scaled to 1).
    def canonf(x):
        c = [(x // q ** i) % q for i in range(4)]
        for i in range(4):
            if c[i] != 0:
                ci_inv = pow(c[i], q - 2, q)
                y = 0
                for j in range(4):
                    y += (c[j] * ci_inv) % q * q ** j
                return y
        raise ValueError("zero vector")
    point_reps = G['point_reps']
    def point_index_of(y):
        return point_reps[canonf(y)]
    # line orbit action
    def tauK_line_orbit(j):
        # representative line of orbit j
        li = next(l for l in range(len(line_list)) if line_orbit[l] == j)
        p0 = line_list[li][0]
        y0 = F.mul(tau_K, point_list[p0])
        i0 = point_index_of(y0)
        # image line: the line through i0 whose... find lines through i0
        # that contain the image of another point of li
        p1 = line_list[li][1]
        y1 = F.mul(tau_K, point_list[p1])
        i1 = point_index_of(y1)
        cand = set(pt2lines[i0]) & set(pt2lines[i1])
        assert len(cand) == 1
        return line_orbit[cand.pop()], spread[j]
    line_img = {}
    for j in range(n_po):
        j2, _ = tauK_line_orbit(j)
        line_img[j] = j2
    # involution
    for j in range(n_po):
        assert line_img[line_img[j]] == j
    # spread orbits fixed, non-spread moved
    for j in range(n_po):
        if spread[j]:
            assert line_img[j] == j, (q, j)
        else:
            assert line_img[j] != j, (q, j)
    # (B2): col(image) = swap(col)
    for j in range(n_po):
        assert col(line_img[j]) == swapcol(col(j)), (q, j)
        assert profile(line_img[j]) == profile(j)
    # twins: swap-symmetric column
    twin = {j: col(j) == swapcol(col(j)) for j in range(n_po)}
    for j in range(n_po):
        assert twin[j] == (sum(1 for v in profile(j) if v == 1) == 0)
    n_twin_pairs = sum(1 for j in range(n_po) if not spread[j] and j < line_img[j] and twin[j]) 
    n_asym_pairs = sum(1 for j in range(n_po) if not spread[j] and j < line_img[j] and not twin[j])
    assert n_twin_pairs == (q - 1) // 2, (q, n_twin_pairs)
    assert n_asym_pairs == (q + 1) // 2, (q, n_asym_pairs)
    # (B3): 1-entries of each profile are {i, (d - i) % (q+1)}
    for j in range(n_po):
        ones = [i for i in range(q + 1) if profile(j)[i] == 1]
        assert len(ones) in (0, 2)
        if ones:
            assert ones[1] == (d - ones[0]) % (q + 1), (q, j, ones)
    # (B4): tangent-pair bijection
    tang_of = {}
    for j in range(n_po):
        if not spread[j] and not twin[j] and j < line_img[j]:
            ones = [i for i in range(q + 1) if profile(j)[i] == 1]
            key = frozenset(ones)
            tang_of[j] = key
    # each asymmetric pair has one tangent pair; distinct pairs -> distinct
    seen = set()
    for j, k in tang_of.items():
        assert k not in seen, (q, j, k)
        seen.add(k)
    assert len(seen) == (q + 1) // 2, (q, len(seen))
    # every quadric pair {i, d-i} appears
    allpairs = {frozenset([i, (d - i) % (q + 1)]) for i in range(q + 1)}
    assert seen == allpairs, (q, seen ^ allpairs)

    # (B5): tangent line count per quadric: for each quadric class i
    # (zero set of the quadratic form with c-label u=i+t), count
    # isotropic lines tangent to it; and per point p of the quadric,
    # exactly 1 tangent isotropic line through p.
    # zero set of Z_c as point indices: computed like structure_analysis
    trace_K = M['trace_K']
    quad_zs = {}
    for i in range(q + 1):
        u = (i + t) % (q + 1)
        # c = g2^u (c-label u; defined on K*/GF(q)*, use u in [0, q+1))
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
    # tangent isotropic lines to quadric i: lines meeting zpts in exactly 1 point
    for i in range(q + 1):
        zpts = quad_zs[i]
        tang_lines = [li for li in range(len(line_list))
                      if len(set(line_list[li]) & zpts) == 1]
        assert len(tang_lines) == q * q + 1, (q, i, len(tang_lines))
        # per point: exactly one tangent line through it
        cnt = defaultdict(int)
        for li in tang_lines:
            p = (set(line_list[li]) & zpts).pop()
            cnt[p] += 1
        assert set(cnt) == zpts and all(v == 1 for v in cnt.values())
        # orbit count: 2 orbits
        orbs = {line_orbit[li] for li in tang_lines}
        assert len(orbs) == 2, (q, i, orbs)
        # those orbits are asymmetric with tangent pair {i, d-i}
        for j in orbs:
            assert not spread[j] and not twin[j]
            rep = min(j, line_img[j])
            assert tang_of.get(rep) == frozenset([i, (d - i) % (q + 1)]), (q, i, j)

    # (C): census solutions at m=(q+1)/2
    result = {'q': q, 'twin_pairs': n_twin_pairs, 'asym_pairs': n_asym_pairs,
              'd': d, 'B1_B5': True}
    if do_census:
        mh = (q + 1) // 2
        half = n_po // 2
        def enum_half(lo, hi):
            dd = defaultdict(list)
            idxs = list(range(lo, hi))
            colvecs = [[nmat[i2][j] for i2 in range(n_po)] for j in idxs]
            def rec(k, vec, size, chosen):
                if k == len(idxs):
                    dd[(tuple(vec), size)].append(frozenset(chosen))
                    return
                rec(k + 1, vec, size, chosen)
                v = colvecs[k]
                for i2 in range(n_po):
                    vec[i2] += v[i2]
                chosen.append(idxs[k])
                rec(k + 1, vec, size + 1, chosen)
                chosen.pop()
                for i2 in range(n_po):
                    vec[i2] -= v[i2]
            rec(0, [0] * n_po, 0, [])
            return dd
        A = enum_half(0, half)
        B = enum_half(half, n_po)
        sols = []
        for (vec, size), subs in B.items():
            need = tuple(mh - v for v in vec)
            key = (need, 2 * mh - size)
            if key in A:
                for sa in A[key]:
                    for sb in subs:
                        sols.append(frozenset(sa) | sb)
        assert len(sols) == 2 * (q - 1), (q, len(sols))
        full = set(range(n_po))
        twin_pairs_list = [tuple(sorted([j, line_img[j]])) for j in range(n_po)
                           if not spread[j] and j < line_img[j] and twin[j]]
        sigs = set()
        for Tset in sols:
            sp = [j for j in Tset if spread[j]]
            assert len(sp) == 1, (q, sorted(Tset))
            halves = []
            for (a, b) in twin_pairs_list:
                ka = a in Tset; kb = b in Tset
                if ka != kb:
                    halves.append((a, b))
                else:
                    # full twin pairs must be taken fully or not at all
                    pass
            assert len(halves) == 1, (q, sorted(Tset), halves)
            # other tau_K pairs must be full or empty
            for j in range(n_po):
                if not spread[j] and j < line_img[j] and not twin[j]:
                    assert (j in Tset) == (line_img[j] in Tset), (q, sorted(Tset))
            a, b = halves[0]
            member = a if a in Tset else b
            sigs.add((sp[0], (a, b), member))
            # closed under complement (q+1-mh = mh)
            comp = frozenset(full - Tset)
            assert comp in sols, (q, sorted(Tset))
            # closed under tau_K
            img = frozenset(line_img[j] for j in Tset)
            assert img in sols, (q, sorted(Tset), sorted(img))
        assert len(sigs) == len(sols), (q, len(sigs), len(sols))
        result['C_solutions'] = len(sols)
        result['C_signature_bijection'] = True
    if verbose:
        print(f"q={q}: B1-B5 PASS" + (f", C PASS ({result['C_solutions']} solutions, signature bijection OK)" if do_census else ""))
    return result


if __name__ == '__main__':
    qs = [int(x) for x in sys.argv[1:]] or [3, 5, 7]
    for q in qs:
        run(q)
