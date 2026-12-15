#!/usr/bin/env python3
"""verify_transport_2328.py <kits-root> <listings-dir> -- X0 transport
verification for the fetched pin-horizon batch 23-28 kits.

For each of the six kits, re-computes the git blob SHA-1 of every
fetched file and compares it with the GitHub directory-listing blob
SHA recorded in the listing JSON (evidence/listing-bNN.json, captured
from the GitHub API by the 0021z session at HEAD 5e25107b2f), and
verifies every MANIFEST-sha256 pin against the file bytes. Empty
(.err) files are created locally when the listing size is 0 and their
blob SHA must equal the empty-blob constant. Prints
TRANSPORT2328_OK files=<n> bad=<n> man=<n> manbad=<n> on success.
"""
import sys
import os
import json
import hashlib

EMPTY_BLOB = "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391"

KITS = {
    23: ("n11-pinhorizon23-side-2050z-20261214", "listing-b23.json"),
    24: ("n11-pinhorizon24-side-2010z-20261214", "listing-b24.json"),
    25: ("n11-pinhorizon25-side-2050z-20261214", "listing-b25.json"),
    26: ("n11-pinhorizon26-side-2010z-20261214", "listing-b26.json"),
    27: ("n11-pinhorizon27-side-2115z-20261214", "listing-b27.json"),
    28: ("n11-pinhorizon28-side-2139z-20261214", "listing-b28.json"),
}


def main():
    if len(sys.argv) != 3:
        print("usage: verify_transport_2328.py <kits-root> <listings-dir>")
        return 2
    kits_root, listings_dir = sys.argv[1], sys.argv[2]
    total_files = total_bad = total_man = total_manbad = 0
    for b, (kdir_name, lname) in sorted(KITS.items()):
        kdir = os.path.join(kits_root, kdir_name)
        listing = json.load(open(os.path.join(listings_dir, lname)))
        expect = {}
        for sub in ["root", "/input", "/output", "/scripts"]:
            for e in listing[sub]:
                if e["t"] != "file":
                    continue
                rel = e["n"] if sub == "root" else sub[1:] + "/" + e["n"]
                expect[rel] = (e["sha"], e["s"])
        bad = []
        for rel, (sha, size) in sorted(expect.items()):
            p = os.path.join(kdir, rel)
            if not os.path.exists(p):
                bad.append(rel + " MISSING")
                continue
            data = open(p, "rb").read()
            blob = hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()
            if blob != sha or len(data) != size:
                bad.append(rel + " BLOB-MISMATCH")
            if size == 0 and blob != EMPTY_BLOB:
                bad.append(rel + " EMPTY-BLOB-CONST")
        man = {}
        for line in open(os.path.join(kdir, "MANIFEST-sha256")):
            h, pth = line.split()
            man[pth] = h
        bad2 = []
        for pth, h in man.items():
            p = os.path.join(kdir, pth)
            if not os.path.exists(p):
                bad2.append(pth + " MISSING")
                continue
            d = hashlib.sha256(open(p, "rb").read()).hexdigest()
            if d != h:
                bad2.append(pth + " SHA-MISMATCH")
        extra = []
        for root, dirs, files in os.walk(kdir):
            for f in files:
                r = os.path.relpath(os.path.join(root, f), kdir)
                if r not in man and r != "MANIFEST-sha256":
                    extra.append(r)
        print("kit b%d: files=%d blobBad=%d manEntries=%d manBad=%d extra=%d"
              % (b, len(expect), len(bad), len(man), len(bad2), len(extra)))
        for x in bad + bad2 + extra:
            print("  BAD " + x)
        total_files += len(expect)
        total_bad += len(bad) + len(bad2) + len(extra)
        total_man += len(man)
        total_manbad += len(bad2)
    print("TRANSPORT2328_OK files=%d bad=%d man=%d manbad=%d"
          % (total_files, total_bad, total_man, total_manbad))
    return 0 if total_bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
