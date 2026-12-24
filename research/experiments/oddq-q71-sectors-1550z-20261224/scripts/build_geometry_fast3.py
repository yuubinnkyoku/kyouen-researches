"""build_geometry_fast3: RREF line dedup + CSR structures (1550z fastlane).

Semantically identical output to build_geometry_fast2 (verified by
verify_stack3.py V2 at q = 7, 11, 13: same point_list, same line_list
in the same order, same point_lines, same orbits/sig arrays), with two
optimizations for q = 71 (n = 25,412,081, P = L = 363,024):

  1. Line dedup by the RREF of the 2x4 generator matrix instead of the
     sorted point tuple. A candidate line (a, b) is the projectivization
     of the 2-dimensional GF(q)-subspace span(a, b): its point set is
     {canon(a + lam*b)} + {canon(b)}. Two candidates give the same line
     iff the subspaces coincide iff their RREFs over GF(q) are equal.
     The insertion order (order of first encounter in the unchanged
     candidate iteration) is identical, so line_list keeps the fast2
     order exactly. This removes the P*(q+1)^2 canon+lookup hot loop
     (~1.9G point computations at q = 71), leaving P*(q+1) RREFs
     (~26M) plus (q+1) point computations per UNIQUE line only.
  2. line_list and point_lines are stored as CSR (flat array('i') +
     offsets) behind a lightweight wrapper whose __getitem__ materializes
     a list slice on demand. At q = 71 this is 105 MB each instead of
     ~229 MB each as lists-of-lists.
"""
import sys
from array import array
from collections import Counter

sys.path.insert(0, 'scripts')
from oddq_norm_model import build


class CSR:
    """Read-only CSR structure: __getitem__ materializes a list slice."""
    __slots__ = ('flat', 'off')

    def __init__(self, flat, off):
        self.flat = flat
        self.off = off

    def __len__(self):
        return len(self.off) - 1

    def __getitem__(self, i):
        return list(self.flat[self.off[i]:self.off[i + 1]])


def build_geometry_fast3(q, verbose=True):
    M = build(q, verbose)
    F = M['F']; B = M['B']; sigma = M['sigma']
    n = F.n

    def coords(x):
        return [(x // q**i) % q for i in range(4)]

    def canon(x):
        c = coords(x)
        for i in range(4):
            if c[i] != 0:
                ci_inv = pow(c[i], q - 2, q)
                y = 0
                for j in range(4):
                    y += (c[j] * ci_inv) % q * q**j
                return y
        raise ValueError("zero vector")

    # inverse table over GF(q)* (replaces pow() in the hot paths)
    invq = [0] * q
    for c in range(1, q):
        invq[c] = pow(c, q - 2, q)
    q1_ = q; q2_ = q * q; q3_ = q * q * q; q4_ = q * q * q * q

    # ---- point reps (identical order to fast2: first encounter of the
    #      canonical representative as x runs 1..n-1) ----
    point_reps = {}
    point_list = []
    ap = point_list.append
    for x in range(1, n):
        c0 = x % q
        if c0:
            ci = invq[c0]
            t = x // q
            c1 = t % q; t //= q
            c2 = t % q; c3 = t // q
            y = ((c0 * ci) % q + ((c1 * ci) % q) * q1_ +
                 ((c2 * ci) % q) * q2_ + ((c3 * ci) % q) * q3_)
        else:
            t = x // q
            c1 = t % q; t //= q
            c2 = t % q; c3 = t // q
            if c1:
                ci = invq[c1]
                y = (q1_ + ((c2 * ci) % q) * q2_ + ((c3 * ci) % q) * q3_)
            elif c2:
                ci = invq[c2]
                y = (q2_ + ((c3 * ci) % q) * q3_)
            else:
                y = q3_
        if y not in point_reps:
            point_reps[y] = len(point_list)
            ap(y)
    P = len(point_list)
    assert P == (q + 1) * (q * q + 1), (P, (q + 1) * (q * q + 1))
    sig_point = [0] * P
    for i, x in enumerate(point_list):
        y = canon(F.mul(sigma, x))
        sig_point[i] = point_reps[y]
    point_orbit = [-1] * P
    orbits = []
    for i in range(P):
        if point_orbit[i] == -1:
            o = len(orbits)
            j = i
            while point_orbit[j] == -1:
                point_orbit[j] = o
                j = sig_point[j]
            orbits.append(None)
    n_p_orb = len(orbits)
    assert n_p_orb == 2 * (q + 1), n_p_orb
    cnt = Counter(point_orbit)
    assert all(v == (q * q + 1) // 2 for v in cnt.values()), set(cnt.values())

    def Bmat(x):
        return [B(x, q**j) for j in range(4)]

    def solve_kernel(rows):
        m = len(rows)
        A = [r[:] for r in rows]
        piv = []
        r = 0
        for c in range(4):
            pr = None
            for rr in range(r, m):
                if A[rr][c] % q != 0:
                    pr = rr; break
            if pr is not None:
                A[r], A[pr] = A[pr], A[r]
                inv = pow(A[r][c], q - 2, q)
                A[r] = [(v * inv) % q for v in A[r]]
                for rr in range(m):
                    if rr != r and A[rr][c] % q != 0:
                        fct = A[rr][c]
                        A[rr] = [(v - fct * w) % q for v, w in zip(A[rr], A[r])]
                piv.append(c)
                r += 1
        free = [c for c in range(4) if c not in piv]
        basis = []
        for fc in free:
            v = [0] * 4
            v[fc] = 1
            for i, pc in enumerate(piv):
                v[pc] = (-A[i][fc]) % q
            basis.append(sum(v[j] * q**j for j in range(4)))
        return basis

    def rank(vs):
        A = [coords(v)[:] for v in vs]
        r = 0
        for c in range(4):
            pr = None
            for rr in range(r, len(A)):
                if A[rr][c] % q != 0:
                    pr = rr; break
            if pr is not None:
                A[r], A[pr] = A[pr], A[r]
                inv = pow(A[r][c], q - 2, q)
                A[r] = [(vv * inv) % q for vv in A[r]]
                for rr in range(r + 1, len(A)):
                    if A[rr][c] % q != 0:
                        fct = A[rr][c]
                        A[rr] = [(vv - fct * ww) % q
                                 for vv, ww in zip(A[rr], A[r])]
                r += 1
        return r

    # ---- line construction with RREF dedup (CHANGE 1) ----
    line_set = set()
    line_flat = array('i')
    line_off = array('i', [0])
    lset_add = line_set.add
    lflat_app = line_flat.append
    loff_app = line_off.append
    pr_get = point_reps.__getitem__
    for i, x in enumerate(point_list):
        basis = solve_kernel([Bmat(x)])
        basis2 = [x]
        for b in basis:
            if rank(basis2 + [b]) > len(basis2):
                basis2.append(b)
        assert len(basis2) == 3, (len(basis2), basis, x)
        x_, u, v = basis2[0], basis2[1], basis2[2]
        cu = coords(u); cv = coords(v)
        cx = coords(x_)
        cand_dirs = []
        for t in range(q):
            w = 0
            for j in range(4):
                w += ((cu[j] + t * cv[j]) % q) * q**j
            cand_dirs.append(w)
        cand_dirs.append(v)
        assert len(cand_dirs) == q + 1
        for b_ in cand_dirs:
            cb = coords(b_)
            # RREF of the 2x4 matrix with rows (cx, cb) over GF(q).
            # Standard column-by-column reduction (row swaps allowed):
            # the RREF is unique for the row space, so it is a faithful
            # key for the subspace span(cx, cb) = the line.
            rows = [cx[0], cx[1], cx[2], cx[3],
                    cb[0], cb[1], cb[2], cb[3]]
            nr = 0
            for c in range(4):
                pr = None
                for rr in range(nr, 2):
                    if rows[4 * rr + c]:
                        pr = rr
                        break
                if pr is None:
                    continue
                if pr != nr:
                    (rows[0], rows[1], rows[2], rows[3],
                     rows[4], rows[5], rows[6], rows[7]) = \
                    (rows[4], rows[5], rows[6], rows[7],
                     rows[0], rows[1], rows[2], rows[3])
                base = 4 * nr
                ci = invq[rows[base + c]]
                for j in range(4):
                    rows[base + j] = rows[base + j] * ci % q
                for rr in range(2):
                    if rr != nr:
                        f = rows[4 * rr + c]
                        if f:
                            b2 = 4 * rr
                            for j in range(4):
                                rows[b2 + j] = (rows[b2 + j] -
                                                f * rows[base + j]) % q
                nr += 1
                if nr == 2:
                    break
            assert nr == 2, "rank-1 candidate (impossible)"
            key = ((rows[0] + rows[1] * q1_ + rows[2] * q2_ +
                    rows[3] * q3_) * q4_ +
                   (rows[4] + rows[5] * q1_ + rows[6] * q2_ +
                    rows[7] * q3_))
            if key not in line_set:
                lset_add(key)
                # point set of the unique line (identical to fast2)
                pts = set()
                pts_add = pts.add
                for lam in range(q):
                    w = 0
                    for j in range(4):
                        w += ((cx[j] + lam * cb[j]) % q) * q**j
                    pts_add(pr_get(canon(w)))
                pts_add(pr_get(canon(b_)))
                assert len(pts) == q + 1, (len(pts), q + 1)
                for p in sorted(pts):
                    lflat_app(p)
                loff_app(len(line_flat))
    # free the dedup structure before point_lines is built (CHANGE 2)
    del line_set
    L = len(line_off) - 1
    assert L == (q + 1) * (q * q + 1), (L, (q + 1) * (q * q + 1))
    # ---- point_lines as CSR (CHANGE 3) ----
    pcnt = array('i', bytes(4 * P))
    for p in line_flat:
        pcnt[p] += 1
    assert all(c == q + 1 for c in pcnt)
    pl_off = array('i', [0])
    tot = 0
    for c in pcnt:
        tot += c
        pl_off.append(tot)
    pl_flat = array('i', bytes(4 * tot))
    cur = list(pl_off)
    for li in range(L):
        for k in range(line_off[li], line_off[li + 1]):
            p = line_flat[k]
            pl_flat[cur[p]] = li
            cur[p] += 1
    del cur
    point_lines = CSR(pl_flat, pl_off)
    line_list = CSR(line_flat, line_off)
    # sigma action on lines: unique line through the two image points
    sig_line = [0] * L
    for li in range(L):
        p0 = point_reps[canon(F.mul(sigma, point_list[line_flat[line_off[li]]]))]
        p1 = point_reps[canon(F.mul(sigma, point_list[line_flat[line_off[li] + 1]]))]
        s0 = set(pl_flat[pl_off[p0]:pl_off[p0 + 1]])
        cand = s0.intersection(pl_flat[pl_off[p1]:pl_off[p1 + 1]])
        assert len(cand) == 1, (li, len(cand))
        sig_line[li] = cand.pop()
    line_orbit = [-1] * L
    next_id = 0
    for li in range(L):
        if line_orbit[li] == -1:
            j = li
            while line_orbit[j] == -1:
                line_orbit[j] = next_id
                j = sig_line[j]
            assert j == li
            next_id += 1
    line_orbit_ids = {}
    for li in range(L):
        o = line_orbit[li]
        if o not in line_orbit_ids:
            line_orbit_ids[o] = len(line_orbit_ids)
    line_orbit = [line_orbit_ids[line_orbit[li]] for li in range(L)]
    n_l_orb = len(line_orbit_ids)
    assert n_l_orb == 2 * (q + 1), n_l_orb
    return dict(M=M, q=q, P=P, L=L, point_list=point_list, line_list=line_list,
                point_lines=point_lines, point_orbit=point_orbit,
                line_orbit=line_orbit, sig_point=sig_point, sig_line=sig_line,
                point_reps=point_reps)


if __name__ == '__main__':
    import time
    for qt in [int(a) for a in sys.argv[1:]] or [7]:
        t0 = time.time()
        G = build_geometry_fast3(qt, verbose=False)
        print(f"q={qt}: P={G['P']} L={G['L']} ({time.time()-t0:.1f}s)")
