#!/usr/bin/env python3
"""x0_blobcheck_b3132.py -- X0 transport check for the b31/b32 pin-horizon kits.

Independent third-party check (zero kit-code import). For every file in the
pinned GitHub directory listings (listings.tsv, fetched this session from
main HEAD), verify that the kit's published bytes match the primary source:
- output/ raws: the append-only bank originals on the knowledge mount
  (_n11-pinhorizon31-side-2245z-20261214-bank / _n11-pinhorizon32-side-2345z-20261216-bank),
  compared by git blob SHA-1 (computed locally with sha1 of "blob <size>\0<content>").
- all other files (input/, scripts/, README, MANIFEST): fetched from main this
  session and staged under staged/<kit>/<sub>/<name>; compared by git blob SHA-1
  against the listing, and sha256 against the kit MANIFEST-sha256 pins.

Empty .err files: listing must show the git empty-blob SHA-1 constant
e69de29bb2d1d6434b8b29ae775ad8c2e48c5391 and size 0; local empty file is then
byte-exact by definition (0001z precedent).

Usage: python3 x0_blobcheck_b3132.py <workdir>
"""
import hashlib
import os
import sys

WORK = sys.argv[1] if len(sys.argv) > 1 else '/home/user/work/pinhz-b3132-xcheck'
MOUNT = '/home/user/knowledge/kyouen-research'
BANK = {
    'b31': os.path.join(MOUNT, '_n11-pinhorizon31-side-2245z-20261214-bank'),
    'b32': os.path.join(MOUNT, '_n11-pinhorizon32-side-2345z-20261216-bank'),
}
EMPTY_BLOB = 'e69de29bb2d1d6434b8b29ae775ad8c2e48c5391'


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b'blob %d\x00' % len(data) + data).hexdigest()


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main():
    checks = 0
    bad = 0
    report = []

    def ok(cond, label):
        nonlocal checks, bad
        checks += 1
        if not cond:
            bad += 1
            report.append('BAD ' + label)

    # load listings
    entries = []
    with open(os.path.join(WORK, 'listings.tsv')) as f:
        header = f.readline()
        assert header.startswith('kit\tsub\tname\tsha\tsize')
        for line in f:
            kit, sub, name, sha, size = line.rstrip('\n').split('\t')
            entries.append((kit, sub, name, sha, int(size)))
    ok(len(entries) == 201, 'listing count == 201 (got %d)' % len(entries))

    # load MANIFEST-sha256 pins per kit
    man = {}
    for kit in ('b31', 'b32'):
        pins = {}
        with open(os.path.join(WORK, 'staged', kit, 'MANIFEST-sha256')) as f:
            for line in f:
                line = line.rstrip('\n')
                if not line or line.startswith('#'):
                    continue
                h, p = line.split(None, 1)
                pins[p] = h
        man[kit] = pins
    # MANIFEST excludes itself (self-exclusion convention, b2-xcheck precedent)
    ok(len(man['b31']) == 99, 'b31 MANIFEST entries == 99 excl self (got %d)' % len(man['b31']))
    ok(len(man['b32']) == 100, 'b32 MANIFEST entries == 100 excl self (got %d)' % len(man['b32']))

    n_out = n_staged = n_empty = 0
    for kit, sub, name, lsha, lsize in entries:
        rel = (sub + '/' + name) if sub != '.' else name
        # 1) listing-internal consistency for empty files
        if lsize == 0:
            ok(lsha == EMPTY_BLOB, '%s/%s empty file has empty-blob SHA in listing' % (kit, rel))
            n_empty += 1
        # 2) primary-source comparison
        if sub == 'output':
            bank_path = os.path.join(BANK[kit], name)
            ok(os.path.exists(bank_path), 'bank file exists %s/%s' % (kit, name))
            with open(bank_path, 'rb') as f:
                data = f.read()
            ok(len(data) == lsize, '%s/%s bank size == listing size (%d vs %d)' % (kit, name, len(data), lsize))
            ok(git_blob_sha(data) == lsha, '%s/%s bank git blob SHA == listing' % (kit, name))
            # 3) MANIFEST pin
            pin = man[kit].get('output/' + name)
            ok(pin is not None, '%s/%s in MANIFEST' % (kit, name))
            if pin:
                ok(sha256(data) == pin, '%s/%s bank sha256 == MANIFEST pin' % (kit, name))
            n_out += 1
        else:
            staged = os.path.join(WORK, 'staged', kit, rel)
            ok(os.path.exists(staged), 'staged file exists %s/%s' % (kit, rel))
            with open(staged, 'rb') as f:
                data = f.read()
            ok(len(data) == lsize, '%s/%s staged size == listing size (%d vs %d)' % (kit, rel, len(data), lsize))
            ok(git_blob_sha(data) == lsha, '%s/%s staged git blob SHA == listing' % (kit, rel))
            pin = man[kit].get(rel)
            if rel == 'MANIFEST-sha256':
                # self-excluded from its own pins; the listing blob-SHA check covers it
                ok(True, '%s MANIFEST-sha256 self-exclusion acknowledged' % kit)
            else:
                ok(pin is not None, '%s/%s in MANIFEST' % (kit, rel))
                if pin:
                    ok(sha256(data) == pin, '%s/%s staged sha256 == MANIFEST pin' % (kit, rel))
            n_staged += 1

    ok(n_out == 158, 'output files checked == 158 (got %d)' % n_out)
    ok(n_staged == 43, 'staged files checked == 43 (got %d)' % n_staged)
    ok(n_empty == 48, 'empty .err files == 48 (got %d)' % n_empty)

    print('X0BLOB3132_OK files=%d BAD=%d empty=%d' % (len(entries), bad, n_empty)
          if bad == 0 else 'X0BLOB3132_BAD files=%d BAD=%d' % (len(entries), bad))
    for r in report:
        print(r)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
