#!/usr/bin/env python3
"""compare_dump.py — set-level pairverify of the published m=10 s19 perm0
dump against the independent enumeration.

Side A (published): dump_m10_s19_perm0.jsonl (136th host kit 9, md5
c2d09b66271282c66f891fbce80f63d7, 2,554,680 lines). Grouped by fix pair
(i, j) = lex index of (row0 4-subset, row1 5-subset); per pair we compute
count and md5 over the sorted list of "i2,i3" lines.

Side B (independent): output/enum_pairs.jsonl from
enumerate_m10_s19_perm0.py, same per-pair aggregates computed during
enumeration.

Checks:
 [0] dump line count == 2,554,680 and global md5 == published digest
 [1] all dump lines are perm 0, profile [4,5,5,5], size 19, q 6, m 10
 [2] dump (i, j) are exactly the lex indices of (rows[0], rows[1])
 [3] per-pair count+md5 equality for all 52,920 pairs (set equality per
     pair; md5 over the sorted (i2, i3) multiset)
 [4] totals: solutions 2,554,680, witness pairs 34,912 (published census
     constants)
"""
import hashlib
import json
import sys
from itertools import combinations

M = 10
S4 = [sum(1 << x for x in c) for c in combinations(range(M), 4)]
S5 = [sum(1 << x for x in c) for c in combinations(range(M), 5)]
I4 = {s: i for i, s in enumerate(S4)}
I5 = {s: i for i, s in enumerate(S5)}
N5 = len(S5)

DUMP = sys.argv[1] if len(sys.argv) > 1 else \
    "/home/user/knowledge/kyouen-research/_136th-kit9/dump_m10_s19_perm0.jsonl"
ENUM = sys.argv[2] if len(sys.argv) > 2 else \
    "/home/user/knowledge/kyouen-research/_m10-pairverify/output/enum_pairs.jsonl"

PUB_MD5 = "c2d09b66271282c66f891fbce80f63d7"
PUB_LINES = 2554680
PUB_WITNESS_PAIRS = 34912

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + detail) if detail else ""))
    if not ok:
        fails.append(name)


# ---- side A: aggregate the dump
per_pair = {}  # (i0, i1) -> [count, md5 hasher]
nlines = 0
h_global = hashlib.md5()
bad_meta = 0
bad_idx = 0
with open(DUMP, "rb") as f:
    for raw in f:
        nlines += 1
        h_global.update(raw)
        d = json.loads(raw)
        if not (d["m"] == 10 and d["q"] == 6 and d["size"] == 19
                and d["perm"] == 0 and d["profile"] == [4, 5, 5, 5]):
            bad_meta += 1
        r0 = sum(1 << x for x in d["rows"][0])
        r1 = sum(1 << x for x in d["rows"][1])
        i0, i1 = I4.get(r0), I5.get(r1)
        if i0 != d["i"] or i1 != d["j"]:
            bad_idx += 1
        r2 = sum(1 << x for x in d["rows"][2])
        r3 = sum(1 << x for x in d["rows"][3])
        key = (i0, i1)
        ent = per_pair.get(key)
        if ent is None:
            ent = per_pair[key] = [0, hashlib.md5(), []]
        ent[0] += 1
        ent[2].append((I5[r2], I5[r3]))

# finalize per-pair md5 over sorted (i2, i3)
aggA = {}
for key, (cnt, _, lst) in per_pair.items():
    lst.sort()
    h = hashlib.md5()
    for (i2, i3) in lst:
        h.update(f"{i2},{i3}\n".encode())
    aggA[key] = (cnt, h.hexdigest())

check("[0] dump line count", nlines == PUB_LINES, str(nlines))
check("[0] dump global md5", h_global.hexdigest() == PUB_MD5, h_global.hexdigest())
check("[1] all lines perm0/[4,5,5,5]/s19/q6/m10", bad_meta == 0, str(bad_meta))
check("[2] (i,j) == lex indices of (rows0,rows1)", bad_idx == 0, str(bad_idx))

# ---- side B: load enumeration aggregates
aggB = {}
totB = 0
for line in open(ENUM):
    d = json.loads(line)
    aggB[tuple(d["pair"])] = (d["n"], d["md5"])
    totB += d["n"]

check("[3] dump pairs are a subset of enum pairs", set(aggA) <= set(aggB),
      f"A={len(aggA)} B={len(aggB)}")
mism = [k for k in aggA if aggA[k] != aggB[k]]
zero_b = [k for k in aggB if aggB[k][0] == 0]
check("[3] per-pair count+md5 equal on all dump pairs", not mism,
      f"mismatches={len(mism)} first={mism[:3]}")
check("[3] enum zero-solution pairs are exactly the absent ones",
      set(aggA) == set(aggB) - set(zero_b) and not (set(aggA) & set(zero_b)),
      f"zeroB={len(zero_b)}")
totA = sum(v[0] for v in aggA.values())
check("[4] total solutions", totA == totB == PUB_LINES,
      f"A={totA} B={totB}")
check("[4] witness pairs", len(aggA) == PUB_WITNESS_PAIRS
      and len(aggB) - len(zero_b) == PUB_WITNESS_PAIRS,
      f"A={len(aggA)} B_nonzero={len(aggB) - len(zero_b)}")

print(f"FAILURES: {len(fails)}")
sys.exit(1 if fails else 0)
