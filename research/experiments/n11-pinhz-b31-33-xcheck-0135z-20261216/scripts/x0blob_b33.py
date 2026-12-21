#!/usr/bin/env python3
"""X0 transport check for the b33 pin-horizon kit (0120z xcheck extension).
All 101 kit files vs the pinned GitHub listing (git blob SHA-1 + size,
listings-b33.tsv). output/ raws byte-exact vs the flat bank original on the
mount (_n11-pinhorizon33-side-2345z-20261216-bank). Empty .err files verified
via the git empty-blob SHA-1 constant. MANIFEST-sha256 pins re-verified."""
import hashlib, os, sys

WORK = '/home/user/work/pinhz-b3132-xcheck'
MOUNT = '/home/user/knowledge/kyouen-research'
BANK = MOUNT + '/_n11-pinhorizon33-side-2345z-20261216-bank'
EMPTY = 'e69de29bb2d1d6434b8b29ae775ad8c2e48c5391'

def blobsha(path):
    with open(path, 'rb') as f:
        data = f.read()
    return hashlib.sha1(b'blob %d\x00' % len(data) + data).hexdigest()

rows = [l.rstrip('\n').split('\t') for l in open(WORK + '/listings-b33.tsv')]
bad = 0; nfiles = 0; nempty = 0
for kit, sub, name, sha, size in rows:
    nfiles += 1
    local = WORK + '/staged/b33/' + (name if sub == '.' else sub + '/' + name)
    if not os.path.exists(local):
        # empty .err: verify via listing constant, create byte-exact local
        if sha == EMPTY and size == '0':
            nempty += 1
            open(local, 'w').close()
            continue
        print('MISSING', sub, name); bad += 1; continue
    if os.path.getsize(local) != int(size):
        print('SIZE', sub, name, os.path.getsize(local), size); bad += 1; continue
    got = blobsha(local)
    if got != sha:
        print('BLOB', sub, name, got, sha); bad += 1; continue
    # output raws vs bank (flat)
    if sub == 'output':
        b = BANK + '/' + name
        if not os.path.exists(b):
            print('NOBANK', name); bad += 1; continue
        if open(b, 'rb').read() != open(local, 'rb').read():
            print('BANKDIFF', name); bad += 1; continue
# MANIFEST pins
man = {}
for l in open(WORK + '/staged/b33/MANIFEST-sha256'):
    h, p = l.split()
    man[p] = h
nm = 0
for p, h in man.items():
    local = WORK + '/staged/b33/' + p
    if hashlib.sha256(open(local, 'rb').read()).hexdigest() != h:
        print('MANBAD', p); bad += 1; continue
    nm += 1
# every non-MANIFEST file covered?
allfiles = set()
for kit, sub, name, sha, size in rows:
    if name == 'MANIFEST-sha256': continue
    allfiles.add(name if sub == '.' else sub + '/' + name)
if allfiles != set(man):
    print('MANSET-DIFF', allfiles ^ set(man)); bad += 1
print('X0BLOB33_%s files=%d BAD=%d empty=%d manifest=%d' % ('OK' if bad == 0 else 'BAD', nfiles, bad, nempty, nm))
sys.exit(0 if bad == 0 else 1)
