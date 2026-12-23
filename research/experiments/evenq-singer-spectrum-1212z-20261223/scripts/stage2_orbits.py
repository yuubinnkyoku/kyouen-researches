"""Stage 2: build W(3,8) with the sigma-invariant form A, compute
<sigma>-orbits on points and lines, and search for invariant m-ovoids
(point side) and m-covers (line side) as unions of orbits."""

import sys
import os
import json
import itertools

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from geom_even import Field  # noqa: E402

F = Field(2, 3)
F.selftest()
Q = 8

with open(os.path.join(HERE, "stage1.json")) as fh:
    st1 = json.load(fh)
C = st1["C"]
A = st1["A"]


def bform(u, v):
    """A(u,v) for coordinate tuples."""
    acc = 0
    for i in range(4):
        if u[i]:
            for j in range(4):
                if A[i][j] and v[j]:
                    acc = F.add(acc, F.mul(F.mul(u[i], A[i][j]), v[j]))
    return acc


def normalize(v):
    v = tuple(v)
    assert any(v)
    for i in range(4):
        if v[i]:
            inv = F.inv(v[i])
            return tuple(F.mul(c, inv) for c in v)
    raise AssertionError


def mat_vec(M, v):
    out = [0] * 4
    for i in range(4):
        acc = 0
        for j in range(4):
            if M[i][j] and v[j]:
                acc = F.add(acc, F.mul(M[i][j], v[j]))
        out[i] = acc
    return out


def main():
    # ---- points ----
    pts, idx = [], {}
    for v in itertools.product(range(Q), repeat=4):
        if not any(v):
            continue
        w = normalize(v)
        if w not in idx:
            idx[w] = len(pts)
            pts.append(w)
    n = len(pts)
    assert n == 585, n

    # ---- lines: spans of isotropic pairs ----
    lines = set()
    for a in range(n):
        pa = pts[a]
        for b in range(a + 1, n):
            if bform(pa, pts[b]) != 0:
                continue
            s = set()
            for t in range(Q):
                z = tuple(F.add(pa[i], F.mul(t, pts[b][i])) for i in range(4))
                if any(z):
                    s.add(idx[normalize(z)])
            s.add(b)  # the point at infinity of the affine param
            s.add(a)
            assert len(s) == 9
            lines.add(frozenset(s))
    lines = sorted(lines, key=lambda s: tuple(sorted(s)))
    assert len(lines) == 585, len(lines)

    # ---- structural self-checks ----
    assert all(len(L) == 9 for L in lines)
    deg = [0] * n
    for L in lines:
        for p in L:
            deg[p] += 1
    assert all(d == 9 for d in deg), "point degree"
    for L in lines:
        Ls = sorted(L)
        for x in Ls:
            for y in Ls:
                if x != y:
                    assert bform(pts[x], pts[y]) == 0, "not isotropic"
    print("geometry: 585 points, 585 lines, 9/9, isotropy OK")

    # ---- sigma orbits on points ----
    def sigma_point(p):
        return idx[normalize(mat_vec(C, pts[p]))]

    # orbit of each point
    p_orbit_of = [-1] * n
    p_orbits = []
    for p in range(n):
        if p_orbit_of[p] >= 0:
            continue
        o = []
        cur = p
        while True:
            assert p_orbit_of[cur] < 0
            p_orbit_of[cur] = len(p_orbits)
            o.append(cur)
            cur = sigma_point(cur)
            if cur == p:
                break
        p_orbits.append(o)
    print("point orbits:", len(p_orbits), "sizes:", sorted(len(o) for o in p_orbits))
    assert len(p_orbits) == 9
    assert all(len(o) == 65 for o in p_orbits)

    # ---- sigma orbits on lines ----
    line_index = {L: i for i, L in enumerate(lines)}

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
    print("line orbits:", len(l_orbits), "sizes:", sorted(len(o) for o in l_orbits))
    assert len(l_orbits) == 9
    assert all(len(o) == 65 for o in l_orbits)

    # ---- orbit incidence matrices ----
    # P[i][j] = |point-orbit_i  cap  L| for L in line-orbit j  (constant)
    P = [[None] * 9 for _ in range(9)]
    for j, lo in enumerate(l_orbits):
        for li in lo:
            counts = [0] * 9
            for p in lines[li]:
                counts[p_orbit_of[p]] += 1
            for i in range(9):
                if P[i][j] is None:
                    P[i][j] = counts[i]
                else:
                    assert P[i][j] == counts[i], "orbit incidence not constant"
    # L[i][j] = #lines of line-orbit j through a point of point-orbit i
    Lm = [[None] * 9 for _ in range(9)]
    for i, po in enumerate(p_orbits):
        for p in po:
            counts = [0] * 9
            for li in range(len(lines)):
                if p in lines[li]:
                    counts[l_orbit_of[li]] += 1
            for j in range(9):
                if Lm[i][j] is None:
                    Lm[i][j] = counts[j]
                else:
                    assert Lm[i][j] == counts[j], "line orbit incidence not constant"
    # row/col sums sanity
    for i in range(9):
        assert sum(P[i]) == 9, (i, P[i])      # 65 points x 9 lines / 65 lines per orbit
        assert sum(Lm[i]) == 9, (i, Lm[i])    # lines through a point
    for j in range(9):
        assert sum(P[i][j] for i in range(9)) == 9, (j, [P[i][j] for i in range(9)])   # points on a line
        assert sum(Lm[i][j] for i in range(9)) == 9, (j, [Lm[i][j] for i in range(9)])
    print("P matrix (point orbits x line orbits):")
    for row in P:
        print("  ", row)
    print("L matrix (point orbits x line orbits):")
    for row in Lm:
        print("  ", row)

    # ---- subset search ----
    # Point side (m-ovoid): select POINT orbits (rows of P); every line orbit
    # must see m points of the union -> row-mask search on P.
    # Line side (m-cover): select LINE orbits (COLUMNS of Lm); every point
    # orbit must be covered m times -> column-mask search on Lm.
    # NOTE (methodological correction): an earlier draft ran a row-mask
    # search on Lm for the line side.  That is wrong even though P == Lm:
    # P == Lm only says the two matrices coincide entrywise, while the two
    # searches act on different index sets (point orbits vs line orbits), and
    # P is not symmetric.  The correct line-side masks are the column masks
    # of Lm; stage3 re-derives them independently and verifies the witnesses.

    def search_rows(M):
        sols = {r: [] for r in range(10)}
        for mask in range(1 << 9):
            sums = [0] * 9
            for i in range(9):
                if (mask >> i) & 1:
                    for j in range(9):
                        sums[j] += M[i][j]
            m = sums[0]
            if all(s == m for s in sums):
                sols[m].append(mask)
        return sols

    def search_cols(M):
        sols = {r: [] for r in range(10)}
        for mask in range(1 << 9):
            sums = [0] * 9
            for j in range(9):
                if (mask >> j) & 1:
                    for i in range(9):
                        sums[i] += M[i][j]
            m = sums[0]
            if all(s == m for s in sums):
                sols[m].append(mask)
        return sols

    Psol = search_rows(P)
    Lsol = search_cols(Lm)
    print("point-side invariant m-ovoid solutions by m:")
    for m in range(10):
        if Psol[m]:
            print(f"  m={m}: {len(Psol[m])} subset(s): {[bin(x) for x in Psol[m][:8]]}")
    print("line-side invariant m-cover solutions by m:")
    for m in range(10):
        if Lsol[m]:
            print(f"  m={m}: {len(Lsol[m])} subset(s): {[bin(x) for x in Lsol[m][:8]]}")

    with open(os.path.join(HERE, "stage2.json"), "w") as fh:
        json.dump({
            "pts": [list(p) for p in pts],
            "lines": [sorted(L) for L in lines],
            "p_orbits": p_orbits,
            "l_orbits": l_orbits,
            "P": P,
            "L": Lm,
            "Psol": {str(k): v for k, v in Psol.items()},
            "Lsol": {str(k): v for k, v in Lsol.items()},
        }, fh)
    print("stage2.json written")


if __name__ == "__main__":
    main()
