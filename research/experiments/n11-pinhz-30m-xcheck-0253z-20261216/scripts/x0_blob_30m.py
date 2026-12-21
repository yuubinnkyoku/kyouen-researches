#!/usr/bin/env python3
"""X0 for the 30M-side xcheck kit (0253z session, 2026-12-16).

Byte-exactness of the published 30M-side kit output against the
append-only measurement bank, via git blob SHAs.

evidence/main-output-listing.txt is the GitHub directory listing of
research/experiments/n11-pinhorizon-30m-side-0132z-20261216/output on
main, fetched fresh from the GitHub API this session (107 entries,
"<blob-sha> <size> <name>" per line, all shas 40 hex chars). This
script recomputes each bank file's git blob SHA locally
(sha1 of "blob <size>\\0<content>") and requires all 105 bank-backed
entries to match. The remaining 2 entries (x5-run1.log,
x5-run2.log) are kit-only session artifacts of the 0132z session's
own X5-lite runs, not bank files; they are byte-preserved in
evidence/30mkit/ and covered by the published kit's MANIFEST, and
are disclosed here as expected non-bank entries.

Erratum recorded this session: an earlier hand-assembled copy of
this listing (not shipped) carried one 41-character sha for
r57244.third.done (an extra '3' inserted at byte 30), which produced
a false BAD against a byte-identical bank file. The shipped listing
is the unmodified API response; lesson: never transcribe listing
shas by hand, always re-fetch.

Prints X0BLOB30M_OK files=105 BAD=0 on success.
"""
import hashlib
import os
import sys

MOUNT = '/home/user/knowledge/kyouen-research'
BANK = MOUNT + '/_n11-pinhorizon-30m-side-0132z-20261216-bank'
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
LISTING = os.path.join(KIT, 'evidence', 'main-output-listing.txt')

NON_BANK = {'x5-run1.log', 'x5-run2.log'}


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
    ok = bad == 0 and n == 105 and nonbank == NON_BANK
    print('X0BLOB30M_%s files=%d BAD=%d nonbank=%d' %
          ('OK' if ok else 'BAD', n, bad, len(nonbank)))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
