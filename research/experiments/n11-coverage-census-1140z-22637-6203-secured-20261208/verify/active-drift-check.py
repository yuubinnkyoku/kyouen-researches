#!/usr/bin/env python3
"""Drift-aware integrity check for sections of ACTIVE lanes.

For the six dirs that changed vs the 1030Z census (14743, 11641, 22637,
15453, 6203, 14165): every file recorded in the snapshot must exist in
the live dir with byte-identical content (done markers are
write-once); live files absent from the snapshot must be newer than
the gather window end (2026-12-08 11:57:30Z) - expected mid-flight
drift, not corruption. Exit nonzero on any violation.
"""
import glob, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = '/home/user/knowledge/kyouen-research'
SNAP = os.path.join(HERE, 'input/raw-done-snapshot.txt')
GATHER_END = '2026-12-08 11:57:30'
ACTIVE = {'_n11-169th-class14743-lane/output', '_n11-174th-class11641-lane/output',
          '_n11-210th-class22637-lane/output', '_n11-170th-class15453-lane/output',
          '_n11-173rd-class6203-lane/output', '_n11-176th-class14165-lane/output'}

bad = 0
checked = 0
# full-file compare pass
cur, files = None, {}
buf = {}
for line in open(SNAP):
    line = line.rstrip('\n')
    if line.startswith('### DIR '):
        cur = line[8:]; files.setdefault(cur, {})
        continue
    if cur in ACTIVE and line.startswith('==> ') and line.endswith(' <=='):
        fn = line[4:-4]; files[cur][fn] = []
        continue
    if cur in ACTIVE and fn:
        files[cur][fn].append(line)
for d, fs in files.items():
    if d not in ACTIVE or not fs:
        continue
    for fn, content in fs.items():
        while content and content[-1] == '':
            content.pop()
        data = open(f'{ROOT}/{d}/{fn}', 'rb').read().decode()
        want = data.split('\n')
        if want and want[-1] == '':
            want = want[:-1]
        if content != want:
            print(f'FAIL {d}/{fn}: content mismatch'); bad += 1
    snapset = set(fs)
    for p in glob.glob(f'{ROOT}/{d}/r*.done'):
        b = os.path.basename(p)
        if b not in snapset:
            mt = os.path.getmtime(p)
            import datetime
            if datetime.datetime.utcfromtimestamp(mt).strftime('%Y-%m-%d %H:%M:%S') <= GATHER_END:
                print(f'FAIL {d}/{b}: live file predates gather end but missing from snapshot'); bad += 1
            else:
                print(f'drift-ok {d}/{b} (newer than gather window)')
    print(f'OK {d}: {len(fs)} snapshot files content-verified')
print(f'active sections verified: {len(files)}  snapshot-files checked: {checked}  bad={bad}')
sys.exit(1 if bad else 0)
