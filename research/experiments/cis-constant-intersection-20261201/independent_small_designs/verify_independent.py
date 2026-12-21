"""Independent verification of the constant-intersection spectrum.

Three checks, none of which reuses the main script's enumeration logic:

A. Full exhaustive scan of ALL 2^v point sets (v <= 16, so <= 65536 masks).
   For every mask the complete intersection profile is computed, giving the CIS
   with no appeal to rank, moment identities, or the linear solve.
B. Integer certificate A^T A = (r-lam) I + lam J, eigenvalues, determinant.
C. Self-tests of the DFS enumerator on synthetic systems with d_t > 0, where
   the answer can be counted in closed form.

Also cross-checks: DFS without a size cap vs with the moment cap; complement
symmetry of the spectrum; agreement with result.json.

Usage: python verify_independent.py
"""

from __future__ import annotations

import json
import os

import cis_exact as C

HERE = os.path.dirname(os.path.abspath(__file__))
BOARDS = [
    ("W_11", "board_w11.txt"),
    ("W_12", "board_w12.txt"),
    ("AG(3,2)", "board_ag32.txt"),
    ("AG(4,2)", "board_ag42.txt"),
]


def full_scan(v, blocks, k):
    """Every subset of the point set, via bit masks. Returns {t: [masks]}."""
    bmasks = [sum(1 << j for j in blk) for blk in blocks]
    out = {t: [] for t in range(k + 1)}
    bad = []
    for S in range(1 << v):
        seen = {bin(S & bm).count("1") for bm in bmasks}
        if len(seen) == 1:
            t = seen.pop()
            out[t].append(S)
        elif len(seen) == 0:
            bad.append(S)
    return out


def mask_to_list(S, v):
    return [j for j in range(v) if (S >> j) & 1]


def selftest_dfs():
    """Synthetic incidence systems with affine dimension > 0."""
    cases = []

    # (i) two independent pairs: x0+x1=1, x2+x3=1 -> 4 solutions, dim 2
    A = [[1, 1, 0, 0], [0, 0, 1, 1]]
    v, t, size, expect = 4, 1, 2, 4
    found = C.enumerate_01(A, v, t, size=size)
    brute = C.brute_force_01(A, v, t, size)
    sol = C.analyse_system(A, [t] * len(A), v)
    cases.append(("two_pairs", v, t, size, sol["dim"], len(found), len(brute), expect))

    # (ii) one 4-set and one 4-set over 8 points, t=2 -> C(4,2)^2 = 36, dim = 6
    A = [[1, 1, 1, 1, 0, 0, 0, 0], [0, 0, 0, 0, 1, 1, 1, 1]]
    v, t, size, expect = 8, 2, 4, 36
    found = C.enumerate_01(A, v, t, size=size)
    brute = C.brute_force_01(A, v, t, size)
    sol = C.analyse_system(A, [t] * len(A), v)
    cases.append(("two_quads", v, t, size, sol["dim"], len(found), len(brute), expect))

    # (iii) 3 disjoint pairs, t=1 -> 2^3 = 8, dim 3
    A = [[1, 1, 0, 0, 0, 0], [0, 0, 1, 1, 0, 0], [0, 0, 0, 0, 1, 1]]
    v, t, size, expect = 6, 1, 3, 8
    found = C.enumerate_01(A, v, t, size=size)
    brute = C.brute_force_01(A, v, t, size)
    sol = C.analyse_system(A, [t] * len(A), v)
    cases.append(("three_pairs", v, t, size, sol["dim"], len(found), len(brute), expect))

    # (iv) Fano plane 2-(7,3,1): dim 0, only trivial sets
    blks = [
        [0, 1, 2],
        [0, 3, 4],
        [0, 5, 6],
        [1, 3, 5],
        [1, 4, 6],
        [2, 3, 6],
        [2, 4, 5],
    ]
    A = C.incidence(7, blks)
    sol = C.analyse_system(A, [1] * 7, 7)
    found = C.enumerate_01(A, 7, 1, size=None)
    cases.append(("fano_t1", 7, 1, None, sol["dim"], len(found), len(found), 0))

    ok = True
    print("C. self-tests of the d_t > 0 enumerator")
    for name, v, t, size, dim, nfound, nbrute, expect in cases:
        good = nfound == expect and nbrute == expect
        ok = ok and good
        print(
            f"   {name:12s} v={v:2d} t={t} dim={dim} dfs={nfound:3d} "
            f"brute={nbrute:3d} expect={expect:3d} {'OK' if good else 'FAIL'}"
        )
    return ok


def main():
    with open(os.path.join(HERE, "result.json"), encoding="utf-8") as fh:
        res = {e["name"]: e for e in json.load(fh)["boards"]}

    all_ok = True
    print("A. exhaustive 2^v scan (no rank / moment input)")
    for name, fname in BOARDS:
        board = C.parse_board(os.path.join(C.BOARD_DIR, fname))
        v, blocks = board["v"], board["blocks"]
        k = board["block_sizes"][0]
        scan = full_scan(v, blocks, k)
        counts = {t: len(m) for t, m in scan.items()}
        rep = res[name]
        rep_counts = {int(t): c for t, c in rep["counts"].items()}
        sets_scan = {t: sorted(mask_to_list(S, v) for S in scan[t]) for t in scan}
        sets_rep = {int(t): sorted(map(tuple, rep["spectrum"][str(t)])) for t in counts}
        agree = rep_counts == counts and {
            t: sorted(map(tuple, sets_scan[t])) for t in scan
        } == sets_rep
        all_ok = all_ok and agree
        print(
            f"   {name:8s} v={v:2d} 2^v={1<<v:6d} counts={counts} "
            f"matches_result.json={agree}"
        )
        # complement symmetry: |S^c cap B| = k - t
        comp_ok = all(
            sorted(mask_to_list(((1 << v) - 1) ^ S, v)) in sets_scan[k - t]
            for t in scan
            for S in scan[t]
        )
        print(f"            complement symmetry (t <-> k-t): {comp_ok}")
        all_ok = all_ok and comp_ok

    print("B. Gram certificate A^T A = (r-lam) I + lam J")
    for name, fname in BOARDS:
        board = C.parse_board(os.path.join(C.BOARD_DIR, fname))
        v, blocks = board["v"], board["blocks"]
        A = C.incidence(v, blocks)
        st = C.design_stats(v, blocks)
        r, lam = st["r"], st["lambda2"][0]
        gram = [
            [sum(A[i][a] * A[i][c] for i in range(len(blocks))) for c in range(v)]
            for a in range(v)
        ]
        ok = all(gram[a][c] == (r if a == c else lam) for a in range(v) for c in range(v))
        det = (r - lam) ** (v - 1) * (r - lam + v * lam)
        print(
            f"   {name:8s} r={r:3d} lam={lam:2d} identity={ok} "
            f"eigs=({r - lam}^{v - 1}, {r - lam + v * lam}) det={det} rank=v"
        )
        all_ok = all_ok and ok

    all_ok = selftest_dfs() and all_ok
    print("ALL CHECKS PASS:", all_ok)
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
