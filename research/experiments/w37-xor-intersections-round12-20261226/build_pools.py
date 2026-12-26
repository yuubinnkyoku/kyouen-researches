"""Build the deduplicated round12 XOR-scan universe (only scratch writes).

Reads the tracked m4 cover pools, verifies every distinct mask is a 400-bit,
200-line, point-load-4 cover on the tracked geometry, deduplicates to a
partition of five disjoint source classes, and writes:
  output/masks.bin   header uint32 N + N records of 7 little-endian uint64
  output/masks_hex.txt.gz  sorted distinct masks in hex (0x-prefixed)
  output/pools.json  pool metadata, partition labels, hashes
"""
from __future__ import annotations
import gzip, hashlib, json, struct, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R = ROOT / "research/experiments"
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)
GEOM = R / "w37-m4-local-round6-20261226/geometry.json"

# raw pool name -> (relative path, role)
RAW = {
    "known": "w37-newtrades-round10-20261226/known27480_masks.txt.gz",
    "r9new": "w37-automorphic-switch-round9-20261226/output/new_covers_all1670_masks.txt.gz",
    "r10new1670": "w37-newtrades-round10-20261226/new1670_masks.txt.gz",
    "gen2": "w37-switch-closure-round10-20261226/output/gen2_unique_masks_all.txt.gz",
    "r11new": "w37-trade-apply-gen2-round11-20261226/output/outside_masks.txt.gz",
    "r10out174": "w37-newtrades-round10-20261226/outside174_masks.txt.gz",
    "r10tradeout": "w37-newtrades-round10-20261226/trade_switch_outside_masks.txt.gz",
    "r10extra12": "w37-newtrades-round10-20261226/closure_extra_masks.txt.gz",
    "y0recomb": "w37-y0-recombination-round11-20261226/output/all_masks_hex.txt.gz",
}
# Disjoint partition classes, in priority order for labels.
CLASSES = ["known", "r9new", "gen2", "r11new", "r10out_extra"]


def load_pool(rel):
    arr = []
    with gzip.open(R / rel, "rt") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            tok = s.split()[-1]
            arr.append(int(tok, 16))
    return arr


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    t0 = time.time()
    raw = {}
    for k, rel in RAW.items():
        arr = load_pool(rel)
        raw[k] = set(arr)
        print(f"{k}: lines={len(arr)} unique={len(raw[k])} sha256={sha256_file(R / rel)}", flush=True)

    known = raw["known"]
    r9 = raw["r9new"]
    assert raw["r10new1670"] == r9, "r10new1670 differs from r9new"
    gen2 = raw["gen2"]
    r11 = raw["r11new"]
    r10 = raw["r10out174"] | raw["r10tradeout"] | raw["r10extra12"]
    # Disjointness of the three older families.
    assert not (known & r9) and not (known & gen2) and not (r9 & gen2)
    # r11new is outside known U r9 U gen2 by construction.
    assert not (r11 & (known | r9 | gen2))
    cls = {}
    for m in known:
        cls[m] = "known"
    for m in r9:
        cls[m] = "r9new"
    for m in gen2:
        cls[m] = "gen2"
    for m in r11:
        cls[m] = "r11new"
    extra = (r10 | raw["r10extra12"]) - set(cls)
    assert extra == raw["r10out174"] - (known | r9 | gen2 | r11)
    for m in extra:
        cls[m] = "r10out_extra"
    union = sorted(cls)
    print(f"distinct universe: {len(union)}", flush=True)
    counts = Counter(cls[m] for m in union)
    assert counts == Counter({"known": 27480, "r9new": 1670, "gen2": 11524,
                              "r11new": 236, "r10out_extra": 82}), counts
    assert len(union) == 40992

    # Validate bit count and point loads 4 on the full geometry for every mask.
    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    for i, m in enumerate(union):
        assert m.bit_count() == 200
        assert m >> 400 == 0
        loads = [0] * 400
        mm = m
        while mm:
            lsb = mm & -mm
            li = lsb.bit_length() - 1
            mm ^= lsb
            for p in lines[li]:
                loads[p] += 1
        assert all(x == 4 for x in loads), (hex(m), Counter(loads))
    print(f"validated {len(union)} masks: bit_count=200, all 400 point loads=4", flush=True)

    with open(OUT / "masks.bin", "wb") as f:
        f.write(struct.pack("<I", len(union)))
        for m in union:
            f.write(m.to_bytes(56, "little"))
    with gzip.open(OUT / "masks_hex.txt.gz", "wt") as f:
        for m in union:
            f.write("0x" + format(m, "0100x") + "\n")

    # Raw-pool membership bitmask per universe member, and partition class.
    raw_names = list(RAW)
    membership = {}
    for m in union:
        bits = 0
        for j, k in enumerate(raw_names):
            if m in raw[k]:
                bits |= 1 << j
        membership[m] = bits
    meta = {
        "geometry": str(GEOM.relative_to(ROOT)),
        "raw_pools": {
            k: {
                "path": RAW[k],
                "count": len(raw[k]),
                "sha256_gz": sha256_file(R / RAW[k]),
                "membership_bit": 1 << j,
            }
            for j, k in enumerate(raw_names)
        },
        "partition_classes": {c: counts[c] for c in CLASSES},
        "universe_n": len(union),
        "universe_sha256_masks_bin": sha256_file(OUT / "masks.bin"),
        "masks_hex_gz_sha256": sha256_file(OUT / "masks_hex.txt.gz"),
    }
    # Membership category label: disjoint partition class plus raw pools outside it.
    cats = Counter()
    for m in union:
        others = [k for k in raw_names
                  if k not in ("known", "r9new", "gen2", "r11new")
                  and (membership[m] >> raw_names.index(k)) & 1]
        cats["+".join([cls[m]] + others)] += 1
    meta["membership_categories"] = dict(cats)
    json.dump(meta, open(OUT / "pools.json", "w"), indent=1, sort_keys=True)
    print(json.dumps(meta["partition_classes"], sort_keys=True))
    for c, n in sorted(cats.items(), key=lambda kv: -kv[1]):
        print(f"  {n:6d}  {c}")
    print(f"done in {time.time()-t0:.1f}s; masks.bin bytes={(OUT/'masks.bin').stat().st_size}")


if __name__ == "__main__":
    main()
