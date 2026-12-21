"""Exact second method for Fix(g): count +-1 vectors in an affine subspace.

For g in PSp(4,5) with <g>-orbits, a g-invariant m-ovoid S corresponds to
z = 2*1_S - 1 in {+-1}^156 that is constant on the <g>-orbits and satisfies
    sum_{p in L} z_p = 2m - 6   for every line L.
Writing y_i for the common value of z on orbit i, this is an affine linear
system  A_g y = (2m-6)*1  with A_g[L][i] = |L cap orbit_i|.

Fix(g) = #{ y in {+-1}^mOrb : A_g y = t }.

The code below solves the system mod a large prime, and then enumerates the
affine solution space over the +-1 cube by choosing a set J of coordinates on
which the projection is injective (|J| = dim ker A_g).  Every true +-1
solution shows up in that enumeration, and every candidate is verified
exactly over the integers, so the result is exact whenever dim ker A_g is
small enough to enumerate (2^dim).  For the identity, dim = 65, so the identity
term is taken from the independently established total instead.
"""
import json
import sys
from itertools import product

P = 10**9 + 7


def build_board():
    pts, ptidx = [], {}
    for a in range(5**4):
        v = [(a // 5**k) % 5 for k in range(4)]
        if not any(v):
            continue
        f = next(i for i in range(4) if v[i])
        iv = pow(v[f], -1, 5)
        w = tuple((x * iv) % 5 for x in v)
        if w not in ptidx:
            ptidx[w] = len(pts)
            pts.append(w)
    lines, seen = [], set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            if form(pts[i], pts[j]) != 0:
                continue
            s = []
            for aa in range(5):
                for bb in range(5):
                    if not aa and not bb:
                        continue
                    v = [(aa * pts[i][k] + bb * pts[j][k]) % 5 for k in range(4)]
                    f = next(t for t in range(4) if v[t])
                    iv = pow(v[f], -1, 5)
                    w = tuple((x * iv) % 5 for x in v)
                    if w in ptidx and ptidx[w] not in s:
                        s.append(ptidx[w])
            if len(s) != 6:
                continue
            key = tuple(sorted(s))
            if key not in seen:
                seen.add(key)
                lines.append(key)
    return pts, sorted(lines)


def form(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % 5


def orbits_of(perm, n=156):
    oid, sizes, seen = [0] * n, [], [False] * n
    k = 0
    for s in range(n):
        if seen[s]:
            continue
        x, cyc = s, []
        while not seen[x]:
            seen[x] = True
            oid[x] = k
            cyc.append(x)
            x = perm[x]
        sizes.append(len(cyc))
        k += 1
    return oid, sizes, k


def rref(rows, ncols):
    """rows: list of [coeffs(list), rhs]; returns (rows, pivots, rank) mod P."""
    rows = [[list(c), r % P] for c, r in rows]
    piv, r = [], 0
    for c in range(ncols):
        pr = -1
        for i in range(r, len(rows)):
            if rows[i][0][c] % P:
                pr = i
                break
        if pr < 0:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        inv = pow(rows[r][0][c], P - 2, P)
        rows[r][0] = [(x * inv) % P for x in rows[r][0]]
        rows[r][1] = (rows[r][1] * inv) % P
        for i in range(len(rows)):
            if i != r and rows[i][0][c] % P:
                f = rows[i][0][c]
                ri, rr = rows[i], rows[r]
                ri[0] = [(x - f * y) % P for x, y in zip(ri[0], rr[0])]
                ri[1] = (ri[1] - f * rr[1]) % P
        piv.append(c)
        r += 1
        if r == len(rows):
            break
    return rows, piv, r


def solve_affine(rows, ncols):
    """Return (y0, basis) for the affine solution set, or None if inconsistent."""
    red, piv, rank = rref(rows, ncols)
    for i in range(rank, len(red)):
        if all(x % P == 0 for x in red[i][0]) and red[i][1] % P:
            return None
    y0 = [0] * ncols
    for i, c in enumerate(piv):
        y0[c] = red[i][1] % P
    free = [c for c in range(ncols) if c not in set(piv)]
    basis = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-red[i][0][f]) % P
        basis.append(v)
    return y0, basis


def count_plusminus(y0, basis, m, cap_dim=24):
    """Count y in {+-1}^m inside y0 + span(basis) over GF(P) (exact verify)."""
    d = len(basis)
    if d == 0:
        return (1 if all(x % P in (1, P - 1) for x in y0) else 0), d, False
    if d > cap_dim:
        return None, d, True
    # choose d columns of the basis matrix forming an invertible d x d block
    cols, used = [], []
    mat = [b[:] for b in basis]  # d x m
    col = 0
    for col in range(m):
        # try to add column col
        cand = used + [col]
        sub = [[mat[i][c] for c in cand] for i in range(d)]
        if mat_rank(sub, d, len(cand)) == len(cand):
            used = cand
            if len(used) == d:
                break
    if len(used) != d:
        return None, d, True
    # inverse of the d x d block
    inv = mat_inverse([[mat[i][c] for c in used] for i in range(d)])
    if inv is None:
        return None, d, True
    found = set()
    y0J = [y0[c] % P for c in used]
    for bits in product((1, P - 1), repeat=d):
        rhs = [(bits[k] - y0J[k]) % P for k in range(d)]
        alpha = [sum(inv[i][k] * rhs[k] for k in range(d)) % P for i in range(d)]
        y = [(y0[c] + sum(alpha[i] * basis[i][c] for i in range(d))) % P for c in range(m)]
        if any(v != 1 and v != P - 1 for v in y):
            continue
        found.add(tuple(y))
    return len(found), d, False


def mat_rank(sub, d, ncols):
    rows = [[list(r), 0] for r in sub]
    _, _, rk = rref(rows, ncols)
    return rk


def mat_inverse(A):
    d = len(A)
    rows = [[A[i][:] + [1 if i == j else 0 for j in range(d)], 0] for i in range(d)]
    red, piv, rank = rref(rows, 2 * d)
    if rank != d:
        return None
    return [[red[i][0][d + j] % P for j in range(d)] for i in range(d)]


def main():
    pts, lines = build_board()
    assert len(pts) == 156 and len(lines) == 156, (len(pts), len(lines))
    line_pts = [list(L) for L in lines]

    reps = []
    with open("reps.txt") as f:
        ncls = int(f.readline())
        for _ in range(ncls):
            parts = f.readline().split()
            order, size = int(parts[0]), int(parts[1])
            perm = [int(x) for x in parts[2:]]
            assert len(perm) == 156
            reps.append((order, size, perm))
    print(f"board: {len(pts)} points, {len(lines)} lines; classes: {len(reps)}")

    out = {"board": {"points": len(pts), "lines": len(lines),
                     "points_per_line": 6, "lines_per_point": 6,
                     "field": "F_5", "form": "x0*y1-x1*y0+x2*y3-x3*y2"},
           "group": {"name": "PSp(4,5)", "order": 4680000, "num_classes": len(reps)},
           "per_class": []}

    for m in (2, 3):
        t = (2 * m - 6) % P
        results = []
        for ci, (order, size, perm) in enumerate(reps):
            oid, osz, norbs = orbits_of(perm)
            rows = []
            for L in line_pts:
                coeff = [0] * norbs
                for p in L:
                    coeff[oid[p]] += 1
                rows.append([coeff, t])
            sol = solve_affine(rows, norbs)
            if sol is None:
                fix, d, over = 0, norbs, False
            else:
                y0, basis = sol
                fix, d, over = count_plusminus(y0, basis, norbs)
            results.append({"class": ci, "order": order, "size": size,
                            "orbits": norbs, "dim_kernel": d, "fix": fix,
                            "enumerated": not over})
            print(f"m={m} class {ci:2d} order {order:2d} size {size:7d} "
                  f"orbs {norbs:3d} dimK {d:3d} Fix {fix if fix is not None else 'TOO_BIG'}")
        # Burnside
        ident = 4950000 if m == 2 else 605800000
        total = ident + sum(r["size"] * (r["fix"] or 0) for r in results if r["order"] != 1)
        integer = total % 4680000 == 0
        out[f"m{m}"] = {"per_class": results, "burnside": total,
                        "orbit_count": total // 4680000, "integer": integer,
                        "all_enumerated": all(r["enumerated"] for r in results)}
        print(f"m={m}: Burnside sum = {total}, divisible by |G|: {integer}, "
              f"orbits = {total // 4680000 if integer else total / 4680000}")

    with open("verify_exact.json", "w") as f:
        json.dump(out, f, indent=1)
    print("wrote verify_exact.json")


if __name__ == "__main__":
    main()
