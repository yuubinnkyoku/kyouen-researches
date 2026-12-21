"""Mod-2 reduction of the m-ovoid line system.

A 3-ovoid S satisfies A x = 3*1 with x in {0,1}^n, where A is the point-line
incidence matrix of W(3,q) (n lines x n points, n = (q+1)(q^2+1)).  Reducing
mod 2 gives A x = 1 over GF(2).  So if that GF(2) system has no solution, no
odd m-ovoid exists at all.  Solvability proves nothing.
"""
import json
import sys

from geom import make


def gf2_solve(rows_eq, n_rhs):
    """Rows are (mask, rhs).  Returns (consistent, rank, solution_mask or None)."""
    piv = {}          # pivot column -> (mask, rhs)
    for mask, rhs in rows_eq:
        m, r = mask, rhs
        while m:
            c = m.bit_length() - 1
            if c in piv:
                pm, pr = piv[c]
                m ^= pm
                r ^= pr
            else:
                # normalise: eliminate this pivot from existing rows is not needed
                piv[c] = (m, r)
                break
        else:
            if r:
                return False, len(piv), None
    rank = len(piv)
    # back-substitute for an arbitrary solution: free vars = 0
    x = 0
    for c in sorted(piv, reverse=True):
        m, r = piv[c]
        # m has highest bit c and possibly lower bits already solved
        low = m & ((1 << c) - 1)
        val = r ^ ((low & x).bit_count() & 1)
        if val:
            x |= 1 << c
    return True, rank, x


def run(q):
    pts, idx, lines, _ = make(q)
    n = len(pts)
    assert len(lines) == n
    eqs = []
    for L in lines:
        mask = 0
        for p in L:
            mask |= 1 << idx[p]
        eqs.append(mask)
    # consistency of A x = 1 : append rhs bit as column n
    rows = [(mask, 1) for mask in eqs]
    ok, rank, x = gf2_solve(rows, n)
    # also rank of A alone mod 2
    rows0 = [(mask, 0) for mask in eqs]
    _, rank_A, _ = gf2_solve(rows0, n)
    # verify the returned solution really satisfies the system
    verified = None
    if ok:
        verified = all(((mask & x).bit_count() & 1) == 1 for mask in eqs)
    out = {
        "q": q, "n_points": n, "n_lines": len(lines),
        "rank_A_mod2": rank_A, "rank_augmented": rank,
        "ones_in_colspace_mod2": ok,
        "solution_weight": None if x is None else x.bit_count(),
        "solution_verified": verified,
        "odd_m_obstructed_mod2": not ok,
    }
    return out


if __name__ == "__main__":
    res = [run(int(a)) for a in sys.argv[1:]] or [run(q) for q in (3, 5, 7)]
    print(json.dumps(res, indent=1))
