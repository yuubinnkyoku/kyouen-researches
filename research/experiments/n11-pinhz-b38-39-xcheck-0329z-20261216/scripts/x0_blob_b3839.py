#!/usr/bin/env python3
"""X0 for the b38/b39 third-party xcheck (0329z session, 2026-12-16).

Compares the bank copies of the published kit outputs
(_n11-pinhorizon38-crosscap-0322z-20261216-bank,
 _n11-pinhorizon39-crosscap-0333z-20261216-bank, on the knowledge
mount) against the main-repository listings pinned in
evidence/main-output-listing-b38.txt / -b39.txt, by git blob SHA
(sha1('blob <size>\\0' + content)) and size, file by file.

No kit code, no table input. Verdicts are NOT consumed; the 11x11
empty board remains UNKNOWN.
"""
import hashlib, os, sys

X = os.path.dirname(os.path.abspath(__file__))
EV = X + '/../evidence'
MOUNT = '/home/user/knowledge/kyouen-research'

KITS = {
    'b38': ('_n11-pinhorizon38-crosscap-0322z-20261216-bank', 'main-output-listing-b38.txt'),
    'b39': ('_n11-pinhorizon39-crosscap-0333z-20261216-bank', 'main-output-listing-b39.txt'),
}

def blob_sha(path):
    data = open(path, 'rb').read()
    return hashlib.sha1(b'blob %d\x00' % len(data) + data).hexdigest(), len(data)

ok = bad = 0
for tag, (bank, listing) in KITS.items():
    expected = {}
    for line in open(f'{EV}/{listing}'):
        if line.startswith('#') or not line.strip():
            continue
        name, sha, size = line.split()
        expected[name] = (sha, int(size))
    got = {}
    bankdir = f'{MOUNT}/{bank}'
    for name in os.listdir(bankdir):
        sha, size = blob_sha(f'{bankdir}/{name}')
        got[name] = (sha, size)
    if set(expected) != set(got):
        print(f'BAD {tag}: file-set mismatch only-main={sorted(set(expected)-set(got))} only-bank={sorted(set(got)-set(expected))}')
        bad += 1
        continue
    for name in sorted(expected):
        if expected[name] == got[name]:
            ok += 1
        else:
            bad += 1
            print(f'BAD {tag} {name}: main={expected[name]} bank={got[name]}')

print()
if bad:
    print(f'X0BLOB3839_BAD files={ok} BAD={bad}')
    sys.exit(1)
print(f'X0BLOB3839_OK files={ok} BAD=0')
sys.exit(0)
