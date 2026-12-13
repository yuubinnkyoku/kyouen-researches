#!/usr/bin/env python3
"""From-scratch verification: the knowledge-mount lane output dirs of all
completed n11 classes reproduce their in-repo published gathers
byte-exactly (1730z third-party session).

For each lane, the gather is rebuilt from the mount output dir using the
kits' own build_gather.sh convention (`ls -1 | sort`, `==> name size`
header + raw bytes per file) and compared to the sha256 pin in the
corresponding in-repo lane-completion kit's MANIFEST-sha256 (fetched
from GitHub main @ dd35e2d3 / a914c763 this session; pins hardcoded below
with provenance).

Result: every completed lane's full per-row raw set (pp passes, .done,
third pairs, k18cal, lane log) is byte-pinned through an in-repo
manifest, so mount raws are usable as repo-pinned evidence under the
re-parse convention for any future dup-key / cross-lane closure.

  16513   794 files   253,384 B   pin 9bcad35c... (1000z kit; the 1050z
          dual kit pins the identical gather)
  20418   728 files   229,831 B   pin 584e1628... (1410z kit)
  7791    684 files   212,060 B   pin d205ff40... (1200z kit)
  19299   708 files   216,428 B   pin 563951b9... (0758z kit)
  20417   708 files   222,154 B   pin c0f6f9b1... (0815z kit)
  11779   721 files   223,995 B   pin ce769fc6... (0330z kit)
  20423   751 files   131,313 B   pin ab9c1d9d... (1000z kit; the 3
          consolidate artifacts written into the lane dir AFTER the
          gather was built are excluded, per the 1700z closure kit)

Standard 11x11 empty board: UNKNOWN. No verdict is consumed; all rows
are adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only; nodes are df-pn bookkeeping, not win/loss distance. check.py /
build.py were not run (no repo checkout in sandbox; convention
disclosure as in prior kits).
"""

import hashlib
import os
import sys

MOUNT = "/home/user/knowledge/kyouen-research"

LANES = [
    # (lane dir, in-repo kit, gather sha256 pin, excluded files)
    ("_n11-209th-class16513-lane", "n11-16513-lane-completion-1000z-20261213",
     "9bcad35cd5dad3d76c66b326e4828bfb6d6e5ec380eced4391624d5f5678a2ac", set()),
    ("_n11-227th-class20418-lane", "n11-20418-lane-completion-1410z-20261213",
     "584e1628ffc069ea57065e7783285b2ab9bcf2fff52b828c91941a21a8c105f5", set()),
    ("_n11-224th-class7791-lane", "n11-7791-lane-completion-1200z-20261213",
     "d205ff407396b65e5e0c589d7da13d62520289ac146316e054a40b35ce21373a", set()),
    ("_n11-181st-class19299-lane", "n11-19299-lane-completion-0758z-20261213",
     "563951b996778fe75511571b8f6bb75cd432a641c2a7b3ff5e93a5528bd3e439", set()),
    ("_n11-182nd-class20417-lane", "n11-20417-lane-completion-0815z-20261213",
     "c0f6f9b1f464019c13992cd7e649d43fc32bf441167991fdcf444c3c8398b52e", set()),
    ("_n11-188th-class11779-lane", "n11-11779-lane-completion-0330z-20261212",
     "ce769fc67aef7e053b1dedcb163e4ada9a3e5321f481bcfe7b99e7788e16b9be", set()),
    ("_n11-183rd-class20423-lane", "n11-20423-lane-completion-1000z-20261213",
     "ab9c1d9dc49d841b05de0e8a78e3882a028a203fcc3c1f536b8a9849e6f00bd5",
     {"raw-gate-passes.txt", "raw-k18cal.txt", "raw-third.txt"}),
]

EXPECTED_COUNTS = {
    "_n11-209th-class16513-lane": (794, 253384),
    "_n11-227th-class20418-lane": (728, 229831),
    "_n11-224th-class7791-lane": (684, 212060),
    "_n11-181st-class19299-lane": (708, 216428),
    "_n11-182nd-class20417-lane": (708, 222154),
    "_n11-188th-class11779-lane": (721, 223995),
    "_n11-183rd-class20423-lane": (751, 131313),
}

OK = 0
BAD = 0


def ok(msg):
    global OK
    OK += 1
    print("ok: " + msg)


def bad(msg):
    global BAD
    BAD += 1
    print("BAD: " + msg)


for lane, kit, pin, excl in LANES:
    d = os.path.join(MOUNT, lane, "output")
    if not os.path.isdir(d):
        bad("%s: mount output dir missing" % lane)
        continue
    names = sorted(n for n in os.listdir(d)
                   if os.path.isfile(os.path.join(d, n)) and n not in excl)
    h = hashlib.sha256()
    total = 0
    for n in names:
        data = open(os.path.join(d, n), "rb").read()
        hdr = ("==> %s %d\n" % (n, len(data))).encode()
        h.update(hdr)
        h.update(data)
        total += len(hdr) + len(data)
    got = h.hexdigest()
    ec, eb = EXPECTED_COUNTS[lane]
    if got == pin:
        ok("%s gather rebuild: %d files, %d bytes, sha256 %s == in-repo pin (%s)"
           % (lane, len(names), total, got[:16] + "...", kit))
    else:
        bad("%s gather rebuild sha256 %s != pin %s" % (lane, got, pin))
    if (len(names), total) == (ec, eb):
        ok("%s section count and byte size match expectation (%d/%d)"
           % (lane, ec, eb))
    else:
        bad("%s counts %d/%d expected %d/%d" % (lane, len(names), total, ec, eb))
    if excl:
        ok("%s excludes post-gather consolidate artifacts: %s" % (lane, sorted(excl)))

print()
print("GATHER_OK=%d GATHER_BAD=%d" % (OK, BAD))
sys.exit(0 if BAD == 0 else 1)
