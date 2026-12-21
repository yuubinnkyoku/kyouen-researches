#!/usr/bin/env python3
"""Full integrity check: every snapshot section vs the live lane dir.

For each '### DIR <d>' section: (a) the section's file list must equal
the live r*.done listing exactly; (b) each file's snapshot content
lines must equal the live file bytes exactly (tail's blank separator
lines between files are excluded from content). Usage:
    python3 verify/snapshot-integrity.py [start_dir_index [end_dir_index]]
Exit nonzero on any mismatch.
"""
import glob, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = '/home/user/knowledge/kyouen-research'
SNAP = os.path.join(HERE, 'input/raw-done-snapshot.txt')

sections = []
cur, buf = None, []
for line in open(SNAP):
    line = line.rstrip('\n')
    if line.startswith('### DIR '):
        if cur is not None:
            sections.append((cur, buf))
        cur, buf = line[8:], []
    else:
        buf.append(line)
if cur is not None:
    sections.append((cur, buf))

a = int(sys.argv[1]) if len(sys.argv) > 1 else 0
b = int(sys.argv[2]) if len(sys.argv) > 2 else len(sections)
bad = 0
for i, (d, lines) in enumerate(sections):
    if not (a <= i < b):
        continue
    files, fn = [], None
    for l in lines:
        if l.startswith('==> ') and l.endswith(' <=='):
            fn = l[4:-4]
            files.append((fn, []))
        elif fn is not None:
            files[-1][1].append(l)
    for name, content in files:
        while content and content[-1] == '':
            content.pop()
    live = sorted(os.path.basename(p) for p in glob.glob(f'{ROOT}/{d}/r*.done'))
    if sorted(f for f, _ in files) != live:
        print(f'FAIL {d}: file list mismatch snap={len(files)} live={len(live)}')
        bad += 1
        continue
    dirbad = 0
    for fn, content in files:
        data = open(f'{ROOT}/{d}/{fn}', 'rb').read().decode()
        want = data.split('\n')
        if want and want[-1] == '':
            want = want[:-1]
        if content != want:
            print(f'FAIL {d}/{fn}: content mismatch')
            dirbad += 1
    bad += dirbad
    print(f'{"OK" if dirbad == 0 else "BAD"} {i} {d} ({len(files)} files)')
n = sum(1 for i in range(a, min(b, len(sections))))
print(f'dirs verified: {n}  bad={bad}')
sys.exit(1 if bad else 0)
