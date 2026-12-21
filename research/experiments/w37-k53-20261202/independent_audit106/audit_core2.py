"""Audit core v2: fast enumeration of ALL projective lines of PG(3,int) via RREF of 2x4 bases."""
import itertools
import numpy as np

J4 = np.array([[0, 1, 0, 0],
               [-1, 0, 0, 0],
               [0, 0, 0, 1],
               [0, 0, -1, 0]], dtype=np.int64)


class W3q:
    def __init__(self, q):
        self.q = q
        pts = []
        for v in itertools.product(range(q), repeat=4):
            if all(c == 0 for c in v):
                continue
            first = next(c for c in v if c != 0)
            inv = pow(int(first), q - 2, q)
            w = tuple(int(c) * inv % q for c in v)
            if w not in pts:
                pts.append(w)
        pts.sort()
        self.pts = pts
        self.n = len(pts)
        self.pidx = {p: i for i, p in enumerate(pts)}
        self.X = np.array(pts, dtype=np.int64)
        self.B = (self.X @ J4 @ self.X.T) % q
        self.perp = [np.nonzero(self.B[i] == 0)[0].tolist() for i in range(self.n)]
        self.A = np.zeros((self.n, self.n), dtype=np.int64)
        for i in range(self.n):
            self.A[i, self.perp[i]] = 1
        np.fill_diagonal(self.A, 0)

        # --- all projective lines via RREF of 2x4 matrices
        def rref2(u, v, q):
            a = [list(u), list(v)]
            piv = []
            row = 0
            for col in range(4):
                p = None
                for r in range(row, 2):
                    if a[r][col] % q:
                        p = r
                        break
                if p is None:
                    continue
                a[row], a[p] = a[p], a[row]
                inv = pow(int(a[row][col]), q - 2, q)
                a[row] = [c * inv % q for c in a[row]]
                for r in range(2):
                    if r != row and a[r][col] % q:
                        f = a[r][col]
                        a[r] = [(a[r][k] - f * a[row][k]) % q for k in range(4)]
                piv.append(col)
                row += 1
                if row == 2:
                    break
            return tuple(tuple(x) for x in a)

        lines = {}
        for i in range(self.n):
            for j in range(i + 1, self.n):
                key = rref2(self.X[i], self.X[j], q)
                if key in lines:
                    continue
                b1, b2 = key
                span = set()
                for a in range(q):
                    for b in range(q):
                        if a == 0 and b == 0:
                            continue
                        v = [(a * b1[k] + b * b2[k]) % q for k in range(4)]
                        first = next(c for c in v if c)
                        inv = pow(int(first), q - 2, q)
                        span.add(self.pidx[tuple(int(c) * inv % q for c in v)])
                lines[key] = sorted(span)
        self.all_lines = list(lines.values())
        iso = []
        for key in lines:
            b1, b2 = np.array(key[0]), np.array(key[1])
            if int(b1 @ J4 @ b2) % q == 0:
                iso.append(sorted(lines[key]))
        self.lines = iso
        self.nlines = len(iso)
        self.noniso_lines = [L for L in self.all_lines if L not in set(map(tuple, iso))] if len(iso) < 60 else None
        isoset = {tuple(L) for L in iso}
        self.noniso_lines = [L for L in self.all_lines if tuple(L) not in isoset]
        self.lines_at = [[] for _ in range(self.n)]
        for k, L in enumerate(self.lines):
            for p in L:
                self.lines_at[p].append(k)
        self.inc = np.zeros((self.nlines, self.n), dtype=np.int64)
        for k, L in enumerate(self.lines):
            self.inc[k, L] = 1
        self.inc_all = np.zeros((len(self.all_lines), self.n), dtype=np.int64)
        for k, L in enumerate(self.all_lines):
            self.inc_all[k, L] = 1

    def trace(self, T):
        v = np.zeros(self.n, dtype=np.int64)
        v[list(T)] = 1
        return self.inc @ v

    def perp_counts(self, T):
        v = np.zeros(self.n, dtype=np.int64)
        v[list(T)] = 1
        return self.A @ v + v

    def is_itight(self, T, i):
        T = set(T)
        c = self.perp_counts(T)
        bad = [(p, int(c[p]), i + self.q if p in T else i) for p in range(self.n)
               if c[p] != (i + self.q if p in T else i)]
        return (len(bad) == 0), len(T) == i * (self.q + 1), bad[:5]

    def tight_index(self, T):
        T = set(T)
        if len(T) % (self.q + 1):
            return None
        i = len(T) // (self.q + 1)
        return i if self.is_itight(T, i)[0] else None


def m_ovoid_search(w, m, seed=0, iters=20000, restarts=30):
    """1-flip local search; cost = sum_L (|T cap L| - m)^2 over isotropic lines."""
    rng = np.random.default_rng(seed)
    n, q = w.n, w.q
    target = m * (q * q + 1)
    inc = w.inc                     # (nlines, n) 0/1
    incT = inc.T.astype(np.int64)   # (n, nlines)
    best = (None, 10 ** 9)
    for rs in range(restarts):
        T = np.zeros(n, dtype=bool)
        T[rng.choice(n, size=target, replace=False)] = True
        for it in range(iters):
            cnt = inc @ T.astype(np.int64)
            dev = cnt - m
            cost = int(dev @ dev)
            if cost == 0:
                return np.nonzero(T)[0].tolist(), 0
            # delta for adding p (not in T): +2*sum_{L at p} dev + deg ; for removing p (in T): -2*sum dev + deg
            s = incT @ dev                # (n,) sum of dev over lines at p
            deg = inc.sum(axis=1)         # constant (q+1)
            d_add = 2 * s + deg
            d_rem = -2 * s + deg
            delta = np.where(T, d_rem, d_add)
            delta[T] = d_rem[T]
            # pick best flip, with a little noise and only flips that keep the size
            # size-preserving: need one removal + one addition
            rem = np.where(T)[0]
            add = np.where(~T)[0]
            # choose best removal and best addition greedily
            r_best = rem[np.argmin(delta[rem])]
            a_best = add[np.argmin(delta[add])]
            if delta[r_best] + delta[a_best] < 0 or rng.random() < 0.25:
                T[r_best] = False
                T[a_best] = True
            else:
                # random restart-ish move to escape
                T[rng.choice(rem)] = False
                T[rng.choice(add)] = True
        cnt = inc @ T.astype(np.int64)
        cost = int(np.sum((cnt - m) ** 2))
        if cost < best[1]:
            best = (np.nonzero(T)[0].tolist(), cost)
    return best
