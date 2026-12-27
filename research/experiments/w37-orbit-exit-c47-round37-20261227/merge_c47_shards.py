#!/usr/bin/env python3
"""Merge completed c47 synchronous shards into canonical results_c47.json."""
from __future__ import annotations
import argparse, json
from pathlib import Path
from collections import Counter

ap = argparse.ArgumentParser()
ap.add_argument('--shard-dir', required=True)
ap.add_argument('--shards', type=int, default=16)
ap.add_argument('--out', required=True)
ap.add_argument('--allow-incomplete', action='store_true')
a = ap.parse_args()
sd = Path(a.shard_dir)
all_results = []
shard_meta = []
argsets = []
for k in range(a.shards):
    p = sd / f'results_c47_shard_{k:02d}.json'
    obj = json.loads(p.read_text())
    meta = obj['shard']
    shard_meta.append(meta)
    argsets.append(obj['arguments'])
    if not meta.get('complete') and not a.allow_incomplete:
        raise SystemExit(f'shard {k} incomplete: {meta}')
    all_results.extend(obj['results'])
assert all(x == argsets[0] for x in argsets)
keys = {(r['source'], r['overlap'], r['pair'][0], r['pair'][1]) for r in all_results}
assert len(keys) == len(all_results), 'duplicate pair record across shards'
all_results.sort(key=lambda r: (r.get('source', ''), -r.get('overlap', 0), r.get('pair', [0, 0])))
payload = dict(arguments=argsets[0], results=all_results,
               driver=dict(kind='independent synchronous OS-process shards; no ProcessPoolExecutor',
                           shards=a.shards, shard_meta=shard_meta))
out = Path(a.out)
tmp = out.with_suffix(out.suffix + '.tmp')
tmp.write_text(json.dumps(payload, indent=1) + '\n')
tmp.replace(out)
print('merged records', len(all_results), 'unique pairs', len(keys))
print('statuses', dict(Counter(r.get('status', 'ERROR') for r in all_results)))
print('errors', sum('error' in r for r in all_results), 'complete_shards', sum(bool(m.get('complete')) for m in shard_meta))
print('shard wall_s min/median/max', min(m.get('wall_s',0) for m in shard_meta),
      sorted(m.get('wall_s',0) for m in shard_meta)[a.shards//2], max(m.get('wall_s',0) for m in shard_meta))
