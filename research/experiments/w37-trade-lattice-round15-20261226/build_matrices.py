"""Round15 task-66: load W(3,7) geometry + known 1621 two-covers, build A and D.

Scratch-only. Reads tracked files read-only. Outputs data/A.npy, data/D.npy,
data/meta.json.
"""
from __future__ import annotations
import gzip, json, sys, time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
import wplane  # noqa: E402

POOLS = ROOT / "research/experiments/w37-m2-hybrids-round13-20261226/among186/pools.json.gz"
OUT = HERE / "data"


def main():
    OUT.mkdir(exist_ok=True)
    t0 = time.time()
    g = wplane.build(7)
    lines = [tuple(sorted(L)) for L in g["iso_lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    A = np.zeros((400, 400), dtype=np.int16)
    for l, L in enumerate(lines):
        for p in L:
            A[p, l] = 1
    assert A.sum() == 3200 and (A.sum(axis=0) == 8).all() and (A.sum(axis=1) == 8).all()
    print("A built", time.time() - t0, flush=True)

    pools = json.load(gzip.open(POOLS, "rt"))
    recs = []
    for pool in ("A", "B", "E"):
        for r in pools[pool]:
            rr = dict(r)
            rr.setdefault("pool", pool)
            rr["pool_group"] = pool
            recs.append(rr)
    assert len(recs) == 1621
    masks = []
    seen = set()
    for r in recs:
        b = bytes.fromhex(r["hex"])
        assert len(b) == 50
        m = int.from_bytes(b, "big")
        # docs: hex is big-endian 400-bit mask; bit l = line l. Use int(hex,16)
        m2 = int(r["hex"], 16)
        assert m == m2
        assert m < (1 << 400)
        assert m not in seen
        seen.add(m)
        masks.append(m)
    print("masks loaded", len(masks), flush=True)

    # Validate every mask is a valid 2-cover: 100 lines, each point load 2.
    M = np.zeros((len(masks), 400), dtype=np.int16)
    for i, m in enumerate(masks):
        ls = []
        x = m
        while x:
            b = x & -x
            ls.append(b.bit_length() - 1)
            x ^= b
        assert len(ls) == 100, (i, len(ls), recs[i].get("cid"), recs[i].get("pool"))
        M[i, ls] = 1
    loads = M @ A.T
    assert (loads == 2).all(), np.unique(loads, return_counts=True)
    print("all 1621 masks valid 2-covers: loads {2:400}", flush=True)

    # D rows = m_i - m_0 (in {-1,0,1}) for i=1..1620
    base_idx = 0
    D = M[1:] - M[0:1]
    assert D.shape == (1620, 400)
    assert D.min() == -1 and D.max() == 1
    ADt = A.astype(np.int32) @ D.T.astype(np.int32)
    assert (ADt == 0).all(), "A D^T nonzero!"
    assert (D[0] != 0).any()
    np.save(OUT / "A.npy", A.astype(np.int8))
    np.save(OUT / "D.npy", D.astype(np.int8))
    np.save(OUT / "masks.npy", M.astype(np.int8))
    meta = dict(
        n=400, pools={p: len(pools[p]) for p in ("A", "B", "E")},
        total=len(masks), base_idx=base_idx,
        base_record=recs[0],
        D_shape=list(D.shape), ADt_zero=True, all_masks_valid_2covers=True,
        lines=lines,
        record_ids=[dict(pool=r["pool_group"], idx=r.get("idx"), cid=r.get("cid"),
                         source=r.get("source"), profile_label=r.get("profile_label"),
                         overlap_Y0=r.get("overlap_Y0")) for r in recs],
        elapsed=time.time() - t0,
    )
    (OUT / "meta.json").write_text(json.dumps(meta))
    # Also save masks as hex list and base record
    np.save(OUT / "base_mask_bits.npy", M[0].astype(np.int8))
    print("saved", OUT, "elapsed", time.time() - t0, flush=True)
    print("base record:", recs[0], flush=True)


if __name__ == "__main__":
    main()
