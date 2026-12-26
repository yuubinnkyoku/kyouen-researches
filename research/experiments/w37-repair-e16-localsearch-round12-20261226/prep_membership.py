"""Summarize validated mass1 covers; direct known1428 membership; write inputs for spwalk."""
from __future__ import annotations
import json, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
recs = json.loads((HERE / "validated_covers.json").read_text())
known_json = json.loads((HERE / "pseudo1428_masks.json").read_text())
known = set(int(h, 16) for h in known_json["mask_hex"])
print("known1428 reconstructed:", known_json["n"], "unique", len(known), "labels", known_json["profile_label_counts"])
assert len(known) == 1428

# distinct by mask
uniq = {}
for r in recs:
    m = int(r["mask_hex"], 16)
    assert r["valid_2cover"] and r["edges"] == 400 and r["deg"] == {"8": 100}
    if m not in uniq:
        uniq[m] = dict(mask_hex=r["mask_hex"], S=r["S"], profile_label=r["profile_label"],
                       overlap_Y0=r["overlap_Y0"], cids=set(), runs=[],
                       overlap_C=r.get("overlap_C"), overlap_H0=r.get("overlap_H0"),
                       added_outside_C=r.get("added_outside_C"), iters=r.get("iters"))
    u = uniq[m]
    u["cids"].add(r.get("cid"))
    u["runs"].append((r.get("cid"), r.get("run"), r.get("iters"), r.get("elapsed")))
print("found records:", len(recs), "distinct masks:", len(uniq))
print("profile counts (distinct):", dict(sorted(Counter(u["profile_label"] for u in uniq.values()).items())))
for lab in ("H_A", "H_B", "Y0_type"):
    us = [u for u in uniq.values() if u["profile_label"] == lab]
    if us:
        ov = sorted(u["overlap_Y0"] for u in us)
        print(f"  {lab}: n={len(us)} ovY0 min={ov[0]} max={ov[-1]} hist={dict(sorted(Counter(ov).items()))}")
ov_all = sorted(u["overlap_Y0"] for u in uniq.values())
print("all: ovY0 min", ov_all[0], "max", ov_all[-1], "ovY0<=3:", sum(v <= 3 for v in ov_all), "ovY0=0:", sum(v == 0 for v in ov_all))
print("overlap with source C: min", min(u["overlap_C"] for u in uniq.values()), "max", max(u["overlap_C"] for u in uniq.values()),
      "| overlap H0: min", min(u["overlap_H0"] for u in uniq.values()), "max", max(u["overlap_H0"] for u in uniq.values()))
# direct membership
direct = [u for m, u in uniq.items() if m in known]
print("DIRECT known1428 membership:", len(direct), "of", len(uniq))
for u in direct:
    kn = [k for k in known_json["mask_hex"] if int(k, 16) == int(u["mask_hex"], 16)]
    print("  direct:", u["profile_label"], "ovY0", u["overlap_Y0"], "cids", sorted(u["cids"]))
# write ordered list for spwalk
order = sorted(uniq.values(), key=lambda u: ({"H_A": 0, "H_B": 1, "Y0_type": 2}.get(u["profile_label"], 9), u["overlap_Y0"], u["mask_hex"]))
with (HERE / "known1428_hex.txt").open("w") as f:
    for h in known_json["mask_hex"]:
        f.write(h + "\n")
with (HERE / "covers_hex.txt").open("w") as f:
    for u in order:
        f.write(u["mask_hex"] + "\n")
idx = [dict(index=i, mask_hex=u["mask_hex"], profile_label=u["profile_label"], overlap_Y0=u["overlap_Y0"],
            cids=sorted(u["cids"]), direct_known1428=(int(u["mask_hex"], 16) in known),
            overlap_C=u["overlap_C"], overlap_H0=u["overlap_H0"], added_outside_C=u["added_outside_C"])
       for i, u in enumerate(order)]
(HERE / "unique_covers_index.json").write_text(json.dumps(idx, indent=1) + "\n")
print("wrote covers_hex.txt n=", len(order), "known1428_hex.txt n=", len(known_json["mask_hex"]))
