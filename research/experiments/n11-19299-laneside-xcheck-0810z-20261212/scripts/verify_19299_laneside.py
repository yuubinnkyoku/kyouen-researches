#!/usr/bin/env python3
# verify_19299_laneside.py -- third-party lane-side verification of the
# class-19299 lane's FOUR backward dup obligations (OB1/OB2/OB3/OB4)
# against the pre-registered pins, reading the LIVE lane output dir
# READ-ONLY. Deterministic, stdlib only.
#
# Pins and their registration provenance:
# - OB1 r6791==r1973 (class 16686, 208th lane): registered by the 0545z
#   19299 thirdparty xcheck kit (commits 64196887 + e8a67be3), the
#   stale-README-correction NEW pin.
# - OB2 r6793==r862 (class 16901, 153rd lane): staged-README pin,
#   re-verified by the 0545z kit.
# - OB3 r6810==r6701 (class 18683, 180th lane): FW1 value pin registered
#   by the 0630z kit (802a0c15), re-confirmed node-exactly by the 0700z
#   kit battery (f92b50bc) and the 0730z thirdparty xcheck (e4f7e9a3).
# - OB4 r6822==r894 (class 19749, 153rd lane): staged-README pin,
#   re-verified by the 0545z kit.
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
    "/home/user/knowledge/kyouen-research/_n11-181st-class19299-lane/output")
BUDGET = "15000000"

# (row, obid, key, legal, gate_pin, third_pin)
OBS = [
    ("6791", "OB1", "1153203529356148736:32", "92",
     ("2", "4408264"), ("2", "5058506")),
    ("6793", "OB2", "1152922054379438080:288", "82",
     ("2", "3531578"), ("2", "4022698")),
    ("6810", "OB3", "1152922054379442176:32", "100",
     ("2", "4223674"), ("2", "4901213")),
    ("6822", "OB4", "1152922123098914816:32", "90",
     ("2", "3240501"), ("2", "3679363")),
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
    print("# verify_19299_laneside.py -- lane-side check vs prereg pins")
    print("# mode: LANE_OUTPUT_DIR=%s" % LANE)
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
    print("FINAL19299LANESIDE_OK=%d BAD=%d PENDING=%d" % (OK, BAD, PEND))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
