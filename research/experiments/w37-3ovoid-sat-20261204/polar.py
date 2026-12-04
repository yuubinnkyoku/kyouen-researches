"""Polarity of W(3,q): non-isotropic lines, the involution L -> L^perp, and pair enumeration.

For a *non-isotropic* line L (B restricted to L is non-degenerate) the perp L^perp
is again a line and L cap L^perp = 0, so (L, L^perp) is a pair of skew lines.  The
polar-pair theorem (K1579) says an m-ovoid S satisfies

    |S cap L| + |S cap L^perp| = 2m

for every such pair.  That is *implied* by the line conditions, so adding it to a
SAT instance cannot change the answer -- but it can change the search effort a lot.
Nothing here is assumed: both the involution and the identity are checked against
a real witness before use.
"""

from __future__ import annotations

from typing import Dict, List, Sequence, Tuple

from geom_path import FORMS, Geometry

q = None  # set by build()


def _nullspace2(rows: Sequence[Sequence[int]], p: int) -> List[List[int]]:
    """Basis of the nullspace of a 2x4 matrix over F_p (dim 2 expected)."""
    A = [[x % p for x in r] for r in rows]
    piv = []
    r = 0
    for c in range(4):
        if r >= len(A):
            break
        pr = next((i for i in range(r, len(A)) if A[i][c] % p), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        inv = pow(A[r][c], -1, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(A[i][j] - f * A[r][j]) % p for j in range(4)]
        piv.append(c)
        r += 1
    free = [c for c in range(4) if c not in piv]
    basis = []
    for f in free:
        v = [0, 0, 0, 0]
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-A[i][f]) % p
        basis.append(v)
    return basis


def build(qq: int = 7) -> Dict[str, object]:
    global q
    q = qq
    g = Geometry(qq, FORMS["01+23"])
    pts, idx, M = g.points, g.index, g.M
    n = len(pts)

    def B(u, v):
        s = 0
        for a in range(4):
            if u[a]:
                Ma = M[a]
                for c in range(4):
                    s += u[a] * Ma[c] * v[c]
        return s % qq

    # all lines of PG(3,7) = isotropic (from geom) + non-isotropic
    iso = list(g.lines)
    iso_set = set(iso)
    noniso_set: set = set()
    from geom_path import geom as _g

    F = _g.Fp(qq)
    for i in range(n):
        pi = pts[i]
        for j in range(i + 1, n):
            pj = pts[j]
            if B(pi, pj) == 0:
                continue
            L = set()
            for t in range(qq):
                w = tuple((pi[a] + t * pj[a]) % qq for a in range(4))
                L.add(idx[_g._canonical(w, F)])
            L.add(j)
            L = tuple(sorted(L))
            if len(L) != qq + 1 or L in iso_set:
                continue
            noniso_set.add(L)
    noniso = sorted(noniso_set)

    # polarity on non-isotropic lines: L^perp = nullspace of the 2x4 matrix
    perp: Dict[Tuple[int, ...], Tuple[int, ...]] = {}
    for L in noniso:
        u1, u2 = pts[L[0]], pts[L[1]]
        rows = [[B(u, e) for e in _basis()] for u in (u1, u2)]
        basis = _nullspace2(rows, qq)
        S = set()
        for t in range(qq):
            w = tuple((basis[0][a] + t * basis[1][a]) % qq for a in range(4))
            S.add(idx[_g._canonical(w, F)])
        S.add(idx[_g._canonical(tuple(basis[1]), F)])
        key = tuple(sorted(S))
        perp[L] = key

    return {
        "g": g,
        "points": pts,
        "lines": iso,
        "noniso": noniso,
        "perp": perp,
        "noniso_set": noniso_set,
    }


def _basis() -> List[Tuple[int, int, int, int]]:
    return [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]


def polar_pairs(env) -> List[Tuple[Tuple[int, ...], Tuple[int, ...]]]:
    perp, noniso_set = env["perp"], env["noniso_set"]
    pairs, done = [], set()
    for L in env["noniso"]:
        if L in done:
            continue
        M = perp[L]
        assert M in noniso_set, "perp of a non-isotropic line is not a non-isotropic line"
        assert not (set(L) & set(M)), "perp line must be skew to L"
        assert perp[M] == L, "polarity is not an involution"
        pairs.append((L, M))
        done.add(L)
        done.add(M)
    return pairs
