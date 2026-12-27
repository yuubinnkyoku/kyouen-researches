#!/usr/bin/env python3
"""Generate sampled explicit known-orbit covers s = g(K) (and pair specs).

K is uniform from the literal tracked known10080 B-fixed census; g is a
product of uniformly random symplectic transvections from the tracked
2400x400 line permutation table (tracked w37-cegar-asym-round19 out).
Writes only scratch/orbit-flips-round27/out/.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
OUT = EXP / "out"
ROOT = EXP.parents[1]
TRACKED_N = ROOT / "research/experiments/w37-bminus-round24-20261227/out/N.npy"


def words_from_lines(lines):
    w = np.zeros(7, dtype=np.uint64)
    for l in lines:
        w[int(l) >> 6] |= np.uint64(1) << np.uint64(int(l) & 63)
    return w


def int_from_words(w):
    return sum(int(w[i]) << (64 * i) for i in range(7))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nA", type=int, default=10000)
    ap.add_argument("--nB", type=int, default=10000)
    ap.add_argument("--nC", type=int, default=3000)
    ap.add_argument("--nD", type=int, default=3000)
    ap.add_argument("--seed", type=int, default=270127)
    ap.add_argument("--tag", default="main")
    args = ap.parse_args()
    t0 = time.time()
    rng = np.random.default_rng(args.seed)

    P = np.fromfile(OUT / "transvections.bin", dtype="<u2").reshape(2400, 400)
    K = np.fromfile(OUT / "known10080.u64.bin", dtype="<u8").reshape(10080, 7)
    lp = np.fromfile(OUT / "line_perm_B.bin", dtype="<i4")
    N = np.load(TRACKED_N).astype(np.float32)
    H = np.fromfile(OUT / "H400.bin", dtype=np.uint8).reshape(400, 400)
    # literal census set of python ints
    literal = set(int_from_words(K[i]) for i in range(10080))
    assert len(literal) == 10080
    # line lists from K words
    K_lines = np.empty((10080, 100), dtype=np.int32)
    for i in range(10080):
        ls = []
        for w in range(7):
            bits = int(K[i, w])
            while bits:
                b = bits & -bits
                ls.append(w * 64 + b.bit_length() - 1)
                bits ^= b
        assert len(ls) == 100
        K_lines[i] = ls
    assert int(K_lines.max()) == 399
    # B map as python function on mask ints (400 bit)
    lp_list = lp.tolist()
    # precompute bit mapping helper: B(mask) by looping set bits

    def bmap(m):
        out = 0
        x = m
        while x:
            b = x & -x
            l = b.bit_length() - 1
            out |= 1 << lp_list[l]
            x ^= b
        return out

    orbit_words = []
    meta = []  # cover_id, K_index, n_transvections_total, role
    pair_rows = []  # pair_id, scheme, s_src, s_idx, t_src, t_idx

    def add_cover(kidx, steps):
        nonlocal orbit_words
        cur = K_lines[kidx].copy()
        for r in steps:
            cur = P[int(r)][cur]
        w = words_from_lines(cur)
        orbit_words.append(w)
        cid = len(orbit_words) - 1
        return cid

    def rand_steps(L):
        return rng.integers(0, 2400, size=L)

    # Scheme A: independent random orbit cover s=g1 K1 vs t=g2 K2
    for i in range(args.nA):
        Ls = int(rng.integers(20, 101))
        Lt = int(rng.integers(20, 101))
        Ks = int(rng.integers(10080))
        Kt = int(rng.integers(10080))
        s = add_cover(Ks, rand_steps(Ls))
        meta.append([s, Ks, Ls, "A_s", i])
        t = add_cover(Kt, rand_steps(Lt))
        meta.append([t, Kt, Lt, "A_t", i])
        pair_rows.append([len(pair_rows), "A", 0, s, 0, t])

    # Scheme B: literal B-fixed known10080 K (source known) vs random orbit g K'
    for i in range(args.nB):
        Lt = int(rng.integers(20, 101))
        Ks = int(rng.integers(10080))
        Kt = int(rng.integers(10080))
        t = add_cover(Kt, rand_steps(Lt))
        meta.append([t, Kt, Lt, "B_t", i])
        pair_rows.append([len(pair_rows), "B", 1, Ks, 0, t])

    # Scheme C: shared random prefix g (length 20..100): s=g(K1), t=g(h(K2)), h short 1..6
    for i in range(args.nC):
        Lg = int(rng.integers(20, 101))
        K1 = int(rng.integers(0, 10080))
        same = (i % 2 == 0)
        K2 = K1 if same else int(rng.integers(10080))
        Lh = int(rng.integers(1, 7))
        g = rand_steps(Lg)
        h = rand_steps(Lh)
        s = add_cover(K1, g)
        meta.append([s, K1, Lg, "C_s", i])
        t = add_cover(K2, np.concatenate([h, g]))
        meta.append([t, K2, Lh + Lg, "C_t", i])
        scheme = "C_same" if K1 == K2 else "C_diff"
        pair_rows.append([len(pair_rows), scheme, 0, s, 0, t])

    # Scheme D: literal B-fixed K vs short transport h(K') (h length 1..6)
    for i in range(args.nD):
        K1 = int(rng.integers(10080))
        same = (i % 2 == 0)
        K2 = K1 if same else int(rng.integers(10080))
        Lh = int(rng.integers(1, 7))
        h = rand_steps(Lh)
        t = add_cover(K2, h)
        meta.append([t, K2, Lh, "D_t", i])
        scheme = "D_same" if K1 == K2 else "D_diff"
        pair_rows.append([len(pair_rows), scheme, 1, K1, 0, t])

    # save
    n = len(orbit_words)
    W = np.stack(orbit_words).astype("<u8")
    assert W.shape == (n, 7)
    W.tofile(OUT / f"orbit_covers_{args.tag}.u64.bin")
    with open(OUT / f"orbit_covers_{args.tag}_meta.tsv", "w", newline="\n") as f:
        f.write("orbit_cover_id\tK_index\twalk_len\trole\tpair_serial\n")
        for row in meta:
            f.write("\t".join(map(str, row)) + "\n")
    with open(OUT / f"pair_specs_{args.tag}.tsv", "w", newline="\n") as f:
        f.write("pair_id\tscheme\ts_src\ts_idx\tt_src\tt_idx\n")
        for row in pair_rows:
            f.write("\t".join(map(str, row)) + "\n")

    # ---- validate every generated orbit cover directly from incidence ----
    masks = [int_from_words(W[i]) for i in range(n)]
    pop = np.array([m.bit_count() for m in masks], dtype=np.int32)
    assert set(pop.tolist()) == {100}, set(pop.tolist())
    # loads via incidence N (points x lines): S @ N.T
    S = np.zeros((n, 400), dtype=np.float32)
    for i in range(n):
        for w in range(7):
            bits = int(W[i, w])
            while bits:
                b = bits & -bits
                S[i, w * 64 + b.bit_length() - 1] = 1.0
                bits ^= b
    loads = S @ N.T
    assert loads.shape == (n, 400)
    assert np.all(loads == 2.0), np.unique(loads)
    # B-fixedness and literal membership
    bfixed = np.zeros(n, dtype=bool)
    lit = np.zeros(n, dtype=bool)
    for i in range(n):
        bfixed[i] = (bmap(masks[i]) == masks[i])
        lit[i] = masks[i] in literal
    # verify distinct count within each role? global unique
    unique_masks = len(set(masks))
    # save per-cover validation tsv
    with open(OUT / f"orbit_covers_{args.tag}_validation.tsv", "w", newline="\n") as f:
        f.write("orbit_cover_id\tK_index\twalk_len\trole\tpopcount\tloads_all2\tB_fixed\tliteral_known10080\tmask_hex\n")
        for i in range(n):
            r = meta[i]
            f.write(f"{i}\t{r[1]}\t{r[2]}\t{r[3]}\t{pop[i]}\t1\t{int(bfixed[i])}\t{int(lit[i])}\t{format(masks[i], '0100x')}\n")
    summary = dict(tag=args.tag, seed=args.seed, nA=args.nA, nB=args.nB, nC=args.nC, nD=args.nD,
                   orbit_covers=n, pairs=len(pair_rows), unique_orbit_covers=unique_masks,
                   all_size100=True, all_loads2=True,
                   B_fixed_count=int(bfixed.sum()), non_B_fixed_count=int((~bfixed).sum()),
                   literal_known10080_count=int(lit.sum()), outside_literal_known10080=int((~lit).sum()),
                   role_counts={k: int(sum(1 for r in meta if r[3].split("_")[0] == k)) for k in ["A", "B", "C", "D"]},
                   role_Bfixed={k: int(sum(1 for i, r in enumerate(meta) if r[3].split("_")[0] == k and bfixed[i])) for k in ["A", "B", "C", "D"]},
                   role_literal={k: int(sum(1 for i, r in enumerate(meta) if r[3].split("_")[0] == k and lit[i])) for k in ["A", "B", "C", "D"]},
                   loads_hist={"2": int((loads == 2).sum())},
                   elapsed_s=round(time.time() - t0, 2))
    (OUT / f"gen_summary_{args.tag}.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1), flush=True)


if __name__ == "__main__":
    main()
