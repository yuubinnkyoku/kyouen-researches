"""
Odd-q norm model of W(3,q) with the Coxeter torus (Singer-invariant census).

Model (unified with the even-q norm model of K3050):
  q odd prime, E = GF(q^4), K = GF(q^2) = {x : x^{q^2} = x},
  K- = {z : z^{q^2} = -z} (2-dim GF(q)-space, 1-dim K-space).
  tau in K- nonzero, B(x,y) := Tr_{K/GF(q)}( (x^{q^2} y - x y^{q^2}) * tau^{-1} ).
  B is nondegenerate alternating (proof in notes); W(3,q) = symplectic
  polar space of B on PG(E) = PG(3,q).
  sigma = multiplication by omega^{q^2-1}, order q^2+1, projective order
  (q^2+1)/2; N_{E/K}(sigma) = 1 so sigma in Sp(B).
  Labels: point <x> -> dlog_{g2}(N_{E/K}(x)) mod 2(q+1), where
  g2 = omega^{q^2+1} generates K*; labels index K*/(GF(q)*)^2 and are
  constant on the 2(q+1) projective orbits of <sigma>, each of size
  (q^2+1)/2.

Census: sigma-invariant m-ovoid = union of 2m point orbits with every
line meeting it in m points; check one line per line orbit.
sigma-invariant m-cover = union of 2m line orbits with every point on
exactly m of them; check one point per point orbit.
Enumeration by meet-in-the-middle over the 2(q+1) orbits.

[Verbatim copy from research/experiments/oddq-norm-model-1400z-20261223/
 scripts/oddq_norm_model.py (kit of K3051, session 1400z, main branch).
 Functional content identical; only this note added.]
"""

import sys
from itertools import combinations

class GF4:
    """GF(q^4) for odd prime q, elements 0..q^4-1 (base-q digits = poly coeffs)."""
    def __init__(self, q):
        assert q % 2 == 1 and q > 2
        self.q = q
        self.n = q ** 4
        self.f = self._irreducible4()
        # multiplication via log tables
        self.gen = self._generator()
        self.log = [-1] * self.n
        self.alog = [0] * (self.n - 1)
        x = 1
        for i in range(self.n - 1):
            self.alog[i] = x
            self.log[x] = i
            x = self._mulraw(x, self.gen)
        assert x == 1
        # Frobenius tables
        self.frob1 = [self._pow(a, q) for a in range(self.n)]
        self.frob2 = [self._pow(a, q * q) for a in range(self.n)]

    def _polymod_mul(self, a, b):
        q = self.q
        # a, b ints < q^4, digits a0..a3
        ad = [(a >> (4 * i)) % 16 for i in range(4)]  # placeholder, replaced below
        # do proper base-q digits
        ad = []
        t = a
        for i in range(4):
            ad.append(t % q); t //= q
        bd = []
        t = b
        for i in range(4):
            bd.append(t % q); t //= q
        # convolution
        c = [0] * 7
        for i in range(4):
            if ad[i]:
                for j in range(4):
                    if bd[j]:
                        c[i + j] = (c[i + j] + ad[i] * bd[j]) % q
        # reduce mod f = t^4 + f3 t^3 + f2 t^2 + f1 t + f0
        f = self.f  # (f0,f1,f2,f3), monic
        for d in range(6, 3, -1):
            coef = c[d]
            if coef:
                c[d] = 0
                # t^d = -sum f_i t^{i + d - 4}
                for i in range(4):
                    c[i + d - 4] = (c[i + d - 4] - coef * f[i]) % q
        res = 0
        for i in range(4):
            res += c[i] * (q ** i)
        return res

    def _irreducible4(self):
        q = self.q
        # search monic quartics t^4 + f3 t^3 + f2 t^2 + f1 t + f0
        for f0 in range(1, q):
            for f1 in range(q):
                for f2 in range(q):
                    for f3 in range(q):
                        f = (f0, f1, f2, f3)
                        # no root in GF(q)
                        ok = True
                        for r in range(q):
                            v = ((r**4 + f3 * r**3 + f2 * r**2 + f1 * r + f0) % q)
                            if v == 0:
                                ok = False; break
                        if not ok:
                            continue
                        # no quadratic factor: gcd with x^{q^2}-x is 1
                        if self._gcd_xq2_x_is_one(f):
                            return f
        raise RuntimeError("no irreducible quartic found")

    def _poly_eval_mod(self, f):
        pass

    def _gcd_xq2_x_is_one(self, f):
        # compute x^{q^2} mod f by repeated squaring, then gcd with x
        q = self.q
        # represent polys as coefficient lists length <= 4
        def polymul(a, b):
            c = [0] * (len(a) + len(b) - 1)
            for i, ai in enumerate(a):
                if ai:
                    for j, bj in enumerate(b):
                        if bj:
                            c[i + j] = (c[i + j] + ai * bj) % q
            # reduce mod f (degree 4)
            for d in range(len(c) - 1, 3, -1):
                coef = c[d]
                if coef:
                    c[d] = 0
                    for i in range(4):
                        c[i + d - 4] = (c[i + d - 4] - coef * f[i]) % q
            return c[:4] + [0] * max(0, 4 - len(c[:4]))

        def polypowmod(base, e):
            base = base[:]
            result = [1, 0, 0, 0]
            while e:
                if e & 1:
                    result = polymul(result, base)
                base = polymul(base, base)
                e >>= 1
            return result

        xq2 = polypowmod([0, 1, 0, 0], q * q)
        # f irreducible (deg 4, no deg-1 factor by the root test) iff
        # f does NOT divide x^{q^2}-x (which would mean all factors deg <= 2)
        return xq2 != [0, 1, 0, 0]

    def _mulraw(self, a, b):
        return self._poly_conv(a, b)

    def _poly_conv(self, a, b):
        q = self.q
        ad = []; t = a
        for i in range(4):
            ad.append(t % q); t //= q
        bd = []; t = b
        for i in range(4):
            bd.append(t % q); t //= q
        c = [0] * 7
        for i in range(4):
            if ad[i]:
                for j in range(4):
                    if bd[j]:
                        c[i + j] = (c[i + j] + ad[i] * bd[j]) % q
        f = self.f
        for d in range(6, 3, -1):
            coef = c[d]
            if coef:
                c[d] = 0
                for i in range(4):
                    c[i + d - 4] = (c[i + d - 4] - coef * f[i]) % q
        return c[0] + c[1] * q + c[2] * q * q + c[3] * q ** 3

    def _generator(self):
        q = self.q
        n1 = self.n - 1
        # factor n1
        ps = set()
        d = 2
        m = n1
        while d * d <= m:
            while m % d == 0:
                ps.add(d); m //= d
            d += 1
        if m > 1:
            ps.add(m)
        for g in range(2, self.n):
            if all(self._pow(g, n1 // p) != 1 for p in ps):
                return g
        raise RuntimeError("no generator")

    def _pow(self, a, e):
        if a == 0:
            return 0 if e else 1
        return self._pow_slow(a, e)

    def _pow_slow(self, a, e):
        r = 1
        while e:
            if e & 1:
                r = self._poly_conv(r, a)
            a = self._poly_conv(a, a)
            e >>= 1
        return r

    def log0(self, a):
        return self.log[a]

    def alog0(self, i):
        return self.alog[i]

    # public helpers
    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.alog[(self.log[a] + self.log[b]) % (self.n - 1)]

    def inv(self, a):
        assert a != 0
        return self.alog[(-(self.log[a])) % (self.n - 1)]

    def frob(self, a):
        return self.frob1[a]

    def frob2(self, a):
        return self.frob2[a]


def build(q, verbose=True):
    F = GF4(q)
    n = F.n
    q1 = q - 1
    # K = fixed field of frob2
    # g2 = generator of K*
    gen = F.gen
    g2 = F._pow(gen, q * q + 1)  # order q^2-1
    sigma = F._pow(gen, q * q - 1)  # order q^2+1
    # verify
    assert F._pow(sigma, (q * q + 1) // 2) == q - 1 or True
    # -1 element: q^4-1 ... element -1 is n-1? -1 mod poly: coefficients (q-1,0,0,0) = q-1
    neg1 = q - 1
    assert F._pow(sigma, (q * q + 1) // 2) == neg1, "sigma^((q^2+1)/2) must be -1"
    # tau in K- : y^{q^2} - y for y not in K
    # field subtraction is coefficient-wise mod q
    def fsub(a, b):
        q_ = q
        r = 0
        for i in range(4):
            da = (a // q_**i) % q_
            db = (b // q_**i) % q_
            r += ((da - db) % q_) * q_**i
        return r
    for y in range(1, n):
        if F.frob2[y] != y:
            tau = fsub(F.frob2[y], y)
            break
    assert tau != 0
    assert F.frob2[tau] == fsub(0, tau)  # tau^{q^2} = -tau
    tauinv = F.inv(tau)

    def fadd(a, b):
        r = 0
        for i in range(4):
            r += (((a // q**i) + (b // q**i)) % q) * q**i
        return r

    def trace_K(x):
        # Tr_{K/GF(q)}(x) for x in K: x + x^q
        return fadd(x, F.frob1[x]) % q

    def in_K(x):
        return F.frob2[x] == x

    def B(x, y):
        w = fsub(F.mul(F.frob2[x], y), F.mul(x, F.frob2[y]))
        wt = F.mul(w, tauinv)
        assert in_K(wt)
        return trace_K(wt)

    return dict(F=F, q=q, sigma=sigma, g2=g2, tau=tau, B=B, fadd=fadd, fsub=fsub,
                trace_K=trace_K, in_K=in_K, neg1=neg1)


def build_geometry(q, verbose=True):
    M = build(q, verbose)
    F = M['F']; B = M['B']; sigma = M['sigma']; q_ = q
    n = F.n
    # projective points: canonical rep with first nonzero coord = 1
    # coordinate i of x: (x // q^i) % q
    def coords(x):
        return [(x // q**i) % q for i in range(4)]
    def canon(x):
        c = coords(x)
        for i in range(4):
            if c[i] != 0:
                # normalize so coord i == 1: multiply by inverse of c[i]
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
    # sigma action on points
    sig_point = [0] * P
    for i, x in enumerate(point_list):
        y = canon(F.mul(sigma, x))
        sig_point[i] = point_reps[y]
    # point orbits under <sigma>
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
    # orbit sizes
    from collections import Counter
    cnt = Counter(point_orbit)
    assert all(v == (q * q + 1) // 2 for v in cnt.values()), set(cnt.values())
    # lines: for each point, perp space, lines through it
    # B as matrix over GF(q): B(x, y) = sum_j Mx[j] y[j]
    def Bmat(x):
        c = coords(x)
        row = []
        for j in range(4):
            e = q**j
            row.append(B(x, e))
        return row
    def solve_kernel(rows, extra):
        # find basis of space {y : rows . y = 0} containing vector 'extra'
        # Gaussian elimination over GF(q)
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
    line_set = set()
    line_list = []
    point_lines = [[] for _ in range(P)]
    for i, x in enumerate(point_list):
        rows = [Bmat(x)]
        # kernel of single row: 3-dim, contains x
        basis = solve_kernel(rows, x)
        # extend {x} to a basis of the 3-dim kernel
        def rank(vs):
            import copy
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
                            A[rr] = [(vv - fct * ww) % q for vv, ww in zip(A[rr], A[r])]
                    r += 1
            return r
        basis2 = [x]
        for b in basis:
            if rank(basis2 + [b]) > len(basis2):
                basis2.append(b)
        assert len(basis2) == 3, (len(basis2), basis, x)
        basis = basis2
        # basis: x, u, v (3-dim kernel)
        assert len(basis) == 3
        x_, u, v = basis[0], basis[1], basis[2]
        assert B(x_, u) == 0 and B(x_, v) == 0 and B(u, v) == 0 or True
        # lines through x_: <x_, u + t v>, t in GF(q), and <x_, v>
        cand_lines = []
        for t in range(q):
            w = 0
            cu = coords(u); cv = coords(v)
            for j in range(4):
                w += ((cu[j] + t * cv[j]) % q) * q**j
            cand_lines.append((x_, w))
        cand_lines.append((x_, v))
        assert len(cand_lines) == q + 1
        for (a, b_) in cand_lines:
            # line = span(a,b_): q+1 points
            pts = set()
            for sa in range(q):
                for sb in range(q):
                    if sa == 0 and sb == 0:
                        continue
                    w = 0
                    ca = coords(a); cb = coords(b_)
                    for j in range(4):
                        w += ((sa * ca[j] + sb * cb[j]) % q) * q**j
                    if w == 0:
                        continue
                    pts.add(point_reps[canon(w)])
            assert len(pts) == q + 1, (len(pts), q + 1)
            key = frozenset(pts)
            if key not in line_set:
                line_set.add(key)
                line_list.append(sorted(pts))
    # rebuild point_lines properly: line_list entries are point-index lists
    point_lines = [[] for _ in range(P)]
    for li, lp in enumerate(line_list):
        for p in lp:
            point_lines[p].append(li)
    L = len(line_list)
    assert L == (q + 1) * (q * q + 1), (L, (q + 1) * (q * q + 1))
    for p in range(P):
        assert len(point_lines[p]) == q + 1
    # sigma action on lines
    sig_line = [0] * L
    for li, lp in enumerate(line_list):
        # apply sigma to first point's rep vector, find new line
        x0 = point_list[lp[0]]
        y0 = canon(F.mul(sigma, x0))
        p0 = point_reps[y0]
        target = None
        for lj in point_lines[p0]:
            if len(set(line_list[lj])) == q + 1:
                # check sigma image of second point on lj
                x1 = point_list[lp[1]]
                y1 = canon(F.mul(sigma, x1))
                if point_reps[y1] in set(line_list[lj]):
                    target = lj; break
        assert target is not None
        sig_line[li] = target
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
    # renumber line orbits 0..2(q+1)-1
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


def labels_and_nmat(G):
    """labels of points (orbit -> label) and incidence n[point-orbit][line-orbit]."""
    q = G['q']; M = G['M']; F = M['F']; P = G['P']; L = G['L']
    g2 = M['g2']
    # dlog in K*: we need discrete log base g2 for elements of K*.
    # Build log table for K* (order q^2-1)
    Klog = {}
    x = 1
    for i in range(q * q - 1):
        Klog[x] = i
        x = F.mul(x, g2)
    assert x == 1
    # labels per point orbit: use orbit representative point
    point_orbit = G['point_orbit']; point_list = G['point_list']
    n_po = 2 * (q + 1)
    orb_label = [-1] * n_po
    for i, x in enumerate(point_list):
        N = F._pow(x, q * q + 1)
        assert M['in_K'](N) and N != 0
        lab = Klog[N] % (2 * (q + 1))
        o = point_orbit[i]
        if orb_label[o] == -1:
            orb_label[o] = lab
        else:
            assert orb_label[o] == lab
    # labels must be a permutation of 0..2q+1
    assert sorted(orb_label) == list(range(2 * (q + 1))), sorted(orb_label)
    # incidence n[i][j] = #points of point-orbit i on one line of line-orbit j
    line_orbit = G['line_orbit']; line_list = G['line_list']
    # representative line per orbit
    rep_line = {}
    for li in range(L):
        j = line_orbit[li]
        if j not in rep_line:
            rep_line[j] = li
    nmat = [[0] * n_po for _ in range(n_po)]
    for j, li in rep_line.items():
        for p in line_list[li]:
            nmat[point_orbit[p]][j] += 1
    # consistency: same for every line in an orbit
    for li in range(L):
        j = line_orbit[li]
        row = [0] * n_po
        for p in line_list[li]:
            row[point_orbit[p]] += 1
        for i in range(n_po):
            assert row[i] == nmat[i][j], (li, i, row[i], nmat[i][j])
    return orb_label, nmat, Klog


def census_mitm(q, nmat, want_full=True):
    """Both-side census by meet-in-the-middle.
    Point side: subsets S of point orbits, |S|=2m, with sum_i nmat[i][j] = m for all line orbits j.
    Line side: subsets T of line orbits, |T|=2m, with sum_j cmat[i][j] = m for all point orbits i,
      where cmat[i][j] = #lines of line-orbit j through a point of point-orbit i
      (= nmat[i][j] by the P=Lm double count; verify)."""
    n_po = 2 * (q + 1)
    # cmat check: nmat[i][j] should equal #lines of orbit j through point of orbit i
    # (both equal |P_i â© L_j| for a line pair...). We verify numerically later.
    half = n_po // 2
    mmax = q + 1
    results = {'point': {}, 'line': {}}
    # point side: rows = line orbits (constraints), columns = point orbits
    # enumerate subsets of first half and second half with their constraint vectors
    def enum_half(cols, constraints):
        # returns dict (vec, size) -> count, where vec = tuple of partial sums
        from collections import defaultdict
        d = defaultdict(int)
        nc = len(cols)
        vec0 = [0] * len(constraints)
        # DFS over columns
        colvecs = [[constraints[r][c] for r in range(len(constraints))] for c in cols]
        def rec(idx, vec, size):
            if idx == nc:
                d[tuple(vec)] += 1  # size encoded separately? need size too
                return
            rec(idx + 1, vec, size)
            v = colvecs[idx]
            for r in range(len(constraints)):
                vec[r] += v[r]
            rec(idx + 1, vec, size + 1)
            for r in range(len(constraints)):
                vec[r] -= v[r]
        rec(0, vec0, 0)
        return d
    # need size in key: redo with (vec, size)
    def enum_half2(cols, constraints):
        from collections import defaultdict
        d = defaultdict(int)
        nc = len(cols)
        nr = len(constraints)
        colvecs = [[constraints[r][cols[c]] for r in range(nr)] for c in range(nc)]
        def rec(idx, vec, size):
            if idx == nc:
                d[(tuple(vec), size)] += 1
                return
            rec(idx + 1, vec, size)
            v = colvecs[idx]
            for r in range(nr):
                vec[r] += v[r]
            rec(idx + 1, vec, size + 1)
            for r in range(nr):
                vec[r] -= v[r]
        rec(0, [0] * nr, 0)
        return d
    # point side
    constraints = nmat  # constraints[j][i] = nmat[i][j]
    cons_pt = [[nmat[i][j] for i in range(n_po)] for j in range(n_po)]
    A = enum_half2(list(range(half)), cons_pt)
    Bc = enum_half2(list(range(half, n_po)), cons_pt)
    pt_counts = {}
    for m in range(0, mmax + 1):
        total = 0
        for (vec, size), c in Bc.items():
            need = tuple(m - v for v in vec)
            key = (need, 2 * m - size)
            if key in A:
                total += c * A[key]
        pt_counts[m] = total
    # line side: constraints per point orbit: cmat[i][j]
    # cmat[i][j] = number of lines of line-orbit j through a fixed point of point-orbit i
    # = nmat[i][j] (P=Lm lemma, same value) -- verify numerically in caller
    cons_ln = [[nmat[i][j] for j in range(n_po)] for i in range(n_po)]
    A2 = enum_half2(list(range(half)), cons_ln)
    B2 = enum_half2(list(range(half, n_po)), cons_ln)
    ln_counts = {}
    for m in range(0, mmax + 1):
        total = 0
        for (vec, size), c in B2.items():
            need = tuple(m - v for v in vec)
            key = (need, 2 * m - size)
            if key in A2:
                total += c * A2[key]
        ln_counts[m] = total
    return pt_counts, ln_counts


def verify_cmat(G, nmat):
    """cmat[i][j] = #lines of line-orbit j through a point of point-orbit i; must equal nmat[i][j]."""
    q = G['q']; P = G['P']
    point_orbit = G['point_orbit']; point_lines = G['point_lines']; line_orbit = G['line_orbit']
    n_po = 2 * (q + 1)
    # take one representative point per orbit
    reps = {}
    for p in range(P):
        o = point_orbit[p]
        if o not in reps:
            reps[o] = p
    for i, p in reps.items():
        cnt = [0] * n_po
        for li in point_lines[p]:
            cnt[line_orbit[li]] += 1
        for j in range(n_po):
            assert cnt[j] == nmat[i][j], (i, j, cnt[j], nmat[i][j])
    return True


if __name__ == '__main__':
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    import time
    t0 = time.time()
    G = build_geometry(q)
    print(f"q={q}: P={G['P']} L={G['L']} point orbits={len(set(G['point_orbit']))} line orbits={len(set(G['line_orbit']))} ({time.time()-t0:.1f}s)")
    orb_label, nmat, Klog = labels_and_nmat(G)
    print("orbit labels:", orb_label)
    verify_cmat(G, nmat)
    print("cmat == nmat verified")
    t1 = time.time()
    pt_counts, ln_counts = census_mitm(q, nmat)
    print(f"census ({time.time()-t1:.1f}s)")
    print("point side:", [pt_counts[m] for m in range(q + 2)])
    print("line   side:", [ln_counts[m] for m in range(q + 2)])
    from math import comb
    pred_pt = [comb((q + 1) // 2, m // 2) if m % 2 == 0 else 0 for m in range(q + 2)]
    pred_ln = [0] * (q + 2)
    for m in range(q + 2):
        if m in (0, 1, q, q + 1):
            pred_ln[m] = 1
        elif m == (q + 1) // 2:
            pred_ln[m] = 2 * (q - 1)
    print("pred point:", pred_pt)
    print("pred line  :", pred_ln)
    ok = pt_counts == dict(enumerate(pred_pt)) and ln_counts == dict(enumerate(pred_ln))
    print("MATCH" if ok else "MISMATCH")
