#!/usr/bin/env python3
"""Independent catalog-free Python verifier (exact Python bigint 4x4 determinant,
zero shared code, zero bitboards, zero precomputed forbidden-quad tables).

Checks:
1. Field-by-field exact agreement between C++ enum/rho JSON outputs and Rust
   independent enumeration/rho JSON outputs on n=6 and n=7 (including canonical
   order-independent SplitMix64 XOR and SUM hashes, orbit counts, config counts,
   orbit-size histograms, rho/minb/tau/b/guard histograms, hard-point splits, and
   exception family/union histograms).
2. Independent pure-geometry verification of ALL published witness sets in
   rho_n7_k10..k14.json, rho_n6_k10..k11.json, rho_n5_k9.json:
   - exact safety (no 4 stones collinear/cocircular via 4x4 bigint det)
   - exact maximality (every empty point completes >= 1 forbidden 4-tuple)
   - exact canonical D4 orbit representative & orbit size
   - exact b(p), |G(p)|, tau(p) (via exact branch-and-bound hitting set)
   - exact rho(S) and minb(S) matching witness JSON
   - exact exception family size and union size on exc_ge5_witnesses
"""

from __future__ import annotations

import itertools
import json
import pathlib
import sys
from typing import List, Set, Tuple

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "output"


def is_forbidden(n: int, pts: Tuple[int, int, int, int]) -> bool:
    a, b, c, d = pts
    x0, y0 = a % n, a // n
    x1, y1 = b % n, b // n
    x2, y2 = c % n, c // n
    x3, y3 = d % n, d // n
    z0 = x0 * x0 + y0 * y0
    r10, r11, r12 = x1 * x1 + y1 * y1 - z0, x1 - x0, y1 - y0
    r20, r21, r22 = x2 * x2 + y2 * y2 - z0, x2 - x0, y2 - y0
    r30, r31, r32 = x3 * x3 + y3 * y3 - z0, x3 - x0, y3 - y0
    return (
        r10 * (r21 * r32 - r22 * r31)
        - r11 * (r20 * r32 - r22 * r30)
        + r12 * (r20 * r31 - r21 * r30)
    ) == 0


def d4_images(n: int, s: List[int]) -> List[Tuple[int, ...]]:
    imgs = []
    for g in range(8):
        out = []
        for p in s:
            x, y = p % n, p // n
            if g == 0:
                nx, ny = x, y
            elif g == 1:
                nx, ny = n - 1 - y, x
            elif g == 2:
                nx, ny = n - 1 - x, n - 1 - y
            elif g == 3:
                nx, ny = y, n - 1 - x
            elif g == 4:
                nx, ny = n - 1 - x, y
            elif g == 5:
                nx, ny = x, n - 1 - y
            elif g == 6:
                nx, ny = y, x
            else:
                nx, ny = n - 1 - y, n - 1 - x
            out.append(ny * n + nx)
        imgs.append(tuple(sorted(out)))
    return imgs


def mask_key(s: Tuple[int, ...]) -> int:
    v = 0
    for p in s:
        v |= 1 << p
    return v


def min_hitting_set(triples: List[Set[int]]) -> int:
    if not triples:
        return 0
    inter = set.intersection(*triples)
    if inter:
        return 1

    def can_hit(rem: int, chosen: Set[int]) -> bool:
        target = None
        for t in triples:
            if not (t & chosen):
                target = t
                break
        if target is None:
            return True
        if rem == 0:
            return False
        for v in sorted(target):
            chosen.add(v)
            if can_hit(rem - 1, chosen):
                chosen.remove(v)
                return True
            chosen.remove(v)
        return False

    for limit in range(2, len(set().union(*triples)) + 1):
        if can_hit(limit, set()):
            return limit
    raise RuntimeError("unreachable")


def verify_witness_config(n: int, mask_list: List[int]) -> dict:
    assert len(mask_list) == len(set(mask_list)), "duplicate stones"
    s = sorted(mask_list)
    imgs = d4_images(n, s)
    stab = sum(1 for im in imgs if im == tuple(s))
    canon_key = min(mask_key(im) for im in imgs)
    assert canon_key == mask_key(tuple(s)), f"non-canonical witness for n={n}: {s}"
    osz = 8 // stab

    # Safety check: all 4-subsets
    for q in itertools.combinations(s, 4):
        assert not is_forbidden(n, q), f"UNSAFE witness n={n} {s}: {q}"

    # Blocking triples for every empty point
    s_set = set(s)
    triples_by_p: dict[int, List[Set[int]]] = {}
    for p in range(n * n):
        if p in s_set:
            continue
        trs = []
        for a, b, c in itertools.combinations(s, 3):
            if is_forbidden(n, (a, b, c, p)):
                trs.append({a, b, c})
        assert trs, f"NON-MAXIMAL witness n={n} {s}: empty point {p} is legal"
        triples_by_p[p] = trs

    rho = min(min_hitting_set(trs) for trs in triples_by_p.values())
    minb = min(len(trs) for trs in triples_by_p.values())
    return {"osz": osz, "rho": rho, "minb": minb, "triples_by_p": triples_by_p}


def compare_cpp_and_rust(n: int) -> None:
    cpp_enum = json.loads((OUT / f"enum_n{n}.json").read_text())
    rust = json.loads((OUT / f"rust_verify_n{n}.json").read_text())

    for field in ["n", "N", "forbidden_quads", "total_safe", "total_maximal_configs", "total_orbits", "safe_by_k"]:
        assert cpp_enum[field] == rust[field], f"n={n} mismatch on {field}: cpp={cpp_enum[field]} rust={rust[field]}"

    cpp_rows = {r["k"]: r for r in cpp_enum["rows"]}
    rust_rows = {r["k"]: r for r in rust["rows"]}
    assert set(cpp_rows) == set(rust_rows), f"n={n} row keys mismatch"

    for k in sorted(cpp_rows):
        ce = cpp_rows[k]
        rr = rust_rows[k]
        cr = json.loads((OUT / f"rho_n{n}_k{k}.json").read_text())

        for f in ["orbits", "configs", "orbit_size_hist", "canon_xor_splitmix64", "canon_sum_splitmix64"]:
            assert ce[f] == rr[f], f"n={n} k={k} enum mismatch on {f}: cpp={ce[f]} rust={rr[f]}"

        for f in [
            "orbits", "configs", "unsafe_cnt", "nonmax_cnt",
            "rho_orbits", "rho_configs", "minb_orbits", "minb_configs",
            "tau_points_orbits", "b_points_orbits", "guard_size_orbits",
            "hard_pts_disjoint", "hard_pts_intersecting", "exc_fam_size", "exc_union_size",
        ]:
            if isinstance(cr[f], dict):
                c_nz = {key: val for key, val in cr[f].items() if val != 0}
                r_nz = {key: val for key, val in rr[f].items() if val != 0}
                assert c_nz == r_nz, f"n={n} k={k} rho mismatch on {f}: cpp={cr[f]} rust={rr[f]}"
            else:
                assert cr[f] == rr[f], f"n={n} k={k} rho mismatch on {f}: cpp={cr[f]} rust={rr[f]}"

        # Internal accounting invariants
        n_empty = n * n - k
        assert cr["id1_fail"] == 0 and cr["id2_fail"] == 0 and cr["id3_fail"] == 0
        assert sum(cr["rho_orbits"].values()) == cr["orbits"]
        assert sum(cr["rho_configs"].values()) == cr["configs"]
        assert sum(cr["minb_orbits"].values()) == cr["orbits"]
        assert sum(cr["minb_configs"].values()) == cr["configs"]
        assert sum(cr["tau_points_orbits"].values()) == cr["orbits"] * n_empty
        assert sum(cr["b_points_orbits"].values()) == cr["orbits"] * n_empty
        assert sum(cr["guard_size_orbits"].values()) == cr["orbits"] * n_empty
        assert cr["guard_size_orbits"]["2"] == 0
        assert cr["b_points_orbits"].get("1", 0) == cr["guard_size_orbits"]["3"]
        assert cr["tau_points_orbits"].get("1", 0) == cr["guard_size_orbits"]["1"] + cr["guard_size_orbits"]["3"]
        rho_ge2 = sum(v for r, v in cr["rho_orbits"].items() if int(r) >= 2)
        assert cr["hard_pts_disjoint"] + cr["hard_pts_intersecting"] == rho_ge2 * n_empty

        print(f"CROSS-CHECK PASS: n={n} k={k} orbits={cr['orbits']} configs={cr['configs']} xor={ce['canon_xor_splitmix64']}")


def check_witnesses() -> int:
    targets = [
        (5, 9),
        (6, 10), (6, 11),
        (7, 10), (7, 11), (7, 12), (7, 13), (7, 14),
    ]
    checked = 0
    cache: dict[tuple[int, int, tuple[int, ...]], dict] = {}

    def get_res(n: int, k: int, mask: List[int]) -> dict:
        key = (n, k, tuple(mask))
        if key not in cache:
            cache[key] = verify_witness_config(n, mask)
        return cache[key]

    for n, k in targets:
        data = json.loads((OUT / f"rho_n{n}_k{k}.json").read_text())
        for label in ["rho_ge2_witnesses", "rho_ge3_witnesses", "minb_ge3_witnesses"]:
            for w in data[label]:
                res = get_res(n, k, w["mask"])
                assert res["osz"] == w["osz"]
                assert res["rho"] == w["rho"]
                assert res["minb"] == w["minb"]
                checked += 1
        for w in data["tau_ge5_witnesses"]:
            res = get_res(n, k, w["mask"])
            trs = res["triples_by_p"][w["p"]]
            assert len(trs) == w["b"]
            tau = min_hitting_set(trs)
            assert tau == w["tau"]
            hit = set(w["hit"])
            assert len(hit) == w["tau"] and all(t & hit for t in trs)
            checked += 1
        for w in data["max_b_witnesses"]:
            res = get_res(n, k, w["mask"])
            trs = res["triples_by_p"][w["p"]]
            assert len(trs) == w["b"]
            tau = min_hitting_set(trs)
            assert tau == w["tau"]
            hit = set(w["hit"])
            assert len(hit) == w["tau"] and all(t & hit for t in trs)
            checked += 1
        for w in data["exc_ge5_witnesses"]:
            res = get_res(n, k, w["mask"])
            trs = res["triples_by_p"][w["p"]]
            assert len(trs) == w["fam_size"]
            for t1, t2 in itertools.combinations(trs, 2):
                assert t1 & t2, "expected pairwise intersecting triples"
            assert not set.intersection(*trs), "expected empty total intersection"
            uni = set().union(*trs)
            assert len(uni) == w["union_size"]
            assert min_hitting_set(trs) == w["tau"]
            checked += 1
        print(f"WITNESSES PASS: n={n} k={k} (unique_configs={len(cache)}, checks={checked})", flush=True)
    return checked


def check_published_baselines() -> None:
    expected_safe = {
        2: 15,
        3: 298,
        4: 5811,
        5: 151394,
        6: 5081289,
        7: 179810350,
    }
    expected_forb = {2: 1, 3: 14, 4: 194, 5: 826, 6: 2491, 7: 6364}
    expected_max_configs = {
        2: {3: 4},
        3: {5: 56},
        4: {5: 176, 6: 688, 7: 64},
        5: {5: 4, 6: 1136, 7: 11280, 8: 4340, 9: 100},
        6: {6: 8, 7: 3952, 8: 115496, 9: 199184, 10: 30492, 11: 464},
        # K0031, K1907, K1919, K1926, K1924, K1923 (k=10,11 newly computed)
        7: {7: 16, 8: 29752, 9: 1295820, 12: 152776, 13: 1952, 14: 16},
    }
    for n in range(2, 8):
        d = json.loads((OUT / f"enum_n{n}.json").read_text())
        assert d["forbidden_quads"] == expected_forb[n]
        assert d["total_safe"] == expected_safe[n]
        got = {r["k"]: r["configs"] for r in d["rows"]}
        for k, exp_c in expected_max_configs[n].items():
            assert got[k] == exp_c, f"baseline mismatch n={n} k={k}: {got[k]} != {exp_c}"
        print(f"BASELINE PASS: n={n} F_n={d['forbidden_quads']} total_safe={d['total_safe']}")


def main() -> int:
    check_published_baselines()
    for n in [6, 7]:
        if (OUT / f"rust_verify_n{n}.json").exists():
            compare_cpp_and_rust(n)
    checked = check_witnesses()
    print(f"ALL PYTHON INDEPENDENT CHECKS PASS (witness entries checked: {checked})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
