#!/usr/bin/env python3
# flush_to_witness.py -- convert decide v3/v4/v5 FLUSH_FILE JSONL witness lines
# into witness JSON files for witness_check.py (catalog-free Fraction check).
# Each FLUSH line is {"type": <type-sig>, "witness": [ids]}; the box is taken
# from the catalog JSON given as the 2nd arg (cat.box).
# Usage: python3 flush_to_witness.py <flush.jsonl> <catalog.json> <out-prefix>
# Writes <out-prefix>-01.json ... one file per line (max 50 lines by default,
# env MAX_LINES to override) and prints the count.
import json, sys, os

flush, catfile, prefix = sys.argv[1], sys.argv[2], sys.argv[3]
maxlines = int(os.environ.get("MAX_LINES", "50"))
box = json.load(open(catfile))["box"]
n = 0
with open(flush) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        d = json.loads(line)
        n += 1
        if n > maxlines:
            continue
        with open("%s-%02d.json" % (prefix, n), "w") as o:
            json.dump({"box": box, "witness": d["witness"],
                       "type": d.get("type"), "src": flush}, o)
print(json.dumps({"flush": flush, "lines": n, "box": box}))
