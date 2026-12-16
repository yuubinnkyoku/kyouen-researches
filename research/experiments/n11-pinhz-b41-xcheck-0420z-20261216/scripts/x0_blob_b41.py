#!/usr/bin/env python3
"""X0 for the b41 third-party xcheck (0329z-cont session, 2026-12-16).

Compares the bank copy of the published b41 kit output
(_n11-pinhorizon41-indefesc-0350z-20261216-bank, on the knowledge
mount) against the main-repository listing pinned in
evidence/main-output-listing-b41.txt, by git blob SHA and size,
file by file. No kit code, no table input. Verdicts are NOT
consumed; the 11x11 empty board remains UNKNOWN.
"""
import hashlib, os, sys

X = os.path.dirname(os.path.abspath(__file__))
EV = X + '/../evidence'
MOUNT = '/home/user/knowledge/kyouen-research'
BANK = '_n11-pinhorizon41-indefesc-0350z-20261216-bank'

expected = {}
for line in open(f'{EV}/main-output-listing-b41.txt'):
    if line.startswith('#') or not line.strip():
        continue
    name, sha, size = line.split()
    expected[name] = (sha, int(size))

got = {}
bankdir = f'{MOUNT}/{BANK}'
for name in os.listdir(bankdir):
    data = open(f'{bankdir}/{name}', 'rb').read()
    sha = hashlib.sha1(b'blob %d\x00' % len(data) + data).hexdigest()
    got[name] = (sha, len(data))

ok = bad = 0
if set(expected) != set(got):
    print(f'BAD file-set mismatch only-main={sorted(set(expected)-set(got))} '
          f'only-bank={sorted(set(got)-set(expected))}')
    bad += 1
else:
    for name in sorted(expected):
        if expected[name] == got[name]:
            ok += 1
        else:
            bad += 1
            print(f'BAD {name}: main={expected[name]} bank={got[name]}')

print()
if bad:
    print(f'X0BLOB41_BAD files={ok} BAD={bad}')
    sys.exit(1)
print(f'X0BLOB41_OK files={ok} BAD=0')
sys.exit(0)
