#!/usr/bin/env python3
"""verify_18683_forward_battery.py -- third-party lane-side battery
verification of the class-18683 lane rows whose measurements create
node-exact value pins for the staged-unstarted 19299 / 20423 / 20417
lanes' future prereg obligations (the forward pairings FW1/FW3/FW4 of
the 18683 prereg kit, commit 86cccf90; the PENDING rows of the 19299
groundwork kit 23e88c8f and the 20417/20423 groundwork kit 17bf8a16).

Authored 2026-12-12 ~06:1xZ by a fresh repo-side long-term-lane session
while the class-18683 lane (owner session lineage 0450z -> 0510z
relaunch) was still running. The lane is read READ-ONLY; this verifier
never writes to the lane dir.

Per row: internal-consistency battery from PRIMARY raws only --
  gate .done == "v nodes budget";
  pp1-pp4 all present, node-exact among themselves (result+nodes+budget)
  and key-exact (key_lo:key_hi == the worklist key) with legal == the
  worklist legal;
  third.A/third.B present, nodes equal (pair-identical), key-exact,
  result == gate result, legalA == legalB == worklist legal;
  third.done == "v nodes budget pair-identical" with nodes == third.A.
On success the measured (gate, third) values are printed as the pin
that the partner row must reproduce node-exactly when its own lane
runs (r6810 for r6701, r6927 for r6717, r6869 for r6723).

A row not yet landed is PENDING (not BAD). Any inconsistency is BAD and
must be flagged immediately. No verdict is consumed; WIN/LOSS
adjudication is chain-owner only; nodes are df-pn ledger counts, not
distances; 11x11 UNKNOWN; check.py/build.py not run.

Env: LANE_OUTPUT_DIR (default: the live lane output dir on the
knowledge mount). Deterministic, stdlib only.
"""
import os
import sys

LANE = os.environ.get(
    "LANE_OUTPUT_DIR",
    "/home/user/knowledge/kyouen-research/_n11-180th-class18683-lane/output")
BUDGET = "15000000"

# (row, fwid, partner_row, partner_class, key, legal)
# FW2 (r6715==r8225@20418) appended by the 0650z session: the 20418 lane
# is not staged yet, but the r6715 measurement is landed and pinning it now
# costs nothing (same battery, same primary raws).
ROWS = [
    ("6701", "FW1", "6810", "19299", "1152922054379442176:32", "100"),
    ("6715", "FW2", "8225", "20418", "1153062242095203328:68720001024", "100"),
    ("6717", "FW3", "6927", "20423", "1152921642046849024:67109376", "100"),
    ("6723", "FW4", "6869", "20417", "1152921642046849024:66048", "98"),
]

OK = 0
BAD = 0
PEND = 0


def ok(msg):
    global OK
    OK += 1
    print("OK   %s" % msg)


def bad(msg):
    global BAD
    BAD += 1
    print("BAD  %s" % msg)


def pend(msg):
    global PEND
    PEND += 1
    print("PEND %s" % msg)


def parse_done(p):
    try:
        t = open(p).read().strip().split()
    except OSError:
        return None
    return tuple(t) if len(t) == 3 else None


def parse_third_done(p):
    try:
        t = open(p).read().strip().split()
    except OSError:
        return None
    return tuple(t) if len(t) == 4 and t[3] == "pair-identical" else None


def line_of(p, prefix):
    try:
        for line in open(p):
            if line.startswith(prefix):
                return line.rstrip("\n").split(",")
    except OSError:
        return None
    return None


def main():
    print("# verify_18683_forward_battery.py -- lane-side battery + value-pin extraction")
    for row, fwid, prow, pcls, key, legal in ROWS:
        tag = "%s(r%s->r%s@%s)" % (fwid, row, prow, pcls)
        gate = parse_done(os.path.join(LANE, "r%s.done" % row))
        if gate is None:
            pend("%s gate .done absent (row not landed yet)" % tag)
            continue
        errs = []
        replays = []
        for k in (1, 2, 3, 4):
            rp = line_of(os.path.join(LANE, "r%s.%s.pp%d.out" % (row, BUDGET, k)), "replay,")
            if rp is None:
                errs.append("pp%d no replay line" % k)
                continue
            replays.append(rp)
            if rp[5] != BUDGET:
                errs.append("pp%d budget %s" % (k, rp[5]))
            if "%s:%s" % (rp[9], rp[10]) != key:
                errs.append("pp%d key %s:%s != %s" % (k, rp[9], rp[10], key))
            if rp[3] != legal:
                errs.append("pp%d legal %s != %s" % (k, rp[3], legal))
        if len(replays) == 4:
            vals = {(r[6], r[7]) for r in replays}
            if len(vals) != 1:
                errs.append("gate battery not node-exact: %s" % sorted(vals))
        if errs:
            bad("%s gate battery: %s" % (tag, errs))
            continue
        gv, gn = replays[0][6], replays[0][7]
        if gate != (gv, gn, BUDGET):
            bad("%s gate done %s != battery %s %s %s" % (tag, gate, gv, gn, BUDGET))
            continue
        ok("%s gate battery 4/4 node-exact result=%s nodes=%s, key %s, legal %s"
           % (tag, gv, gn, key, legal))
        ta = line_of(os.path.join(LANE, "r%s.third.A.%s" % (row, BUDGET)), "third,")
        tb = line_of(os.path.join(LANE, "r%s.third.B.%s" % (row, BUDGET)), "third,")
        td = parse_third_done(os.path.join(LANE, "r%s.third.done" % row))
        if ta is None or tb is None:
            pend("%s third A/B not both present (third pass in flight?)" % tag)
            continue
        terrs = []
        if ta[6] != tb[6]:
            terrs.append("third A nodes %s != B %s" % (ta[6], tb[6]))
        if (ta[5], tb[5]) != (gv, gv):
            terrs.append("third result %s/%s != gate %s" % (ta[5], tb[5], gv))
        if "%s:%s" % (ta[9], ta[10]) != key:
            terrs.append("third key %s:%s != %s" % (ta[9], ta[10], key))
        if ta[3] != ta[4] or ta[3] != legal:
            terrs.append("third legal %s/%s != %s" % (ta[3], ta[4], legal))
        if td is None:
            terrs.append("third.done malformed")
        elif (td[0], td[1], td[2]) != (gv, ta[6], BUDGET):
            terrs.append("third.done %s != %s %s %s" % (td, gv, ta[6], BUDGET))
        if terrs:
            bad("%s third battery: %s" % (tag, terrs))
            continue
        ok("%s third A/B pair-identical result=%s nodes=%s == third.done" % (tag, gv, ta[6]))
        print("PIN  %s: r%s measured gate [%s %s %s] third [%s %s %s pair-identical] -- "
              "r%s (class %s) must reproduce node-exactly when its lane runs"
              % (tag, row, gv, gn, BUDGET, gv, ta[6], BUDGET, prow, pcls))
    print("FINAL18683FWBATTERY_OK=%d BAD=%d PENDING=%d" % (OK, BAD, PEND))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
