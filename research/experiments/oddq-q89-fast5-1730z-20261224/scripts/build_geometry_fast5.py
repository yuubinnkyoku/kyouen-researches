"""build_geometry_fast5: NO point_lines, key2li line recovery (q89 fastlane).

Semantically identical output to build_geometry_fast3 (verified by
verify_fast5.py V1/V2 at q = 7, 11, 13: same point_list, same line_list
in the same order, same orbits/sig arrays), with the point_lines CSR
REMOVED ENTIRELY for q = 89 (n = 62,742,241, P = L = 712,980):

  Motivation: at q = 89 the minimal stack4 (fast3 + GF4 singleton +
  26-bit pack) OOMed at anon-rss 1020 MB against the 1040 MB memcg
  (extract_q89_oom_stack4.log, this session): GF4 tables ~408 MB +
  line_flat ~257 MB + point_lines pl_flat ~257 MB + point structures
  ~150 MB. The 1630z full stack4 answered this with a LAZY
  point_lines, but its source was reset-lost; fast5 removes the
  transpose altogether.

  Key fact (proved, elementary): every point stored in line_list is a
  scalar multiple of a vector in the 2-dim GF(q)-subspace spanning its
  line, and the RREF key of that subspace (the dedup key of fast3
  CHANGE 1) determines the line. Hence the unique line through two
  distinct points p, q is

      key2li[line_key(coords(p), coords(q))]

  with line_key the SAME RREF computation fast3 uses inline in the
  build loop (RREF of the 2x4 matrix over GF(q) is unique per row
  space). fast5 therefore:

  1. keeps the dedup structure as a DICT key2li: key -> line index
     (~95 MB at q = 89) instead of freeing it (fast3 CHANGE 2 freed
     the set; the dict replaces both the set and the transpose),
  2. never builds pcnt/pl_flat/pl_off (saves ~260 MB at q = 89);
     G['point_lines'] is None,
  3. computes sig_line via key2li (line through the two sigma-image
     points of the first two points of each line),
  4. stores point_list, sig_point, point_orbit, sig_line, line_orbit
     as array('i') (saves ~90 MB of Python int objects at q = 89).

  Exhaustive self-check (verify_fast5.py V1b): for EVERY line li,
  key2li[line_key(first two points of li)] == li.

  Consumers needing the transpose are reworked outside:
  - oddq_census_key.structure (tlo via key2li),
  - oddq_verify_flat.verify_cmat_flat (single pass over line_flat).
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


def build_geometry_fast5(q, verbose=True):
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

    # ---- line construction with RREF dedup (fast5: dict, not set) ----
    key2li = {}
    line_flat = array('i')
    line_off = array('i', [0])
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
            if key not in key2li:
                key2li[key] = len(line_off) - 1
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
    # fast5: the dedup dict is KEPT (key -> line index); no transpose.
    L = len(line_off) - 1
    assert L == (q + 1) * (q * q + 1), (L, (q + 1) * (q * q + 1))
    assert len(key2li) == L
    point_lines = None
    line_list = CSR(line_flat, line_off)

    # line_key: the SAME inline RREF as the build loop, factored out
    # for the sig_line / census recovery paths (RREF of the 2x4 matrix
    # [coords(u); coords(v)] over GF(q); unique per 2-dim row space).
    def line_key(c1, c2):
        rows = [c1[0], c1[1], c1[2], c1[3],
                c2[0], c2[1], c2[2], c2[3]]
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
        assert nr == 2, "collinear points (impossible for distinct)"
        return ((rows[0] + rows[1] * q1_ + rows[2] * q2_ +
                 rows[3] * q3_) * q4_ +
                (rows[4] + rows[5] * q1_ + rows[6] * q2_ +
                 rows[7] * q3_))

    # sigma action on lines: unique line through the two image points
    # (fast5: via key2li instead of the point_lines transpose)
    sig_line = [0] * L
    for li in range(L):
        p0 = point_reps[canon(F.mul(sigma, point_list[line_flat[line_off[li]]]))]
        p1 = point_reps[canon(F.mul(sigma, point_list[line_flat[line_off[li] + 1]]))]
        key = line_key(coords(point_list[p0]), coords(point_list[p1]))
        sig_line[li] = key2li[key]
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
    # fast5 CHANGE 4: compact arrays (saves ~90 MB of int objects at q=89)
    point_list = array('i', point_list)
    sig_point = array('i', sig_point)
    point_orbit = array('i', point_orbit)
    sig_line = array('i', sig_line)
    line_orbit = array('i', line_orbit)
    return dict(M=M, q=q, P=P, L=L, point_list=point_list, line_list=line_list,
                point_lines=point_lines, point_orbit=point_orbit,
                line_orbit=line_orbit, sig_point=sig_point, sig_line=sig_line,
                point_reps=point_reps, key2li=key2li, line_key=line_key)


if __name__ == '__main__':
    import time
    for qt in [int(a) for a in sys.argv[1:]] or [7]:
        t0 = time.time()
        G = build_geometry_fast5(qt, verbose=False)
        print(f"q={qt}: P={G['P']} L={G['L']} ({time.time()-t0:.1f}s)")
