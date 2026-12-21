#!/usr/bin/env python3
# make_result.py — wrap a single chunk JSONL record into the merged-result
# JSON schema that verify_stage_q5.py stage2 expects ($RESULT_FILE with an
# "arrangements" list indexed by perm). Only the record at its own perm
# index is placed; other indices are null (stage2 reads only [perm]).
#   make_result.py <chunk.jsonl> <out.json>
import json, sys

rec = json.loads(open(sys.argv[1]).read().strip().split("\n")[0])
perms = 10 if rec["profile"] != [2, 4, 4, 4] else 10  # placeholder, use rec.perm+1 length
arrs = [None] * (rec["perm"] + 1)
arrs[rec["perm"]] = rec
out = {"summary": "mu5-profile-sweep-partial", "q": 5, "m": rec.get("m", 20),
       "sigma": None, "perms": len(arrs), "total": None, "arrangements": arrs}
json.dump(out, open(sys.argv[2], "w"))
print("wrote", sys.argv[2], "perm", rec["perm"])
