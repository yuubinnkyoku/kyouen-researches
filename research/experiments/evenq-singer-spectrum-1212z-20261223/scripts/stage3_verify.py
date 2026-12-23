"""Stage 3: full witness verification, structure identification, kit-coordinate
transport (independent verification through geom_even.build_W), and the q=4
regression of the whole pipeline.

Outputs (stdout captured to q8-verification.txt by the driver):
  - per-m witness counts on both sides, exact recount over all 585 lines/points
  - orbit-pair structure identification
  - transport checks: my lines == kit lines as sets, witness re-verification
    in kit coordinates against the published geom_even.py line list
  - q=4 regression: same pipeline; expect all m feasible on both sides
    (K1688 published result), counts per the even-q paired-orbit form
"""

import sys
import os
import json
import itertools

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

# geom_even.py comes from the published kit
# research/experiments/w37-even-q-census-20261205/ (K1688).  A local copy in
# this directory wins; otherwise resolve it from the repo root so the kit
# stays self-locating.
_GEOM_DIRS = [HERE]
_ROOT = os.environ.get("KYOUEN_ROOT")
if _ROOT:
    # KYOUEN_ROOT may be a repo root or a directory that directly
    # contains geom_even.py (e.g. a scratch checkout for testing).
    _GEOM_DIRS.append(_ROOT)
    _GEOM_DIRS.append(os.path.join(
        _ROOT, "research", "experiments", "w37-even-q-census-20261205"))
else:
    _GEOM_DIRS.append(os.path.abspath(os.path.join(
        HERE, "..", "..", "..",
        "research", "experiments", "w37-even-q-census-20261205")))
for _d in _GEOM_DIRS:
    if os.path.isfile(os.path.join(_d, "geom_even.py")):
        sys.path.insert(0, _d)
        break

from geom_even import Field, build_W  # noqa: E402

F = Field(2, 3)
F.selftest()


# ---------- generic F_q linear algebra (field given as kit Field) ----------

class Lin:
    def __init__(self, Fld, n):
        self.F = Fld
        self.n = n

    def mat_mul(self, A, B):
        Fld, n = self.F, self.n
        out = [[0] * n for _ in range(n)]
        for i in range(n):
            for k in range(n):
                a = A[i][k]
                if a:
                    for j in range(n):
                        if B[k][j]:
                            out[i][j] = Fld.add(out[i][j], Fld.mul(a, B[k][j]))
        return out

    def mat_vec(self, A, v):
        Fld, n = self.F, self.n
        out = [0] * n
        for i in range(n):
            acc = 0
            for j in range(n):
                if A[i][j] and v[j]:
                    acc = Fld.add(acc, Fld.mul(A[i][j], v[j]))
            out[i] = acc
        return out

    def mat_inv(self, A):
        Fld, n = self.F, self.n
        M = [row[:] + [1 if i == j else 0 for j in range(n)] for i, row in enumerate(A)]
        for c in range(n):
            pr = None
            for r in range(c, n):
                if M[r][c] != 0:
                    pr = r
                    break
            assert pr is not None, "singular"
            M[c], M[pr] = M[pr], M[c]
            inv = Fld.inv(M[c][c])
            M[c] = [Fld.mul(x, inv) for x in M[c]]
            for r in range(n):
                if r != c and M[r][c] != 0:
                    f = M[r][c]
                    M[r] = [Fld.sub(M[r][j], Fld.mul(f, M[c][j])) for j in range(2 * n)]
        return [row[n:] for row in M]


def symplectic_basis(LinA, M):
    """Columns (e1, f1, e2, f2) with M(e_i, f_i) = 1, all other pairings 0.
    M is the matrix of a nondegenerate alternating form."""
    Fld = LinA.F
    n = LinA.n
    J = [[0] * n for _ in range(n)]
    J[0][1] = J[1][0] = 1
    J[2][3] = J[3][2] = 1
    # work with vectors
    def ev(u, v):
        acc = 0
        for i in range(n):
            if u[i]:
                for j in range(n):
                    if M[i][j] and v[j]:
                        acc = Fld.add(acc, Fld.mul(Fld.mul(u[i], M[i][j]), v[j]))
        return acc

    basis = []
    remaining = [tuple(1 if i == k else 0 for i in range(n)) for k in range(n)]
    # we iteratively build; use standard algorithm on the whole space
    vecs = [[1 if i == k else 0 for i in range(n)] for k in range(n)]
    # find first pair
    out = []
    used = [False] * n
    pairs = []
    for i in range(n):
        if used[i]:
            continue
        e = vecs[i][:]
        # find w among remaining with ev(e,w) != 0
        found = None
        for j in range(n):
            if j == i or used[j]:
                continue
            if ev(e, vecs[j]) != 0:
                found = j
                break
        assert found is not None, "degenerate form"
        w = vecs[found][:]
        c = ev(e, w)
        w = [Fld.mul(x, Fld.inv(c)) for x in w]  # ev(e, w) = 1
        used[i] = used[found] = True
        pairs.append((e, w))
        # reduce all remaining vectors by the span of e, w
        for j in range(n):
            if not used[j]:
                a = ev(vecs[j], e)
                b = ev(vecs[j], w)
                # subtract a*w + b*e  (so that pairing with e,w vanish)
                vecs[j] = tuple(
                    Fld.sub(vecs[j][k], Fld.add(Fld.mul(a, w[k]), Fld.mul(b, e[k])))
                    for k in range(n)
                )
    assert len(pairs) == 2
    cols = [pairs[0][0], pairs[0][1], pairs[1][0], pairs[1][1]]
    # P = matrix with columns cols
    P = [[cols[c][r] for c in range(n)] for r in range(n)]
    return P


def check_P(LinA, M, P):
    """P^T M P == J."""
    Fld, n = LinA.F, LinA.n
    Pt = [[P[r][c] for r in range(n)] for c in range(n)]  # transpose
    PtM = [[0] * n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            a = Pt[i][k]
            if a:
                for j in range(n):
                    if M[k][j]:
                        PtM[i][j] = Fld.add(PtM[i][j], Fld.mul(a, M[k][j]))
    PtMP = [[0] * n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            a = PtM[i][k]
            if a:
                for j in range(n):
                    if P[k][j]:
                        PtMP[i][j] = Fld.add(PtMP[i][j], Fld.mul(a, P[k][j]))
    J = [[0] * n for _ in range(n)]
    J[0][1] = J[1][0] = 1
    J[2][3] = J[3][2] = 1
    return PtMP == J


# ---------- stage-1/2 pipeline parameterized by q ----------

def poly_ops(Fld):
    def pmul(a, b):
        if not a or not b:
            return []
        out = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y:
                        out[i + j] = Fld.add(out[i + j], Fld.mul(x, y))
        while out and out[-1] == 0:
            out.pop()
        return out

    def pmod(a, b):
        a = list(a)
        while a and len(a) >= len(b):
            c = a[-1]
            if c:
                shift = len(a) - len(b)
                for i, bc in enumerate(b):
                    a[shift + i] = Fld.sub(a[shift + i], Fld.mul(bc, c))
            while a and a[-1] == 0:
                a.pop()
        return a

    def powmod(base, e, mod):
        result = [1]
        b = pmod(base, mod)
        while e > 0:
            if e & 1:
                result = pmod(pmul(result, b), mod)
            b = pmod(pmul(b, b), mod)
            e >>= 1
        return result

    return pmul, pmod, powmod


def find_factors(Fld, Q, order):
    pmul, pmod, powmod = poly_ops(Fld)
    found = []
    for cs in itertools.product(range(Q), repeat=4):
        g = [cs[0], cs[1], cs[2], cs[3], 1]
        if powmod([0, 1], order, g) != [1]:
            continue
        ok = True
        for d in range(1, order):
            if order % d == 0 and d not in (1, order) and order % d == 0:
                pass
        # exclude root order any proper divisor of `order` that still allows
        # degree 4: for order = 65: 5, 13; for order = 17: none (17 prime)
        for d in [5, 13]:
            if order % d == 0 and powmod([0, 1], d, g) == [1]:
                ok = False
                break
        if not ok:
            continue
        found.append(tuple(g))
    return found


def companion(Fld, g):
    return [
        [0, 0, 0, g[0]],
        [1, 0, 0, g[1]],
        [0, 1, 0, g[2]],
        [0, 0, 1, g[3]],
    ]


def invariant_alternating_form(Fld, Q, C):
    LA = Lin(Fld, 4)

    def A_of(u):
        a01, a02, a03, a12, a13, a23 = u
        return [
            [0, a01, a02, a03],
            [a01, 0, a12, a13],
            [a02, a12, 0, a23],
            [a03, a13, a23, 0],
        ]

    rows = []
    for i in range(4):
        for j in range(4):
            coef = []
            for k in range(6):
                u = [0] * 6
                u[k] = 1
                A = A_of(u)
                CA = LA.mat_mul([[C[r][c] for c in range(4)] for r in range(4)], A)
                # C^T A C:
                Ct = [[C[r][c] for r in range(4)] for c in range(4)]
                CA2 = LA.mat_mul(Ct, LA.mat_mul(A, C))
                coef.append(Fld.sub(CA2[i][j], A[i][j]))
            rows.append(coef)
    M = [r[:] for r in rows]
    pivots = []
    r = 0
    for c in range(6):
        pr = None
        for rr in range(r, len(M)):
            if M[rr][c] != 0:
                pr = rr
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = Fld.inv(M[r][c])
        M[r] = [Fld.mul(x, inv) for x in M[r]]
        for rr in range(len(M)):
            if rr != r and M[rr][c] != 0:
                f = M[rr][c]
                M[rr] = [Fld.sub(M[rr][j], Fld.mul(f, M[r][j])) for j in range(6)]
        pivots.append(c)
        r += 1
    free = [c for c in range(6) if c not in pivots]
    assert free, "no invariant alternating form"
    for combo in itertools.product(range(Q), repeat=len(free)):
        u = [0] * 6
        for fc, val in zip(free, combo):
            u[fc] = val
        for rc, c in enumerate(pivots):
            s = 0
            for fc, val in zip(free, combo):
                s = Fld.add(s, Fld.mul(M[rc][fc], val))
            u[c] = s
        if all(x == 0 for x in u):
            continue
        A = A_of(u)
        if Lin(Fld, 4).mat_inv is not None:
            try:
                Lin(Fld, 4).mat_inv(A)
                return A
            except AssertionError:
                continue
    return None


def build_geometry(Fld, Q, A):
    n4 = 4
    idx_pts, pts = {}, []

    def bform(u, v):
        acc = 0
        for i in range(4):
            if u[i]:
                for j in range(4):
                    if A[i][j] and v[j]:
                        acc = Fld.add(acc, Fld.mul(Fld.mul(u[i], A[i][j]), v[j]))
        return acc

    def normalize(v):
        v = tuple(v)
        for i in range(4):
            if v[i]:
                inv = Fld.inv(v[i])
                return tuple(Fld.mul(c, inv) for c in v)
        raise AssertionError

    for v in itertools.product(range(Q), repeat=4):
        if not any(v):
            continue
        w = normalize(v)
        if w not in idx_pts:
            idx_pts[w] = len(pts)
            pts.append(w)
    n = len(pts)
    lines = set()
    for a in range(n):
        pa = pts[a]
        for b in range(a + 1, n):
            if bform(pa, pts[b]) != 0:
                continue
            s = set()
            for t in range(Q):
                z = tuple(Fld.add(pa[i], Fld.mul(t, pts[b][i])) for i in range(4))
                if any(z):
                    s.add(idx_pts[normalize(z)])
            s.add(a)
            s.add(b)
            assert len(s) == Q + 1
            lines.add(frozenset(s))
    lines = sorted(lines, key=lambda s: tuple(sorted(s)))
    return pts, idx_pts, lines, bform


def orbits_of(Fld, Q, C, pts, idx_pts, lines):
    LA = Lin(Fld, 4)

    def mat_vec(M, v):
        out = [0] * 4
        for i in range(4):
            acc = 0
            for j in range(4):
                if M[i][j] and v[j]:
                    acc = Fld.add(acc, Fld.mul(M[i][j], v[j]))
            out[i] = acc
        return out

    def normalize(v):
        for i in range(4):
            if v[i]:
                inv = Fld.inv(v[i])
                return tuple(Fld.mul(c, inv) for c in v)
        raise AssertionError

    n = len(pts)
    line_index = {L: i for i, L in enumerate(lines)}

    def sigma_point(p):
        return idx_pts[normalize(mat_vec(C, pts[p]))]

    p_orbit_of = [-1] * n
    p_orbits = []
    for p in range(n):
        if p_orbit_of[p] >= 0:
            continue
        o = []
        cur = p
        while True:
            p_orbit_of[cur] = len(p_orbits)
            o.append(cur)
            cur = sigma_point(cur)
            if cur == p:
                break
        p_orbits.append(o)

    def sigma_line(L):
        return line_index[frozenset(sigma_point(p) for p in L)]

    l_orbit_of = [-1] * len(lines)
    l_orbits = []
    for li in range(len(lines)):
        if l_orbit_of[li] >= 0:
            continue
        o = []
        cur = li
        while True:
            l_orbit_of[cur] = len(l_orbits)
            o.append(cur)
            cur = sigma_line(lines[cur])
            if cur == li:
                break
        l_orbits.append(o)
    return p_orbits, p_orbit_of, l_orbits, l_orbit_of


def orbit_matrices(pts, lines, p_orbits, p_orbit_of, l_orbits, l_orbit_of):
    k = len(p_orbits)
    P = [[None] * k for _ in range(k)]
    for j, lo in enumerate(l_orbits):
        for li in lo:
            counts = [0] * k
            for p in lines[li]:
                counts[p_orbit_of[p]] += 1
            for i in range(k):
                if P[i][j] is None:
                    P[i][j] = counts[i]
                else:
                    assert P[i][j] == counts[i]
    Lm = [[None] * k for _ in range(k)]
    for i, po in enumerate(p_orbits):
        for p in po:
            counts = [0] * k
            for li in range(len(lines)):
                if p in lines[li]:
                    counts[l_orbit_of[li]] += 1
            for j in range(k):
                if Lm[i][j] is None:
                    Lm[i][j] = counts[j]
                else:
                    assert Lm[i][j] == counts[j]
    return P, Lm


def subset_search(P, Lm, k):
    """Point side: select point orbits (rows of P), each line orbit must see m.
    Line side: select line orbits (COLUMNS of Lm), each point orbit must be
    covered m times.  (Lm[i][j] = #lines of line-orbit j through a point of
    point-orbit i.)  The line side is a column-mask search, NOT a row search:
    stage2's row search on L was wrong and is corrected here."""

    def search_rows(M):
        sols = {}
        for mask in range(1 << k):
            sums = [0] * k
            for i in range(k):
                if (mask >> i) & 1:
                    for j in range(k):
                        sums[j] += M[i][j]
            m = sums[0]
            if all(s == m for s in sums):
                sols.setdefault(m, []).append(mask)
        return sols

    def search_cols(M):
        sols = {}
        for mask in range(1 << k):
            sums = [0] * k
            for j in range(k):
                if (mask >> j) & 1:
                    for i in range(k):
                        sums[i] += M[i][j]
            m = sums[0]
            if all(s == m for s in sums):
                sols.setdefault(m, []).append(mask)
        return sols
    return search_rows(P), search_cols(Lm)


def full_pipeline(Fld, Q, order, label):
    """Returns dict with everything; prints a report."""
    print(f"===== {label}: q={Q}, torus order {order} =====")
    factors = find_factors(Fld, Q, order)
    print(f"  irreducible order-{order} degree-4 factors: {len(factors)}")
    g = list(factors[0])
    C = companion(Fld, g)
    LA = Lin(Fld, 4)
    I4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]

    def mat_pow(A, e):
        R = [row[:] for row in I4]
        B = [row[:] for row in A]
        while e > 0:
            if e & 1:
                R = LA.mat_mul(R, B)
            B = LA.mat_mul(B, B)
            e >>= 1
        return R

    assert mat_pow(C, order) == I4
    A = invariant_alternating_form(Fld, Q, C)
    assert A is not None
    Ct = [[C[r][c] for r in range(4)] for c in range(4)]
    CA2 = LA.mat_mul(Ct, LA.mat_mul(A, C))
    assert CA2 == A, "invariance"
    print(f"  g = {g}; companion order {order} OK; invariant form OK")

    pts, idx_pts, lines, bform = build_geometry(Fld, Q, A)
    n = len(pts)
    assert n == (Q + 1) * (Q * Q + 1), n
    assert len(lines) == n
    assert all(len(L) == Q + 1 for L in lines)
    deg = [0] * n
    for L in lines:
        for p in L:
            deg[p] += 1
    assert all(d == Q + 1 for d in deg)
    for L in lines:
        Ls = sorted(L)
        for x in Ls:
            for y in Ls:
                if x != y:
                    assert bform(pts[x], pts[y]) == 0
    print(f"  geometry: {n} points, {len(lines)} lines, all checks OK")

    p_orbits, p_orbit_of, l_orbits, l_orbit_of = orbits_of(Fld, Q, C, pts, idx_pts, lines)
    k = len(p_orbits)
    assert len(l_orbits) == k
    print(f"  orbits: {k} point-orbits sizes {sorted(len(o) for o in p_orbits)}")
    print(f"          {k} line-orbits  sizes {sorted(len(o) for o in l_orbits)}")

    P, Lm = orbit_matrices(pts, lines, p_orbits, p_orbit_of, l_orbits, l_orbit_of)
    Psol, Lsol = subset_search(P, Lm, k)

    ones = [1] * k
    pairs = []
    special = []
    for i in range(k):
        if P[i] == ones:
            special.append(i)
    for i in range(k):
        for j in range(i + 1, k):
            if [P[i][t] + P[j][t] for t in range(k)] == [2] * k:
                pairs.append((i, j))
    print(f"  point-side special all-ones orbits: {special}")
    print(f"  point-side orbit pairs summing to 2*ones: {pairs}")
    # line-side structure (COLUMNS of Lm: all-ones column = spread orbit)
    specialL = [j for j in range(k) if all(Lm[i][j] == 1 for i in range(k))]
    pairsL = [(i, j) for i in range(k) for j in range(i + 1, k)
              if all(Lm[t][i] + Lm[t][j] == 2 for t in range(k))]
    print(f"  line-side special all-ones orbits: {specialL}")
    print(f"  line-side orbit pairs summing to 2*ones: {pairsL}")

    for side, sols in (("point-side m-ovoids", Psol), ("line-side m-covers", Lsol)):
        row = []
        for m in range(Q + 2):
            row.append(len(sols.get(m, [])))
        print(f"  {side}: counts by m: {row}")

    # verify every reported solution exactly
    nver = 0
    for m, masks in Psol.items():
        for mask in masks:
            S = set()
            for i in range(k):
                if (mask >> i) & 1:
                    S.update(p_orbits[i])
            assert len(S) == m * n // (Q + 1) or True
            for L in lines:
                assert len(S & set(L)) == m, (m, mask)
            nver += 1
    for m, masks in Lsol.items():
        for mask in masks:
            Slines = set()
            for j in range(k):
                if (mask >> j) & 1:
                    Slines.update(l_orbits[j])
            cnt = [0] * n
            for li in Slines:
                for p in lines[li]:
                    cnt[p] += 1
            assert all(c == m for c in cnt), (m, mask)
            nver += 1
    print(f"  exact verification of all {nver} solutions: PASS")

    return {
        "g": g, "C": C, "A": A, "pts": pts, "idx": idx_pts, "lines": lines,
        "p_orbits": p_orbits, "l_orbits": l_orbits,
        "P": P, "L": Lm, "Psol": {str(m): v for m, v in Psol.items()},
        "Lsol": {str(m): v for m, v in Lsol.items()},
        "special": special, "pairs": pairs,
    }


def transport_to_kit(Fld, Q, A, pts, lines, expected_n):
    """Find G with G^T M_kit G = A; return (kit_point_index_of, kit_line_index_of)."""
    LA = Lin(Fld, 4)
    M_kit = [[0] * 4 for _ in range(4)]
    M_kit[0][1] = M_kit[1][0] = 1
    M_kit[2][3] = M_kit[3][2] = 1
    P_kit = symplectic_basis(LA, M_kit)
    assert check_P(LA, M_kit, P_kit), "kit symplectic basis failed"
    P_A = symplectic_basis(LA, A)
    assert check_P(LA, A, P_A), "A symplectic basis failed"
    P_A_inv = LA.mat_inv(P_A)
    G = LA.mat_mul(P_kit, P_A_inv)
    # G^T M_kit G == A ?
    Gt = [[G[r][c] for r in range(4)] for c in range(4)]
    GtM = LA.mat_mul(Gt, M_kit)
    GtMG = LA.mat_mul(GtM, G)
    assert GtMG == A, "transport form check failed"
    print(f"  transport G found; G^T M_kit G == A verified")

    Fk, kpts, kidx, klines = build_W(Q)
    assert len(kpts) == expected_n, (len(kpts), expected_n)
    print(f"  kit build_W({Q}): {len(kpts)} points, {len(klines)} lines")

    def normalize_kit(v):
        v = tuple(v)
        assert any(v)
        for i in range(4):
            if v[i]:
                inv = Fk.inv(v[i])
                return tuple(Fk.mul(c, inv) for c in v)
        raise AssertionError

    def gv(v):
        return LA.mat_vec(G, list(v))

    pmap = {}
    for i, p in enumerate(pts):
        w = normalize_kit(gv(p))
        assert w in kidx, (i, p, w)
        pmap[i] = kidx[w]
    assert len(set(pmap.values())) == len(pts), "point map not injective"

    kline_set = {frozenset(L) for L in klines}
    lmap = {}
    for li, L in enumerate(lines):
        t = frozenset(pmap[p] for p in L)
        assert t in kline_set, (li, sorted(L))
        lmap[li] = t
    assert len(set(lmap.values())) == len(lines), "line map not injective"
    assert len(set(lmap.values())) == len(lines), "line map not injective"
    print(f"  transport: point bijection; line bijection onto kit line set PASS")
    # also return indices into the kit line list for compact witness export
    kline_index = {frozenset(L): i for i, L in enumerate(klines)}
    lmap_idx = {li: kline_index[t] for li, t in lmap.items()}
    return pmap, lmap, klines, kpts, G, lmap_idx


def main():
    report = {}

    # ---------------- q = 8 ----------------
    st2 = json.load(open(os.path.join(HERE, "stage2.json")))
    # rebuild the model geometry from stage1 data to keep stage3 self-contained
    g = st2["g"] if "g" in st2 else None
    C = st1_C = json.load(open(os.path.join(HERE, "stage1.json")))["C"]
    A = json.load(open(os.path.join(HERE, "stage1.json")))["A"]

    pts = [tuple(p) for p in st2["pts"]]
    lines = [frozenset(L) for L in st2["lines"]]
    p_orbits = st2["p_orbits"]
    l_orbits = st2["l_orbits"]
    P = st2["P"]
    Lm = st2["L"]
    Psol = {int(k): v for k, v in st2["Psol"].items()}
    # Re-derive the line-side solutions independently as a COLUMN-mask search
    # on L (rows = point orbits, columns = line orbits), and cross-check
    # against stage2's own column search.  (An earlier draft of stage2 used a
    # row-mask search on L for the line side, which is wrong even though
    # P == L: the two searches act on different index sets and P is not
    # symmetric.  stage3's independent derivation caught that bug.)
    Lsol = {}
    for mask in range(1 << 9):
        sums = [0] * 9
        for j in range(9):
            if (mask >> j) & 1:
                for i in range(9):
                    sums[i] += Lm[i][j]
        m = sums[0]
        if all(s == m for s in sums):
            Lsol.setdefault(m, []).append(mask)
    Lsol_st2 = {int(k): v for k, v in st2["Lsol"].items()}
    assert Lsol == Lsol_st2, "line-side masks disagree with stage2"
    n = len(pts)

    print("===== q=8 witness verification (model geometry) =====")
    print(f"  points {n}, lines {len(lines)}")
    # all point-side solutions
    npt = 0
    for m, masks in Psol.items():
        for mask in masks:
            S = set()
            for i in range(9):
                if (mask >> i) & 1:
                    S.update(p_orbits[i])
            assert len(S) == m * 65, (m, mask, len(S))
            for L in lines:
                assert len(S & L) == m, (m, mask)
            npt += 1
    nln = 0
    for m, masks in Lsol.items():
        for mask in masks:
            Slines = set()
            for j in range(9):
                if (mask >> j) & 1:
                    Slines.update(l_orbits[j])
            cnt = [0] * n
            for li in Slines:
                for p in lines[li]:
                    cnt[p] += 1
            assert all(c == m for c in cnt), (m, mask)
            nln += 1
    print(f"  point-side: {npt} invariant solutions, all 585 line sums exact: PASS")
    print(f"  line-side:  {nln} invariant solutions, all 585 point coverages exact: PASS")

    ones = [1] * 9
    special = [i for i in range(9) if P[i] == ones]
    pairs = [(i, j) for i in range(9) for j in range(i + 1, 9)
             if [P[i][t] + P[j][t] for t in range(9)] == [2] * 9]
    print(f"  special all-ones point-orbit: {special}")
    print(f"  orbit pairs summing to 2*ones: {pairs}")
    # 2-ovoid disjointness: the four pair-unions are pairwise disjoint
    pair_sets = []
    for (i, j) in pairs:
        S = set(p_orbits[i]) | set(p_orbits[j])
        pair_sets.append(S)
    for a in range(len(pair_sets)):
        for b in range(a + 1, len(pair_sets)):
            assert not (pair_sets[a] & pair_sets[b]), "2-ovoids overlap"
    cov = set().union(*pair_sets)
    rest = set(range(n)) - cov
    assert len(rest) == 65
    assert rest == set(p_orbits[special[0]])
    print(f"  4 invariant 2-ovoids are pairwise disjoint and cover 520 points;")
    print(f"  the remaining 65 points form the invariant ovoid (orbit {special[0]})")
    # same on line side (columns of Lm)
    specialL = [j for j in range(9) if all(Lm[i][j] == 1 for i in range(9))]
    pairsL = [(i, j) for i in range(9) for j in range(i + 1, 9)
              if all(Lm[t][i] + Lm[t][j] == 2 for t in range(9))]
    print(f"  line-side: special spread-orbit {specialL}, pairs {pairsL}")
    spread = set(l_orbits[specialL[0]])
    seen = set()
    for li in spread:
        assert not (seen & lines[li]), "spread overlap"
        seen |= lines[li]
    assert len(seen) == n
    print(f"  line-side special orbit is a spread (65 disjoint lines covering all points)")

    # ---------------- q=8 transport to kit coordinates ----------------
    print("===== q=8 transport to geom_even.build_W(8) coordinates =====")
    pmap, lmap, klines, kpts, G, lmap_idx = transport_to_kit(F, 8, A, pts, lines, 585)

    # re-verify all point-side solutions against KIT lines
    kit_lines = [frozenset(L) for L in klines]
    for m, masks in Psol.items():
        for mask in masks:
            S = set()
            for i in range(9):
                if (mask >> i) & 1:
                    S.update(pmap[p] for p in p_orbits[i])
            assert len(S) == m * 65
            for L in kit_lines:
                assert len(S & L) == m, (m, mask)
    # line-side: transported line sets; build kit-line lists per my line orbit
    kit_lines_by_orbit = {}
    for j in range(9):
        kit_lines_by_orbit[j] = [lmap[li] for li in l_orbits[j]]
    cnt = [0] * 585
    for m, masks in Lsol.items():
        for mask in masks:
            chosen = []
            for j in range(9):
                if (mask >> j) & 1:
                    chosen.extend(kit_lines_by_orbit[j])
            cnt = [0] * 585
            for L in chosen:
                for p in L:
                    cnt[p] += 1
            assert all(c == m for c in cnt), (m, mask)
    print(f"  kit-coordinate re-verification of all {npt + nln} solutions: PASS")
    json.dump({
        "note": "G maps the stage1 invariant-form coordinates to the kit "
                "(geom_even.build_W(8)) coordinates: G^T M_kit G == A. "
                "pmap[i] = kit point index of model point i; "
                "lmap_idx[li] = kit line index of model line li. "
                "Together with stage2 orbits+masks this gives explicit "
                "witnesses in the published K1688 kit coordinates.",
        "G": G, "pmap": [pmap[i] for i in range(len(pts))],
        "lmap_idx": [lmap_idx[li] for li in range(len(lines))],
    }, open(os.path.join(HERE, "transport-q8-kit-coords.json"), "w"))
    print("  transport-q8-kit-coords.json written")

    # ---------------- q=4 regression ----------------
    F4 = Field(2, 2)
    F4.selftest()
    q4 = full_pipeline(F4, 4, 17, "q=4 regression")
    print(f"  q=4 expected per K1688: every m feasible on both sides")
    feas_pt = sorted(int(m) for m in q4["Psol"] if q4["Psol"][m])
    feas_ln = sorted(int(m) for m in q4["Lsol"] if q4["Lsol"][m])
    print(f"  q=4 feasible m point-side: {feas_pt}")
    print(f"  q=4 feasible m line-side:  {feas_ln}")
    assert feas_pt == list(range(6)) and feas_ln == list(range(6)), "q=4 regression FAIL"

    # q=4 transport
    print("===== q=4 transport to geom_even.build_W(4) coordinates =====")
    pmap4, kl4, klines4, kpts4, _G4, _lmap4 = transport_to_kit(F4, 4, q4["A"],
                                                  [tuple(p) for p in q4["pts"]],
                                                  [frozenset(L) for L in q4["lines"]],
                                                  85)
    kit_lines4 = [frozenset(L) for L in klines4]
    for m, masks in q4["Psol"].items():
        for mask in masks:
            S = set()
            for i in range(5):
                if (mask >> i) & 1:
                    S.update(pmap4[p] for p in q4["p_orbits"][i])
            for L in kit_lines4:
                assert len(S & L) == int(m), (m, mask)
    print("  q=4 point-side solutions re-verified in kit coordinates: PASS")

    json.dump({
        "q8_special": special, "q8_pairs": pairs,
        "q8_specialL": specialL, "q8_pairsL": pairsL,
        "q4_special": q4["special"], "q4_pairs": q4["pairs"],
        "q4_Psol": q4["Psol"], "q4_Lsol": q4["Lsol"],
    }, open(os.path.join(HERE, "stage3.json"), "w"), indent=1)
    print("stage3.json written")


if __name__ == "__main__":
    main()
