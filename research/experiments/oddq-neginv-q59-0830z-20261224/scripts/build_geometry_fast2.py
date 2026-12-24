"""build_geometry_fast2: tuple-keyed line_set + early free (0830z fastlane).

Identical output to oddq_norm_model_fast.build_geometry_fast (verified
by check_q59prep.py C3 deep-compare at q = 7, 11, 13), with two memory
optimizations for q >= 59 (memcg ~1.09 GB):

  1. line_set keys are sorted TUPLES of point indices instead of
     frozensets. A frozenset of q+1 = 60 ints carries a ~128-slot hash
     table (~1.1 KB); a tuple is 56 + 8*(q+1) bytes (~536 B). At
     q = 59 (L = 208,920 lines) this cuts the dedup structure from
     ~230 MB to ~112 MB. Line identity is unchanged: two candidate
     lines have the same point set iff their sorted index tuples are
     equal.

  2. line_set is dropped immediately after the construction loop
     (it is not part of the returned dict), so the ~112 MB does not
     coexist with point_lines during the rest of the build.

Everything else (projective-parameter candidate lines, sigma action via
two-point line intersection, orbit labeling) is inherited unchanged
from the 0400z fast builder.
"""
import sys
from collections import Counter, defaultdict

sys.path.insert(0, 'scripts')
from oddq_norm_model import build


def build_geometry_fast2(q, verbose=True):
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

    point_reps = {}
    point_list = []
    for x in range(1, n):
        y = canon(x)
        if y not in point_reps:
            point_reps[y] = len(point_list)
            point_list.append(y)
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
                for rr in range(len(A)):
                    if rr != r and A[rr][c] % q != 0:
                        fct = A[rr][c]
                        A[rr] = [(vv - fct * ww) % q
                                 for vv, ww in zip(A[rr], A[r])]
                r += 1
        return r

    line_set = set()
    line_list = []
    for i, x in enumerate(point_list):
        basis = solve_kernel([Bmat(x)])
        basis2 = [x]
        for b in basis:
            if rank(basis2 + [b]) > len(basis2):
                basis2.append(b)
        assert len(basis2) == 3, (len(basis2), basis, x)
        x_, u, v = basis2[0], basis2[1], basis2[2]
        cand_lines = []
        cu = coords(u); cv = coords(v)
        for t in range(q):
            w = 0
            for j in range(4):
                w += ((cu[j] + t * cv[j]) % q) * q**j
            cand_lines.append((x_, w))
        cand_lines.append((x_, v))
        assert len(cand_lines) == q + 1
        for (a, b_) in cand_lines:
            pts = set()
            ca = coords(a); cb = coords(b_)
            for lam in range(q):
                w = 0
                for j in range(4):
                    w += ((ca[j] + lam * cb[j]) % q) * q**j
                pts.add(point_reps[canon(w)])
            pts.add(point_reps[canon(b_)])
            assert len(pts) == q + 1, (len(pts), q + 1)
            # CHANGE 1: sorted tuple key instead of frozenset
            key = tuple(sorted(pts))
            if key not in line_set:
                line_set.add(key)
                line_list.append(sorted(pts))
    # CHANGE 2: free the dedup structure before point_lines is built
    del line_set
    point_lines = [[] for _ in range(P)]
    for li, lp in enumerate(line_list):
        for p in lp:
            point_lines[p].append(li)
    L = len(line_list)
    assert L == (q + 1) * (q * q + 1), (L, (q + 1) * (q * q + 1))
    for p in range(P):
        assert len(point_lines[p]) == q + 1
    # sigma action on lines: unique line through the two image points
    sig_line = [0] * L
    for li, lp in enumerate(line_list):
        x0 = point_list[lp[0]]
        y0 = canon(F.mul(sigma, x0))
        p0 = point_reps[y0]
        x1 = point_list[lp[1]]
        y1 = canon(F.mul(sigma, x1))
        p1 = point_reps[y1]
        cand = set(point_lines[p0]) & set(point_lines[p1])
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
    from oddq_norm_model import build_geometry
    for qt in [int(a) for a in sys.argv[1:]] or [7]:
        t0 = time.time()
        Gs = build_geometry(qt, verbose=False)
        t1 = time.time()
        Gf = build_geometry_fast2(qt, verbose=False)
        t2 = time.time()
        same = all(Gs[k] == Gf[k] for k in Gs if k != 'M')
        print(f"q={qt}: slow {t1-t0:.1f}s fast2 {t2-t1:.1f}s identical={same}")
        assert same
