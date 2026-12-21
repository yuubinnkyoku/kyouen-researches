#!/usr/bin/env python3
"""audit_manifest_repo.py -- byte-exact MANIFEST-sha256 vs working-tree audit.

Walks every research/experiments/<kit>/ directory that contains a
MANIFEST-sha256 (or MANIFEST-sha256.txt), parses its "<sha256>  <relpath>"
pins, and verifies each pinned file byte-exactly (sha256 of file bytes).

Classification per entry:
  OK        present, hash matches pin
  MISSING   absent from the kit dir
  MISMATCH  present, hash differs from pin

Usage:
  python3 audit_manifest_repo.py [repo_root] [--kit SUBSTR] [--allow-missing FILE]

--allow-missing may be repeated; a MISSING entry whose kit-relative path
is allow-listed is reported as MISSING-ALLOWED and does not fail the run.
Exit status: 0 iff zero MISMATCH and zero non-allowed MISSING.
"""
import argparse
import hashlib
import os
import re
import sys

MANIFEST_NAMES = ("MANIFEST-sha256", "MANIFEST-sha256.txt")
LINE_RE = re.compile(r"^([0-9a-f]{64})\s+(?:\./)?(.+?)\s*$")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def audit_kit(kit_dir, allow_missing):
    manifest_path = None
    for name in MANIFEST_NAMES:
        p = os.path.join(kit_dir, name)
        if os.path.isfile(p):
            manifest_path = p
            break
    if manifest_path is None:
        return None
    ok = missing = mismatch = 0
    details = []
    with open(manifest_path, "r", encoding="utf-8", errors="replace") as f:
        for raw in f:
            m = LINE_RE.match(raw.strip())
            if not m:
                continue
            pin, rel = m.group(1), m.group(2)
            target = os.path.normpath(os.path.join(kit_dir, rel))
            if not os.path.isfile(target):
                missing += 1
                kind = "MISSING-ALLOWED" if rel in allow_missing else "MISSING"
                details.append((kind, rel, pin[:12]))
            elif sha256_file(target) == pin:
                ok += 1
            else:
                mismatch += 1
                details.append(("MISMATCH", rel, pin[:12]))
    return ok, missing, mismatch, details


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo_root", nargs="?", default=".")
    ap.add_argument("--kit", action="append", default=[],
                    help="substring filter on kit dir names")
    ap.add_argument("--allow-missing", action="append", default=[],
                    help="kit-relative path allowed to be MISSING")
    args = ap.parse_args()
    allow = set(args.allow_missing)
    exp_root = os.path.join(args.repo_root, "research", "experiments")
    if not os.path.isdir(exp_root):
        print("no research/experiments under %r" % args.repo_root)
        return 2
    tot_ok = tot_missing = tot_mismatch = 0
    kits_bad = 0
    for name in sorted(os.listdir(exp_root)):
        kit_dir = os.path.join(exp_root, name)
        if not os.path.isdir(kit_dir):
            continue
        if args.kit and not any(s in name for s in args.kit):
            continue
        res = audit_kit(kit_dir, allow)
        if res is None:
            continue
        ok, missing, mismatch, details = res
        tot_ok += ok
        tot_missing += missing
        tot_mismatch += mismatch
        hard_missing = any(d[0] == "MISSING" for d in details)
        flag = "ANOMALY" if (mismatch or hard_missing) else "OK"
        if flag == "ANOMALY":
            kits_bad += 1
        print("%s %s ok=%d missing=%d mismatch=%d" % (flag, name, ok, missing, mismatch))
        for kind, rel, pin in details:
            print("  %s %s (pin %s...)" % (kind, rel, pin))
    print("TOTAL kits_bad=%d ok=%d missing=%d mismatch=%d" % (kits_bad, tot_ok, tot_missing, tot_mismatch))
    return 1 if (kits_bad or tot_mismatch) else 0


if __name__ == "__main__":
    sys.exit(main())
