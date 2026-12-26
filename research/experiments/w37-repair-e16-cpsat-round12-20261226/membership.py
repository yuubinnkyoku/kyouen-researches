"""Membership of a verified 100-line 2-cover in the tracked B_pseudo-invariant known1428 family.

Usage: python membership.py <mask_hex_or_json_key> [...]
Inputs may be 100-hex mask, or path to JSON with 'mask_hex', 'Hnew', or 'H'.
Direct membership in the fixed 1428 list; if not direct, random Sp transvection walk
until a known1428 mask is hit (records iteration) or max steps exhausted.
"""
from __future__ import annotations
import json, random, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
known = set(int(x, 16) for x in json.loads((HERE / "known1428_masks.json").read_text())["mask_hex"])
P = np.load(HERE / "transvections_2400x400.npy")


def mask_of(sel):
    m = 0
    for l in sel:
        m |= 1 << l
    return m


def walk(m, steps, seed):
    rng = random.Random(seed)
    cur = [l for l in range(400) if (m >> l) & 1]
    t0 = time.time()
    for s in range(steps):
        row = P[rng.getrandbits(16) % 2400]
        mm = 0
        for x in cur:
            mm |= 1 << int(row[x])
        if mm in known:
            return dict(hit_iter=s + 1, steps=s + 1, elapsed_s=round(time.time() - t0, 2))
        cur = [l for l in range(400) if (mm >> l) & 1]
    return dict(hit_iter=None, steps=steps, elapsed_s=round(time.time() - t0, 2))


def main():
    for arg in sys.argv[1:]:
        if Path(arg).exists():
            d = json.loads(Path(arg).read_text())
            if "mask_hex" in d:
                m = int(d["mask_hex"], 16)
            elif "Hnew" in d:
                m = mask_of(d["Hnew"])
            else:
                m = mask_of(d["H"])
            label = arg
        else:
            m = int(arg, 16)
            label = arg[:24]
        out = dict(label=label, mask_hex=format(m, "0100x"), direct_in_known1428=m in known,
                   bit_count=m.bit_count())
        if not out["direct_in_known1428"]:
            out.update(walk(m, 200000, 20261226))
        print(json.dumps(out), flush=True)


if __name__ == "__main__":
    main()
