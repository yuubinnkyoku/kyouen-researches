#!/usr/bin/env python3
# verify_hostbin60m.py -- independent verification of the r6687 gate-side
# 60M fleet-binary (host_bin) battery raws against the pre-registered
# forms (claim _claim-r6687-gate60m-hostbin-20261212.md, pushed to the
# knowledge mount BEFORE launch).
#
# Checks:
# 1. k18 calibration pass: replay fields 4-8 == 88,0,15000000,2,2794769
#    (fleet expectation), key 1152921504606848033:268435456.
# 2. r6687 30M calibration pass: fields 4-8 == 103,0,30000000,0,30000000
#    (the lane-recorded INDET form, r6687.done = "0 30000000 30000000
#    indef" of LANE18683_DONE), key 1152922054363713536:32.
# 3. r6687 60M battery: pp1-pp4 all present with "# replay_done",
#    fields 4-8 all == 103,0,60000000,1,30861702 (4/4 node-exact,
#    wall_s excluded), key-exact, and r6687.hostbin60m.done ==
#    "1 30861702 60000000".
#
# RAW_DIR env: flat dir holding the raws (kit input/); default: the
# battery output dir on the knowledge mount (read-only).
#
# Epistemic: result codes are df-pn ledger outcomes; verdicts NOT
# consumed; WIN/LOSS adjudication chain-owner only; nodes are df-pn
# ledger counts, not distances; 11x11 UNKNOWN; check.py/build.py not
# run.

import os
import sys

RAW_DIR = os.environ.get(
    "RAW_DIR",
    "/home/user/knowledge/kyouen-research/_n11-r6687-gate60m-hostbin-20261212/output")

K18_EXPECT = "88,0,15000000,2,2794769"
CAL30M_EXPECT = "103,0,30000000,0,30000000"
B60_EXPECT = "103,0,60000000,1,30861702"
R6687_KEY = "1152922054363713536:32"
K18_KEY = "1152921504606848033:268435456"

OK = 0
BAD = 0


def ok(m):
    global OK
    OK += 1
    print("OK   %s" % m)


def bad(m):
    global BAD
    BAD += 1
    print("BAD  %s" % m)


def replay_line(path):
    try:
        for line in open(path):
            if line.startswith("replay,"):
                return line.rstrip("\n").split(",")
    except OSError:
        return None
    return None


def done_marker(path):
    try:
        return open(path).read().strip()
    except OSError:
        return None


def main():
    print("# verify_hostbin60m.py -- mode RAW_DIR=%s" % RAW_DIR)
    k = replay_line(os.path.join(RAW_DIR, "k18cal.pp1.out"))
    if k is None:
        bad("k18cal.pp1 no replay line")
    elif ",".join(k[3:8]) == K18_EXPECT and "%s:%s" % (k[9], k[10]) == K18_KEY:
        ok("k18 calibration == fleet expectation %s, key %s" % (K18_EXPECT, K18_KEY))
    else:
        bad("k18 calibration mismatch: %s" % ",".join(k))
    c = replay_line(os.path.join(RAW_DIR, "r6687.cal30m.pp1.out"))
    if c is None:
        bad("r6687.cal30m.pp1 no replay line")
    elif ",".join(c[3:8]) == CAL30M_EXPECT and "%s:%s" % (c[9], c[10]) == R6687_KEY:
        ok("r6687 30M calibration == lane-recorded INDET form %s, key %s"
           % (CAL30M_EXPECT, R6687_KEY))
    else:
        bad("r6687 30M calibration mismatch: %s" % ",".join(c))
    errs = []
    for i in (1, 2, 3, 4):
        p = os.path.join(RAW_DIR, "r6687.60000000.pp%d.out" % i)
        r = replay_line(p)
        if r is None:
            errs.append("pp%d no replay line" % i)
            continue
        if ",".join(r[3:8]) != B60_EXPECT:
            errs.append("pp%d fields %s != %s" % (i, ",".join(r[3:8]), B60_EXPECT))
        if "%s:%s" % (r[9], r[10]) != R6687_KEY:
            errs.append("pp%d key %s:%s != %s" % (i, r[9], r[10], R6687_KEY))
        done_seen = False
        try:
            for line in open(p):
                if line.startswith("# replay_done"):
                    done_seen = True
        except OSError:
            errs.append("pp%d unreadable" % i)
        if not done_seen:
            errs.append("pp%d missing # replay_done" % i)
    if errs:
        bad("r6687 60M battery: %s" % errs)
    else:
        ok("r6687 60M battery 4/4 node-exact %s, key %s" % (B60_EXPECT, R6687_KEY))
    d = done_marker(os.path.join(RAW_DIR, "r6687.hostbin60m.done"))
    if d == "1 30861702 60000000":
        ok("r6687.hostbin60m.done == '1 30861702 60000000'")
    else:
        bad("r6687.hostbin60m.done %r != '1 30861702 60000000'" % d)
    print("FINALHOSTBIN60M_OK=%d BAD=%d" % (OK, BAD))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
