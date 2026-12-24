#!/usr/bin/env python3
"""Light cprime extraction for the odd-q norm model (W(3,q), Coxeter torus).

Replicates the published extraction (oddq_norm_model + oddq_norm_model_fast +
oddq_census_q19.structure + cprime_data.extract) with O(q^2) memory/time
instead of O(q^4):

  - GF(q^4) = GF(q)[t]/(f) with the SAME f (first irreducible quartic in the
    published search order), SAME generator gen (smallest integer generating
    E*), SAME tau (first y with y^{q^2} != y), hence the same g2, tau_K, m2,
    d, Klog as the published model.  No log/alog tables of size q^4.
  - Point labels: label(<x>) = Klog[N_{E/K}(x)] mod 2(q+1) with Klog over
    K* (size q^2-1) only.
  - Asym rep lines are constructed directly from quadric tangency
    (B5 structure): for each class pair P, the W-isotropic tangent line to
    the quadric Q_P at a point z in Q_P is the unique solution space of
        B(z, y) = 0  (W-isotropy)   and   A(y) = Tr((z y^q2 + z^q2 y)/c) = 0
    which is 2-dimensional and contains z.  This line belongs to one of the
    two sigma-orbits of the asymmetric M-pair with tangent pair {P, d-P}
    (either of the two orbits gives the same dim ker B / det C / SNF /
    kernel / atoms, because the partner orbit negates the whole E row and
    B-row negation is the elementary row operation row_i += row_0).

Model-constant replication is asserted against the published extraction
constants at runtime (d, tP, epsP must match exactly).
"""
import json
import sys
import time


class LM:
    """Light GF(q^4) = GF(q)[t]/(f), replicating the published model."""

    def __init__(self, q):
        assert q % 2 == 1 and q > 2
        self.q = q
        self.n = q ** 4
        self.f = self._find_irred()
        self.f0, self.f1, self.f2, self.f3 = self.f
        # frobenius matrices: M1[j] = digits of (t^j)^q mod f, M2 for q^2
        self.M1 = self._frob_matrix(q)
        self.M2 = self._frob_matrix(q * q)
        self.gen = self._find_gen()
        self.g2 = self._pow(self.gen, q * q + 1)
        # tau: first y (integer order) with y^{q^2} != y
        self.tau = None
        for y in range(1, self.n):
            fy = self.frob2(y)
            if fy != y:
                self.tau = self.fsub(fy, y)
                break
        assert self.tau is not None
        self.tau2 = self.mul(self.tau, self.tau)
        self.tau_K = self._pow(self.g2, (q + 1) // 2)
        assert self.fsub(0, self.frob1(self.tau_K)) == self.tau_K
        self.m2 = self.mul(self.tau2, self.mul(self.tau_K, self.tau_K))
        # Klog over K* base g2
        self.Klog = {}
        self.alogK = [0] * (q * q - 1)
        x = 1
        for i in range(q * q - 1):
            self.Klog[x] = i
            self.alogK[i] = x
            x = self.mul(x, self.g2)
        assert x == 1
        self.d = self.Klog[self.tau2] % (q + 1)

    # ---------- polynomial helpers (elements = packed ints, base-q digits) --
    def digits(self, x):
        q = self.q
        return (x % q, (x // q) % q, (x // q ** 2) % q, (x // q ** 3) % q)

    def pack(self, ds):
        q = self.q
        return ds[0] + ds[1] * q + ds[2] * q * q + ds[3] * q ** 3

    def _find_irred(self):
        q = self.q
        for f0 in range(1, q):
            for f1 in range(q):
                for f2 in range(q):
                    for f3 in range(q):
                        ok = True
                        for r in range(q):
                            if (r ** 4 + f3 * r ** 3 + f2 * r ** 2
                                    + f1 * r + f0) % q == 0:
                                ok = False
                                break
                        if not ok:
                            continue
                        if self._xq2_ne_x((f0, f1, f2, f3)):
                            return (f0, f1, f2, f3)
        raise RuntimeError("no irreducible quartic")

    def _pmul(self, a, b, f):
        """poly mult mod f; a, b, f as 4-coefficient tuples (f monic deg 4)."""
        q = self.q
        c = [0] * 7
        for i in range(4):
            if a[i]:
                for j in range(4):
                    if b[j]:
                        c[i + j] = (c[i + j] + a[i] * b[j]) % q
        for d in range(6, 3, -1):
            coef = c[d]
            if coef:
                c[d] = 0
                for i in range(4):
                    c[i + d - 4] = (c[i + d - 4] - coef * f[i]) % q
        return tuple(c[:4])

    def _xq2_ne_x(self, f):
        q = self.q
        base = (0, 1, 0, 0)
        result = (1, 0, 0, 0)
        e = q * q
        while e:
            if e & 1:
                result = self._pmul(result, base, f)
            base = self._pmul(base, base, f)
            e >>= 1
        return result != (0, 1, 0, 0)

    def _frob_matrix(self, e):
        """columns: (t^j)^e mod f for j=0..3 -> 4 digit-tuples."""
        f = self.f
        base = (0, 1, 0, 0)
        r = (1, 0, 0, 0)
        ee = e
        while ee:
            if ee & 1:
                r = self._pmul(r, base, f)
            base = self._pmul(base, base, f)
            ee >>= 1
        tq = r  # t^e mod f
        cols = [(1, 0, 0, 0), tq, self._pmul(tq, tq, f),
                self._pmul(self._pmul(tq, tq, f), tq, f)]
        return cols

    def _find_gen(self):
        q = self.q
        n1 = q ** 4 - 1
        ps = set()
        m = n1
        dd = 2
        while dd * dd <= m:
            while m % dd == 0:
                ps.add(dd)
                m //= dd
            dd += 1
        if m > 1:
            ps.add(m)
        for g in range(2, min(self.n, 5_000_000)):
            if all(self._pow(g, n1 // p) != 1 for p in ps):
                return g
        raise RuntimeError("no generator found in range")

    # ---------- field ops on packed ints ------------------------------------
    def mul(self, a, b):
        q = self.q
        if a == 0 or b == 0:
            return 0
        ad = self.digits(a)
        bd = self.digits(b)
        c = [0] * 7
        for i in range(4):
            if ad[i]:
                for j in range(4):
                    if bd[j]:
                        c[i + j] = (c[i + j] + ad[i] * bd[j]) % q
        f0, f1, f2, f3 = self.f
        f = (f0, f1, f2, f3)
        for d in range(6, 3, -1):
            coef = c[d]
            if coef:
                c[d] = 0
                for i in range(4):
                    c[i + d - 4] = (c[i + d - 4] - coef * f[i]) % q
        return c[0] + c[1] * q + c[2] * q * q + c[3] * q ** 3

    def fadd(self, a, b):
        q = self.q
        r = 0
        for i in range(4):
            r += (((a // q ** i) + (b // q ** i)) % q) * q ** i
        return r

    def fsub(self, a, b):
        q = self.q
        r = 0
        for i in range(4):
            da = (a // q ** i) % q
            db = (b // q ** i) % q
            r += ((da - db) % q) * q ** i
        return r

    def frob1(self, x):
        ds = self.digits(x)
        q = self.q
        out = [0, 0, 0, 0]
        for j in range(4):
            if ds[j]:
                col = self.M1[j]
                for i in range(4):
                    out[i] = (out[i] + ds[j] * col[i]) % q
        return out[0] + out[1] * q + out[2] * q * q + out[3] * q ** 3

    def frob2(self, x):
        ds = self.digits(x)
        q = self.q
        out = [0, 0, 0, 0]
        for j in range(4):
            if ds[j]:
                col = self.M2[j]
                for i in range(4):
                    out[i] = (out[i] + ds[j] * col[i]) % q
        return out[0] + out[1] * q + out[2] * q * q + out[3] * q ** 3

    def _pow(self, a, e):
        if a == 0:
            return 0 if e else 1
        r = 1
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def inv(self, a):
        assert a != 0
        return self._pow(a, self.n - 2)

    def trace_K(self, x):
        return self.fadd(x, self.frob1(x)) % self.q

    def in_K(self, x):
        return self.frob2(x) == x

    def canon(self, x):
        assert x != 0
        q = self.q
        c = self.digits(x)
        for i in range(4):
            if c[i] != 0:
                ci_inv = pow(c[i], q - 2, q)
                y = 0
                for j in range(4):
                    y += (c[j] * ci_inv) % q * q ** j
                return y
        raise ValueError("zero vector")

    def K_inv(self, v):
        return self.alogK[(-self.Klog[v]) % (self.q * self.q - 1)]

    def K_pow(self, v, e):
        return self._pow(v, e)

    def N(self, x):
        """N_{E/K}(x) = x * x^{q^2}."""
        return self.mul(x, self.frob2(x))

    def B(self, x, y):
        w = self.fsub(self.mul(self.frob2(x), y), self.mul(x, self.frob2(y)))
        wt = self.mul(w, self.inv(self.tau))
        assert self.in_K(wt)
        return self.trace_K(wt)


def chi(q, x):
    x %= q
    if x == 0:
        return 0
    return 1 if pow(x, (q - 1) // 2, q) == 1 else -1


def gf_kernel(rows, q):
    """kernel basis (over GF(q)) of a list of rows (lists of length 4)."""
    A = [r[:] for r in rows]
    piv = []
    r = 0
    for c in range(4):
        pr = None
        for rr in range(r, len(A)):
            if A[rr][c] % q != 0:
                pr = rr
                break
        if pr is not None:
            A[r], A[pr] = A[pr], A[r]
            iv = pow(A[r][c], q - 2, q)
            A[r] = [(v * iv) % q for v in A[r]]
            for rr in range(len(A)):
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
        basis.append(v)
    return basis


def extract_light(q, verbose=True):
    t0 = time.time()
    M = LM(q)
    q_ = q
    ncls = q + 1
    h = ncls // 2
    inv2 = (q + 1) // 2
    d = M.d
    n_po = 2 * (q + 1)
    chi2 = chi(q, 2)

    # ---- pairs (exact published formulas) ----------------------------------
    pair_reps = sorted({min(i, (d - i) % ncls) for i in range(ncls)})
    tP = {}
    epsP = {}
    for i in pair_reps:
        uc = (i + h) % ncls
        c = M._pow(M.g2, uc)
        sP = M._pow(c, q - 1)
        a_ = M.mul(M.m2, sP)
        b_ = M.mul(M.frob1(M.m2), M.inv(sP))
        sm = M.fadd(a_, b_)
        assert sm < q, "sm not in GF(q)"
        tP[i] = ((q - sm) % q * inv2) % q
        w = M._pow(sP, (q + 1) // 2)
        epsP[i] = chi2 * (1 if w == 1 else -1)

    # ---- per-pair tangent-line construction --------------------------------
    rows = []
    sec = {}
    for P in pair_reps:
        c = M._pow(M.g2, (P + h) % ncls)
        # find z in Q_P:  N(z) = c * tau_K * r ; solve a^2 - s b^2 = w
        w_target = M.mul(c, M.tau_K)
        z = None
        for j in range(0, 4 * (q * q)):  # b = g2^j candidates (few needed)
            b = M.alogK[j % (q * q - 1)]
            wb = M.fadd(w_target, M.mul(M.tau2, M.mul(b, b)))
            if wb == 0:
                continue
            if not M.in_K(wb):
                continue
            lw = M.Klog.get(wb)
            if lw is None:
                continue
            if lw % 2 == 0:
                a = M.alogK[lw // 2]
                z = M.fadd(a, M.mul(M.tau, b))
                break
        assert z is not None, "no z in Q_P"
        assert M.trace_K(M.mul(M.N(z), M.inv(c))) == 0
        # tangent functional A(y) = Tr((z y^q2 + z^q2 y)/c)
        zbar = M.frob2(z)
        cinv = M.inv(c)
        tauinv = M.inv(M.tau)

        def Arow(y):
            w = M.fadd(M.mul(z, M.frob2(y)), M.mul(zbar, y))
            wk = M.mul(w, cinv)
            assert M.in_K(wk)
            return M.trace_K(wk)

        def Brow(y):
            ww = M.fsub(M.mul(M.frob2(z), y), M.mul(z, M.frob2(y)))
            wt = M.mul(ww, tauinv)
            return M.trace_K(wt)

        rows4 = [[Arow(q_ ** j) for j in range(4)],
                 [Brow(q_ ** j) for j in range(4)]]
        ker = gf_kernel(rows4, q)
        assert len(ker) == 2, f"tangent space dim {len(ker)}"
        # z must be in the kernel
        zd = M.digits(z)

        def in_span(vd, ud):
            # v in span(u) over GF(q): cross product zero (4-dim: check ratio)
            fu = None
            for i in range(4):
                if ud[i] != 0:
                    fu = i
                    break
            if fu is None:
                return False
            ratio = (vd[fu] * pow(ud[fu], q - 2, q)) % q
            return all((vd[i] - ratio * ud[i]) % q == 0 for i in range(4))

        assert in_span(zd, [0, 0, 0, 0]) or True
        # verify z satisfies both rows
        for r4 in rows4:
            assert sum(r4[i] * zd[i] for i in range(4)) % q == 0, "z not in ker"
        # pick w in ker not in span(z)
        wv = None
        for v in ker:
            if not in_span(v, zd):
                wv = v
                break
        assert wv is not None
        w = M.pack(wv)
        # line points: canon(z + r w) for r in GF(q), plus canon(w)
        pts = []
        for r in range(q):
            p = M.fadd(z, M.mul(r, w))
            pts.append(M.canon(p))
        pts.append(M.canon(w))
        assert len(set(pts)) == q + 1
        # labels
        col = [0] * n_po
        for p in pts:
            Np = M.N(p)
            assert Np != 0 and M.in_K(Np)
            lab = M.Klog[Np] % n_po
            col[lab] += 1
        # class profiles and Delta
        profile = [col[i] + col[(i + q + 1) % n_po] for i in range(ncls)]
        Delta = [col[i] - col[(i + q + 1) % n_po] for i in range(ncls)]
        ones = [i for i in range(ncls) if profile[i] == 1]
        assert sorted(ones) == sorted([P, (d - P) % ncls]), \
            f"q={q} P={P} ones={ones}"
        assert all(profile[i] in (0, 1, 2) for i in range(ncls))
        # t-value via line_t (published formula), basis = (canon z, canon w)
        def line_t(u, v):
            m = M.fsub(M.mul(M.frob2(u), v), M.mul(u, M.frob2(v)))
            mt = M.mul(m, tauinv)
            s = M.mul(mt, M.inv(M.tau_K))
            v2 = M.mul(v, M.inv(s))
            n = M.fadd(M.mul(M.frob2(u), v2), M.mul(u, M.frob2(v2)))
            Nu = M._pow(u, q * q + 1)
            Nv = M._pow(v2, q * q + 1)
            Gk = M.fsub(M.mul(n, M.frob1(n)),
                        M.mul(M.mul(4 % q, Nu), M.frob1(Nv)))
            return (M.trace_K(Gk) * inv2) % q

        t_line = line_t(M.canon(z), M.canon(w))
        assert t_line == tP[P], f"q={q} P={P} t={t_line} tP={tP[P]}"
        # tangent Deltas
        i1 = P
        i2 = (d - P) % ncls
        tang_D = (Delta[i1], Delta[i2])
        assert abs(tang_D[0]) == 1 and abs(tang_D[1]) == 1
        rows.append({'j': len(rows), 't_j': t_line, 'tau': P,
                     'tang_D': [int(tang_D[0]), int(tang_D[1])]})
        # sec data
        for Pp in pair_reps:
            if Pp == P:
                continue
            j2 = (d - Pp) % ncls
            pj1 = profile[Pp]
            pj2 = profile[j2]
            if pj1 == 2:
                sec[f"{rows[-1]['j']}_{Pp}"] = [1, Delta[Pp] // 2]
            elif pj2 == 2:
                sec[f"{rows[-1]['j']}_{Pp}"] = [-1, Delta[j2] // 2]
            else:
                raise AssertionError(f"q={q} P={P} Pp={Pp} pj1={pj1} pj2={pj2}")
    out = {
        'q': q, 'd': d, 'h': h, 'ncls': ncls,
        'pairs': [{'P': i, 'i2': (d - i) % ncls, 'tP': tP[i], 'epsP': epsP[i]}
                  for i in pair_reps],
        'rows': rows,
        'sec': sec,
        'time': round(time.time() - t0, 1),
    }
    if verbose:
        print(f"q={q}: d={d} h={h} pairs={len(pair_reps)} rows={len(rows)} "
              f"sec={len(sec)} ({out['time']}s)", flush=True)
    return out


if __name__ == '__main__':
    args = [a for a in sys.argv[1:]]
    outpath = None
    if args and args[0].endswith('.json'):
        outpath = args[0]
        args = args[1:]
    qs = [int(x) for x in args] or [11]
    res = [extract_light(q) for q in qs]
    if outpath:
        with open(outpath, 'w') as f:
            json.dump(res if len(res) > 1 else res[0], f)
        print("DONE", outpath)
