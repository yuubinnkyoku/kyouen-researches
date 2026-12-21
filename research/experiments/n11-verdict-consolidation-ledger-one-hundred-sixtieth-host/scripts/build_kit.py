#!/usr/bin/env python3
"""Build the verdict-consolidation ledger kit files from state.json."""
import json, csv, hashlib, collections, os, datetime

BASE = '/home/user/knowledge/kyouen-research'
WORK = f'{BASE}/_n11-verdict-ledger-work'
KIT = f'{WORK}/kit'
os.makedirs(KIT, exist_ok=True)

d = json.load(open(f'{WORK}/state.json'))
merged = {int(k): v for k, v in d['merged'].items()}
prov = {int(k): v for k, v in d['prov'].items()}
cls = {int(k): v for k, v in d['cls'].items()}
conflicts = d['conflicts']

WL = f'{BASE}/_n11-166th-class34912-lane/input/probe-worklist.csv'
rows = {}
for r in csv.DictReader(open(WL)):
    p = int(r['probe_order'])
    rows[p] = dict(lo=int(r['lo']), hi=int(r['hi']), legal=int(r['legal']),
                   cls=int(r['serving_class']), cf=int(r['closure_first']),
                   ct=int(r['closure_third']), s5=int(r['s5_index']))

# sanity: closure_first/third constant within class?
nonconst = 0
bycls = collections.defaultdict(list)
for p, r in rows.items(): bycls[r['cls']].append(p)
for cid, ps in bycls.items():
    cfs = set(rows[p]['cf'] for p in ps); cts = set(rows[p]['ct'] for p in ps)
    if len(cfs) > 1 or len(cts) > 1: nonconst += 1
print('classes with non-constant closure_first/third:', nonconst)

VL = {1: 'WIN', 2: 'LOSS', 0: 'INDET'}

# ---- measured-rows.csv
with open(f'{KIT}/measured-rows.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['probe_order','s5_index','lo','hi','legal','serving_class',
                'closure_first','closure_third','verdict','verdict_label','sources'])
    for p in sorted(merged):
        r = rows[p]
        w.writerow([p, r['s5'], r['lo'], r['hi'], r['legal'], r['cls'],
                    r['cf'], r['ct'], merged[p], VL[merged[p]],
                    ';'.join(sorted(prov[p].keys()))])

# ---- class-health.csv
with open(f'{KIT}/class-health.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['class_id','root','group_third','rows_total','rows_measured',
                'win','loss','indef','status','probe_min','probe_max'])
    for cid in sorted(cls):
        c = cls[cid]
        w.writerow([cid, c['first'], c['third'], c['n'], c['cov'],
                    c['w'], c['l'], c['i'], c['status'], c['pmin'], c['pmax']])

# ---- per-root-ledger.csv
byroot = collections.defaultdict(list)
for cid, c in cls.items(): byroot[c['first']].append((cid, c))
with open(f'{KIT}/per-root-ledger.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['root','classes_total','classes_win_hit','classes_all_loss_full',
                'classes_all_loss_partial','classes_unmeasured','active_remaining',
                'rows_total','rows_measured','rows_remaining',
                'free_now_classes','closing_groups'])
    for root in sorted(byroot):
        entries = byroot[root]
        wh = [cid for cid, c in entries if c['status'] == 'win_hit']
        alf = [cid for cid, c in entries if c['status'] == 'all_loss_full']
        alp = [cid for cid, c in entries if c['status'] == 'all_loss_partial']
        um = [cid for cid, c in entries if c['status'] == 'unmeasured']
        rt = sum(c['n'] for _, c in entries); rm = sum(c['cov'] for _, c in entries)
        groups = ' '.join(f'({root},{c["third"]})' for cid, c in entries if c['status'] == 'all_loss_full')
        w.writerow([root, len(entries), len(wh), len(alf), len(alp), len(um),
                    len(alp) + len(um), rt, rm, rt - rm,
                    ' '.join(str(x) for x in sorted(alf)), groups])

# ---- coverage-summary.json
covkeys = set((rows[p]['lo'], rows[p]['hi']) for p in merged)
vc = collections.Counter(merged.values())
# holes among rows 1..1074 (the sweep front) + beyond-front
front = [p for p in range(1, 1075) if p not in merged]
beyond = sorted(p for p in merged if p > 1074)
summary = {
    'kit': 'n11-verdict-consolidation-ledger',
    'worklist_sha256_pin': '202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa',
    'worklist_rows': len(rows), 'worklist_distinct_keys': 59962,
    'measured_rows': len(merged),
    'verdict_counts': {'WIN': vc[1], 'LOSS': vc[2], 'INDET': vc[0]},
    'distinct_keys_covered': len(covkeys),
    'class_health': dict(collections.Counter(c['status'] for c in cls.values())),
    'roots': len(byroot),
    'front_rows_1_1074_unmeasured': front,
    'beyond_front_measured_positions': {'count': len(beyond), 'positions': beyond},
    'cap_escalation_resolutions': conflicts,
    'indef_rows': sorted(p for p, v in merged.items() if v == 0),
    'notes': {
        'verdict_semantics': '1=WIN (S4-side mover wins: the fourth-move candidate dies), 2=LOSS (S4-side mover loses at every reply: the fourth-move candidate stands, group-closing), 0=INDET at gate cap',
        'class_status': 'win_hit=at least one measured row WIN; all_loss_full=all rows measured, all LOSS (free_now candidate); all_loss_partial=measured rows all LOSS, class incomplete; unmeasured=no row measured',
        'adoption': 'all verdicts adoption-pending scratch; WIN/LOSS adjudication is chain-owner only',
        'epistemic': 'standard 11x11 empty board UNKNOWN; no verdict consumed by this kit',
    },
}
json.dump(summary, open(f'{KIT}/coverage-summary.json', 'w'), indent=1)
print('measured rows:', len(merged), 'verdicts:', dict(vc))
print('distinct keys covered:', len(covkeys))
print('front unmeasured rows 1..1074:', front)
print('beyond-front measured:', len(beyond))
print('kit files written to', KIT)
