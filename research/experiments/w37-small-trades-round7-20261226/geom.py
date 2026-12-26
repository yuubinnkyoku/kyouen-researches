"""W(3,7) geometry, catalogue seeds, invariant line permutations, exact checks.

All work is scratch-only; tracked inputs are read read-only. Line indices are
the canonical quotient.geometry(7) ordering (verified equal to frame_data).
"""
from __future__ import annotations

import gzip
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXP = ROOT / "research/experiments"
OUT = EXP / "w37-invariant-m4-census-20261226/output"
sys.path.insert(0, str(EXP / "w37-quotient-exact-20261206"))
import quotient as Q  # noqa: E402

_G = None


def geometry():
    """Return (pts, lines, through, meetmask). meetmask[i] bit j iff lines meet."""
    global _G
    if _G is not None:
        return _G
    pts, raw = Q.geometry(7)
    lines = [tuple(sorted(L)) for L in raw]
    assert len(pts) == 400 and len(lines) == 400
    assert all(len(L) == 8 for L in lines)
    assert len({frozenset(L) for L in lines}) == 400
    through = [[] for _ in range(400)]
    for li, L in enumerate(lines):
        for p in L:
            through[p].append(li)
    assert all(len(t) == 8 for t in through)
    sets = [set(L) for L in lines]
    meetmask = [0] * 400
    for i in range(400):
        m = 0
        for j in range(400):
            if i != j and sets[i] & sets[j]:
                assert len(sets[i] & sets[j]) == 1
                m |= 1 << j
        meetmask[i] = m
    assert all(x.bit_count() == 56 for x in meetmask)
    _G = (pts, lines, through, meetmask)
    return _G


def lines_to_mask(lines):
    m = 0
    for li in lines:
        assert isinstance(li, int) and 0 <= li < 400
        m |= 1 << li
    return m


def mask_to_lines(mask):
    out = []
    while mask:
        low = mask & -mask
        out.append(low.bit_length() - 1)
        mask ^= low
    return out


def loads_of(line_indices):
    _, lines, _, _ = geometry()
    loads = [0] * 400
    for li in line_indices:
        for p in lines[li]:
            loads[p] += 1
    return loads


def load_masks_from_tsv(path):
    masks = []
    with gzip.open(path, "rt") as f:
        hdr = f.readline().rstrip("\n").split("\t")
        mi = hdr.index("mask_hex")
        for line in f:
            if not line.strip():
                continue
            row = line.rstrip("\n").split("\t")
            masks.append(int(row[mi], 16))
    return masks


def verify_m4_mask(mask):
    """Exact checks for an m=4 line cover given as a 400-bit integer mask."""
    li = mask_to_lines(mask)
    checks = {
        "size_200": len(li) == 200,
        "distinct": len(set(li)) == 200 and all(0 <= x < 400 for x in li),
        "loads_all_4": set(loads_of(li)) == {4},
    }
    checks["ok"] = all(checks.values())
    return checks


def line_permutation(M):
    """Line permutation li -> image line under projective matrix M."""
    pts, lines, _, _ = geometry()
    M = [int(x) % 7 for x in M]
    assert len(M) == 16
    point_idx = {tuple(p): i for i, p in enumerate(pts)}
    inv7 = [0, 1, 4, 5, 2, 3, 6]

    def canon(v):
        v = [int(x) % 7 for x in v]
        for x in v:
            if x:
                ip = inv7[x]
                return tuple((y * ip) % 7 for y in v)
        raise ValueError("zero")

    # pair -> line map
    pair_to_line = {}
    for li, L in enumerate(lines):
        for ai in range(len(L)):
            for bi in range(ai + 1, len(L)):
                pair_to_line[(L[ai], L[bi])] = li
    perm = []
    for li in range(400):
        u, v = lines[li][0], lines[li][1]
        pu, pv = pts[u], pts[v]
        qu = canon([sum(M[4 * r + c] * pu[c] for c in range(4)) for r in range(4)])
        qv = canon([sum(M[4 * r + c] * pv[c] for c in range(4)) for r in range(4)])
        iu, iv = point_idx[qu], point_idx[qv]
        perm.append(pair_to_line[(min(iu, iv), max(iu, iv))])
    assert sorted(perm) == list(range(400))
    return perm


REPS = {
    "B_pseudo": [0, 0, 6, 0, 0, 0, 0, 6, 1, 0, 0, 0, 0, 1, 0, 0],
    "C_outer": [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 6, 0, 0, 0, 0, 6],
    "p3_00": [2, 0, 0, 0, 0, 2, 0, 0, 0, 0, 4, 0, 0, 0, 0, 4],
    "p3_01": [1, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1, 0, 0, 0, 0, 4],
    "p5_02": [0, 0, 6, 1, 6, 6, 0, 6, 1, 0, 0, 0, 1, 1, 0, 0],
}

_PERM = {}


def rep_perm(name):
    if name not in _PERM:
        _PERM[name] = line_permutation(REPS[name])
    return _PERM[name]


def is_invariant(mask, name):
    perm = rep_perm(name)
    lines = mask_to_lines(mask)
    return all((mask >> perm[li]) & 1 for li in lines)


def group_orbit_reps_on_mask(mask, name):
    """Representatives of <rep(name)>-orbits on the lines contained in mask."""
    perm = rep_perm(name)
    contained = set(mask_to_lines(mask))
    reps = []
    seen = set()
    for li in sorted(contained):
        if li in seen:
            continue
        orb = []
        x = li
        while x not in orb:
            orb.append(x)
            x = perm[x]
        assert all(x in contained for x in orb), (name, li, orb)
        seen.update(orb)
        reps.append(li)
    return reps


def catalogue_seeds():
    """Return ordered dict seed_name -> (mask, invariant_group_name)."""
    seeds = {}
    # p5 complete census 872 (invariant under p5_02)
    for i, m in enumerate(load_masks_from_tsv(OUT / "p5_02_c_covers.tsv.gz")):
        seeds[f"p5:{i}"] = (m, "p5_02")
    # partial p3_00 / p3_01 C enumerations
    for cell in ("p3_00", "p3_01"):
        for i, m in enumerate(load_masks_from_tsv(OUT / f"{cell}_c_covers.tsv.gz")):
            seeds[f"{cell}:{i}"] = (m, cell)
    # B / C MILP closed sets
    for cell, pref in (("B_pseudo", "B_pseudo_milp_covers.tsv.gz"), ("C_outer", "C_outer_milp_covers.tsv.gz")):
        for i, m in enumerate(load_masks_from_tsv(OUT / pref)):
            seeds[f"{cell}:{i}"] = (m, cell)
    # tracked symmetric covers
    for cell in ("B_pseudo", "p3_00", "p3_01", "p5_02"):
        p = EXP / "w37-symmetric-m4-covers-20261226/output" / f"{cell}_inv_m4.json"
        d = json.load(open(p))
        seeds[f"{cell}:tracked"] = (lines_to_mask(d["lines"]), cell)
    # zero-fixed pseudo parent
    p = EXP / "w37-zero-fixed-involution-20261226/output/B_pseudo_zero_fixed_parent.json"
    d = json.load(open(p))
    seeds["zero:parent"] = (lines_to_mask(d["lines"]), "B_pseudo")
    return seeds


def verify_trade(A, R, a=None):
    """Exact verification of a line-point incidence trade t = +1_A - 1_R."""
    _, lines, _, _ = geometry()
    A = list(A)
    R = list(R)
    out = {}
    out["A_size"] = len(A)
    out["R_size"] = len(R)
    out["A_distinct"] = len(set(A)) == len(A) and all(0 <= x < 400 for x in A)
    out["R_distinct"] = len(set(R)) == len(R) and all(0 <= x < 400 for x in R)
    out["nonempty"] = len(A) > 0
    out["disjoint"] = len(set(A) & set(R)) == 0
    out["equal_sizes"] = len(A) == len(R)
    if a is not None:
        out["expected_a"] = len(A) == len(R) == a
    incA = loads_of(A)
    incR = loads_of(R)
    out["incidence_equal"] = incA == incR
    out["load_hist"] = {str(k): int(v) for k, v in sorted(Counter(incA).items())}
    out["partial_spread_A"] = max(incA) <= 1
    out["partial_spread_R"] = max(incR) <= 1
    out["support_size"] = sum(1 for x in incA if x)
    out["ok"] = (
        out["A_size"] == out["R_size"] == len(set(A)) == len(set(R))
        and out["nonempty"]
        and out["disjoint"]
        and out["incidence_equal"]
        and all(isinstance(x, int) and 0 <= x < 400 for x in A + R)
        and (a is None or out["expected_a"])
    )
    return out


def apply_trade_to_cover(mask, A, R):
    """If R subset C and A subset C^c, return C'=(C\\R) union A and checks."""
    Rm = lines_to_mask(R)
    Am = lines_to_mask(A)
    checks = {
        "R_subset_C": (Rm & mask) == Rm,
        "A_disjoint_C": (Am & mask) == 0,
    }
    newmask = (mask & ~Rm) | Am
    checks["new_size_200"] = newmask.bit_count() == 200
    checks["new_loads_all_4"] = set(loads_of(mask_to_lines(newmask))) == {4}
    checks["all_ok"] = all(checks.values())
    return newmask, checks


if __name__ == "__main__":
    pts, lines, through, meetmask = geometry()
    seeds = catalogue_seeds()
    bad = []
    for name, (m, g) in seeds.items():
        v = verify_m4_mask(m)
        inv = is_invariant(m, g)
        if not v["ok"] or not inv:
            bad.append((name, v, inv))
    print("geometry ok lines", len(lines), "seeds", len(seeds), "bad", bad[:5], "badcount", len(bad))
