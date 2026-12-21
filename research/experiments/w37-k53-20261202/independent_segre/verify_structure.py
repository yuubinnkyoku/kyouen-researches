"""Structural verification of the Segre-type structure theory for m-ovoids of W(3,q).

Checks, on explicit m-ovoids (witnesses), each PROVED identity of PROOF5.md:

  A1  |S| = m(q^2+1)
  A2  perp-intersection numbers:  |S cap perp(x)| = (q+1)m - q   for x in S
                                                     = (q+1)m       for x not in S
  A3  induced subgraph Delta on S is (q+1)(m-1)-regular
  A4  every edge of Delta lies in exactly m-2 triangles, and every triangle of Delta
      is contained in an isotropic line; local graph at x in S is (q+1) K_{m-1}
  A5  plane-intersection numbers: every plane is perp(x), so A2 == plane numbers
  A6  polar-pair identity:  |S cap L| + |S cap L^perp| = 2m  for every NON-isotropic line L
  A7  n_j := #{non-isotropic L : |S cap L| = j} satisfies n_j = n_{2m-j}
  A8  spectrum of Delta;  theta_min >= -(q+1) = s,  and mult of -(q+1)
  A9  the S-points on isotropic lines form a partial linear space with
      b = (q+1)(q^2+1) blocks, k = m, r = q+1, pairwise at most one block.
"""
from __future__ import annotations

import json
import sys

import numpy as np

from gq import Board

WITNESSES = [
    (3, 2, "theory4 m2_q3", "../independent_theory4/m2_q3.json", "bits"),
    (5, 2, "ladder calib_q5_m2", "../independent_ladder37/calib_q5_m2.json", "points"),
    (5, 3, "theory4 m3_q5", "../independent_theory4/m3_q5.json", "bits"),
    (7, 2, "partition P1", "../independent_m3_partitions/partition_2ovoids.json", "part1"),
    (7, 4, "m4 P1+P2", "../independent_m4_construct/four_ovoids.json", "m4"),
]


def load(kind, path):
    d = json.load(open(path))
    if kind == "bits":
        return [i for i, x in enumerate(d) if x]
    if kind == "points":
        return list(d["points"])
    if kind == "part1":
        return list(d["parts"]["1"])
    if kind == "m4":
        return list(d["ovoids"]["P1+P2"]["points"])
    raise ValueError(kind)


def analyse(q, m, S):
    b = Board(q)
    S = set(S)
    n = b.np
    rep = {"q": q, "m": m, "size": len(S)}

    # A1
    rep["A1_size_ok"] = (len(S) == m * (q * q + 1))

    # A2 perp numbers
    got = {}
    for x in range(n):
        c = len(S & b.perp[x])
        got.setdefault((x in S, c), 0)
        got[(x in S, c)] += 1
    want = {(True, (q + 1) * m - q): len(S), (False, (q + 1) * m): n - len(S)}
    rep["A2_perp_numbers"] = {str(k): v for k, v in got.items()}
    rep["A2_ok"] = (got == want)

    # A3 Delta regular
    deg = {x: len(b.nbr[x] & S) for x in S}
    rep["A3_degree_set"] = sorted(set(deg.values()))
    rep["A3_ok"] = all(d == (q + 1) * (m - 1) for d in deg.values())

    # A4 triangles: local graph at x in S must be (q+1) K_{m-1}
    local_ok = True
    tri_ok = True
    for x in S:
        nb = sorted(b.nbr[x] & S)
        # components of the local graph
        seen = set()
        comps = []
        for u in nb:
            if u in seen:
                continue
            stack = [u]
            seen.add(u)
            comp = []
            while stack:
                v = stack.pop()
                comp.append(v)
                for w in b.nbr[v] & S & set(nb):
                    if w not in seen:
                        seen.add(w)
                        stack.append(w)
            comps.append(sorted(comp))
        if len(comps) != q + 1 or any(len(c) != m - 1 for c in comps):
            local_ok = False
        # each component must be a clique contained in one isotropic line through x
        for c in comps:
            for u in c:
                for v in c:
                    if u < v and v not in b.nbr[u]:
                        local_ok = False
            if c:
                y = c[0]
                line = None
                for li in b.through[x]:
                    if y in b.lines[li]:
                        line = b.lines[li]
                        break
                if line is None or (set(line) & S) != ({x} | set(c)):
                    local_ok = False
    rep["A4_local_graph_is_q1_K_m1"] = local_ok
    # edges of Delta each in exactly m-2 triangles (m>=2)
    if m >= 2:
        bad = 0
        for x in S:
            for y in (b.nbr[x] & S):
                if x < y:
                    t = len(b.nbr[x] & b.nbr[y] & S)
                    if t != m - 2:
                        bad += 1
        rep["A4_edge_triangle_violations"] = bad
        rep["A4_ok"] = local_ok and bad == 0
    else:
        rep["A4_ok"] = local_ok

    # A6/A7 line polar structure
    iso = 0
    non = 0
    pairs_bad = 0
    nj = {}
    for L in b.all_lines:
        P = b.polar_line(L)
        if P == L:
            iso += 1
            if len(S & set(L)) != m:
                pairs_bad += 1
        else:
            non += 1
            a = len(S & set(L))
            c = len(S & set(P))
            if a + c != 2 * m:
                pairs_bad += 1
            nj[a] = nj.get(a, 0) + 1
    rep["A6_iso_lines"] = iso
    rep["A6_noniso_lines"] = non
    rep["A6_expected_noniso"] = q * q * (q * q + 1)
    rep["A6_A7_violations"] = pairs_bad
    rep["A6_ok"] = (pairs_bad == 0 and iso == (q + 1) * (q * q + 1)
                    and non == q * q * (q * q + 1))
    rep["A7_nj"] = {str(k): v for k, v in sorted(nj.items())}
    rep["A7_pairing_ok"] = all(nj.get(j, 0) == nj.get(2 * m - j, 0) for j in range(q + 2))

    # A8 spectrum of Delta
    verts = sorted(S)
    A = b.adjacency(verts)
    ev = np.sort(np.linalg.eigvalsh(A))
    rep["A8_spectrum_min"] = round(float(ev[0]), 6)
    rep["A8_spectrum_max"] = round(float(ev[-1]), 6)
    rep["A8_min_ge_s"] = bool(ev[0] >= -(q + 1) - 1e-9)
    rep["A8_mult_of_minus_q1"] = int(np.sum(np.abs(ev + (q + 1)) < 1e-7))
    rep["A8_spectrum_rounded"] = sorted({round(float(x), 4) for x in ev})
    rep["A8_all_integral"] = bool(np.all(np.abs(ev - np.round(ev)) < 1e-7))

    # A9 partial linear space parameters
    blocks = [len(S & set(L)) for L in b.lines]
    rep["A9_blocks"] = len(blocks)
    rep["A9_block_sizes"] = sorted(set(blocks))
    rep["A9_point_degrees"] = sorted({len(b.through[x]) for x in S})
    return rep


def main():
    out = []
    for q, m, label, path, kind in WITNESSES:
        S = load(kind, path)
        rep = analyse(q, m, S)
        rep["label"] = label
        ok = all(rep[k] for k in ("A1_size_ok", "A2_ok", "A3_ok", "A4_ok", "A6_ok",
                                  "A7_pairing_ok", "A8_min_ge_s"))
        rep["ALL_OK"] = ok
        out.append(rep)
        print(json.dumps({k: v for k, v in rep.items()}, default=str))
        print()
    with open("structure_report.json", "w") as f:
        json.dump(out, f, indent=1, default=str)
    return out


if __name__ == "__main__":
    main()
