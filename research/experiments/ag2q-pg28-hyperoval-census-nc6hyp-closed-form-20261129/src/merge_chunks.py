#!/usr/bin/env python3
# merge chunked AG6 census results from verify_indep.py and assert the full partition
import sys, json, glob
chunks = []
for fn in sorted(glob.glob(sys.argv[1])):
    chunks.append(json.load(open(fn)))
tot = sum(c['total'] for c in chunks); con = sum(c['conic'] for c in chunks)
nuc = sum(c['hyperoval_nuc'] for c in chunks); comp = sum(c['complete'] for c in chunks)
mid = sum(c['middle'] for c in chunks); ext = sum(c['complete_but_pg_ext'] for c in chunks)
merged = {'chunk_files': len(chunks), 'total': tot, 'conic': con, 'hyperoval_nuc': nuc,
          'complete': comp, 'middle': mid, 'complete_but_pg_ext': ext}
json.dump(merged, open(sys.argv[2], 'w'), indent=1)
assert tot == 4158336 and con == 1279488 and nuc == 1919232 and comp == 959616 and mid == 0 and ext == 0, merged
print("MERGE-CHUNKS PASS", json.dumps(merged))
