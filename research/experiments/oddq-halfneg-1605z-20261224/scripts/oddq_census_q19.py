"""q=19-extension helpers of the odd-q norm-model census kit (K3051 line).

Trimmed local copy from research/experiments/oddq19-pointside-1537z-20261223/
scripts/oddq_census_q19.py (session 1537z kit, main branch): keeps the
GF4._pow speed patch (validated against _pow_slow), the int-packed MITM
census_counts, and the Theorem-B structure() classifier. The remainder of
the original file (q=19 census driver, Conjecture C tables) is not needed
here and was dropped.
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
    return counts

# ------------------------------------------------------- Theorem-B structure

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
              + (", B5 PASS" if B5 else ""), flush=True)
    return res
