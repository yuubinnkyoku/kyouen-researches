#!/usr/bin/env python3
"""Round27 asset builder/verifier (scratch/orbit-flips-round27 only).

Reads tracked read-only assets:
  - w37-bminus-round24-20261227/out/{N,H,S_known,line_perm_B}.npy
  - w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json
  - w37-cegar-asym-round19-20261226/out/transvections.bin
  - w37-m2-hybrids-round13-20261226/among186/pools.json.gz (key B = known1428)
Writes only under scratch/orbit-flips-round27/out/.
"""
from __future__ import annotations
import gzip
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
OUT = EXP / "out"
ROOT = EXP.parents[1]
R = ROOT / "research/experiments"
B24 = R / "w37-bminus-round24-20261227" / "out"
CLOSURE = R / "w37-bfixed-normalizer-closure-round17-20261226" / "out" / "orbit_closure.json"
TRANS = R / "w37-cegar-asym-round19-20261226" / "out" / "transvections.bin"
TRANS_META = R / "w37-cegar-asym-round19-20261226" / "out" / "prep_meta.json"
POOLS = R / "w37-m2-hybrids-round13-20261226" / "among186" / "pools.json.gz"
EXPECTED_TRANS_SHA = "864964c94b0e574b616f2f30a38a2efd46e6e2f4c83568874ebf8989300417b1"


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    t0 = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    rep = {}

    N = np.load(B24 / "N.npy")
    H = np.load(B24 / "H.npy")
    S = np.load(B24 / "S_known.npy")
    lp = np.load(B24 / "line_perm_B.npy")
    assert N.shape == (400, 400) and N.dtype == np.int8
    assert H.shape == (400, 400) and H.dtype == np.int8
    assert S.shape == (10080, 400) and S.dtype == np.int8
    assert lp.shape == (400,) and lp.dtype == np.int32
    assert set(np.unique(N).tolist()) == {0, 1}
    assert set(np.unique(H).tolist()) == {0, 1}
    assert set(np.unique(S).tolist()) == {0, 1}
    assert np.array_equal(H, H.T)
    assert np.array_equal(np.diag(H), np.zeros(400, dtype=np.int8))
    # line incidence: 8 points per line, 8 lines per point
    assert set(N.sum(0).tolist()) == {8} and set(N.sum(1).tolist()) == {8}
    # Gram relation H = N^T N - 8 I : two distinct lines intersect in at most one isotropic point
    G = N.T.astype(np.int16) @ N.astype(np.int16)
    assert np.array_equal(G - 8 * np.eye(400, dtype=np.int16), H.astype(np.int16))
    # rows of S are exactly 100 line indicators and loads are exactly 2
    assert set(S.sum(1).tolist()) == {100}
    loads = S.astype(np.int16) @ N.T.astype(np.int16)  # rows covers, cols points
    assert set(np.unique(loads).tolist()) == {2}
    # B line permutation: involution with 8 fixed lines; fixed lines match round24 report
    assert np.array_equal(lp[lp], np.arange(400))
    fixed = np.where(lp == np.arange(400))[0]
    assert fixed.tolist() == [180, 186, 223, 241, 272, 290, 327, 333]
    assert np.array_equal(S[:, lp], S)  # all literal known10080 are B-fixed
    rep["B"] = dict(fixed_lines=fixed.tolist(), involution=True, fixed_count=int(fixed.size))

    # geometry rebuild from tracked wplane (independent of N.npy)
    sys.path.insert(0, str(R / "w37-3ovoid-plane-20261205"))
    import wplane  # noqa: E402
    geo = wplane.build(7)
    pts, raw = geo["pts"], geo["iso_lines"]
    lines = [tuple(sorted(L)) for L in raw]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    assert len(pts) == 400
    N2 = np.zeros((400, 400), dtype=np.int8)
    for l, L in enumerate(lines):
        for p in L:
            N2[p, l] = 1
    assert np.array_equal(N2, N)
    rep["geometry_rebuild"] = "wplane.build(7) -> 400 lines x 8 points exactly matches tracked N.npy"
    del N2

    # known10080 masks from orbit_closure
    d = json.loads(CLOSURE.read_text())
    mh = d["mask_hex"]
    assert len(mh) == 10080 and d["total"] == 10080 and d["old_seeds"] == 1428 and d["new_beyond_old1428"] == 8652
    masks = [int(h, 16) for h in mh]
    assert len(set(masks)) == 10080
    assert all(m.bit_count() == 100 for m in masks)
    # cross-check masks against S_known rows
    for i, m in enumerate(masks):
        row = np.zeros(400, dtype=np.int8)
        for l in range(400):
            row[l] = (m >> l) & 1
        assert np.array_equal(row, S[i]), i
    rep["known10080"] = dict(count=10080, distinct=10080, size=100, loads="{2:400}",
                              matches_S_known=True, all_B_fixed=True, closure_sha256=sha256(CLOSURE))

    # pools: known1428 = key B, subset of known10080
    with gzip.open(POOLS, "rt", encoding="utf-8") as f:
        pd = json.load(f)
    k1428 = [int(r["hex"], 16) for r in pd["B"]]
    assert len(k1428) == 1428 and len(set(k1428)) == 1428
    kset = set(k1428)
    assert kset <= set(masks)
    assert all(((m ^ sum(1 << int(lp[l]) for l in range(400) if (m >> l) & 1)) == 0) for m in k1428)
    k1428_hex = "\n".join(format(m, "0100x") for m in k1428) + "\n"
    meta_t = json.loads(TRANS_META.read_text())
    # write exactly the tracked byte format (CRLF on this checkout) and verify set/order equality
    tracked_hex_path = R / "w37-cegar-asym-round19-20261226/out/known1428_hex.txt"
    tracked_tokens = tracked_hex_path.read_text().split()
    assert tracked_tokens == [format(m, "0100x") for m in k1428]
    (OUT / "known1428_hex.txt").write_bytes(tracked_hex_path.read_bytes())
    rep["known1428"] = dict(count=1428, subset_of_known10080=True, all_B_fixed=True,
                            pools_sha256=sha256(POOLS),
                            hex_sha256=sha256(OUT / "known1428_hex.txt"),
                            tracked_hex_sha256=sha256(tracked_hex_path),
                            tracked_meta_sha256=meta_t["known1428_sha256"])
    assert rep["known1428"]["hex_sha256"] == rep["known1428"]["tracked_hex_sha256"]
    assert rep["known1428"]["tracked_hex_sha256"] == meta_t["known1428_sha256"]

    # transvections
    tsha = sha256(TRANS)
    assert tsha == EXPECTED_TRANS_SHA
    meta = json.loads(TRANS_META.read_text())
    assert meta["perms_sha256"] == tsha
    P = np.fromfile(TRANS, dtype="<u2").reshape(2400, 400)
    assert P.shape == (2400, 400) and int(P.max()) == 399
    # every row a permutation of 0..399
    for r in range(2400):
        assert np.array_equal(np.sort(P[r]), np.arange(400, dtype=np.uint16)), r
    # cross-check with saved transvection matrices: each is symplectic over F7 (M^T J M = J)
    mats = np.load(R / "w37-cegar-asym-round19-20261226/out/transvection_mats.npy")
    assert mats.shape == (2400, 4, 4)
    J = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [6, 0, 0, 0], [0, 6, 0, 0]], dtype=np.int64)
    for r in range(2400):
        M = mats[r].astype(np.int64) % 7
        assert np.array_equal((M.T @ J @ M) % 7, J), r
        assert int(np.linalg.matrix_power(M, 1).sum()) >= 0
    # all 2400 rows preserve line intersection adjacency H
    Hb = H.astype(bool)
    for r in range(2400):
        Pr = P[r].astype(np.intp)
        assert np.array_equal(Hb[np.ix_(Pr, Pr)], Hb), r
    rep["transvections"] = dict(shape=[2400, 400], dtype="<u2", sha256=tsha,
                                matches_tracked_meta=True, all_rows_permutations=True,
                                all_2400_matrices_symplectic_mod7=True,
                                all_2400_line_perms_preserve_H=True)

    # write binary assets for C
    H.astype(np.uint8).tofile(OUT / "H400.bin")
    N.astype(np.uint8).tofile(OUT / "N400.bin")
    lp.astype("<i4").tofile(OUT / "line_perm_B.bin")
    np.ascontiguousarray(P.astype("<u2")).tofile(OUT / "transvections.bin")
    K = np.zeros((10080, 7), dtype="<u8")
    for i, m in enumerate(masks):
        for w in range(7):
            K[i, w] = (m >> (64 * w)) & ((1 << 64) - 1)
    K.tofile(OUT / "known10080.u64.bin")
    # also full 400-bit rows as 7-word uint64 (for convenience / cross-check)
    S64 = np.zeros((10080, 7), dtype="<u8")
    for i in range(10080):
        for l in np.where(S[i] == 1)[0]:
            S64[i, int(l) >> 6] |= np.uint64(1) << np.uint64(int(l) & 63)
    assert np.array_equal(S64, K)
    rep["assets"] = dict(
        H400_bin=sha256(OUT / "H400.bin"), N400_bin=sha256(OUT / "N400.bin"), line_perm_B_bin=sha256(OUT / "line_perm_B.bin"),
        transvections_bin=sha256(OUT / "transvections.bin"),
        known10080_u64_bin=sha256(OUT / "known10080.u64.bin"))
    rep["elapsed_s"] = round(time.time() - t0, 2)
    (OUT / "asset_check.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
