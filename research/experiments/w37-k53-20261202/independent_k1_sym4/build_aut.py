"""Build H' = {(t,u) : t in F_q^*, u in F_q^2} inside W(3,q) and verify its
automorphism group (translations of the Heisenberg group + GL(2,q)).

Everything is self-contained: the board W(3,q) is rebuilt from the polar form
    B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2        (symplectic, PG(3,q))
so that collinear <=> B(x,y) = 0.  Chart  x = (u1,u2,1,t)  gives
    B((t,u),(s,v)) = t - s + w(u,v),   w(u,v) = u1 v2 - u2 v1,
which is the H-adjacency used throughout (`chart_adjacency_mismatches == 0`
in ../independent_k1_294/build.py, re-verified here independently).

H' is the induced subgraph on t != 0 (equivalently the non-neighbourhood in H
of the chart point P = (0,(0,0))), q^2(q-1) vertices.

Writes, for q = 3,5,7:
    Hp_q{q}.txt     H' edge list  ("n m" header, 0-based)
    Hp_q{q}.json    vertex -> (t,u) chart coords + board label of each point
and  aut_q{q}.json  automorphism verification + orbit data.
"""
from __future__ import annotations

import itertools
import json
import sys

import numpy as np


# ---------------------------------------------------------------- board ------
def canon(v, q):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


def bform(x, y, q):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def wform(u, v, q):
    return (u[0] * v[1] - u[1] * v[0]) % q


def board(q):
    pts = sorted({canon(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
    idx = {p: i for i, p in enumerate(pts)}
    n = len(pts)
    coll = np.zeros((n, n), dtype=bool)
    for i in range(n):
        for j in range(i + 1, n):
            if bform(pts[i], pts[j], q) == 0:
                coll[i, j] = coll[j, i] = True
    return pts, idx, coll


# ------------------------------------------------------- chart and H' --------
def build_Hp(q):
    """Return (t,u) list, H'-adjacency (numpy bool), board labels."""
    pts, idx, coll = board(q)
    assert len(pts) == (q + 1) * (q * q + 1), (len(pts), q)
    p0 = idx[(0, 0, 0, 1)]
    assert p0 == 0
    # chart: all points not collinear with p0  (B(x,p0) = x2 = 1)
    chart = []
    for j in range(len(pts)):
        if j == p0 or coll[p0, j]:
            continue
        x = pts[j]
        inv = pow(x[2], -1, q)
        t = (x[3] * inv) % q
        u = ((x[0] * inv) % q, (x[1] * inv) % q)
        chart.append((t, u, j))
    assert len(chart) == q ** 3
    pos = {(t, u): i for i, (t, u, j) in enumerate(chart)}

    # H adjacency from the board (induced) -- ground truth
    H = np.zeros((q ** 3, q ** 3), dtype=bool)
    for i, (_, _, pi) in enumerate(chart):
        H[i] = coll[pi][[pj for (_, _, pj) in chart]]
    np.fill_diagonal(H, False)
    # and from the formula   (t,u) ~ (s,v)  <=>  s - t + w(u,v) = 0
    Hf = np.zeros_like(H)
    for (t, u), i in pos.items():
        for (s, v), j in pos.items():
            if i != j and (s - t + wform(u, v, q)) % q == 0:
                Hf[i, j] = True
    mismatch = int((H != Hf).sum())
    assert mismatch == 0, mismatch
    assert set(np.unique(H.sum(1))) == {q * q - 1}, np.unique(H.sum(1))

    # H' = t != 0
    keep = [i for i, (t, u, j) in enumerate(chart) if t % q != 0]
    assert len(keep) == q * q * (q - 1)
    remap = {old: new for new, old in enumerate(keep)}
    n = len(keep)
    Hp = H[np.ix_(keep, keep)]
    verts = [{"v": remap[i], "t": chart[i][0], "u": list(chart[i][1]),
              "board": chart[i][2]} for i in keep]
    return verts, Hp, H, chart, pos


# --------------------------------------------------------- automorphisms -----
def translation_perms(q, pos):
    """(t,u) -> (t + c + w(u,a), u + a)  for all (c,a) in F_q^3."""
    out = []
    for a1 in range(q):
        for a2 in range(q):
            for c in range(q):
                a = (a1, a2)
                p = [0] * (q ** 3)
                for (t, u), i in pos.items():
                    p[i] = pos[((t + c + wform(u, a, q)) % q,
                               ((u[0] + a[0]) % q, (u[1] + a[1]) % q))]
                out.append(p)
    return out


def gl_perms(q):
    """(t,u) -> (sigma t, A u)  with det A = sigma.  |GL(2,q)| of them."""
    out = []
    for a, b, c, d in itertools.product(range(q), repeat=4):
        det = (a * d - b * c) % q
        if det == 0:
            continue
        out.append(((a, b, c, d), det))
    return out


def apply_gl(t, u, M, sigma, q):
    a, b, c, d = M
    return ((sigma * t) % q, ((a * u[0] + b * u[1]) % q, (c * u[0] + d * u[1]) % q))


def check_aut(A, perms, name):
    """A: n x n bool adjacency.  perms: list of index permutations.
    Exact check that each perm preserves adjacency (numpy fancy indexing)."""
    bad = 0
    n = A.shape[0]
    for p in perms:
        pa = np.asarray(p)
        if not np.array_equal(A[np.ix_(pa, pa)], A):
            bad += 1
    yield {"group": name, "order": len(perms), "failures": bad, "n": n}


def orbits(perms, n):
    """Orbits of the group generated by `perms` (they form a group here)."""
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for p in perms:
        for i in range(n):
            union(i, p[i])
    d = {}
    for i in range(n):
        d.setdefault(find(i), []).append(i)
    return sorted(d.values(), key=lambda o: (-len(o), o[0]))


# ------------------------------------------------------------------ main -----
def main(qs):
    report = {}
    for q in qs:
        verts, Hp, H, chart, pos = build_Hp(q)
        n = len(verts)
        info = {"q": q, "n_Hp": n, "Hp_edges": int(Hp.sum() // 2),
                "Hp_degrees": sorted({int(x) for x in Hp.sum(1)})}

        # ---- write H' edge list + vertex map
        with open(f"Hp_q{q}.txt", "w", encoding="utf-8") as f:
            e = [(i, j) for i in range(n) for j in range(i + 1, n) if Hp[i, j]]
            f.write(f"{n} {len(e)}\n")
            for i, j in e:
                f.write(f"{i} {j}\n")
        with open(f"Hp_q{q}.json", "w", encoding="utf-8") as f:
            json.dump(verts, f)

        # ---- translations: automorphisms of H (not of H')
        tp = translation_perms(q, pos)
        assert len(tp) == q ** 3
        info["translations"] = list(check_aut(H, tp, "translations"))[0]
        # do they preserve H' setwise?  only the identity does (level shift)
        lev = np.array([t for (t, u, j) in chart])
        preserve = sum(1 for p in tp if np.array_equal(lev[np.asarray(p)], lev))
        info["translations_preserving_levels"] = preserve
        assert preserve == 1

        # ---- GL(2,q)-type maps: automorphisms of H and of H'
        gl = gl_perms(q)
        assert len(gl) == (q * q - 1) * (q * q - q), len(gl)
        # exactness of w(Au,Av) = det(A) w(u,v)   <->   A^T J A = det(A) J
        J = np.array([[0, 1], [-1, 0]], dtype=np.int64)
        wbad = 0
        for M, det in gl:
            A = np.array([[M[0], M[1]], [M[2], M[3]]], dtype=np.int64)
            if not np.array_equal(A.T @ J @ A % q, det * J % q):
                wbad += 1
        info["w_det_identity_failures"] = wbad
        assert wbad == 0
        # permutations of the q^3 chart vertices
        perms_H = []
        for M, det in gl:
            p = [0] * (q ** 3)
            for (t, u), i in pos.items():
                p[i] = pos[apply_gl(t, u, M, det, q)]
            perms_H.append(p)
        info["gl_on_H"] = list(check_aut(H, perms_H, "GL(2,q) on H"))[0]
        # induced permutations of H' (t != 0 is preserved since sigma != 0)
        keep = [i for i, (t, u, j) in enumerate(chart) if t % q != 0]
        remap = {old: new for new, old in enumerate(keep)}
        perms_Hp = [[remap[p[old]] for old in keep] for p in perms_H]
        info["gl_on_Hp"] = list(check_aut(Hp, perms_Hp, "GL(2,q) on H'"))[0]

        # ---- orbits
        orb = orbits(perms_Hp, n)
        info["Hp_orbit_count"] = len(orb)
        info["Hp_orbit_sizes"] = [len(o) for o in orb]
        info["Hp_orbits_reps"] = [o[0] for o in orb]
        # the u = 0 vertices
        u0 = [v["v"] for v in verts if v["u"] == [0, 0]]
        info["u0_vertices"] = u0
        info["u0_is_one_orbit"] = sorted(u0) == sorted(orb[-1]) or sorted(u0) == sorted(orb[0])
        info["u0_independent"] = not any(Hp[a, b] for a in u0 for b in u0 if a != b)

        # ---- stabiliser of a chosen vertex v0 = (t=1, u=(1,0))
        v0 = [v["v"] for v in verts if v["t"] == 1 and v["u"] == [1, 0]][0]
        info["v0"] = v0
        stab = [p for p in perms_Hp if p[v0] == v0]
        info["stab_v0_order"] = len(stab)
        info["stab_v0_is_group"] = len({tuple(p) for p in stab}) == len(stab)
        # verify it is a subgroup (closed) -- cheap for order <= 8
        if len(stab) <= 8:
            S = {tuple(p) for p in stab}
            closed = all(tuple(stab[i][j] for j in range(n)) in S
                         for i in range(len(stab)) for j in range(len(stab)))
            info["stab_v0_closed"] = closed
        so = orbits(stab, n)
        info["stab_v0_orbits"] = [{"size": len(o), "rep": o[0], "members": o}
                                  for o in so if len(o) and o[0] != v0]
        # the 252 remaining after deleting v0 and its H'-neighbours
        nbr = {j for j in range(n) if Hp[v0, j]}
        rest = [j for j in range(n) if j != v0 and not Hp[v0, j]]
        info["nbr_v0"] = len(nbr)
        info["rest_size"] = len(rest)
        info["rest_orbit_reps"] = [o[0] for o in so if o[0] in set(rest)]

        report[q] = info
        with open(f"aut_q{q}.json", "w", encoding="utf-8") as f:
            json.dump(info, f, indent=1)
        print(json.dumps({k: v for k, v in info.items()
                          if k not in ("stab_v0_orbits", "Hp_orbits_reps",
                                       "u0_vertices", "nbr_v0")}), flush=True)
    return report


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [3, 5, 7])
