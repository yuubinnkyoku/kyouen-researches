"""Step 2/3: exact degree-d Macaulay membership tests (dense, small cases)."""
import argparse
import pathlib
import sys
import time
import json

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import (ROOT, incidence_from_wplane, affine_setup, save_json, quad_coeffs)
from macaulay import macaulay_matrix_dense, quad_terms_as_pairs, membership_rows, batch_echelon_membership

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)


def get_setup(args):
    if args.q == 7:
        from common import load_frame_data, incidence_from_lines
        points, lines, rest = load_frame_data()
        return affine_setup(lines, 400, args.m, args.p)
    w = incidence_from_wplane(args.q)
    n = w["n"]
    return affine_setup(w["iso_lines"], n, args.m, args.p)


def run_one(q, m, p, d, verbose=True, save=True, method="incremental", want_dual=False):
    t0 = time.time()
    if q == 7:
        from common import load_frame_data
        _, lines, _ = load_frame_data()
        st = affine_setup(lines, 400, m, p)
    else:
        w = incidence_from_wplane(q)
        st = affine_setup(w["iso_lines"], w["n"], m, p)
    n, r = st["K"].shape
    print(f"[q={q} m={m} p={p} d={d}] n={n} affine r={r} rankN={st['rank']} x0={st['c0']}", flush=True)
    if d < 2:
        # degree 0/1: only constants/linears; q's constant+linear part decoupled
        const, lin, quad = quad_coeffs(st)
        cols = np.vstack([const[:, None], lin.T])  # dim 1+r, n columns
        A = cols.T
        res = membership_rows(A, np.array([1] + [0] * r, dtype=np.int16), p, verbose=verbose)
        # note: with only constant+linear of q_i, but true deg<=1 ideal has no quadrics; q_i are degree2 so
        # their contribution to deg<=1 is only via truncation: still membership of 1 in span of q_i in
        # total degree<=1 requires quadratic parts cancel (ignored here) -> not a valid test; skip d<2.
        raise RuntimeError("d<2 not meaningful for quadrics")
    terms = quad_terms_as_pairs(st)
    A, index, meta = macaulay_matrix_dense(st, d, terms=terms, verbose=verbose)
    dim = A.shape[0]
    target = np.zeros(dim, dtype=np.int16)
    target[index[()]] = 1
    print(f"  Macaulay: {A.shape[0]} monomial rows x {A.shape[1]} generator-multiple columns", flush=True)
    if method == "batch":
        # build A.T directly contiguous
        V = np.ascontiguousarray(A.T, dtype=np.int16)
        res = batch_echelon_membership(V, target, p, verbose=verbose, progress_every=max(1, A.shape[0] // 8), want_dual=want_dual)
    else:
        res = membership_rows(A.T, target, p, verbose=verbose, progress_every=max(1, A.shape[1] // 10))
    res.update({"q": q, "m": m, "p": p, "d": d, "n": n, "r": r, "rankN": st["rank"],
                "const_target": "1", "total_elapsed_s": round(time.time() - t0, 3)})
    print(f"  => rank={res['rank']} / {res['nrows']} columns, 1 in span: {res['target_in_span']}, {res['elapsed_s']}s", flush=True)
    if save:
        tag = f"membership_q{q}_m{m}_p{p}_d{d}.json"
        save_json(OUT / tag, res)
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--p", type=int, required=True)
    ap.add_argument("--d", type=int, required=True)
    ap.add_argument("--no-save", action="store_true")
    ap.add_argument("--method", default="incremental", choices=["incremental", "batch"])
    ap.add_argument("--tag", default=None)
    ap.add_argument("--dual", action="store_true")
    args = ap.parse_args()
    run_one(args.q, args.m, args.p, args.d, save=not args.no_save, method=args.method, want_dual=args.dual)
