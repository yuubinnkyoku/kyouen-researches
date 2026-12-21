#!/usr/bin/env python3
# compile27.py — aggregate round27 SA runs (campaign27b cold any2, campaign27w warm full-cover,
# sweep27 cold m=14..17) into sa_negative_round27.json. Heuristic record (non-proof).
import json, re, sys

runs = []
def parse_log(path, tool_default):
    try:
        lines = open(path).read().splitlines()
    except FileNotFoundError:
        return
    cur = None
    def close(run, how):
        run['close'] = how
        runs.append(run)
    for ln in lines:
        m = re.match(r'### any2 m=(\d+) T=(\d+) seed=(\d+)(?: iters=(\d+))? start', ln)
        mw = re.match(r'### warm m=(\d+) T=(\d+) (\S+) sa=(\d+) start', ln)
        if m:
            if cur is not None: close(cur, 'no-output')
            kind, mm_, T, warm, seed, iters = 'any2', int(m.group(1)), int(m.group(2)), None, m.group(3), int(m.group(4)) if m.group(4) else 2000000
        elif mw:
            if cur is not None: close(cur, 'no-output')
            kind, mm_, T, warm, seed, iters = 'warm', int(mw.group(1)), int(mw.group(2)), mw.group(3), mw.group(4), 2000000
            m = mw  # truthy
        else:
            m = None
        if m:
            if cur is not None:
                close(cur, 'no-output')
            pass
            tool = 'anneal_2bm_any2.js+WARM(sum2-perfect-full-cover)' if kind == 'warm' else 'anneal_2bm_any2.js'
            cur = {'m': mm_, 'T': T, 'seed': seed, 'iters': iters, 'tool': tool,
                   'warm': warm, 'found': False, 'best': None, 'output': False}
            continue
        if cur is not None and ln.startswith('{"found":'):
            d = json.loads(ln)
            cur['output'] = True
            cur['found'] = bool(d.get('found'))
            cur['best'] = d.get('best')
            close(cur, 'ok')
            cur = None
        elif cur is not None and ('initRandom failed' in ln or 'no budget-feasible pattern' in ln or ln.startswith('Error')):
            cur['output'] = True
            cur['error'] = ln[:80]
            close(cur, 'init-fail')
            cur = None
    if cur is not None:
        close(cur, 'no-output')

parse_log('campaign27b.log', 'anneal_2bm_any2.js')
parse_log('campaign27w.log', 'anneal_2bm_any2.js')
parse_log('sweep27.log', 'anneal_2bm_any2.js')
parse_log('lane8.log', 'anneal_2bm_any2.js')
parse_log('lane9.log', 'anneal_2bm_any2.js')

agg = {}
for r in runs:
    key = (r['m'], r['T'], r['tool'])
    a = agg.setdefault(key, {'runs': 0, 'found': 0, 'best': None})
    a['runs'] += 1
    if r['found']: a['found'] += 1
    if r['best'] is not None and (a['best'] is None or r['best'] < a['best']): a['best'] = r['best']
out = {'round': 'round27 (2026-12-08)',
       'kind': 'SA negative/positive runs (heuristic; negatives are NOT non-existence proofs)',
       'note': 'any2 cold = 1-row-inclusive pattern space (round26 fixed tool); warm = sum2-perfect-full-cover constructed starts (make_warm27.js)',
       'runs': runs, 'aggregate': [{'m': k[0], 'T': k[1], 'tool': k[2], **v} for k, v in sorted(agg.items())]}
print(json.dumps(out, indent=1))
