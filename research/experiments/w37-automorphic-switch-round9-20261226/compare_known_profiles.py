#!/usr/bin/env python3
"""Compare exact skew-common-neighbour profiles of new switched m4 covers
against all stored maximal symmetric catalog covers (catalog27426_masks.npy).
Parallelized with multiprocessing; each worker rebuilds W(3,7) line-neighbour bitsets.
"""
from __future__ import annotations

import gzip
import json
import multiprocessing as mp
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def init():
    global N, LINES
    sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
    import wplane
    LINES = wplane.build(7)["iso_lines"]
    N = []
    for i in range(400):
        m = 0
        for j in range(400):
            if set(LINES[i]) & set(LINES[j]):
                m |= 1 << j
        N.append(m)


def profile(mask):
    ids = [i for i in range(400) if mask >> i & 1]
    assert len(ids) == 200
    h = Counter()
    total = 0
    for ai, a in enumerate(ids):
        ni = N[a] & mask
        total += ni.bit_count()
        for bj in range(ai + 1, 200):
            if not (ni >> ids[bj] & 1):
                h[(ni & N[ids[bj]] & mask).bit_count()] += 1
    assert total == 5000 and sum(h.values()) == 17500
    return tuple(sorted(h.items()))


def work_known(items):
    out = []
    for rowidx, row in items:
        out.append((int(rowidx), profile(_row_to_mask(row))))
    return out


def work_new(items):
    return [(int(key), profile(int(mask))) for key, mask in items]


def _row_to_mask(row):
    m = 0
    for w in range(7):
        m |= int(row[w]) << (64 * w)
    return m


def main():
    import numpy as np
    scratch = ROOT / "scratch/automorphic-switch-round9"
    # Tracked-only reproduction: the 27,480-row catalog npy and raw hits are
    # large scratch intermediates; final masks and the prior profile counts
    # are shipped under output/. If raw scratch is present, audit it directly.
    if (scratch / "catalog27426_masks.npy").exists() and (scratch / "hits_bench100k.json").exists():
        arr = np.load(scratch / "catalog27426_masks.npy")
        hits = json.loads((scratch / "hits_bench100k.json").read_text())
        uniq = sorted({int(h["Cnew_hex"], 16) for h in hits})
        event_count = len(hits)
    else:
        arr = None
        with gzip.open(HERE / "output/new_covers_all1670_masks.txt.gz", "rt") as f:
            uniq = sorted({int(line.strip(), 16) for line in f if line.strip()})
        event_count = 1714
    t0 = time.time()
    nproc = 8
    prior = HERE / "profile_comparison.json"
    cached_known = None
    if prior.exists():
        old = json.loads(prior.read_text())
        if (arr is None or old.get("known_catalog_masks") == int(len(arr))) and len(old.get("known_profile_counts", {})) == old.get("known_distinct_profiles"):
            cached_known = Counter({tuple((int(k), int(v)) for k, v in eval(ph)): c
                                    for ph, c in old["known_profile_counts"].items()})
            print("reusing", len(cached_known), "known profiles", flush=True)
    with mp.Pool(nproc, initializer=init) as pool:
        if cached_known is not None:
            known_profiles = cached_known
        else:
            assert arr is not None
            chunks = [[(i + j, arr[i + j]) for j in range(len(arr[i:i + 600]))]
                      for i in range(0, len(arr), 600)]
            known_profiles = Counter()
            known_examples = {}
            for res in pool.imap_unordered(work_known, chunks):
                for rowidx, ph in res:
                    known_profiles[ph] += 1
                    known_examples.setdefault(ph, int(rowidx))
            print("known catalog profiles", len(known_profiles), "elapsed", round(time.time() - t0, 1), flush=True)
        new_chunks = [[(i + j, uniq[i + j]) for j in range(len(uniq[i:i + 150]))]
                      for i in range(0, len(uniq), 150)]
        new_profiles = Counter()
        new_examples = {}
        for res in pool.imap_unordered(work_new, new_chunks):
            for mask, ph in res:
                new_profiles[ph] += 1
                new_examples.setdefault(ph, mask)
    new_only = [ph for ph in new_profiles if ph not in known_profiles]
    shared = [ph for ph in new_profiles if ph in known_profiles]
    out = dict(
        known_catalog_masks=int(len(arr)) if arr is not None else 27480,
        known_distinct_profiles=len(known_profiles),
        new_unique_masks=len(uniq), new_mask_events=event_count,
        new_distinct_profiles=len(new_profiles),
        new_profiles_not_in_known_catalog=[dict(profile=dict(ph), count=new_profiles[ph],
                                                  example_hex=hex(new_examples[ph])) for ph in sorted(new_only, key=lambda p: -new_profiles[p])],
        new_profiles_also_known=[dict(profile=dict(ph), new_count=new_profiles[ph],
                                       known_count=known_profiles[ph], example_hex=hex(new_examples[ph])) for ph in sorted(shared, key=lambda p: -new_profiles[p])],
        known_profile_counts={str(list(ph)): c for ph, c in known_profiles.items()},
        elapsed_s=round(time.time() - t0, 2),
    )
    HERE.mkdir(parents=True, exist_ok=True)
    (HERE / "profile_comparison.json").write_text(json.dumps(out, indent=1) + "\n")
    print("new masks", len(uniq), "new profiles", len(new_profiles),
          "NEW-ONLY profiles", len(new_only), "shared with known", len(shared),
          "new masks whose profile NEW-ONLY", sum(new_profiles[p] for p in new_only),
          "elapsed", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
