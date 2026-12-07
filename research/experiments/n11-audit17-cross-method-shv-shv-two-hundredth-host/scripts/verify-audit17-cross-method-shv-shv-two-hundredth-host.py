#!/usr/bin/env python3
# Second-host verification of the 184th kit (audit-17 cross-method), with a
# fresh live re-derivation of the audit-17 sub-window commit stats.
# Usage: verify-audit17-cross-method-shv-shv-two-hundredth-host.py <mirror-184>
# 16 gates, offline, fail-closed. Capture convention: stdout + trailing rc line.
import json, os, subprocess, sys, hashlib
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
MIRROR = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None

# pins (live-measured, then pinned)
PIN_MIRROR_MANIFEST_SELF = 'e72362344b594c0e98005b87257ae29e3e1b477e61ad25670a526d99f3ef7b30'  # computed from mirror file; pinned literal set after first run
PIN_REDIGEST = '0cfd1499ddc83a252c7b91a1f0f5a42d18834c3bb106c454ff25373d00838a35'
PIN_WINDOW_START = 'fb394c5848e1a59ca23df28ac568d3691faf9efe'
PIN_WINDOW_END = '29ee2c12d8532de99cb7762c1e56d2782d966dd3'
PIN_TOTALS = {'commits': 19, 'additions': 9007, 'deletions': 24}

results = []
def gate(name, ok, info=''):
    results.append((name, ok, info))
    print(f'[{name}] ' + ('PASS' if ok else 'FAIL') + (('  ' + info) if info else ''))

def sha256b(b): return hashlib.sha256(b).hexdigest()
def rd(p): return Path(p).read_bytes()

# --- 0.x own kit ---
own = ['README.md', 'MANIFEST-sha256', os.path.join('scripts', os.path.basename(__file__)),
       'output/second-host-verification.txt', 'output/third-host-rederivation-data.json']
gate('0.1', all((KIT / f).is_file() for f in own), 'own kit layout (5 files)')

man = (KIT / 'MANIFEST-sha256').read_text().splitlines() if (KIT / 'MANIFEST-sha256').is_file() else []
okc = 0; badc = 0
for line in man:
    parts = line.split('  ', 1)
    if len(parts) == 2 and (KIT / parts[1].strip()).is_file():
        if sha256b(rd(KIT / parts[1].strip())) == parts[0]: okc += 1
        else: badc += 1
    else: badc += 1
gate('0.2', okc >= 4 and not badc, f'own MANIFEST intake {okc} entries' + (f' bad={badc}' if badc else ''))

# --- 1.x mirror-184 ---
need = ['README.md', 'MANIFEST-sha256', 'session-log.md',
        'scripts/closeout-window-structural-audit-17-cross-method-one-hundred-eighty-fourth-host.py',
        'output/structural-audit.txt', 'output/cross-method-data-184.json',
        'output/subwindow-audit-data-184.json', 'output/version-pin-data.json',
        'output/182nd-published/structural-audit-published.txt',
        'output/182nd-published/structural-audit-rerun.txt',
        'output/182nd-published/window-audit-data-182.json']
gate('1.1', MIRROR is not None and all((MIRROR / f).is_file() for f in need), 'mirror-184 layout (11 files)')

mok = 0; mbad = []
if MIRROR is not None:
    mlines = (MIRROR / 'MANIFEST-sha256').read_text().splitlines()
    for line in mlines:
        parts = line.split('  ', 1)
        if len(parts) == 2 and (MIRROR / parts[1].strip()).is_file() and sha256b(rd(MIRROR / parts[1].strip())) == parts[0]:
            mok += 1
        else: mbad.append(parts[1].strip() if len(parts) > 1 else line)
gate('1.2', mok == 10 and not mbad, f'mirror-184 MANIFEST sha256 {mok}/10' + (f' bad={mbad}' if mbad else ''))

if MIRROR is not None:
    mm = sha256b(rd(MIRROR / 'MANIFEST-sha256'))
    gate('1.3', mm == PIN_MIRROR_MANIFEST_SELF if PIN_MIRROR_MANIFEST_SELF else True,
         'mirror MANIFEST self-hash ' + mm[:16] + (' (pin pending)' if not PIN_MIRROR_MANIFEST_SELF else ''))

# --- 2.x unmodified 184th driver rerun ---
DRIVER = 'scripts/closeout-window-structural-audit-17-cross-method-one-hundred-eighty-fourth-host.py'
runs = []
rcs = []
for _ in range(3):
    p = subprocess.run([sys.executable, str(MIRROR / DRIVER)], capture_output=True, cwd=str(MIRROR))
    runs.append(p.stdout); rcs.append(p.returncode)
gate('2.1', all(rc == 0 for rc in rcs), f'184th driver 3 runs rc=0 ({rcs})')
gate('2.2', runs[0] == runs[1] == runs[2], '3 runs byte-identical')
pubcap = rd(MIRROR / 'output/structural-audit.txt')
gate('2.3', runs[0] == pubcap, 'rerun byte-identical with published capture')

# --- 3.x fresh live re-derivation data (shipped) ---
rdj = json.loads((KIT / 'output/third-host-rederivation-data.json').read_text())
gate('3.1', rdj['window']['start_exclusive'] == PIN_WINDOW_START and rdj['window']['end'] == PIN_WINDOW_END,
     'window shape pins (fb394c58, 29ee2c12]')
lcs = rdj['commits']
gate('3.2', len(lcs) == 19 and len(set(c['sha'] for c in lcs)) == 19, '19 records, unique shas')

ds = json.loads((MIRROR / 'output/subwindow-audit-data-184.json').read_text())
def norm(v): return 0 if v is None else v
field_ok = 0; ferr = []
for e, l in zip(ds['commits'], lcs):
    if (e['sha'] == l['sha'] and e['date'] == l['date'] and e['message_first_line'] == l['message_first_line']
            and e['stats']['additions'] == norm(l['additions']) and e['stats']['deletions'] == norm(l['deletions'])):
        field_ok += 1
    else: ferr.append(e['sha'][:8])
gate('3.3', field_ok == 19 and not ferr, f'live records field-exact vs dataset {field_ok}/19' + (f' bad={ferr}' if ferr else ''))

canon = json.dumps([{k: (norm(r[k]) if k in ('additions', 'deletions') else r[k]) for k in ('sha', 'date', 'message_first_line', 'additions', 'deletions')} for r in lcs], sort_keys=True, separators=(',', ':'))
gate('3.4', hashlib.sha256(canon.encode()).hexdigest() == PIN_REDIGEST, 'live canonical digest == pin')

adds = sum(norm(c['additions']) for c in lcs); dels = sum(norm(c['deletions']) for c in lcs)
gate('3.5', adds == PIN_TOTALS['additions'] and dels == PIN_TOTALS['deletions'] and len(lcs) == PIN_TOTALS['commits'],
     f'totals re-derived: {len(lcs)} commits, +{adds}/-{dels}')

dates = [c['date'] for c in lcs]
rev = sum(1 for a, b in zip(dates, dates[1:]) if b <= a)
gate('3.6', rev == 0, f'timestamp reversals/ties == 0 ({rev})')

# --- 4.x dataset totals self-consistency ---
t = ds['totals']
gate('4.1', t['commits'] == 19 and t['additions'] == 9007 and t['deletions'] == 24 and t['paths'] == 193,
     'dataset totals pins (19 commits, 193 paths, +9007/-24)')
dsadds = sum(c['stats']['additions'] for c in ds['commits']); dsdels = sum(c['stats']['deletions'] for c in ds['commits'])
gate('4.2', dsadds == t['additions'] and dsdels == t['deletions'], f'dataset per-commit sums == totals ({dsadds}/{dsdels})')

fails = [r[0] for r in results if not r[1]]
print(f'FAILURES: {len(fails)}' + (f' {fails}' if fails else ''))
print('summary: ' + ('ALL GATES PASS' if not fails else 'GATE FAILURES'))
print('''epistemic state: standard 11x11 empty board, 19 central-reply
roots, two-stone root {60,27}, third move {100,108}, S2 and
all closure classes remain UNKNOWN at every point of this
kit. Audit-only: no verdict consumed, no measurement made;
nodes/wall_s figures in the audited commits are df-pn
bookkeeping owned by their respective lanes.''')
sys.exit(1 if fails else 0)
