"""Recover high-order abstract graph automorphisms of r10only82 m4 covers and test
whether they are induced by projective/symplectic maps M in PGL(4,7)/GSp(4,7).

Reads tracked census read-only. Writes only under scratch/m4-aut-geometry-round16/work.
"""
from __future__ import annotations

import csv
import json
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WORK = HERE / "work"
sys.path.insert(0, str(HERE))
import common  # noqa: E402

ROOT = HERE.parents[1]
CENSUS = ROOT / "research/experiments/w37-asymmetric-new236-round12-20261226/r10only82/census_r10only82.tsv"
P = 7


def canon(v, p=P):
    v = [int(c) % p for c in v]
    for c in v:
        if c:
            inv = pow(c, -1, p)
            return tuple((x * inv) % p for x in v)
    return None


def mat_vec_cols(cols, v):
    return tuple(sum(cols[j][i] * v[j] for j in range(4)) % P for i in range(4))


def matmul(A, B, p=P):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            if A[i][k]:
                aik = A[i][k]
                for j in range(n):
                    C[i][j] = (C[i][j] + aik * B[k][j]) % p
    return C


def matpow(A, k):
    n = len(A)
    R = [[int(i == j) for j in range(n)] for i in range(n)]
    while k:
        if k & 1:
            R = matmul(R, A)
        A = matmul(A, A)
        k >>= 1
    return R


def scalar_matrix(A):
    n = len(A)
    c = A[0][0] % P
    if c == 0:
        return None
    for i in range(n):
        for j in range(n):
            if A[i][j] % P != (c if i == j else 0):
                return None
    return c


def proj_order(M):
    """Order of the projective class [M] in PGL: min k>=1 with M^k scalar."""
    n = len(M)
    Id = [[int(i == j) for j in range(n)] for i in range(n)]
    A = Id
    for k in range(1, 1000):
        A = matmul(A, M)
        if scalar_matrix(A) is not None:
            return k
    raise RuntimeError("order > 1000")


J = [[0, 0, 1, 0], [0, 0, 0, 1], [P - 1, 0, 0, 0], [0, P - 1, 0, 0]]


def transpose(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def gsp_lambda(M):
    """Return lambda if M^T J M = lambda J (M in GSp), else None."""
    A = matmul(matmul(transpose(M), J), M)
    lam = A[0][2] % P
    if lam == 0:
        return None
    for i in range(4):
        for j in range(4):
            if A[i][j] % P != lam * J[i][j] % P:
                return None
    return lam


def reconstruct_pgl(pts, pidx, pt_perm, frame):
    """Try to reconstruct an F7-linear M with M(pt p)=pt h(p) for all p.

    frame = [e0,e1,e2,e3,s] point indices.  Normalise first column exactly to
    the canonical image of e0 (overall scalar free).  At most 6^3=216 ratios.
    Returns list of matching (M, lambda_or_None).
    """
    e0, e1, e2, e3, s = frame
    v0 = pts[pt_perm[e0]]
    vs = [pts[pt_perm[e1]], pts[pt_perm[e2]], pts[pt_perm[e3]]]
    w = pts[pt_perm[s]]
    sols = []
    for c1 in range(1, P):
        for c2 in range(1, P):
            for c3 in range(1, P):
                cs = (c1, c2, c3)
                vsum = tuple((v0[i] + sum(cs[j] * vs[j][i] for j in range(3))) % P for i in range(4))
                if vsum == (0, 0, 0, 0) or canon(vsum) != w:
                    continue
                cols = [v0] + [tuple(cs[j] * vs[j][i] % P for i in range(4)) for j in range(3)]
                # M columns are cols[0..3]; verify on all 400 projective points
                good = True
                for p in range(400):
                    img = mat_vec_cols(cols, pts[p])
                    if img == (0, 0, 0, 0) or canon(img) != pts[pt_perm[p]]:
                        good = False
                        break
                if good:
                    # convert columns to row-major M[row][col]
                    M = [[cols[col][row] for col in range(4)] for row in range(4)]
                    sols.append((M, gsp_lambda(M)))
    return sols


def main():
    WORK.mkdir(exist_ok=True)
    rows = list(csv.DictReader(open(CENSUS, encoding="utf-8"), delimiter="\t"))
    high = [r for r in rows if max(int(r["line_count"]), int(r["bip_count"])) >= 12]
    print("high-order rows:", [(r["idx"], r["pair_id"], r["member"], r["origin"], r["line_count"], r["bip_count"]) for r in high], flush=True)
    lines, pt_lines = common.geometry()
    pts = common.wplane.points_lex(P)
    pidx = {v: i for i, v in enumerate(pts)}
    frame = [pidx[(1, 0, 0, 0)], pidx[(0, 1, 0, 0)], pidx[(0, 0, 1, 0)], pidx[(0, 0, 0, 1)], pidx[(1, 1, 1, 1)]]
    assert frame == [57, 8, 1, 0, 114], frame
    out = []
    for r in high:
        idx = int(r["idx"])
        mask = int(r["mask_hex"], 16)
        ls, adj = common.check_cover(mask, lines, pt_lines, want_adj=True)
        # coloured bipartite incidence graph: vertices 0..199 selected line positions, 200+p point p
        badj = [0] * 600
        for i, l in enumerate(ls):
            for p in lines[l]:
                badj[i] |= 1 << (200 + p)
                badj[200 + p] |= 1 << i
        cs = [0] * 200 + [1] * 400
        t = time.time()
        isos, nodes, complete = common.enumerate_isomorphisms(badj, cs, cs, max_count=None)
        dt = time.time() - t
        assert complete and len(isos) == int(r["bip_count"]), (idx, len(isos), r["bip_count"], complete)
        ident = tuple(range(600))
        assert isos[0] == ident
        # line graph independent check count (optional but useful)
        t2 = time.time()
        lisos, lnodes, lcomplete = common.enumerate_isomorphisms(adj, [0] * 200, [0] * 200, max_count=None)
        dt2 = time.time() - t2
        assert lcomplete and len(lisos) == len(isos)
        # check every line-graph aut lifts to the bip aut (restriction map bijective)
        line_restr = {tuple(phi[:200]): phi for phi in isos}
        assert all(tuple(phi) in line_restr for phi in lisos), (idx, "line aut does not lift")
        # point permutations and projective reconstruction
        records = []
        for hi, phi in enumerate(isos):
            pt_perm = [phi[200 + p] - 200 for p in range(400)]
            assert sorted(pt_perm) == list(range(400))
            line_perm_sel = list(phi[:200])
            sols = reconstruct_pgl(pts, pidx, pt_perm, frame)
            rec = {
                "h_index": hi,
                "point_perm": pt_perm,
                "line_perm_selected": line_perm_sel,
                "point_moved": sum(1 for p in range(400) if pt_perm[p] != p),
                "line_moved_selected": sum(1 for i in range(200) if line_perm_sel[i] != i),
                "pgl_realized": bool(sols),
                "pgl_solution_count": len(sols),
                "matrices": [],
            }
            for M, lam in sols:
                rec["matrices"].append({
                    "M": M,
                    "gsp_lambda": lam,
                    "in_GSp": lam is not None,
                    "in_PSp_up_to_scalar": lam is not None and lam in (1, 2, 4),
                    "proj_order": proj_order(M),
                    "trace": sum(M[i][i] for i in range(4)) % P,
                })
            records.append(rec)
        pgl_count = sum(x["pgl_realized"] for x in records)
        gsp_count = sum(any(m["in_GSp"] for m in x["matrices"]) for x in records)
        psp_count = sum(any(m["in_PSp_up_to_scalar"] for m in x["matrices"]) for x in records)
        # unique matrices
        ord_dist = Counter()
        for x in records:
            if x["matrices"]:
                ord_dist[x["matrices"][0]["proj_order"]] += 1
            else:
                ord_dist["NOT_PGL"] += 1
        res = {
            "idx": idx, "pair_id": int(r["pair_id"]), "member": r["member"], "origin": r["origin"],
            "mask_hex": r["mask_hex"], "line_count": len(isos), "bip_count": len(isos),
            "line_graph_count_python": len(lisos), "line_aut_lifts_bijectively": True,
            "line_complete": lcomplete, "bip_complete": complete,
            "line_nodes_python": lnodes, "bip_nodes_python": nodes,
            "seconds_bip": round(dt, 3), "seconds_line": round(dt2, 3),
            "pgl_realized_elements": pgl_count, "gsp_realized_elements": gsp_count,
            "psp_up_to_scalar_elements": psp_count,
            "proj_order_histogram": dict(sorted((str(k), v) for k, v in ord_dist.items())),
            "overlap_Y0": int(r["overlap_Y0"]),
            "skew_hist": json.loads(r["skew_hist_json"]),
            "elements": records,
        }
        out.append(res)
        print(f"idx {idx:2d} pair {r['pair_id']:>2} {r['member']:10s} {r['origin']:16s} |H|={len(isos):2d} python line/bip={len(lisos)}/{len(isos)} nodes={lnodes}/{nodes} PGL={pgl_count}/{len(isos)} GSp={gsp_count}/{len(isos)} PSp*={psp_count}/{len(isos)} orders={dict(sorted((str(k),v) for k,v in ord_dist.items()))} t={dt:.2f}/{dt2:.2f}s", flush=True)
    with open(WORK / "high_order_geometry.json", "w", encoding="utf-8") as f:
        json.dump(out, f)
    print("saved", WORK / "high_order_geometry.json")


if __name__ == "__main__":
    main()
