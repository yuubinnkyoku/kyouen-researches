#!/usr/bin/env python3
"""Optimized synchronous c47 shard worker with checkpoint resume.

Uses solve_fast.py (same CP-SAT model/output as tracked round35 solve_pair,
benchmarked equivalent on sampled OO/OK cores) to continue each deterministic
index shard from the last atomic checkpoint written by solve_c47_shards.py.
Every pair is solved exactly once across all 16 shards.
"""
from __future__ import annotations
import argparse, json, os, time
from pathlib import Path
import solve_fast as S

ap = argparse.ArgumentParser()
ap.add_argument('--shard-k', type=int, required=True)
ap.add_argument('--shard-n', type=int, default=16)
ap.add_argument('--out', required=True)
ap.add_argument('--time', type=float, default=5.0)
ap.add_argument('--seed', type=int, default=20261228)
ap.add_argument('--max-solutions', type=int, default=100)
ap.add_argument('--min-overlap', type=int, default=47)
ap.add_argument('--max-overlap', type=int, default=47)
args = ap.parse_args()
assert args.shard_n > 1 and 0 <= args.shard_k < args.shard_n
start = time.time()
S.init_assets()
print(f'shard {args.shard_k}/{args.shard_n} FAST assets ready in {time.time()-start:.2f}s', flush=True)
pairs_all = []
for src in ['OO', 'OK']:
    pairs_all += S.load_pairs(src, args.min_overlap, args.max_overlap, only_nonliteral=True)
total = len(pairs_all)
pairs = [p for idx, p in enumerate(pairs_all) if idx % args.shard_n == args.shard_k]
outpath = Path(args.out)
existing = []
if outpath.exists():
    obj0 = json.loads(outpath.read_text())
    sm = obj0['shard']
    assert sm['k'] == args.shard_k and sm['n'] == args.shard_n and sm['total_pairs'] == total and sm['shard_pairs'] == len(pairs)
    existing = obj0['results']
    # Verify the resumed prefix is exactly this shard's deterministic prefix.
    for idx, r in enumerate(existing):
        p = pairs[idx]
        assert r['source'] == p['source'] and r['overlap'] == p['overlap'] and r['pair'] == [p['i'], p['j']], (idx, r.get('pair'), p)
        assert 'error' not in r
    assert sm.get('dispatched', len(existing)) in (len(existing), max(0, len(existing) - 200))
else:
    obj0 = None
results = list(existing)
resume_from = len(results)
print(f'shard {args.shard_k}/{args.shard_n} total={total} shard_pairs={len(pairs)} resume_from={resume_from}', flush=True)
run_t0 = time.time()

def write_checkpoint(complete=False):
    tmp = outpath.with_suffix(outpath.suffix + '.tmp')
    payload = dict(
        arguments=dict(source='BOTH', min_overlap=args.min_overlap, max_overlap=args.max_overlap,
                       time=args.time, workers=16, seed=args.seed, max_solutions=args.max_solutions,
                       out='scratch/orbit-exit-c47-round37/results_c47.json', no_enumerate=False,
                       include_known=False, allow_literal_literal=False, max_pairs=None,
                       shard_k=0, shard_n=1),
        shard=dict(k=args.shard_k, n=args.shard_n, total_pairs=total, shard_pairs=len(pairs),
                   dispatched=len(results), complete=complete,
                   resume_from=resume_from, fast_session_wall_s=round(time.time()-run_t0, 3),
                   fast_session_process_wall_s=round(time.time()-start, 3)),
        results=list(results))
    tmp.write_text(json.dumps(payload, indent=1) + '\n')
    # Retry transient Windows sharing violations (e.g. an auditor reading the
    # previous checkpoint); os.replace is atomic once it succeeds.
    for attempt in range(50):
        try:
            os.replace(tmp, outpath)
            break
        except PermissionError:
            if attempt == 49:
                raise
            time.sleep(0.2)

for idx in range(resume_from, len(pairs)):
    p = pairs[idx]
    r = S.worker((p, args.time, True, args.seed, args.max_solutions, True))
    results.append(r)
    print(f"[{idx+1}/{len(pairs)}] {r.get('source')} c={r.get('overlap')} pair={r.get('pair')} status={r.get('status', r.get('error'))} elapsed={r.get('elapsed_s')} sols={len(r.get('solutions', []))} classes={[s['classification'] for s in r.get('solutions', [])]}", flush=True)
    if (len(results) - resume_from) % 200 == 0:
        write_checkpoint(False)
assert len(results) == len(pairs)
write_checkpoint(True)
print(f'shard {args.shard_k}/{args.shard_n} FAST COMPLETE pairs={len(results)} session_wall={time.time()-run_t0:.2f}s process={time.time()-start:.2f}s', flush=True)
