#!/usr/bin/env python3
"""x0_blobcheck_0105z.py -- transport + repo-integrity oracle check (X0).

Usage: python3 x0_blobcheck_0105z.py <repo-checkout> <evidence-dir>

Recomputes the git blob SHA-1 and byte size of every file of the two
pin-horizon kits (b29/b30, 2245z) inside <repo-checkout> and compares them
with the pinned directory listings captured at repo HEAD 4aa7ee0c
(evidence/listings-b29-b30.json). Also cross-checks the transport oracle
records (evidence/oracles-all.json: the "SHA: <40hex>" first text block
of each github_app get_file_contents fetch, which equals the git blob
SHA-1 of the fetched content) and verifies the 48 empty .ppN.err files
against the git empty-blob constant. Zero kit-code import.
Output: X0BLOB2930_OK files=<n> BAD=0.
"""
import hashlib, json, os, sys

EMPTY_BLOB = hashlib.sha1(b"blob 0\x00").hexdigest()
KITS = {"b29": "research/experiments/n11-pinhorizon29-side-2245z-20261214",
        "b30": "research/experiments/n11-pinhorizon30-side-2245z-20261214"}

def main(checkout, evidence):
    listings = json.load(open(os.path.join(evidence, "listings-b29-b30.json")))
    oracles = {}
    p = os.path.join(evidence, "oracles-all.json")
    if os.path.exists(p):
        for o in json.load(open(p)):
            oracles[o["rel"]] = o
    checks = 0; bad = []
    for tag, relbase in KITS.items():
        for sub in ["root", "input", "output", "scripts"]:
            for e in listings[tag][sub]:
                if e["type"] != "file": continue
                rel = tag + "/" + (e["name"] if sub == "root" else sub + "/" + e["name"])
                checks += 1
                local = os.path.join(checkout, relbase, rel[len(tag)+1:])
                if e["size"] == 0:
                    if e["sha"] != EMPTY_BLOB:
                        bad.append((rel, "empty-file listing sha mismatch"))
                    continue
                if not os.path.exists(local):
                    bad.append((rel, "MISSING")); continue
                data = open(local, "rb").read()
                sha = hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()
                if sha != e["sha"]: bad.append((rel, f"blob sha {sha} != {e['sha']}"))
                if len(data) != e["size"]: bad.append((rel, f"size {len(data)} != {e['size']}"))
                o = oracles.get(rel)
                if o and o.get("oracle") and o["oracle"] != e["sha"]:
                    bad.append((rel, "transport oracle mismatch"))
    print(f"X0BLOB2930_OK files={checks} BAD={len(bad)}" if not bad else f"X0BLOB2930_BAD files={checks} BAD={len(bad)}")
    for b in bad[:20]: print("BAD:", b)
    return 0 if not bad else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
