#!/usr/bin/env python3
"""pubverify_check.py -- aggregate the chunked pubverify run (published b2scan.py
over (1000,10^4]) and compare with the fast-scan survivors list.

Reads output/pubverify/pub_k_*.log (each ends with a FINAL line), aggregates
kills/survivors over all chunks, and asserts set equality with the fast-scan
survivor list for the same range. Also verifies ledger completeness (36 chunks).

Usage: pubverify_check.py PUBDIR FASTSURVIVORS
"""
import glob
import os
import re
import sys

def main():
    pubdir, fast_path = sys.argv[1], sys.argv[2]
    fast_surv = set(eval(open(fast_path).read().split("survivors=")[1].strip()))
    tot_kills = 0
    pub_surv = set()
    chunks = 0
    for f in sorted(glob.glob(os.path.join(pubdir, "pub_k_*.log"))):
        m = re.search(r"FINAL range=\((\d+),(\d+)\] kills=(\d+)(?: survivors=\[(.*)\]| survivors_count=(\d+))",
                      open(f).read())
        if not m:
            print("NO FINAL:", f); return 1
        lo, hi, kills = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if m.group(5) is not None:
            pass  # count-only form
        else:
            pub_surv |= set(int(x) for x in m.group(4).split(",") if x.strip())
        tot_kills += kills
        chunks += 1
        print(f"chunk ({lo},{hi}] kills={kills}")
    done = len(glob.glob(os.path.join(pubdir, "ledger_*.done")))
    print(f"chunks={chunks} ledger_done={done} total_kills={tot_kills} pub_survivors={len(pub_surv)}")
    ok = True
    if chunks != 36 or done != 36:
        print("INCOMPLETE: expected 36 chunks"); ok = False
    if tot_kills != 544:
        print(f"KILL MISMATCH: {tot_kills} != 544"); ok = False
    if pub_surv != fast_surv:
        only_pub = sorted(pub_surv - fast_surv)[:10]
        only_fast = sorted(fast_surv - pub_surv)[:10]
        print("SURVIVOR SET MISMATCH", only_pub, only_fast); ok = False
    else:
        print(f"survivor sets identical ({len(fast_surv)} boards)")
    print("# pubverify_check:", "ALL PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
