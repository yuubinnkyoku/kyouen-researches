#!/usr/bin/env python3
"""Round21 shared utilities: explicit order-4 elements, C4 balanced-slice model
data, t-action on short choices, and known-orbit calibration helpers.

Scratch only.  Reuses the tracked geometry library symlib.py from
research/experiments/w37-other-sym-round14-20261226 (read-only).
"""
from __future__ import annotations

import gzip
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[1]
OUT = HERE / "output"
OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(ROOT / "research/experiments/w37-3ovoid-plane-20261205"))
sys.path.insert(0, str(ROOT / "research/experiments/w37-other-sym-round14-20261226"))
import symlib  # noqa: E402

R19 = ROOT / "research/experiments/w37-balanced-c8-round19-20261226"
ORDER4_JSON = R19 / "output/order4_elements.json"
KNOWN_GZ = R19 / "output/known_orbit_masks.txt.gz"
KNOWN1428_TXT = R19 / "output/known1428_masks.txt"

KNOWN_PROFILES = {
    "H_A": {0: 2356, 1: 1664, 2: 456, 3: 72, 4: 2},
    "H_B": {0: 2296, 1: 1744, 2: 476, 3: 32, 4: 2},
    "Y0_type": {0: 2422, 1: 1592, 2: 416, 3: 104, 4: 16},
}


def cycles(perm):
    """Cycle decomposition (sorted by minimum element) of a permutation list."""
    return symlib.orbit_partition(perm)


def load_geo():
    return symlib.Geo()


def load_raw_elements():
    return json.loads(ORDER4_JSON.read_text())


def load_known_masks():
    masks = [int(s, 16) for s in gzip.open(KNOWN_GZ, "rt").read().split()]
    masks1428 = [int(s, 16) for s in KNOWN1428_TXT.read_text().split()]
    assert len(masks) == 10080 and len(set(masks)) == 10080
    assert len(masks1428) == 1428 and set(masks1428) <= set(masks)
    return sorted(masks), sorted(masks1428)


def verify_element(geo, raw, index):
    """Independently recompute everything from the explicit matrix M.

    Returns (meta, data) where meta records cycle types and checks, data holds
    the C4 balanced-slice model arrays.
    """
    M = np.array(raw["M"], dtype=int) % 7
    symp = bool(np.all((M.T @ symlib.J @ M) % 7 == symlib.J))
    k, sc = symlib.matrix_order_projectively(M)
    perm, pmap = symlib.apply_matrix(geo, M)
    porbs = cycles(pmap)
    lorbs = cycles(perm)
    pt = Counter(len(o) for o in porbs)
    lt = Counter(len(o) for o in lorbs)
    stored = [tuple(int(x) for x in o) for o in raw["line_orbits"]]
    stored_match = [tuple(o) for o in lorbs] == stored
    assert symp and k == 4 and sc == 6
    assert pt == Counter({4: 100}), pt
    assert lt == Counter({4: 98, 2: 4}), lt
    assert stored_match
    assert sorted(l for o in lorbs for l in o) == list(range(400))

    long_orbs_lines = [o for o in lorbs if len(o) == 4]
    short_orbs = [o for o in lorbs if len(o) == 2]
    assert len(long_orbs_lines) == 98 and len(short_orbs) == 4
    short_lines = sorted(l for o in short_orbs for l in o)
    assert len(short_lines) == 8
    long_lines = sorted(l for o in long_orbs_lines for l in o)
    assert len(long_lines) == 392
    pos = {l: i for i, l in enumerate(long_lines)}
    long_orbs = [[pos[l] for l in o] for o in long_orbs_lines]
    long_inc = [[] for _ in range(400)]
    for i, l in enumerate(long_lines):
        for p in geo.lines[l]:
            long_inc[p].append(i)
    short_inc = {l: list(geo.lines[l]) for l in short_lines}
    # Also index short lines by sorted pool position.
    choices = list(itertools.combinations(range(len(short_lines)), 2))
    choice_loads = []
    for ch in choices:
        ld = [0] * 400
        for j in ch:
            for p in short_inc[short_lines[j]]:
                ld[p] += 1
        choice_loads.append(ld)
    # Pairwise short-line geometry and point short-degrees.
    short_pair_inter = [
        len(set(geo.lines[a]) & set(geo.lines[b]))
        for a, b in itertools.combinations(short_lines, 2)
    ]
    kp = [sum(1 for l in short_lines if p in geo.lines[l]) for p in range(400)]
    short_pts = set(p for l in short_lines for p in geo.lines[l])
    whole_short_point_orbits = sum(1 for o in porbs if set(o) <= short_pts)
    partial_short_point_orbits = sum(
        1 for o in porbs if (set(o) & short_pts) and not (set(o) <= short_pts)
    )

    # Action of t on the 8 short lines: 4 transpositions -> 4 size-2 orbits.
    sl_pos = {l: j for j, l in enumerate(short_lines)}
    t_short_perm = [sl_pos[perm[l]] for l in short_lines]
    assert sorted(Counter(len(o) for o in cycles(t_short_perm)).items()) == [(2, 4)]
    # Action on 28 short choices.
    choice_pos = {c: i for i, c in enumerate(choices)}
    t_choice = [choice_pos[tuple(sorted((t_short_perm[a], t_short_perm[b])))] for a, b in choices]
    t_choice_cycles = cycles(t_choice)
    assert sorted(Counter(len(o) for o in t_choice_cycles).items()) == [(1, 4), (2, 12)]
    # Action on long lines and local variable indices.
    t_long_perm = [pos[perm[l]] for l in long_lines]
    t_long_cycles = cycles(t_long_perm)
    assert sorted(Counter(len(o) for o in t_long_cycles).items()) == [(4, 98)]
    # The very first long variable belongs to a size-4 orbit; identify its cycle.
    l0 = 0
    o0 = next(o for o in t_long_cycles if l0 in o)
    assert len(o0) == 4
    # Ordering l0, t(l0), t^2(l0), t^3(l0):
    o0_seq = [l0]
    for _ in range(3):
        o0_seq.append(t_long_perm[o0_seq[-1]])
    assert sorted(o0_seq) == sorted(o0) and len(set(o0_seq)) == 4

    data = dict(
        index=index,
        seed=raw["seed"],
        M=M.tolist(),
        long_orbs_lines=[list(o) for o in long_orbs_lines],
        short_orbs=[list(o) for o in short_orbs],
        short_lines=short_lines,
        long_lines=long_lines,
        long_orbs=long_orbs,
        long_inc=long_inc,
        short_inc=short_inc,
        choices=[list(c) for c in choices],
        choice_loads=choice_loads,
        o0_seq=o0_seq,
        t_choice_perm=t_choice,
    )
    meta = dict(
        index=index,
        seed=raw["seed"],
        M=M.tolist(),
        symplectic=bool(np.all((M.T @ symlib.J @ M) % 7 == symlib.J)),
        projective_order=int(k),
        scalar=int(sc),
        point_cycle_type=dict(sorted(pt.items())),
        line_cycle_type=dict(sorted(lt.items())),
        stored_line_orbits_match=bool(stored_match),
        long_line_orbits=len(long_orbs_lines),
        long_lines=len(long_lines),
        short_orbits=[list(o) for o in short_orbs],
        short_lines=short_lines,
        short_line_pool_size=len(short_lines),
        short_choice_count=len(choices),
        short_pair_intersection_hist=dict(sorted(Counter(short_pair_inter).items())),
        short_pair_intersections_all_zero=all(v == 0 for v in short_pair_inter),
        point_short_degree_hist=dict(sorted(Counter(kp).items())),
        short_point_count=len(short_pts),
        whole_short_point_orbits=int(whole_short_point_orbits),
        partial_short_point_orbits=int(partial_short_point_orbits),
        t_short_line_perm=t_short_perm,
        t_short_line_cycles=cycles(t_short_perm),
        t_choice_perm=t_choice,
        t_choice_cycles=t_choice_cycles,
        t_choice_orbit_count=len(t_choice_cycles),
        t_long_line_perm=t_long_perm,
        o0_sequence=o0_seq,
    )
    return meta, data


def load_all_verified(geo, indices=None):
    raw = load_raw_elements()
    if indices is None:
        indices = range(len(raw))
    metas, datas = [], []
    for i in indices:
        m, d = verify_element(geo, raw[i], i)
        metas.append(m)
        datas.append(d)
    return metas, datas


def calibration_for_element(geo, meta, data, masks, masks1428=None):
    """Weights of known masks on the 98 size-4 line orbits of one element.

    Balanced slice condition: every long-orbit weight == 1 (and hence exactly
    2 short lines, since total is 100).  Also records deviation statistics.
    """
    long_orbs = data["long_orbs_lines"]
    short_lines = data["short_lines"]
    long_masks = [sum(1 << l for l in o) for o in long_orbs]
    short_mask = sum(1 << l for l in short_lines)
    assert short_mask.bit_count() == 8
    n = len(masks)
    balanced = []
    dev_hist = Counter()
    weight_multiset = Counter()
    weight_value_hist = Counter()
    short_count_hist = Counter()
    records = []
    for m in masks:
        assert m.bit_count() == 100
        ws = tuple((m & lm).bit_count() for lm in long_masks)
        assert len(ws) == 98 and sum(ws) + (m & short_mask).bit_count() == 100
        sc = (m & short_mask).bit_count()
        dev = sum(1 for w in ws if w != 1)
        dev_hist[dev] += 1
        weight_multiset[tuple(sorted(Counter(ws).items()))] += 1
        for w in ws:
            weight_value_hist[w] += 1
        short_count_hist[sc] += 1
        balanced_here = (dev == 0 and sc == 2)
        if balanced_here:
            balanced.append(m)
        records.append((m, sc, dev, ws))
    res = dict(
        element_index=meta["index"],
        total_masks=len(masks),
        distinct_masks=len(set(masks)),
        balanced_all_98_long_weights_equal_1=len(balanced),
        balanced_masks_hex=[f"{m:0100x}" for m in balanced],
        deviant_long_orbits_count_min=min(dev_hist) if dev_hist else None,
        deviant_long_orbits_count_max=max(dev_hist) if dev_hist else None,
        deviant_long_orbits_histogram={str(k): int(v) for k, v in sorted(dev_hist.items())},
        distinct_weight_multiset_patterns=len(weight_multiset),
        weight_multiset_top10=[(list(map(list, pat)), int(cnt)) for pat, cnt in weight_multiset.most_common(10)],
        weight_value_histogram={str(k): int(v) for k, v in sorted(weight_value_hist.items())},
        short_selected_count_histogram={str(k): int(v) for k, v in sorted(short_count_hist.items())},
        all_long_weights_cover_count=sum(cnt for pat, cnt in weight_multiset.items() if all(w == 1 for w, _ in pat)),
    )
    if masks1428 is not None:
        s1428 = set(masks1428)
        rr = [r for r in records if r[0] in s1428]
        assert len(rr) == len(masks1428)
        dev1428 = Counter(r[2] for r in rr)
        bal1428 = [r for r in rr if r[2] == 0 and r[1] == 2]
        res.update(
            old1428_total=len(rr),
            old1428_balanced=len(bal1428),
            old1428_deviant_histogram={str(k): int(v) for k, v in sorted(dev1428.items())},
        )
    return res, records
