#!/usr/bin/env python3
"""Independent validator for any raw_x candidate returned by HiGHS.

Reads run JSON(s), rebuilds geometry from tracked frame file via geom.Geom,
recomputes binary feasibility, loads, energy and Y0 disjointness directly from
the 400 original point/line lists. Does not trust cover_milp.validate_binary.
"""
import argparse
import glob
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from geom import Geom, NP, NL, NFREE, NY0  # noqa: E402


def validate_candidate(g, raw_x, tol=1e-6):
    assert len(raw_x) == NFREE, len(raw_x)
    close = all(abs(v - round(v)) <= tol for v in raw_x)
    rounded = [round(v) for v in raw_x]
    binary = close and all(v in (0, 1) for v in rounded)
    chosen_free = [i for i, v in enumerate(rounded) if v == 1]
    # direct raw geometry: local free line i is original line g.free_to_orig[i]
    load = [0] * NP
    for i in chosen_free:
        orig = g.free_to_orig[i]
        L = g.orig_lines[orig]
        assert len(L) == 8 and len(set(L)) == 8
        for p in L:
            load[p] += 1
    chosen_orig = sorted(g.free_to_orig[i] for i in chosen_free)
    inter = sorted(set(chosen_orig) & set(g.y0))
    y0_load = [0] * NP
    for oi in g.y0:
        for p in g.orig_lines[oi]:
            y0_load[p] += 1
    assert all(v == 2 for v in y0_load), "Y0 itself must load every point exactly 2"
    E = sum((v - 2) ** 2 for v in load)
    valid = bool(binary and len(chosen_free) == 100 and all(v == 2 for v in load) and not inter)
    return {
        "tol": tol,
        "n": len(raw_x),
        "x_min": float(min(raw_x)),
        "x_max": float(max(raw_x)),
        "max_abs_distance_to_integer": float(max(abs(v - round(v)) for v in raw_x)),
        "binary_within_tol": bool(binary),
        "chosen_count": len(chosen_free),
        "chosen_free_local": chosen_free,
        "chosen_orig_ids": chosen_orig,
        "orig_id_min": min(chosen_orig) if chosen_orig else None,
        "orig_id_max": max(chosen_orig) if chosen_orig else None,
        "hex_400bit_big_endian_via_geom_mask_hex": g.mask_hex(chosen_free) if len(chosen_free) == 100 else None,
        "Y0_original_ids": list(g.y0),
        "Y0_intersection_original_ids": inter,
        "disjoint_Y0": not inter,
        "Y0_loads_all_2_verified": True,
        "Z_loads_hist": dict(sorted(Counter(load).items())),
        "Z_loads_all_exactly_2": bool(all(v == 2 for v in load)),
        "Z_count_points_not_2": int(sum(v != 2 for v in load)),
        "Z_low_points_load_lt2": [p for p in range(NP) if load[p] < 2],
        "Z_high_points_load_gt2": [p for p in range(NP) if load[p] > 2],
        "E_energy_sum_load_minus_2_sq": int(E),
        "I_pairs": int(sum(v * (v - 1) // 2 for v in load)),
        "valid_E0_2cover": valid,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json_files", nargs="+")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    g = Geom()
    reports = []
    paths = []
    for a in args.json_files:
        if any(ch in a for ch in "*?["):
            paths.extend(Path(x) for x in sorted(glob.glob(a)))
        elif Path(a).is_dir():
            paths.extend(sorted(Path(a).glob("*.json")))
        else:
            paths.append(Path(a))
    for p in paths:
        d = json.loads(p.read_text())
        rx = d.get("raw_x")
        if rx is None:
            reports.append({"file": str(p), "has_raw_x": False, "valid_E0_2cover": False})
            continue
        v = validate_candidate(g, rx)
        # cross-check against the validation block written by the runner
        runner = d.get("validation") or {}
        keys = ["valid_E0_2cover", "is_binary", "chosen_count", "hex_400bit_big_endian", "E_energy"]
        indep_key = {"is_binary": "binary_within_tol",
                     "hex_400bit_big_endian": "hex_400bit_big_endian_via_geom_mask_hex",
                     "E_energy": "E_energy_sum_load_minus_2_sq"}
        cross = {k: (runner.get(k) == v.get(indep_key.get(k, k))) for k in keys}
        reports.append({"file": str(p), "tag": d.get("tag"), "has_raw_x": True,
                        "independent_validation": v, "runner_agreement": cross})
    out = {"validator": "validate_result.py (direct raw orig_lines/free_to_orig recomputation)",
           "reports": reports}
    txt = json.dumps(out, indent=1)
    if args.out:
        Path(args.out).write_text(txt)
    for r in reports:
        if r.get("has_raw_x"):
            v = r["independent_validation"]
            print(r["file"], "valid_E0_2cover=%s chosen=%s loads=%s disjointY0=%s E=%s runner_agree=%s" % (
                v["valid_E0_2cover"], v["chosen_count"], v["Z_loads_hist"], v["disjoint_Y0"],
                v["E_energy_sum_load_minus_2_sq"], all(r["runner_agreement"].values())))
        else:
            print(r["file"], "no raw_x")


if __name__ == "__main__":
    main()
