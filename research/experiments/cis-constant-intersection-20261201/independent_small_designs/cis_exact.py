"""Constant-intersection spectrum (CIS) of four small 4/5/6-uniform boards.

For each board with incidence matrix A (b x v), and for every t = 0..k, find ALL
0/1 vectors x with A x = t * 1, i.e. all point sets S with |S cap B| = t for
every block B.

Exact arithmetic only (fractions.Fraction). No third-party packages.

Method
------
1. Parse board (header "v b", then "k p1 .. pk" per block). Verify b, k, point
   regularity r_i, block regularity, and the 2-design number lambda.
2. Gaussian elimination over Q on the augmented system [A | t*1]:
   rank(A), consistency, affine solution dimension d_t = v - rank(A).
3. d_t = 0: read off the unique rational solution and test whether it is 0/1.
4. d_t > 0: exhaustive DFS over 0/1 vectors with row-propagation pruning, on the
   layer |S| = t*b/r (forced by double counting when the board is point
   regular). Cross-checked by plain C(v, m) brute force.
5. Moment obstruction lambda*C(|S|,2) = b*C(t,2) at |S| = t*b/r.

Usage: python cis_exact.py [--out result.json] [--summary SUMMARY.md]
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from fractions import Fraction
from itertools import combinations
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
BOARD_DIR = os.path.join(
    REPO, "research", "experiments", "design-kyouen-witt-20261125", "output"
)

BOARDS = [
    ("W_11", "board_w11.txt"),
    ("W_12", "board_w12.txt"),
    ("AG(3,2)", "board_ag32.txt"),
    ("AG(4,2)", "board_ag42.txt"),
]


# --------------------------------------------------------------------------- #
# parsing
# --------------------------------------------------------------------------- #
def parse_board(path):
    with open(path, "r", encoding="utf-8") as fh:
        rows = [ln.split() for ln in fh if ln.strip()]
    v, b_decl = int(rows[0][0]), int(rows[0][1])
    blocks, sizes = [], set()
    for row in rows[1:]:
        k = int(row[0])
        pts = [int(x) for x in row[1:]]
        if len(pts) != k:
            raise SystemExit(f"{path}: block declares k={k} but has {len(pts)} points")
        if len(set(pts)) != k:
            raise SystemExit(f"{path}: repeated point inside a block")
        sizes.add(k)
        blocks.append(pts)
    return {
        "path": path,
        "v": v,
        "b_declared": b_decl,
        "b": len(blocks),
        "block_sizes": sorted(sizes),
        "blocks": blocks,
    }


def incidence(v, blocks):
    """A[i][j] = 1 iff point j lies in block i (integers)."""
    A = [[0] * v for _ in blocks]
    for i, blk in enumerate(blocks):
        for j in blk:
            if not (0 <= j < v):
                raise SystemExit(f"point index {j} out of range 0..{v-1}")
            A[i][j] = 1
    return A


# --------------------------------------------------------------------------- #
# exact linear algebra over Q
# --------------------------------------------------------------------------- #
def rref(aug, ncols):
    """Reduced row echelon form over Q.

    aug: list of rows (each a list of Fraction) of length ncols + nrhs.
    Returns (M, pivots) where pivots[i] is the pivot column of row i.
    """
    M = [row[:] for row in aug]
    nrows = len(M)
    pivots = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        if pv != 1:
            M[r] = [x / pv for x in M[r]]
        for i in range(nrows):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        pivots.append(c)
        r += 1
        if r == nrows:
            break
    return M, pivots


def analyse_system(A, rhs, v):
    """Solve A x = rhs over Q.

    Returns dict(rank, consistent, dim, particular) with particular a list of
    Fractions (free variables set to 0) when consistent.
    """
    b = len(A)
    aug = [
        [Fraction(A[i][j]) for j in range(v)] + [Fraction(rhs[i])] for i in range(b)
    ]
    M, pivots = rref(aug, v)
    rank = len(pivots)
    # a row with all-zero coefficients and a nonzero right-hand side is an
    # inconsistent row; such rows are NOT necessarily pushed to the bottom by
    # the pivot search (the rhs column is never a pivot column), so scan all.
    for i in range(b):
        if all(M[i][j] == 0 for j in range(v)) and M[i][v] != 0:
            return {"rank": rank, "consistent": False, "dim": None, "particular": None}
    x = [Fraction(0)] * v
    for row, c in enumerate(pivots):
        x[c] = M[row][v]
    return {
        "rank": rank,
        "consistent": True,
        "dim": v - rank,
        "particular": x,
    }


# --------------------------------------------------------------------------- #
# exact 0/1 enumeration
# --------------------------------------------------------------------------- #
def enumerate_01(A, v, t, size=None, limit=None):
    """All 0/1 solutions of A x = t*1 by DFS with per-row propagation pruning.

    size: if given, restrict to |supp(x)| = size (exact double-count layer).
    Rows are checked incrementally: a row whose accumulated count exceeds t, or
    whose count plus the still-decidable columns cannot reach t, kills the node.
    """
    b = len(A)
    deg = [sum(A[i][j] for i in range(b)) for j in range(v)]
    # branch on high-degree points first for stronger propagation
    order = sorted(range(v), key=lambda j: (-deg[j], j))
    # rem[r][i] = number of columns among order[i:] that hit row r
    rem = [[0] * (v + 1) for _ in range(b)]
    for i in range(v - 1, -1, -1):
        j = order[i]
        for r in range(b):
            rem[r][i] = rem[r][i + 1] + A[r][j]
    col_rows = [[r for r in range(b) if A[r][j]] for j in range(v)]

    cur = [0] * b
    chosen = []
    sols = []

    def rec(i):
        if limit is not None and len(sols) >= limit:
            return
        for r in range(b):
            if cur[r] > t or cur[r] + rem[r][i] < t:
                return
        if size is not None:
            if len(chosen) > size or len(chosen) + (v - i) < size:
                return
        if i == v:
            if all(c == t for c in cur) and (size is None or len(chosen) == size):
                sols.append(tuple(sorted(chosen)))
            return
        j = order[i]
        rows_j = col_rows[j]
        if all(cur[r] + 1 <= t for r in rows_j):
            for r in rows_j:
                cur[r] += 1
            chosen.append(j)
            rec(i + 1)
            chosen.pop()
            for r in rows_j:
                cur[r] -= 1
        rec(i + 1)

    rec(0)
    return sols


def brute_force_01(A, v, t, size):
    """Plain C(v, size) scan; exact but exponential in principle."""
    b = len(A)
    out = []
    for cand in combinations(range(v), size):
        ok = True
        for i in range(b):
            if sum(A[i][j] for j in cand) != t:
                ok = False
                break
        if ok:
            out.append(cand)
    return out


# --------------------------------------------------------------------------- #
# design bookkeeping
# --------------------------------------------------------------------------- #
def design_stats(v, blocks):
    b = len(blocks)
    kset = {len(blk) for blk in blocks}
    r = [0] * v
    for blk in blocks:
        for j in blk:
            r[j] += 1
    pair = [[0] * v for _ in range(v)]
    for blk in blocks:
        for a, c in combinations(sorted(blk), 2):
            pair[a][c] += 1
            pair[c][a] += 1
    pair_vals = {pair[a][c] for a in range(v) for c in range(a + 1, v)}
    lam_stack = {}
    for s in range(2, max(kset) + 1):
        cnt = {}
        for blk in blocks:
            for sub in combinations(sorted(blk), s):
                cnt[sub] = cnt.get(sub, 0) + 1
        vals = set(cnt.values()) if cnt else set()
        lam_stack[s] = {
            "constant": len(vals) == 1,
            "lambda": sorted(vals),
            "covered": len(cnt),
            "total": comb(v, s),
        }
    return {
        "k_set": sorted(kset),
        "block_regular": len(kset) == 1,
        "r_values": sorted(set(r)),
        "point_regular": len(set(r)) == 1,
        "r": r[0] if len(set(r)) == 1 else None,
        "lambda2": sorted(pair_vals),
        "lambda_stack": lam_stack,
        "b": b,
        "v": v,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(HERE, "result.json"))
    ap.add_argument("--summary", default=os.path.join(HERE, "SUMMARY.md"))
    args = ap.parse_args()

    results = []
    for name, fname in BOARDS:
        path = os.path.join(BOARD_DIR, fname)
        board = parse_board(path)
        v, b, blocks = board["v"], board["b"], board["blocks"]
        kset = board["block_sizes"]
        if len(kset) != 1:
            raise SystemExit(f"{name}: non-uniform block sizes {kset}")
        k = kset[0]
        A = incidence(v, blocks)
        stats = design_stats(v, blocks)
        r = stats["r"]
        lam2 = stats["lambda2"][0] if len(stats["lambda2"]) == 1 else None

        # global rank of A (same for every t; rhs changes only consistency)
        base = analyse_system(A, [0] * b, v)
        rank_A = base["rank"]

        # exact integer certificate for full column rank: A^T A == (r-lam)I + lam J
        gram = [
            [sum(A[i][a] * A[i][c] for i in range(b)) for c in range(v)]
            for a in range(v)
        ]
        gram_ok = None
        gram_cert = None
        if lam2 is not None and r is not None:
            gram_ok = all(
                gram[a][c] == (r if a == c else lam2) for a in range(v) for c in range(v)
            )
            if gram_ok:
                gram_cert = {
                    "identity": "A^T A = (r-lam) I + lam J",
                    "r_minus_lambda": r - lam2,
                    "r_minus_lambda_plus_v_lam": r - lam2 + v * lam2,
                    "eigenvalues": [r - lam2] * (v - 1) + [r - lam2 + v * lam2],
                    "positive_definite": (r - lam2) > 0,
                    "det": str((r - lam2) ** (v - 1) * (r - lam2 + v * lam2)),
                    "implies_rank_equals_v": (r - lam2) > 0,
                }

        per_t = []
        spectrum = {}
        counts = {}
        for t in range(0, k + 1):
            sol = analyse_system(A, [t] * b, v)
            info = {
                "t": t,
                "rank": sol["rank"],
                "consistent": sol["consistent"],
                "dim": sol["dim"],
                "moment_size": None,
                "size_forced": False,
                "unique_solution_exact": None,
                "unique_solution_is_01": None,
                "unique_equals_t_over_k": None,
                "trivial": False,
                "n_solutions": 0,
                "solutions": [],
            }
            # |S| forced by double counting when the board is point regular
            if stats["point_regular"] and r:
                val = Fraction(t * b, r)
                if val.denominator == 1:
                    info["moment_size"] = int(val)
                    info["size_forced"] = True
            if sol["consistent"]:
                partic = sol["particular"]
                if sol["dim"] == 0:
                    is01 = all(x in (0, 1) for x in partic)
                    info["unique_solution_exact"] = [str(x) for x in partic]
                    info["unique_solution_is_01"] = is01
                    # (t/k)*1 is always a rational solution in a block-regular
                    # board, so this comparison decides triviality of d_t = 0.
                    info["unique_equals_t_over_k"] = all(
                        x == Fraction(t, k) for x in partic
                    )
                    if is01:
                        S = tuple(j for j in range(v) if partic[j] == 1)
                        info["n_solutions"] = 1
                        info["solutions"] = [list(S)]
                        info["trivial"] = len(S) in (0, v)
                else:
                    # d_t > 0: exhaustive enumeration
                    if info["size_forced"]:
                        m = info["moment_size"]
                        found = enumerate_01(A, v, t, size=m)
                        chk = brute_force_01(A, v, t, m)
                        if sorted(found) != sorted(chk):
                            raise SystemExit(
                                f"{name} t={t}: DFS/brute-force mismatch "
                                f"{len(found)} vs {len(chk)}"
                            )
                    else:
                        found = enumerate_01(A, v, t, size=None)
                    info["n_solutions"] = len(found)
                    info["solutions"] = [list(s) for s in sorted(found)]
                    info["trivial"] = all(
                        len(s) in (0, v) for s in info["solutions"]
                    )
            spectrum[str(t)] = info["solutions"]
            counts[str(t)] = info["n_solutions"]
            per_t.append(info)

        # moment obstruction lambda*C(|S|,2) = b*C(t,2), |S| = t*b/r
        moment = {"lhs_rhs": [], "holds_all": True, "violations": []}
        if lam2 is not None and stats["point_regular"] and r:
            for t in range(0, k + 1):
                val = Fraction(t * b, r)
                if val.denominator != 1:
                    moment["lhs_rhs"].append(
                        {
                            "t": t,
                            "size": str(val),
                            "integral": False,
                            "holds": None,
                            "note": "|S| non-integral -> no solution",
                        }
                    )
                    continue
                m = int(val)
                lhs = Fraction(lam2 * comb(m, 2))
                rhs = Fraction(b * comb(t, 2))
                holds = lhs == rhs
                if not holds:
                    moment["holds_all"] = False
                    moment["violations"].append(t)
                moment["lhs_rhs"].append(
                    {
                        "t": t,
                        "size": m,
                        "integral": True,
                        "lhs": str(lhs),
                        "rhs": str(rhs),
                        "holds": holds,
                    }
                )
        else:
            moment["holds_all"] = None

        entry = {
            "name": name,
            "file": os.path.relpath(path, REPO).replace(os.sep, "/"),
            "v": v,
            "b": b,
            "k": k,
            "r": r,
            "lambda": lam2,
            "rank_A": rank_A,
            "per_t": per_t,
            "spectrum": spectrum,
            "counts": counts,
            "moment_check": moment,
            "file_header": {
                "declared_v": v,
                "declared_b": board["b_declared"],
                "actual_b": b,
                "actual_k_set": kset,
                "header_matches": board["b_declared"] == b,
            },
            "regularity": {
                "block_regular": stats["block_regular"],
                "point_regular": stats["point_regular"],
                "r_values": stats["r_values"],
            },
            "t_design_lambdas": stats["lambda_stack"],
            "gram_certificate": {
                "A_T_A_matches": gram_ok,
                "detail": gram_cert,
            },
            "gauss_bonus": {},
        }
        # GF(2) rank, cheap and informative for 2-power boards
        entry["gauss_bonus"]["rank_gf2"] = gf2_rank(A, v)
        results.append(entry)

    payload = {
        "experiment": "cis-constant-intersection-20261201",
        "subtask": "independent_small_designs",
        "arithmetic": "exact (fractions.Fraction); 0/1 enumeration is exhaustive",
        "boards_source": "research/experiments/design-kyouen-witt-20261125/output/",
        "notes": {
            "why_spectrum_is_trivial": (
                "Each board is a non-trivial 2-(v,k,lam) design with r > lam, so "
                "A^T A = (r-lam) I + lam J is positive definite with eigenvalues "
                "r-lam (>0) and v*lam + r - lam = r*k (>0); hence rank(A) = v for "
                "every board. Because A((t/k)1) = t*1, the vector (t/k)1 is a "
                "rational solution for every t, and rank(A) = v makes it the only "
                "one. It is 0/1 exactly for t = 0 (x = 0) and t = k (x = 1), so "
                "the constant-intersection sets are only the empty set and the "
                "full point set. d_t = 0 for all t on all four boards."
            ),
            "w11_premise_correction": (
                "The task text describes W_11 as the biplane 2-(11,5,2) with 11 "
                "blocks of size 5. The file board_w11.txt actually declares and "
                "contains 66 blocks of size 5 on 11 points: it is the 2-(11,5,12) "
                "design, in fact the 4-(11,5,1) derived Witt design (every "
                "4-subset in exactly one block, 66*5 = 330 = C(11,4)), not an "
                "11-block biplane."
            ),
            "w12_content": (
                "board_w12.txt declares and contains 132 blocks of size 6 on 12 "
                "points: the 2-(12,6,30) design which is 5-(12,6,1), i.e. the "
                "small Witt design S(5,6,12) (every 5-subset in exactly one "
                "block, 132*6 = 792 = C(12,5))."
            ),
        },
        "boards": results,
    }
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=1)
        fh.write("\n")
    print("wrote", args.out)
    for e in results:
        print(
            f"{e['name']:8s} v={e['v']:2d} b={e['b']:3d} k={e['k']} r={e['r']} "
            f"lam={e['lambda']} rank={e['rank_A']:2d} counts={e['counts']}"
        )
    return payload


def gf2_rank(A, v):
    rows = [sum((A[i][j] & 1) << j for j in range(v)) for i in range(len(A))]
    rank = 0
    for c in range(v):
        bit = 1 << c
        piv = None
        for i in range(rank, len(rows)):
            if rows[i] & bit:
                piv = i
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for i in range(len(rows)):
            if i != rank and (rows[i] & bit):
                rows[i] ^= rows[rank]
        rank += 1
    return rank


if __name__ == "__main__":
    main()
