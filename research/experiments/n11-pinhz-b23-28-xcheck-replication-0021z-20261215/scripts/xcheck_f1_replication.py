#!/usr/bin/env python3
"""F1-REPLICATION: independent third-party verification of the 0001z
finding F1 (double measurement of r19133 / r52025 by the 1530z batch
kit and the b16 batch kit), from repo data only (no mount).

F1 was first reported by the 0001z parallel session
(research/experiments/n11-pinhz-b23-28-xcheck-0001z-20261215/,
X3LITE finding F1). This script re-derives it independently:

  1. TRANSPORT: every evidence file under evidence/f1/{b16,z1530}/ is
     verified against the pinned GitHub directory listings
     (evidence/f1/listing-b16-output.json,
     evidence/f1/listing-z1530-output.json) by recomputed git blob
     SHA-1 (the same oracle as the 2053z X0 layer).
  2. CROSS-KIT ROW AGREEMENT: for r19133 and r52025 the two kits'
     done / gate.fields4-8 / third.done files must be byte-identical,
     and the third.A / third.B lines must agree on fields 1-8,10-
     (wallS field 9 excluded, the published pair-identity convention).
  3. CLAIM-LOG AGREEMENT: both published claim logs
     (evidence/f1/claims/) must claim the same rows (r19133==r1029,
     r52025==r1065) with the same pinned partner ledgers that the
     measured raws reproduce.

If all checks pass, F1 is replicated: the two sessions measured the
same two rows independently, with node-exact agreement (no verdict
conflict), i.e. an accounting miss (double measurement), exactly as
0001z reported.

Usage: python3 xcheck_f1_replication.py <kit-root>
"""

import hashlib
import json
import sys
from pathlib import Path

ROWS = ["r19133", "r52025"]
RAW_SUFFIXES = ["done", "gate.fields4-8", "third.A.15000000",
                "third.B.15000000", "third.done"]
GATE_PINS = {
    "r19133": "82,0,15000000,2,546705",
    "r52025": "81,0,15000000,2,791879",
}
THIRD_PINS = {  # fields 3-8,10- verbatim from both claim logs
    "r19133": ("5,82,82,2,630003,342125,1153202980120428544,1081344,"
               "clean,quads=95670,ttOverwrites=0,memoPower=22"),
    "r52025": ("5,81,81,2,915860,486031,1152921505143718016,1081344,"
               "clean,quads=95670,ttOverwrites=0,memoPower=22"),
}
DONE_PINS = {
    "r19133": "2 546705 15000000",
    "r52025": "2 791879 15000000",
}
THIRD_DONE_PINS = {
    "r19133": "2 630003 15000000 pair-identical",
    "r52025": "2 915860 15000000 pair-identical",
}
CLAIM_PATTERNS = {
    "b16": ["r19133==r1029", "r52025==r1065",
            "82,0,15000000,2,546705", "81,0,15000000,2,791879"],
    # the 1530z claim pins third ledgers in prose form
    # (result=2 nodes=... secondary=... ttOverwrites=0 @cap 15M)
    "z1530": ["r19133 == r1029", "r52025 == r1065",
              "82,0,15000000,2,546705", "81,0,15000000,2,791879",
              "nodes=630003 secondary=342125",
              "nodes=915860 secondary=486031"],
}

checks = 0
bad = 0
failures = []


def ok(cond, label):
    global checks, bad
    checks += 1
    if not cond:
        bad += 1
        failures.append(label)
    print(("PASS " if cond else "BAD  ") + label)


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()


def third_fields(line: str):
    """Split a third CSV line; return fields 1-8,10- (wallS field 9,
    0-indexed 8, excluded) joined, per the pair-identity convention."""
    parts = line.strip().split(",")
    keep = parts[0:8] + parts[9:]
    return ",".join(keep)


def third_claim_pin(line: str):
    """Fields 3-8,10- of a third CSV line (the claim-log pin format,
    wallS excluded), 1-indexed field 3 = index 2."""
    parts = line.strip().split(",")
    return ",".join(parts[2:8] + parts[9:])


def main():
    root = Path(sys.argv[1])
    ev = root / "evidence" / "f1"

    listings = {}
    for kit, fn in [("b16", "listing-b16-output.json"),
                    ("z1530", "listing-z1530-output.json")]:
        entries = json.loads((ev / fn).read_text())
        listings[kit] = {e["n"]: e for e in entries if e.get("t") == "file"}
        ok(len(listings[kit]) in (79, 42),
           f"listing {kit} files={len(listings[kit])}")

    # 1. transport: blob SHA oracle
    for kit in ("b16", "z1530"):
        for row in ROWS:
            for suf in RAW_SUFFIXES:
                name = f"{row}.{suf}"
                p = ev / kit / name
                ok(p.is_file(), f"exists {kit}/{name}")
                if not p.is_file():
                    continue
                data = p.read_bytes()
                sha = git_blob_sha(data)
                ent = listings[kit].get(name)
                ok(ent is not None, f"listed {kit}/{name}")
                if ent is not None:
                    ok(sha == ent["sha"],
                       f"blobsha {kit}/{name} {sha[:12]}")
                ok(ent is not None and data == b"" or len(data) > 0,
                   f"nonempty {kit}/{name}")

    # 2. cross-kit agreement
    for row in ROWS:
        for suf in ("done", "gate.fields4-8", "third.done"):
            a = (ev / "b16" / f"{row}.{suf}").read_text()
            b = (ev / "z1530" / f"{row}.{suf}").read_text()
            ok(a == b, f"crosskit byte-identical {row}.{suf}")
        for suf in ("done", "gate.fields4-8", "third.done"):
            a = (ev / "b16" / f"{row}.{suf}").read_text().strip()
            pin = {"done": DONE_PINS, "gate.fields4-8": GATE_PINS,
                   "third.done": THIRD_DONE_PINS}[suf][row]
            ok(a == pin, f"pin {row}.{suf} == {pin}")
        # third A/B: within-kit pair identity and cross-kit node-exact
        for side in ("A", "B"):
            la = (ev / "b16" / f"{row}.third.{side}.15000000"
                  ).read_text().strip()
            lz = (ev / "z1530" / f"{row}.third.{side}.15000000"
                  ).read_text().strip()
            ok(third_fields(la) == third_fields(lz),
               f"crosskit node-exact third.{side} {row} (wallS excl)")
            ok(la.split(",")[8] != lz.split(",")[8],
               f"wallS differs {row} third.{side} (independent runs)")
            ok(third_claim_pin(la) == THIRD_PINS[row],
               f"claimpin third.{side} {row} b16 raw == claim pin")
            ok(third_claim_pin(lz) == THIRD_PINS[row],
               f"claimpin third.{side} {row} z1530 raw == claim pin")
        # third.done pair-identical marker
        td = (ev / "b16" / f"{row}.third.done").read_text().strip()
        ok(td.endswith("pair-identical"), f"pair-identical {row}")

    # 3. claim logs
    for kit, fn in [("b16", "b16-claim-1915z.md"),
                    ("z1530", "z1530-claim-1530z.md")]:
        text = (ev / "claims" / fn).read_text()
        for pat in CLAIM_PATTERNS[kit]:
            ok(pat in text, f"claim {kit} contains {pat!r}")
        if kit == "b16":
            # b16 claim pins third ledgers verbatim (fields 3-8,10-)
            for row in ROWS:
                ok(THIRD_PINS[row] in text,
                   f"claim b16 pins third ledger {row}")
        ok("claim-before-measure" in text.lower() or
           "BEFORE the" in text,
           f"claim {kit} states claim-before-measure")

    print()
    if bad == 0:
        print(f"F1REP_OK checks={checks} BAD=0")
        print("F1 REPLICATED: r19133 and r52025 were measured twice "
              "(1530z batch and b16 batch), node-exact agreement, "
              "no verdict conflict: double-measurement accounting "
              "miss confirmed from repo data.")
        return 0
    print(f"F1REP_BAD checks={checks} BAD={bad}")
    for f in failures:
        print("  FAIL " + f)
    return 1


if __name__ == "__main__":
    sys.exit(main())
