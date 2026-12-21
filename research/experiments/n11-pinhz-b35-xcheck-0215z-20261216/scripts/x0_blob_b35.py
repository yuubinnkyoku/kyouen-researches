#!/usr/bin/env python3
"""X0 for the b35 xcheck kit (0215z session, 2026-12-16).

Byte-exactness of the published batch-35 kit output files
(research/experiments/n11-pinhorizon35-side-0145z-20261216/output/,
commits f75a6d4e) against the append-only measurement bank on the
knowledge mount (_n11-pinhorizon35-side-0145z-20261216-bank).

Method: the repo-side git blob SHA of every one of the 40 kit output
files was collected this session via the GitHub API (get_file_contents
returns the blob SHA; 0-byte files return an API schema error, which is
the established empty-file signature -- b32/b33 precedent). The pinned
list ships in evidence/kit35-output-blobs.txt. This script recomputes
each bank file's git blob SHA locally
(sha1("blob <size>\\0" + content)) and compares. For EMPTY entries it
checks the bank file exists and is 0 bytes (git empty blob
e69de29bb2d1d6434b8b29ae775ad8c2e48c5391).

Prints X0BLOB35_OK files=<n> BAD=0 on success.
"""
import hashlib
import os
import sys

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
BANK = ('/home/user/knowledge/kyouen-research/'
        '_n11-pinhorizon35-side-0145z-20261216-bank')
EMPTY_BLOB = 'e69de29bb2d1d6434b8b29ae775ad8c2e48c5391'


def git_blob_sha(path):
    data = open(path, 'rb').read()
    h = hashlib.sha1()
    h.update(b'blob %d\x00' % len(data))
    h.update(data)
    return h.hexdigest(), len(data)


def main():
    bad = 0
    n = 0
    for line in open(os.path.join(KIT, 'evidence/kit35-output-blobs.txt')):
        line = line.strip()
        if not line:
            continue
        n += 1
        fname, pin = line.rsplit(' ', 1)
        p = os.path.join(BANK, fname)
        if not os.path.exists(p):
            print('BAD %s missing in bank' % fname)
            bad += 1
            continue
        sha, size = git_blob_sha(p)
        if pin == 'EMPTY':
            if size != 0:
                print('BAD %s expected empty, %d bytes' % (fname, size))
                bad += 1
            elif sha != EMPTY_BLOB:
                print('BAD %s empty but blob %s' % (fname, sha))
                bad += 1
        elif sha != pin:
            print('BAD %s blob %s != pinned %s' % (fname, sha, pin))
            bad += 1
    print('X0BLOB35_%s files=%d BAD=%d' % ('OK' if bad == 0 else 'BAD', n, bad))
    sys.exit(0 if bad == 0 else 1)


if __name__ == '__main__':
    main()
