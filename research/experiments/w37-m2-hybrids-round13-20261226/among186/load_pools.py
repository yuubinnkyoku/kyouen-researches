#!/usr/bin/env python3
"""Load and independently verify all known 2-cover pools for supplementary scans.

Pools:
  A : 186 round12 local-search repaired covers (validated_covers.json).
  B : 1428 fixed B_pseudo-invariant covers reconstructed from tracked pseudo_full_240.log
      (scratch/pseudo1428_masks.json).
  E : extra independently verified witnesses from tracked CP-SAT/root outputs + Y0.
Writes pools.json.gz (masks as hex) and prints membership/overlap summary.
"""
from __future__ import annotations
import gzip, json, re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hyb_common as HC

ROOT = HC.ROOT
CPSAT = ROOT / "research/experiments/w37-repair-e16-cpsat-round12-20261226/root"


def verify_and_info(mask, lines, adj, y0mask):
    ok, detail = HC.validate_mask(mask, lines)
    assert ok, detail
    h = HC.profile(mask, lines, adj)
    return dict(hex=format(mask, "0100x"), profile_label=HC.label_of(h), profile_hist={str(k): v for k, v in h.items()},
                overlap_Y0=(mask & y0mask).bit_count())


def main():
    lines = HC.geometry()
    adj, _ = HC.build_adj(lines)
    y0mask = HC.y0_mask()
    y0info = verify_and_info(y0mask, lines, adj, y0mask)
    print("Y0:", y0info)

    # ---- A ----
    A = HC.load_covers()
    Amasks = [r["mask"] for r in A]
    Aset = set(Amasks)

    # ---- B ----
    Bfile = json.loads((HERE / "pseudo1428_masks.json").read_text())
    assert Bfile["n"] == 1428 and len(Bfile["mask_hex"]) == 1428
    Bmasks = [int(h, 16) for h in Bfile["mask_hex"]]
    assert len(set(Bmasks)) == 1428
    Binfos = []
    for m in Bmasks:
        info = verify_and_info(m, lines, adj, y0mask)
        info["in_A"] = m in Aset
        Binfos.append(info)
    print("B known1428 re-validated 1428/1428 from geometry; profile labels:",
          dict(Counter(i["profile_label"] for i in Binfos)),
          "overlapY0 hist:", dict(sorted(Counter(i["overlap_Y0"] for i in Binfos).items())))
    Bmap = {m: i for i, m in enumerate(Bmasks)}
    print("A ∩ B direct:", sum(1 for m in Amasks if m in Bmap), "/186; Y0 in B:", y0mask in Bmap, "; Y0 in A:", y0mask in Aset,
          "; B ∩ A:", len(set(Bmasks) & Aset))

    # ---- E extras ----
    E = []
    # Y0 itself (known orbit member, endpoint excluded from novelty)
    E.append(dict(source="Y0", pool="Y0", mask=y0mask, info=y0info))
    # root CP-SAT repair_idx404.json
    recs = [("repair_idx404.json", json.loads((CPSAT / "repair_idx404.json").read_text()))]
    for line in (CPSAT / "repair_more.jsonl").read_text().splitlines():
        if line.strip():
            recs.append(("repair_more.jsonl", json.loads(line)))
    for fn, r in recs:
        H = r["Hnew"]
        assert len(H) == 100 and len(set(H)) == 100, (fn, r.get("idx"), len(H))
        m = sum(1 << l for l in H)
        if m in Bmap or m in Aset or any(e["mask"] == m for e in E):
            print("extra duplicate of existing pool:", fn, r.get("pool"), r.get("idx"), r.get("status"), r.get("t"),
                  "inB" if m in Bmap else "", "inA" if m in Aset else "")
            continue
        info = verify_and_info(m, lines, adj, y0mask)
        E.append(dict(source=f"{fn}:{r.get('pool')}:{r.get('idx')}", pool="cpsat_root", mask=m, info=info, t=r.get("t")))
        print("extra NEW witness:", fn, r.get("pool"), r.get("idx"), r.get("status"), "t=", r.get("t"), "profile", info["profile_label"],
              "ovY0", info["overlap_Y0"], "inB", m in Bmap)
    # root m2_trade_closure.json: 2 new valid 2-covers from applying a size-24 trade to known1428
    tc = json.loads((CPSAT / "m2_trade_closure.json").read_text())
    assert tc["initial_known"] == 1428 and len(tc["new_masks"]) == 2
    for k, rec in enumerate(tc["records"]):
        m = int(rec["mask_hex"], 16)
        assert m == tc["new_masks"][k], (k, "mask mismatch")
        if m in Bmap or m in Aset or any(e["mask"] == m for e in E):
            print("trade-closure cover duplicate:", k, "inB" if m in Bmap else "", "inA" if m in Aset else "")
            continue
        info = verify_and_info(m, lines, adj, y0mask)
        E.append(dict(source=f"m2_trade_closure.json:{k}", pool="trade_closure_r12", mask=m, info=info))
        print("extra NEW trade-closure witness:", k, "profile", info["profile_label"], "ovY0", info["overlap_Y0"],
              "record ovY0", rec.get("overlapY0"), "inB", m in Bmap)
    # any other tracked files in CPSAT root? scan for candidate 100-lists not already covered
    print("E extra witnesses (excluding Y0):", len([e for e in E if e["pool"] != "Y0"]))

    out = dict(
        note="A=186 local repaired valid2covers; B=1428 fixed B_pseudo known covers reconstructed from pseudo_full_240.log; E=Y0 + tracked CP-SAT/root extras",
        A=[dict(idx=r["idx"], cid=r["cid"], hex=r["hex"], profile_label=r["profile_label"], overlap_Y0=r["overlap_Y0"]) for r in A],
        B=[dict(idx=i, hex=format(m, "0100x"), profile_label=Binfos[i]["profile_label"], overlap_Y0=Binfos[i]["overlap_Y0"]) for i, m in enumerate(Bmasks)],
        E=[dict(idx=i, source=e["source"], pool=e["pool"], hex=format(e["mask"], "0100x"), profile_label=e["info"]["profile_label"],
                overlap_Y0=e["info"]["overlap_Y0"], t=e.get("t")) for i, e in enumerate(E)],
    )
    with gzip.open(HERE / "pools.json.gz", "wt", encoding="utf-8") as f:
        json.dump(out, f, separators=(",", ":"))
    print("wrote pools.json.gz", (HERE / "pools.json.gz").stat().st_size, "bytes")


if __name__ == "__main__":
    main()
