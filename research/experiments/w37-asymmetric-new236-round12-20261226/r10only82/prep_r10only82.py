"""Derive and prepare the optional r10-only 82-mask extension of task-54.

Universe: tracked w37-newtrades-round10-20261226/output/outside174_masks.txt.gz
(174 masks = round10 base162 + closure extra12, outside known27480 U round9new1670).
Remove tracked gen2new11524 masks (78 overlap) and tracked r11new236 masks (14 overlap,
disjoint from gen2); remainder = 82 masks = 72 base162 + 10 closure-extra12, 41 pairs.

Read-only on tracked inputs; writes only inside scratch/asym-new236-round12/r10only82/.
Also recomputes exact skew-CN histogram and overlap_Y0 for every mask and cross-checks
the 72 masks present in tracked new162_profiles.json.
"""
from __future__ import annotations
import gzip
import hashlib
import json
import struct
import sys
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import common

ROOT = HERE.parents[2]
W10 = ROOT / "research/experiments/w37-newtrades-round10-20261226"
G10 = ROOT / "research/experiments/w37-switch-closure-round10-20261226/output"
R11 = ROOT / "research/experiments/w37-trade-apply-gen2-round11-20261226/output"
ASYM11 = ROOT / "research/experiments/w37-asymmetric-gen2-census-round11-20261226"


def loads(p):
    return [int(l.strip(), 16) for l in gzip.open(p, "rt") if l.strip()]


def main():
    outside174 = loads(W10 / "outside174_masks.txt.gz")
    base162 = set(loads(W10 / "trade_switch_outside_masks.txt.gz"))
    extra12 = set(loads(W10 / "closure_extra_masks.txt.gz"))
    r11new = set(loads(R11 / "outside_masks.txt.gz"))
    known = set(loads(W10 / "known27480_masks.txt.gz"))
    gen2 = {int(json.loads(l)["mask"], 16) for l in gzip.open(G10 / "gen2_profiles_all.jsonl.gz", "rt")}
    O, R, G = set(outside174), r11new, gen2
    assert len(O) == 174 and len(R) == 236 and len(G) == 11524
    assert O == base162 | extra12 and len(base162) == 162 and len(extra12) == 12
    rest = O - R - G
    assert len(O & R) == 14 and len(O & G) == 78 and len(O & R & G) == 0
    assert len(rest) == 82 and not (rest & known) and not (rest & R) and not (rest & G)
    assert len(rest & base162) == 72 and len(rest & extra12) == 10
    FULL = (1 << 400) - 1
    assert all((FULL ^ m) in rest for m in rest)
    rest_order = [m for m in outside174 if m in rest]
    print(f"outside174={len(O)}; in r11new236={len(O&R)}; in gen2={len(O&G)}; r10-only remainder={len(rest)} (base162 {len(rest&base162)} + extra12 {len(rest&extra12)})")
    print(f"remainder complement-closed: {sum((FULL^m) in rest for m in rest)}/{len(rest)}; first in outside174 order: {len(rest_order)}")

    lines, pt = common.geometry()
    y0j = json.load(open(ROOT / "research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json"))
    assert y0j["side"] == "line" and y0j["m"] == 2 and len(y0j["solution"]) == 100
    y0mask = sum(1 << l for l in y0j["solution"])

    new162 = {int(r["mask_hex"], 16): r for r in json.load(open(W10 / "new162_profiles.json"))["records"]}
    assert len(new162) == 162
    extra_recs = {int(r["mask_hex"], 16): r for r in json.load(open(W10 / "closure_extra_covers.json"))}
    assert len(extra_recs) == 12

    cs = json.load(open(ASYM11 / "census_summary.json"))
    sig2 = {}
    for cid, c in cs["per_class"].items():
        sig2[tuple(sorted((int(k), int(v)) for k, v in c["skew_hist"].items()))] = c
    r11prof = {}
    for l in gzip.open(R11 / "profiles_new.jsonl.gz", "rt"):
        r = json.loads(l)
        r11prof[int(r["mask_hex"], 16)] = r

    rows = []
    mism_new162 = []
    mism_r11 = []
    overlap_r11_checked = 0
    for m in rest_order:
        ls, adj = common.check_cover(m, lines, pt, want_adj=True)
        hist = Counter()
        for i in range(200):
            ai = adj[i]
            for j in range(i + 1, 200):
                if (ai >> j) & 1:
                    continue
                hist[(ai & adj[j]).bit_count()] += 1
        assert sum(hist.values()) == 17500  # C(200,2) - 2400 adjacent pairs = 17500 skew pairs
        # adjacent pairs all have 2 common neighbours; histogram recorded is skew pairs only, as tracked profiles
        skew = {str(k): int(v) for k, v in sorted(hist.items())}
        ov = (m & y0mask).bit_count()
        origin = "base162" if m in base162 else "closure_extra12"
        if m in new162:
            rr = new162[m]
            if rr["skew_hist"] != skew or rr["overlap_Y0"] != ov:
                mism_new162.append(hex(m))
        prev = r11prof.get(m)
        if prev is not None:
            overlap_r11_checked += 1
            if prev["skew_hist"] != skew or prev["overlap_Y0"] != ov:
                mism_r11.append(hex(m))
        sig = tuple(sorted((int(k), int(v)) for k, v in skew.items()))
        g2rec = sig2.get(sig)
        rows.append(dict(
            mask=m, hint=format(m, "0100x"), mask_hex=hex(m),
            sha256_le="sha256:" + hashlib.sha256(m.to_bytes(50, "little")).hexdigest(),
            complement=int(FULL ^ m), origin=origin,
            overlap_Y0=ov,
            skew_hist=skew,
            prior_gen2_class=(g2rec["class_id"] if g2rec else None),
            prior_gen2_status=(g2rec["status"] if g2rec else None),
            prior_gen2_order=(json.dumps(g2rec["order_counts_line"], sort_keys=True) if g2rec else None),
            prior_gen2_total=(g2rec["total_masks"] if g2rec else None),
            prior_gen2_trivial=(g2rec["trivial_masks"] if g2rec else None),
            prior_r11_class=(prev["new_class_id"] if prev else None),
            prior_r11_status=(prev["profile_status"] if prev else None),
            tracked_new162_profile_class=(new162[m]["profile_class"] if m in new162 else None),
            closure_trade_id=(extra_recs[m]["trade_id"] if m in extra_recs else None),
            closure_trade_size=(extra_recs[m]["trade_size"] if m in extra_recs else None),
            closure_source_hex=(hex(int(extra_recs[m]["source_mask_hex"], 16)) if m in extra_recs else None),
        ))
    assert not mism_new162, mism_new162
    assert not mism_r11, mism_r11
    print(f"input audit: all {len(rows)} exact m4 covers; skew+overlap recomputation matches tracked new162_profiles on {len(rest&base162)}/72")
    print(f"skew+overlap recomputation matches tracked round11 profiles on {overlap_r11_checked}/{overlap_r11_checked} overlapping masks")

    # canonical = smaller integer; pair ids sorted by canonical
    can = sorted({min(r["mask"], r["complement"]) for r in rows})
    pid_of = {c: i for i, c in enumerate(can)}
    for r in rows:
        c = min(r["mask"], r["complement"])
        r["pair_id"] = pid_of[c]
        r["member"] = "canonical" if r["mask"] == c else "complement"
    assert len(can) == 41
    bym = {r["mask"]: r for r in rows}
    for r in rows:
        c = bym[r["complement"]]
        assert c["pair_id"] == r["pair_id"] and c["member"] != r["member"] and r["overlap_Y0"] + c["overlap_Y0"] == 100

    arr = np.zeros((len(rows), 200), dtype="<u2")
    for i, r in enumerate(rows):
        ls = common.mask_lines(r["mask"])
        assert len(ls) == 200 and ls == sorted(ls)
        arr[i] = ls
    with open(HERE / "tasks_r10only82.bin", "wb") as f:
        f.write(struct.pack("<I", len(rows)))
        f.write(arr.tobytes())
    cols = ["idx", "pair_id", "member", "mask_hex", "sha256_le", "origin", "overlap_Y0",
            "prior_gen2_class", "prior_gen2_status", "prior_gen2_order", "prior_gen2_total", "prior_gen2_trivial",
            "prior_r11_class", "prior_r11_status", "tracked_new162_profile_class", "closure_trade_id", "closure_trade_size", "closure_source_hex"]
    with open(HERE / "meta_r10only82.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(cols) + "\t" + "skew_hist_json\n")
        for i, r in enumerate(rows):
            r["idx"] = i
            f.write("\t".join(str(r.get(k, "")) if r.get(k) is not None else "" for k in cols) + "\t" + json.dumps(r["skew_hist"], sort_keys=True) + "\n")
    with open(HERE / "inputs_r10only82.json", "w", encoding="utf-8") as f:
        json.dump({
            "universe_outside174": 174,
            "outside174_in_r11new236": len(O & R), "outside174_in_gen2": len(O & G), "outside174_in_both": len(O & R & G),
            "outside174_in_neither": len(rest),
            "breakdown": {"base162": 72, "closure_extra12": 10},
            "complement_pairs": len(can), "complement_closed": True,
            "all_loads4": True, "all_outside_known27480_r9_gen2_r11new": True,
            "derivation": "outside174_masks.txt.gz minus gen2_profiles_all.jsonl.gz masks minus r11 outside_masks.txt.gz masks",
            "new162_profile_crosscheck": {"checked": 72, "skew_and_overlap_mismatches": 0},
            "r11_profile_crosscheck": {"checked": overlap_r11_checked, "skew_and_overlap_mismatches": 0},
            "rows": rows,
        }, f, indent=1)
    print("profile matches:", Counter(r["prior_gen2_class"] is not None for r in rows), "r11-profile matches:", Counter(r["prior_r11_class"] is not None for r in rows))
    print("origins:", Counter(r["origin"] for r in rows), "overlap range", min(r["overlap_Y0"] for r in rows), max(r["overlap_Y0"] for r in rows))


if __name__ == "__main__":
    main()
