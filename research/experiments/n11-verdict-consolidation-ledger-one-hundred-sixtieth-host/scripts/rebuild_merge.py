#!/usr/bin/env python3
"""Rebuild the consolidated verdict ledger for the n11 probe worklist.
All sources matched by (lo,hi) key where possible (duplicate-key rows propagate),
plus position-based sources (lane logs, 158th 100M resolutions).
Outputs JSON state to the work dir (durable across env resets)."""
import csv, json, re, collections, os

BASE = '/home/user/knowledge/kyouen-research'
WL = f'{BASE}/_n11-166th-class34912-lane/input/probe-worklist.csv'
OUT = f'{BASE}/_n11-verdict-ledger-work/state.json'

# ---- worklist
rows = {}
keyidx = collections.defaultdict(list)
for r in csv.DictReader(open(WL)):
    p = int(r['probe_order']); lo = int(r['lo']); hi = int(r['hi'])
    rows[p] = dict(lo=lo, hi=hi, legal=int(r['legal']), cls=int(r['serving_class']),
                   cf=int(r['closure_first']), ct=int(r['closure_third']),
                   cun=int(r['class_unknown_now']), mcc=int(r['membership_class_count']),
                   s5=int(r['s5_index']))
    keyidx[(lo, hi)].append(p)

# ---- sources: list of (tag, keymap, posmap, priority)  priority: higher wins
srcs = []
def keysrc(tag, priority, keymap): srcs.append((tag, priority, keymap, {}))
def possrc(tag, priority, posmap): srcs.append((tag, priority, {}, posmap))

# S1 cache544 (chain state at r544 end)
km = {}
for line in open(f'{BASE}/_n97-lane-kit/extkit544/state/r544end.cache'):
    if line.startswith('#'): continue
    q = line.strip().split(',')
    if q[0] != 's5verdict': continue
    km[(int(q[1]), int(q[2]))] = int(q[4])
keysrc('r544end.cache', 1, km)

# S2 143rd asm CSVs (rows 545-703)
for cls in (13758, 14103, 16513):
    km = {}
    for r in csv.DictReader(open(f'{BASE}/_n11-143rd-gate-lane/asm/results-gate-{cls}.csv')):
        lo, hi = r['key'].split(':')
        km[(int(lo), int(hi))] = int(r['verdict'])
    keysrc(f'143rd-asm-{cls}', 2, km)

# S3 gate CSVs (153rd/154th lanes)
for cls, d in ((10968,'_n11-153rd-class10968-lane'),(16901,'_n11-153rd-class16901-lane'),
               (19749,'_n11-153rd-class19749-lane'),(23482,'_n11-154th-class23482-lane')):
    km = {}
    for r in csv.DictReader(open(f'{BASE}/{d}/output/results-gate-{cls}.csv')):
        lo, hi = r['key'].split(':')
        km[(int(lo), int(hi))] = int(r['verdict'])
    keysrc(f'gate-{cls}', 3, km)

# S4 lane logs (position-based; last result line per row wins)
lane_re = re.compile(r'^\d\d:\d\d:\d\d r(\d+) (\d+)M 4/4 node-exact result=(\d) nodes=(\d+)')
indef_re = re.compile(r'^\d\d:\d\d:\d\d r(\d+) (\d+)M 4/4 node-exact INDET \(gate-indef-(\d+)m\)')
for tag, path in (('lane31600-log','_n11-150th-class31600-lane/output/lane150.log'),
                 ('lane25835-log','_n11-156th-class25835-lane/output/lane25835.log'),
                 ('lane30565-log','_n11-160th-class30565-lane/output/lane30565.log')):
    pm = {}
    for line in open(f'{BASE}/{path}'):
        m = lane_re.match(line)
        if m: pm[int(m.group(1))] = int(m.group(3)); continue
        m = indef_re.match(line)
        if m: pm[int(m.group(1))] = 0
    possrc(tag, 4, pm)

# S5 158th 100M resolutions (published 158th kit; raw pp1 SHAs recorded in README)
possrc('158th-100m', 5, {818: 2, 847: 1})

# ---- merge
prov = collections.defaultdict(dict)   # pos -> tag -> (verdict, priority)
for tag, pri, km, pm in srcs:
    for k, v in km.items():
        for p in keyidx.get(k, []):
            prov[p][tag] = (v, pri)
    for p, v in pm.items():
        prov[p][tag] = (v, pri)

merged = {}
conflicts = []
for p, tags in prov.items():
    vs = set(v for v, _ in tags.values())
    if len(vs) == 1:
        merged[p] = vs.pop()
    else:
        # highest priority wins; record disagreement
        best = max(tags.items(), key=lambda x: x[1][1])
        merged[p] = best[1][0]
        conflicts.append({'pos': p, 'verdicts': {t: v for t, (v, _) in tags.items()},
                          'resolved_to': best[1][0], 'by': best[0]})

vc = collections.Counter(merged.values())
print('merged rows:', len(merged))
print('verdict counts (1=WIN,2=LOSS,0=INDET):', dict(vc))
print('conflict rows (multi-verdict):', len(conflicts))
for c in conflicts: print('  ', c)

# distinct keys covered
covkeys = set((rows[p]['lo'], rows[p]['hi']) for p in merged)
print('distinct keys covered:', len(covkeys), '/', len(keyidx))

# class stats
cls = collections.defaultdict(lambda: dict(n=0, cov=0, w=0, l=0, i=0, pmin=None, pmax=None))
for p, r in rows.items():
    c = cls[r['cls']]; c['n'] += 1
    c['pmin'] = p if c['pmin'] is None else min(c['pmin'], p)
    c['pmax'] = p if c['pmax'] is None else max(c['pmax'], p)
for p, v in merged.items():
    c = cls[rows[p]['cls']]; c['cov'] += 1
    if v == 1: c['w'] += 1
    elif v == 2: c['l'] += 1
    else: c['i'] += 1
for cid, c in cls.items():
    if c['cov'] == 0: c['status'] = 'unmeasured'
    elif c['w'] > 0: c['status'] = 'win_hit'
    elif c['cov'] == c['n'] and c['i'] == 0: c['status'] = 'all_loss_full'
    else: c['status'] = 'all_loss_partial'
    c['first'] = rows[c['pmin']]['cf']; c['third'] = rows[c['pmin']]['ct']
print('classes:', len(cls), collections.Counter(c['status'] for c in cls.values()))

json.dump({'merged': {str(k): v for k, v in merged.items()},
           'prov': {str(k): {t: v for t, (v, _) in d.items()} for k, d in prov.items()},
           'conflicts': conflicts,
           'cls': cls, 'covkeys': len(covkeys)},
          open(OUT, 'w'))
print('saved', OUT)
