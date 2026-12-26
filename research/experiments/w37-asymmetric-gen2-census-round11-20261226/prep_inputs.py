"""Prepare compact geometry/task inputs for the C exact IR engine.

Read-only on tracked files; writes only under scratch/asym-gen2-round11/.
Usage: python prep_inputs.py gen2 | round9
Outputs: geometry.txt, tasks_<set>.bin (uint16 lines per mask), meta_<set>.tsv
"""
from __future__ import annotations
import gzip, json, sys, struct
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common


def mask_lines(mask):
    out = []
    x = mask
    while x:
        b = x & -x
        out.append(b.bit_length() - 1)
        x ^= b
    return out


def write_geometry():
    lines, pt = common.geometry()
    assert len(lines) == 400 and len(pt) == 400
    with open(HERE / "geometry.txt", "w") as f:
        f.write("400 400\n")
        for L in lines:
            assert len(L) == 8
            f.write(" ".join(map(str, L)) + "\n")


def write_set(name, rows):
    """rows: list of dict idx,pair_id,member,mask_hex,class_id,status,overlap"""
    arr = np.zeros((len(rows), 200), dtype="<u2")
    for i, r in enumerate(rows):
        ls = mask_lines(int(r["mask_hex"], 16))
        assert len(ls) == 200, (i, len(ls))
        arr[i] = ls
    with open(HERE / f"tasks_{name}.bin", "wb") as f:
        f.write(struct.pack("<I", len(rows)))
        f.write(arr.tobytes())
    with open(HERE / f"meta_{name}.tsv", "w", encoding="utf-8") as f:
        f.write("idx\tpair_id\tmember\tmask_hex\tclass_id\tstatus\toverlap_Y0\n")
        for r in rows:
            f.write("\t".join(str(r[k]) for k in ("idx", "pair_id", "member", "mask_hex", "class_id", "status", "overlap")) + "\n")
    print(name, len(rows), "tasks written")


def prep_gen2():
    G = common.ROOT / "research/experiments/w37-switch-closure-round10-20261226/output"
    summ = json.load(open(G / "profile_gen2_summary.json"))
    status_by = {c["class_id"]: c["status"] for c in summ["classes"]}
    pairs = {}
    with gzip.open(G / "gen2_canonical_pairs.jsonl.gz", "rt") as f:
        for l in f:
            r = json.loads(l)
            pairs[r["canonical_hex"]] = (r["pair_id"], "canonical")
            pairs[r["complement_hex"]] = (r["pair_id"], "complement")
    rows = []
    with gzip.open(G / "gen2_profiles_all.jsonl.gz", "rt") as f:
        for i, l in enumerate(f):
            r = json.loads(l)
            pid, mem = pairs[r["mask"]]
            rows.append(dict(idx=i, pair_id=pid, member=mem, mask_hex=r["mask"],
                             class_id=r["profile_class_id"], status=status_by[r["profile_class_id"]],
                             overlap=r["overlap_Y0"]))
    assert len(rows) == 11524 and len(pairs) == 11524
    write_set("gen2_all", rows)
    # convenience subset files not needed: C reads all and can filter by status metadata externally


def prep_round9():
    R = common.ROOT / "research/experiments/w37-automorphic-switch-round9-20261226"
    rows = []
    with gzip.open(R / "output/new_covers_canonical835.jsonl.gz", "rt") as f:
        recs = [json.loads(l) for l in f]
    for r in recs:
        for mem, hx, ov in (("canonical", r["canonical_hex"], r["overlap_Y0"]),
                            ("complement", r["complement_hex"], r["complement_overlap_Y0"])):
            rows.append(dict(idx=len(rows), pair_id=r["pair_id"], member=mem, mask_hex=hx,
                             class_id=r["hist_profile_class_id"], status="round9", overlap=ov))
    assert len(rows) == 1670
    write_set("round9", rows)


if __name__ == "__main__":
    write_geometry()
    if len(sys.argv) > 1 and sys.argv[1] == "round9":
        prep_round9()
    else:
        prep_gen2()
