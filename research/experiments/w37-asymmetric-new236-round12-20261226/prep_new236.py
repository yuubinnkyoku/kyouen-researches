"""Prepare geometry + task binaries for the round12 Aut census of 236 newly added m4 covers.

Read-only on tracked inputs; writes only inside scratch/asym-new236-round12/.
Usage: python prep_new236.py
Outputs:
  geometry.txt                 geometry for ir_aut.exe
  tasks_new236.bin             236 masks x 200 selected line ids (uint16 LE)
  meta_new236.tsv              one row per mask with tracked class/status/overlap
  pairs_new236.json            canonical/complement pairing and membership facts
  tasks_validation.bin         held-out tracked gen2 masks spanning orders 1,2,4,6,8
  meta_validation.tsv          their tracked reference rows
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
sys.path.insert(0, str(HERE))
import common

ROOT = HERE.parents[1]
TRADE = ROOT / "research/experiments/w37-trade-apply-gen2-round11-20261226/output"
GEN2 = ROOT / "research/experiments/w37-switch-closure-round10-20261226/output"
ASYM11 = ROOT / "research/experiments/w37-asymmetric-gen2-census-round11-20261226"


def norm_hex(s) -> str:
    return hex(s if isinstance(s, int) else int(s, 16))


def norm_hex50(s) -> str:
    """Fixed-width 100-hex-digit (50-byte) representation, no 0x."""
    return format(s if isinstance(s, int) else int(s, 16), "0100x")


def write_geometry():
    lines, pt = common.geometry()
    assert len(lines) == 400 and len(pt) == 400
    with open(HERE / "geometry.txt", "w") as f:
        f.write("400 400\n")
        for L in lines:
            assert len(L) == 8
            f.write(" ".join(map(str, L)) + "\n")


def write_tasks(name, rows, hexfield="mask_hex"):
    arr = np.zeros((len(rows), 200), dtype="<u2")
    for i, r in enumerate(rows):
        ls = common.mask_lines(int(r[hexfield], 16))
        assert len(ls) == 200 and len(set(ls)) == 200, (i, len(ls))
        arr[i] = ls
    with open(HERE / f"tasks_{name}.bin", "wb") as f:
        f.write(struct.pack("<I", len(rows)))
        f.write(arr.tobytes())
    print(f"tasks_{name}.bin: {len(rows)} masks")


def prep_new236():
    raw = [l.strip() for l in gzip.open(TRADE / "outside_masks.txt.gz", "rt") if l.strip()]
    targets = [json.loads(l) for l in gzip.open(TRADE / "outside_targets.jsonl.gz", "rt")]
    profiles = [json.loads(l) for l in gzip.open(TRADE / "profiles_new.jsonl.gz", "rt")]
    assert len(raw) == len(targets) == len(profiles) == 236
    masks = [int(x, 16) for x in raw]
    assert len(set(masks)) == 236
    assert all(int(t["mask_hex"], 16) == m for t, m in zip(targets, masks))
    assert all(int(p["mask_hex"], 16) == m for p, m in zip(profiles, masks))

    # map skew histogram -> gen2 prior class record (gen2 census summary)
    cs = json.load(open(ASYM11 / "census_summary.json"))
    per = cs["per_class"]
    sig2 = {}
    for cid, c in per.items():
        sig = tuple(sorted((int(k), int(v)) for k, v in c["skew_hist"].items()))
        sig2[sig] = cid
    status_short = {
        "gen2_new_only65_profile": "gen2_profile_match_new_only",
        "round9_76_profile": "round9_profile_match",
        "extra12_only_profile": "NEW_ONLY_beyond_known_round9_gen2",
        "known383_profile": "known_profile_match",
    }

    lines, pt = common.geometry()
    rows = []
    for i, (m, t, p) in enumerate(zip(masks, targets, profiles)):
        ls = common.check_cover(m, lines, pt)  # exact: 200 distinct lines, loads {4:400}
        comp = int(t["complement_hex"], 16)
        assert comp in masks and m != comp
        sig = tuple(sorted((int(k), int(v)) for k, v in p["skew_hist"].items()))
        g2 = sig2.get(sig)
        g2rec = per.get(g2) if g2 is not None else None
        if p["profile_status"] == "gen2_new_only65_profile":
            assert g2rec is not None and g2rec["status"] == "NEW_ONLY_vs_known383_and_round9_76"
        elif p["profile_status"] == "round9_76_profile":
            assert g2rec is not None and g2rec["status"] == "round9_profile_match"
        else:
            assert g2rec is None
        rows.append(dict(
            idx=i, mask=m, mask_hex=norm_hex(m), mask_hex100=norm_hex50(m),
            sha256_le="sha256:" + hashlib.sha256(m.to_bytes(50, "little")).hexdigest(),
            complement_hex=norm_hex(comp), overlap_Y0=t["overlap_Y0"],
            class_id=p["new_class_id"], status=p["profile_status"],
            status_vs_known_r9_gen2=status_short[p["profile_status"]],
            prior_gen2_class=g2,
            prior_gen2_total_masks=(g2rec["total_masks"] if g2rec else None),
            prior_gen2_order=(json.dumps(g2rec["order_counts_line"], sort_keys=True) if g2rec else None),
            prior_gen2_trivial_masks=(g2rec["trivial_masks"] if g2rec else None),
            in_base162=t["in_base162"], in_extra12=t["in_extra12"],
            events=t["events"], distinct_sources=t["distinct_sources"],
            distinct_trades=t["distinct_trades"],
            first_trade_size=t["first_trade_size"],
        ))

    # deterministic pair ids: sort pairs by smaller integer member (the canonical member)
    pair_by_can = {}
    for r in rows:
        m = r["mask"]
        comp = int(r["complement_hex"], 16)
        can = min(m, comp)
        pair_by_can[can] = None
    for pid, can in enumerate(sorted(pair_by_can)):
        pair_by_can[can] = pid
    for r in rows:
        m = r["mask"]
        comp = int(r["complement_hex"], 16)
        can = min(m, comp)
        r["pair_id"] = pair_by_can[can]
        r["member"] = "canonical" if m == can else "complement"
    assert len({r["pair_id"] for r in rows}) == 118
    assert Counter(r["member"] for r in rows) == Counter({"canonical": 118, "complement": 118})
    # sanity: complement member shares pair_id
    bymask = {r["mask"]: r for r in rows}
    for r in rows:
        c = bymask[int(r["complement_hex"], 16)]
        assert c["pair_id"] == r["pair_id"] and c["member"] != r["member"]
        assert r["overlap_Y0"] + c["overlap_Y0"] == 100

    write_tasks("new236", rows)
    cols = ["idx", "pair_id", "member", "mask_hex", "sha256_le", "class_id", "status",
            "status_vs_known_r9_gen2", "overlap_Y0", "prior_gen2_class", "prior_gen2_total_masks",
            "prior_gen2_order", "prior_gen2_trivial_masks", "in_base162", "in_extra12",
            "events", "distinct_sources", "distinct_trades", "first_trade_size"]
    with open(HERE / "meta_new236.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(cols) + "\n")
        for r in rows:
            f.write("\t".join(str(r[k]) if r[k] is not None else "" for k in cols) + "\n")
    with open(HERE / "pairs_new236.json", "w", encoding="utf-8") as f:
        json.dump({
            "note": "canonical = lexicographically/integer smaller member of the complement pair; pair_id orders pairs by canonical mask integer",
            "n_masks": 236, "n_pairs": 118,
            "membership_counts": {
                "brand_new_222": sum(not r["in_base162"] and not r["in_extra12"] for r in rows),
                "base162_rediscovery_12": sum(r["in_base162"] for r in rows),
                "extra12_rediscovery_2": sum(r["in_extra12"] for r in rows),
            },
            "pairs": [
                {"pair_id": pid,
                 "canonical": next(r["mask_hex"] for r in rows if r["pair_id"] == pid and r["member"] == "canonical"),
                 "complement": next(r["mask_hex"] for r in rows if r["pair_id"] == pid and r["member"] == "complement")}
                for pid in range(118)
            ],
        }, f, indent=1)
    print("new236 input audit OK: 236 distinct masks, 118 complement pairs, all loads {4:400}")
    print("profile status counts:", dict(Counter(r["status"] for r in rows)))


def prep_validation():
    """Take tracked C reference rows and rebuild a fresh binary for the same masks.

    The tracked gen2 inputs were prepared in gen2_profiles_all.jsonl.gz order, so
    C result idx i corresponds to line i of that gz.  We pick a held-out sample
    spanning every exact order (1,2,4,6,8) from census_gen2_all.tsv and compare
    the freshly compiled scratch exe against tracked results/c_gen2_all.jsonl.
    """
    ref = {}
    with open(ASYM11 / "results/c_gen2_all.jsonl", "rt") as f:
        for idx, l in enumerate(f):
            r = json.loads(l)
            assert r["idx"] == idx
            ref[idx] = r
    tsv = []
    with open(ASYM11 / "census_gen2_all.tsv", encoding="utf-8") as f:
        header = f.readline().rstrip("\n").split("\t")
        for l in f:
            tsv.append(dict(zip(header, l.rstrip("\n").split("\t"))))
    assert len(tsv) == len(ref) == 11524
    print("census_gen2_all.tsv columns:", header)
    # find a representative spread: first few rows of each order, plus first trivial/order4/6/8 etc.
    pick = []
    want = [("1", 5), ("2", 5), ("4", 5), ("6", 5), ("8", 5)]
    for order, n in want:
        got = 0
        for i, r in enumerate(tsv):
            if r["line_order"] == order and r["bip_order"] == order:
                # spread through the file
                if i % 997 == 0 or got == 0:
                    pick.append((i, order))
                    got += 1
                if got >= n:
                    break
        # top up if sparse sampling missed
        j = 0
        while got < n and j < len(tsv):
            if tsv[j]["line_order"] == order and (j, order) not in pick:
                pick.append((j, order))
                got += 1
            j += 1
    pick = sorted(set(pick))
    rows = []
    for i, order in pick:
        r = tsv[i]
        hx = r["mask_hex"]
        rows.append(dict(idx_task=len(rows), gen2_idx=i, mask_hex=hx,
                         ref=ref[i], tracked_order=order, row=r))
    write_tasks("validation", rows)
    with open(HERE / "meta_validation.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("idx_task\tgen2_idx\tmask_hex\ttracked_line_order\ttracked_line_count\ttracked_line_nodes\ttracked_bip_count\ttracked_bip_nodes\n")
        for r in rows:
            refr = r["ref"]
            f.write(f"{r['idx_task']}\t{r['gen2_idx']}\t{norm_hex(r['mask_hex'])}\t{r['tracked_order']}\t{refr['line']['count']}\t{refr['line']['nodes']}\t{refr['bip']['count']}\t{refr['bip']['nodes']}\n")
    print("validation tasks:", len(rows), "orders:", dict(Counter(r["tracked_order"] for r in rows)))


if __name__ == "__main__":
    write_geometry()
    prep_new236()
    prep_validation()
