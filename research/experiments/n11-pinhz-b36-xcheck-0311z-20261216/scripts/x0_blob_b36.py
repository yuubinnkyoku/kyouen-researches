#!/usr/bin/env python3
"""X0 for the b36 cross-cap xcheck kit (0311z session, 2026-12-16).

Byte-exactness of the published b36 cross-cap kit output against the
append-only measurement bank, via git blob SHAs.

evidence/main-output-listing.txt is the GitHub directory listing of
research/experiments/n11-pinhorizon36-crosscap-0250z-20261216/output
on main, fetched fresh from the GitHub API this session (40 entries,
"<blob-sha> <size> <name>" per line, all shas 40 hex chars; listing
saved verbatim from the API response, never transcribed by hand -
see the 30M xcheck erratum). This script recomputes each bank file's
git blob SHA locally (sha1 of "blob <size>\\0<content>") and requires
all 40 entries to match. The published b36 kit output contains no
kit-only non-bank artifacts, so nonbank must be 0.

Prints X0BLOB36_OK files=40 BAD=0 nonbank=0 on success.
"""
import hashlib
import os
import sys

MOUNT = '/home/user/knowledge/kyouen-research'
BANK = MOUNT + '/_n11-pinhorizon36-crosscap-0250z-20261216-bank'
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
LISTING = os.path.join(KIT, 'evidence', 'main-output-listing.txt')

NON_BANK = set()


def blob_sha(path):
    data = open(path, 'rb').read()
    h = hashlib.sha1()
    h.update(('blob %d' % len(data)).encode('ascii'))
    h.update(b'\x00')
    h.update(data)
    return h.hexdigest(), len(data)


def main():
    bad = 0
    n = 0
    nonbank = set()
    for line in open(LISTING):
        parts = line.split()
        if len(parts) != 3:
            continue
        sha, size, name = parts
        if len(sha) != 40 or len(size) == 0 or not size.isdigit():
            print('BAD listing line malformed: %r' % line)
            bad += 1
            continue
        p = os.path.join(BANK, name)
        if not os.path.exists(p):
            if name in NON_BANK:
                nonbank.add(name)
                continue
            print('BAD missing bank file %s' % name)
            bad += 1
            continue
        bsha, bsize = blob_sha(p)
        n += 1
        if bsha != sha or bsize != int(size):
            print('BAD %s bank=%s/%d main=%s/%s' %
                  (name, bsha, bsize, sha, size))
            bad += 1
    ok = bad == 0 and n == 40 and nonbank == NON_BANK
    print('X0BLOB36_%s files=%d BAD=%d nonbank=%d' %
          ('OK' if ok else 'BAD', n, bad, len(nonbank)))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
