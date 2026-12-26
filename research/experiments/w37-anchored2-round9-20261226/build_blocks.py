#!/usr/bin/env python3
"""Aggregate every verified anchored cover witnessed so far into no-good lists.

Sources (read-only):
  * our out/random_trials*.jsonl records (D and twin)
  * scratch/lead-anchored2/*.json snapshots (D and twin_switch)
  * scratch/lead-anchored2/random_trials.json (root's unique D witnesses)
Only covers independently verified here (100 distinct, loads == 2) and
anchored in the expected orientation are included.
"""
from __future__ import annotations
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common  # noqa: E402


def main():
    geo = common.Geo()
    cand_R, cand_A = set(), set()
    prov = Counter()

    def add(S, source):
        S = sorted(int(x) for x in S)
        if len(S) != 100 or not geo.verify(S)["ok"]:
            return
        m = geo.mask_hex(S)
        if geo.anchor_ok(S, "R"):
            cand_R.add(m)
            prov[source + ":R"] += 1
        elif geo.anchor_ok(S, "A"):
            cand_A.add(m)
            prov[source + ":A"] += 1
        else:
            prov[source + ":neither"] += 1

    for path in sorted((HERE / "out").glob("random_trials*.jsonl")):
        for line in path.read_text().splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("status") in ("OPTIMAL", "FEASIBLE"):
                add(r["D"], "ours")
                add(r["twin"], "ours")
    for path in sorted((HERE / "out").glob("enum_*.json")):
        try:
            d = json.loads(path.read_text())
        except Exception:
            continue
        for r in d.get("records", []):
            add(r["D"], "ours_enum")
            add(r["twin"], "ours_enum")
    if common.LEAD_DIR.exists():
        for rec in common.load_root_snapshot():
            add(rec["lines"], "root_snapshot")
        rp = common.LEAD_DIR / "random_trials.json"
        if rp.exists():
            for r in json.loads(rp.read_text()):
                if isinstance(r, dict) and "D" in r:
                    add(r["D"], "root_random")
        for p in sorted(common.LEAD_DIR.glob("*.json")):
            try:
                d = json.loads(p.read_text())
            except Exception:
                continue
            if isinstance(d, dict):
                for key in ("D", "lines", "solution", "twin_switch"):
                    if key in d and isinstance(d[key], list) and len(d[key]) == 100:
                        add(d[key], "root_files")
    blocks_R = [sorted(li for li in range(400) if (int(m, 16) >> li) & 1) for m in sorted(cand_R)]
    blocks_A = [sorted(li for li in range(400) if (int(m, 16) >> li) & 1) for m in sorted(cand_A)]
    out = HERE / "out" / "blocked_covers.json"
    out.write_text(json.dumps(dict(
        note="anchored covers independently verified; no-goods block exactly these covers",
        n_R=len(blocks_R), n_A=len(blocks_A),
        n_R_H_A=sum(1 for S in blocks_R if geo.profile(S)["profile_label"] == "H_A"),
        n_R_Y0=sum(1 for S in blocks_R if geo.profile(S)["profile_label"] == "Y0_type"),
        n_R_new=sum(1 for S in blocks_R if geo.profile(S)["profile_label"] == "NEW_profile"),
        n_A_H_A=sum(1 for S in blocks_A if geo.profile(S)["profile_label"] == "H_A"),
        n_A_Y0=sum(1 for S in blocks_A if geo.profile(S)["profile_label"] == "Y0_type"),
        n_A_new=sum(1 for S in blocks_A if geo.profile(S)["profile_label"] == "NEW_profile"),
        provenance=dict(prov),
        block_R=blocks_R, block_A=blocks_A,
        mask_R=sorted(cand_R), mask_A=sorted(cand_A),
    ), indent=1) + "\n")
    print("unique anchored R", len(cand_R), "A", len(cand_A), "prov", dict(prov), flush=True)
    print(json.dumps(json.loads(out.read_text()) | {"block_R": "omitted", "block_A": "omitted", "mask_R": "omitted", "mask_A": "omitted"}, indent=1), flush=True)


if __name__ == "__main__":
    main()
