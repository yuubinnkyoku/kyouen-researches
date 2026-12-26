"""Inspect round12 XOR scan inputs: pool sizes, overlaps, validity as m4 covers."""
import gzip, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R = ROOT / "research/experiments"
FILES = {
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
GEOM = R / "w37-m4-local-round6-20261226/geometry.json"


def load(rel):
    arr = []
    with gzip.open(R / rel, "rt") as f:
        for line in f:
            s = line.strip()
            if s:
                tok = s.split()[-1]
                try:
                    arr.append(int(tok, 16))
                except ValueError:
                    raise ValueError(f"bad line in {rel}: {s[:120]!r}")
    return arr


def main():
    sets = {}
    for k, rel in FILES.items():
        arr = load(rel)
        uniq = set(arr)
        bits = set(x.bit_count() for x in uniq)
        print(f"{k}: lines={len(arr)} unique={len(uniq)} bitcounts={bits}", flush=True)
        sets[k] = uniq
    names = list(FILES)
    print("--- pairwise overlap counts")
    for i, a in enumerate(names):
        for b in names[:i]:
            c = len(sets[a] & sets[b])
            if c:
                print(f"{a} & {b}: {c}", flush=True)
    # Validate point loads of every distinct mask in the main union.
    geo = json.load(open(GEOM))
    lines = [tuple(L) for L in geo["lines"]]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    union = set().union(*sets.values())
    print(f"distinct masks over all pools: {len(union)}", flush=True)
    bad = []
    load_dist = {}
    for m in union:
        loads = [0] * 400
        for li, L in enumerate(lines):
            if (m >> li) & 1:
                for p in L:
                    loads[p] += 1
        sig = tuple(sorted(set(loads)))
        load_dist[sig] = load_dist.get(sig, 0) + 1
        if any(x != 4 for x in loads):
            bad.append(m)
    print(f"point-load signatures over all 400 points: {load_dist}; bad count={len(bad)}", flush=True)
    # membership categories for union members
    cat = {}
    for m in union:
        cat[m] = tuple(k for k in names if m in sets[k])
    from collections import Counter
    cnt = Counter(cat.values())
    print("--- membership categories")
    for c, n in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0])):
        print(n, c)


if __name__ == "__main__":
    main()
