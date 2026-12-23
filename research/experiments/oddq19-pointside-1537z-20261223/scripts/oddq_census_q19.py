"""q=19 extension of the odd-q norm-model census (K3051/K3052/K3053 line).

Extends the complete sigma-invariant census (both sides, all m) of the
odd-q norm model (oddq-norm-model-1400z, K3051; finite verification up to
q = 17) to q = 19 with an int-packed meet-in-the-middle, and re-verifies
the line-orbit structure (Theorem B checks B1-B5), Conjecture C at
m = (q+1)/2, and the class-collapse statements (CC0-CC3, forced-rest
uniqueness, (par(s), t) -> (F, FA) tables) at q = 19.

Model code (GF4, build, build_geometry, labels_and_nmat, verify_cmat) is
reused verbatim from scripts/oddq_norm_model.py of the 1400z kit; the only
change is a speed patch of GF4._pow via the log table (validated against
the original _pow_slow on a random sample at every q).

MITM packing: a constraint vector of n_po entries, each in [0, q+1]
(point side: column sums of nmat over chosen point orbits are bounded by
the q+1 points of a line; line side likewise), is packed as a Python int
with 8 bits per entry (carry-free addition). Size histograms are packed
as ints with 32 bits per size slot (counts < 2^32).
"""
import sys
import json
import time
import random
from collections import defaultdict

sys.path.insert(0, 'scripts')
from oddq_norm_model import (GF4, build, build_geometry, labels_and_nmat,
                             verify_cmat)

# ---------------------------------------------------------------- speed patch
_orig_pow_slow = GF4._pow_slow

def _patch_pow(self, a, e):
    if a == 0:
        return 0 if e else 1
    if 'log' not in self.__dict__ or 'alog' not in self.__dict__:
        return _orig_pow_slow(self, a, e)  # pre-table phase (generator search)
    n1 = self.n - 1
    return self.alog[(self.log[a] * e) % n1]

def apply_patch(F):
    """Validate the log-based _pow against _pow_slow, then patch the class."""
    rnd = random.Random(99991)
    for _ in range(50):
        a = rnd.randrange(1, F.n)
        e = rnd.randrange(0, 4 * F.n)
        assert _orig_pow_slow(F, a, e) == _patch_pow(F, a, e), (a, e)
    GF4._pow = _patch_pow

# ------------------------------------------------------------------- MITM

def pack(vec):
    v = 0
    for j, x in enumerate(vec):
        v |= x << (8 * j)
    return v

def census_counts(nmat, n_po, mmax, side):
    """Both-side census by MITM. side='point': choose point orbits
    (column i of nmat contributes nmat[i][j] to line-orbit constraint j);
    side='line': choose line orbits (column j contributes nmat[i][j] to
    point-orbit constraint i). Returns counts[m] for m in 0..mmax."""
    half = n_po // 2
    if side == 'point':
        colvecs = [pack([nmat[i][j] for j in range(n_po)]) for i in range(n_po)]
    else:
        colvecs = [pack([nmat[i][j] for i in range(n_po)]) for j in range(n_po)]

    def build_half(cols):
        d = {0: 1}
        for cv in cols:
            nd = dict(d)
            for vec, sc in d.items():
                nv = vec + cv
                nsc = sc << 32
                prev = nd.get(nv)
                nd[nv] = nsc if prev is None else prev + nsc
            d = nd
        return d

    t0 = time.time()
    A = build_half(colvecs[:half])
    B = build_half(colvecs[half:])
    MASK = 0
    for j in range(n_po):
        MASK |= 1 << (8 * j)
    nslot = half + 1
    counts = [0] * (mmax + 1)
    for vecB, scB in B.items():
        vb = vecB.to_bytes(n_po, 'little')
        mx = max(vb)
        if mx > mmax:
            continue
        bslots = scB.to_bytes(4 * nslot, 'little')
        for m in range(mx, mmax + 1):
            scA = A.get(m * MASK - vecB)
            if scA is None:
                continue
            aslots = scA.to_bytes(4 * nslot, 'little')
            for sa in range(nslot):
                ca = int.from_bytes(aslots[4 * sa:4 * sa + 4], 'little')
                if ca == 0:
                    continue
                sb = 2 * m - sa
                if 0 <= sb < nslot:
                    cb = int.from_bytes(bslots[4 * sb:4 * sb + 4], 'little')
                    counts[m] += ca * cb
    return counts, time.time() - t0

def solutions_at_m(nmat, n_po, m, side):
    """Enumerate all sigma-invariant solutions at fixed m (subsets of
    orbits) via MITM + pruned DFS reconstruction."""
    half = n_po // 2
    if side == 'point':
        colvecs = [pack([nmat[i][j] for j in range(n_po)]) for i in range(n_po)]
    else:
        colvecs = [pack([nmat[i][j] for i in range(n_po)]) for j in range(n_po)]
    MASK = 0
    for j in range(n_po):
        MASK |= 1 << (8 * j)
    BAD = 0
    for j in range(n_po):
        BAD |= 0xE0 << (8 * j)
    target = m * MASK

    # step 1: matching (vecA, vecB, sizeA, sizeB) tuples via counting dicts
    def build_half(cols):
        d = {0: 1}
        for cv in cols:
            nd = dict(d)
            for vec, sc in d.items():
                nv = vec + cv
                nsc = sc << 32
                prev = nd.get(nv)
                nd[nv] = nsc if prev is None else prev + nsc
            d = nd
        return d
    A = build_half(colvecs[:half])
    B = build_half(colvecs[half:])
    nslot = half + 1
    matched = []
    for vecB, scB in B.items():
        vb = vecB.to_bytes(n_po, 'little')
        if max(vb) > m:
            continue
        scA = A.get(target - vecB)
        if scA is None:
            continue
        bslots = scB.to_bytes(4 * nslot, 'little')
        aslots = scA.to_bytes(4 * nslot, 'little')
        for sa in range(nslot):
            ca = int.from_bytes(aslots[4 * sa:4 * sa + 4], 'little')
            if ca == 0:
                continue
            sb = 2 * m - sa
            if 0 <= sb < nslot:
                cb = int.from_bytes(bslots[4 * sb:4 * sb + 4], 'little')
                if cb:
                    matched.append((target - vecB, sa, ca, vecB, sb, cb))
    # step 2: reconstruct subsets per matched tuple (cross-checked against
    # the counting multiplicities ca, cb recorded during matching)
    sols = []
    def dfs(cols, idx, remaining, size_left, chosen, out):
        if idx == len(cols):
            if remaining == 0 and size_left == 0:
                out.append(frozenset(chosen))
            return
        # not chosen
        dfs(cols, idx + 1, remaining, size_left, chosen, out)
        # chosen
        r2 = remaining - cols[idx]
        if r2 & BAD == 0 and size_left > 0:
            chosen.append(idx)
            dfs(cols, idx + 1, r2, size_left - 1, chosen, out)
            chosen.pop()
    total = 0
    for vecA, sa, ca, vecB, sb, cb in matched:
        outA = []
        dfs(colvecs[:half], 0, vecA, sa, [], outA)
        assert len(outA) == ca, (len(outA), ca)
        outB = []
        dfs(colvecs[half:], 0, vecB, sb, [], outB)
        assert len(outB) == cb, (len(outB), cb)
        total += ca * cb
        for x in outA:
            for y in outB:
                sols.append(frozenset(list(x) + [h + half for h in y]))
    assert total == len(sols)
    return sols

# ------------------------------------------------------- structure (B1-B5, C)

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
              + (", B5 PASS" if B5 else ""))
    return res

# --------------------------------------------------- Conjecture C + collapse

def conjecture_c(q, G, st, nmat, sols, verbose=True):
    """Conjecture C checks + class collapse (CC3) + forced-rest tables."""
    n_po = 2 * (q + 1)
    m = (q + 1) // 2
    spread = st['spread']; spar = st['spar']; line_img = st['line_img']
    twin_pairs = st['twin_pairs']; asym_pairs = st['asym_pairs']
    tinfo = st['tinfo']; aproj = st['aproj']
    assert len(sols) == 2 * (q - 1), (q, len(sols))
    full = set(range(n_po))
    forced = {}
    n_sigs = set()
    for T in sols:
        sp = [j for j in T if spread[j]]
        assert len(sp) == 1, (q, sorted(T))
        s = sp[0]
        htw = [tp for tp in twin_pairs if (tp[0] in T) != (tp[1] in T)]
        assert len(htw) == 1, (q, sorted(T))
        t = htw[0]
        FT = frozenset(tp for tp in twin_pairs if tp[0] in T and tp[1] in T)
        FA = frozenset(ap for ap in asym_pairs if ap[0] in T and ap[1] in T)
        for j in range(n_po):  # asymmetric M-pairs full or empty (proved)
            if not spread[j] and j < line_img[j] and not st['twin'][j]:
                assert (j in T) == (line_img[j] in T), (q, sorted(T), j)
        assert len(FT) + len(FA) == m - 1, (q, sorted(T))
        for i in range(q + 1):  # class equations (CC3)
            rhs = (1 if i % 2 == spar[s] else 0) + (1 if i in tinfo[t] else 0)
            rhs += 2 * sum(1 for tp in FT if i in tinfo[tp])
            rhs += sum(aproj[a][i] for a in FA)
            assert rhs == m, (q, sorted(T), i, rhs)
        # complement + tau_K closure
        comp = frozenset(full - T)
        assert comp in sols, (q, sorted(T))
        img = frozenset(line_img[j] for j in T)
        assert img in sols, (q, sorted(T), sorted(img))
        key = (spar[s], t)
        n_sigs.add(key)
        if key in forced:
            assert forced[key] == (FT, FA), (q, key)
        else:
            forced[key] = (FT, FA)
    assert len(n_sigs) == q - 1, (q, len(n_sigs))
    if verbose:
        print(f"  Conjecture C PASS: {len(sols)} solutions, "
              f"{len(n_sigs)} signatures, forced rest unique")
    return forced

# ------------------------------------------------------------------- driver

def run(q, do_B5=True, want_solutions=True, verbose=True):
    out = {'q': q}
    t0 = time.time()
    F0 = GF4(q)  # patches validated inside apply_patch
    apply_patch(F0)
    G = build_geometry(q, verbose=False)
    out['geometry_s'] = round(time.time() - t0, 1)
    if verbose:
        print(f"q={q}: P={G['P']} L={G['L']} ({out['geometry_s']}s)")
    orb_label, nmat, Klog = labels_and_nmat(G)
    verify_cmat(G, nmat)
    if verbose:
        print("  labels OK (permutation of 0..2q+1), cmat == nmat verified")
    mmax = q + 1
    pt_counts, t_pt = census_counts(nmat, n_po := 2 * (q + 1), mmax, 'point')
    ln_counts, t_ln = census_counts(nmat, n_po, mmax, 'line')
    from math import comb
    pred_pt = [comb((q + 1) // 2, mm // 2) if mm % 2 == 0 else 0 for mm in range(mmax + 1)]
    pred_ln = [0] * (mmax + 1)
    for mm in range(mmax + 1):
        if mm in (0, 1, q, q + 1):
            pred_ln[mm] = 1
        elif mm == (q + 1) // 2:
            pred_ln[mm] = 2 * (q - 1)
    out['census_point'] = pt_counts
    out['census_line'] = ln_counts
    out['census_point_match'] = pt_counts == pred_pt
    out['census_line_match'] = ln_counts == pred_ln
    out['census_seconds'] = [round(t_pt, 1), round(t_ln, 1)]
    if verbose:
        print(f"  census ({t_pt:.0f}s+{t_ln:.0f}s): point "
              f"{'MATCH' if out['census_point_match'] else 'MISMATCH ' + str(pt_counts)}, "
              f"line {'MATCH' if out['census_line_match'] else 'MISMATCH ' + str(ln_counts)}")
    # structure
    t1 = time.time()
    st = structure(q, G, orb_label, nmat, Klog, do_B5=do_B5, verbose=verbose)
    out['structure_seconds'] = round(time.time() - t1, 1)
    out['d'] = st['d']
    out['n_twin_pairs'] = len(st['twin_pairs'])
    out['n_asym_pairs'] = len(st['asym_pairs'])
    # Conjecture C at m=(q+1)/2 (line side)
    if want_solutions:
        t2 = time.time()
        mh = (q + 1) // 2
        sols = solutions_at_m(nmat, n_po, mh, 'line')
        assert len(sols) == ln_counts[mh], (len(sols), ln_counts[mh])
        forced = conjecture_c(q, G, st, nmat, sols, verbose=verbose)
        out['C_seconds'] = round(time.time() - t2, 1)
        out['C_solutions'] = len(sols)
        # serializable forced-rest tables
        tabs = []
        for (p, t), (FT, FA) in sorted(forced.items(), key=lambda x: (x[0][0], sorted(x[0][1]))):
            tabs.append({
                'par': p,
                'halved_twin': sorted(st['tinfo'][t]),
                'FT': sorted(sorted(st['tinfo'][x]) for x in FT),
                'FA': sorted([
                    [sorted(i for i in range(q + 1) if st['aproj'][x][i] == 1),
                     sorted(i for i in range(q + 1) if st['aproj'][x][i] == 2)]
                    for x in FA
                ]),
            })
        out['forced_rest_table'] = tabs
        # twin/asym inventory for pattern analysis
        out['twin_supports'] = sorted(sorted(st['tinfo'][tp]) for tp in st['twin_pairs'])
        out['asym_profiles'] = sorted([
            [sorted(i for i in range(q + 1) if st['aproj'][ap][i] == 1),
             sorted(i for i in range(q + 1) if st['aproj'][ap][i] == 2)]
            for ap in st['asym_pairs']])
    return out, G, st, (orb_label, nmat, Klog)


if __name__ == '__main__':
    import os
    qs = [int(x) for x in sys.argv[1:]] or [19]
    results = []
    for q in qs:
        print(f"--- q={q} ---", flush=True)
        try:
            out, _, _, _ = run(q, do_B5=(q == max(qs)), verbose=True)
            out['status'] = 'PASS'
        except AssertionError as e:
            import traceback
            traceback.print_exc()
            out = {'q': q, 'status': 'ASSERTION FAILED: ' + str(e)[:300]}
        results.append(out)
        with open('outputs/census_q19.json', 'w') as f:
            json.dump(results, f, indent=1)
    ok = all(r.get('status') == 'PASS' and r.get('census_point_match')
             and r.get('census_line_match') for r in results)
    print("ALL PASS" if ok else "CHECK RESULTS")
