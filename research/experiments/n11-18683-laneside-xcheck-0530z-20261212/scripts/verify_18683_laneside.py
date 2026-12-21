#!/usr/bin/env python3
# verify_18683_laneside.py -- third-party lane-side verification of the
# class-18683 lane's THREE backward dup obligations (OB1/OB2/OB3) against
# the pre-registered pins (n11-18683-prereg-obligations-0450z-20261212),
# reading the LIVE lane output dir READ-ONLY. Deterministic, stdlib only.
#
# Per obligation: the lane's fresh measurement must reproduce the partner
# side node-exactly: gate .done == "v nodes budget"; pp1-pp4 replays all
# node-exact (result+nodes+budget) and key-exact (key_lo:key_hi == the
# obligation key) with legal == the worklist legal; third.A/third.B nodes
# equal (pair-identical), key-exact, == third.done "v nodes budget
# pair-identical"; every value == the prereg pin.
#
# A row not yet landed is reported PENDING (not BAD). A value mismatch is
# BAD and must be flagged immediately as a WIN/LOSS or node conflict.
#
# Epistemic: no verdict consumed; WIN/LOSS adjudication chain-owner only;
# nodes are df-pn ledger counts; 11x11 UNKNOWN; check.py/build.py not run.

import os
import sys

LANE = os.environ.get(
    "LANE_OUTPUT_DIR",
    "/home/user/knowledge/kyouen-research/_n11-180th-class18683-lane/output")
BUDGET = "15000000"

# (row, obid, key, legal, gate_pin, third_pin)
OBS = [
    ("6675", "OB1", "1153203529339375616:32", "94",
     ("2", "4808485"), ("2", "5578960")),
    ("6677", "OB2", "1152922054362664960:288", "88",
     ("1", "5041501"), ("1", "5829819")),
    ("6706", "OB3", "1152922123082141696:32", "90",
     ("2", "4569398"), ("2", "5261541")),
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
    print("# verify_18683_laneside.py -- lane-side check vs prereg pins")
    for row, obid, key, legal, gate_pin, third_pin in OBS:
        tag = "%s(r%s)" % (obid, row)
        gate = parse_done(os.path.join(LANE, "r%s.done" % row))
        if gate is None:
            pend("%s gate .done absent (row not landed yet)" % tag)
            continue
        if gate == (gate_pin[0], gate_pin[1], BUDGET):
            ok("%s gate done %s %s %s == prereg pin" % (tag, gate_pin[0], gate_pin[1], BUDGET))
        else:
            bad("%s gate done %s != pin %s -- WIN/LOSS or node CONFLICT"
                % (tag, gate, gate_pin))
        errs = []
        for k in (1, 2, 3, 4):
            rp = line_of(os.path.join(LANE, "r%s.%s.pp%d.out" % (row, BUDGET, k)), "replay,")
            if rp is None:
                errs.append("pp%d no replay line" % k)
                continue
            if rp[5] != BUDGET:
                errs.append("pp%d budget %s" % (k, rp[5]))
            if (rp[6], rp[7]) != (gate_pin[0], gate_pin[1]):
                errs.append("pp%d result/nodes %s/%s != pin %s/%s"
                            % (k, rp[6], rp[7], gate_pin[0], gate_pin[1]))
            if "%s:%s" % (rp[9], rp[10]) != key:
                errs.append("pp%d key %s:%s != %s" % (k, rp[9], rp[10], key))
            if rp[3] != legal:
                errs.append("pp%d legal %s != %s" % (k, rp[3], legal))
        if errs:
            bad("%s gate battery: %s" % (tag, errs))
        else:
            ok("%s gate battery 4/4 node-exact vs pin, key %s, legal %s"
               % (tag, key, legal))
        ta = line_of(os.path.join(LANE, "r%s.third.A.%s" % (row, BUDGET)), "third,")
        tb = line_of(os.path.join(LANE, "r%s.third.B.%s" % (row, BUDGET)), "third,")
        td = parse_third_done(os.path.join(LANE, "r%s.third.done" % row))
        terrs = []
        if ta is None or tb is None:
            pend("%s third A/B not both present (third pass in flight?)" % tag)
            continue
        if ta[6] != tb[6]:
            terrs.append("third A nodes %s != B %s" % (ta[6], tb[6]))
        if (ta[5], tb[5]) != (gate_pin[0], gate_pin[0]):
            terrs.append("third result %s/%s != gate %s" % (ta[5], tb[5], gate_pin[0]))
        if "%s:%s" % (ta[9], ta[10]) != key:
            terrs.append("third key %s:%s != %s" % (ta[9], ta[10], key))
        if ta[3] != ta[4]:
            terrs.append("third legalA %s != legalB %s" % (ta[3], ta[4]))
        if td is None:
            terrs.append("third.done malformed")
        elif (td[0], td[1], td[2]) != (third_pin[0], third_pin[1], BUDGET):
            terrs.append("third.done %s != pin %s %s %s" % (td, third_pin[0], third_pin[1], BUDGET))
        elif ta is not None and td[1] != ta[6]:
            terrs.append("third.done nodes %s != third.A %s" % (td[1], ta[6]))
        if terrs:
            bad("%s third battery: %s" % (tag, terrs))
        else:
            ok("%s third A/B pair-identical nodes %s == third.done == pin" % (tag, third_pin[1]))
    print("FINAL18683LANESIDE_OK=%d BAD=%d PENDING=%d" % (OK, BAD, PEND))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
