#!/usr/bin/env python3
# verify_tiling.py — verify that the published chunk records exactly tile the
# full pair space of every Sigma=14 arrangement at m=19, with unknown=0 and
# witnesses=0 everywhere.  Usage: verify_tiling.py <chunks_dir>
import json, glob, sys
d = sys.argv[1] if len(sys.argv) > 1 else "output/chunks"
recs = {}
for f in sorted(glob.glob(d + "/*.jsonl")):
    for line in open(f):
        line = line.strip()
        if not line: continue
        r = json.loads(line)
        recs.setdefault(r["perm"], []).append((f.split("/")[-1], r))
ok = True
grand = 0
for perm in range(10):
    rs = recs.get(perm, [])
    assert rs, f"perm {perm}: no records"
    ivs = sorted((r["pairFrom"], r["pairTo"]) for f, r in rs)
    union = 0; cur_lo, cur_hi = ivs[0]
    for lo, hi in ivs[1:]:
        if lo > cur_hi:
            union += cur_hi - cur_lo; cur_lo, cur_hi = lo, hi
        else:
            cur_hi = max(cur_hi, hi)
    union += cur_hi - cur_lo
    permPairs = rs[0][1]["permPairs"]
    unk = sum(r["unknown"] for f, r in rs)
    wit = sum(r["witnesses"] for f, r in rs)
    good = (union == permPairs and unk == 0 and wit == 0)
    ok = ok and good
    grand += union
    print(f"perm {perm} {rs[0][1]['profile']}: union {union}/{permPairs} unknown={unk} witnesses={wit} chunks={len(rs)} {'OK' if good else 'FAIL'}")
print(f"GRAND union: {grand} (expected 8284950)")
print("VERDICT: PASS" if (ok and grand == 8284950) else "VERDICT: FAIL")
sys.exit(0 if (ok and grand == 8284950) else 1)
