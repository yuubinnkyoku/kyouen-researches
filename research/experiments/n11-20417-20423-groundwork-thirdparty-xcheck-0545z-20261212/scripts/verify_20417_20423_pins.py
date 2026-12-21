#!/usr/bin/env python3
"""verify_20417_20423_pins.py -- third-party verification of the six
backward value pins registered/re-verified by the 20417/20423 prereg
groundwork kit (n11-20417-20423-prereg-groundwork-0535z-20261212,
commit 17bf8a16), against PRIMARY lane raws.

Independently authored by the third-party session (0545z, 2026-12-12;
same session as the 18683 prereg rerun / post-drain census rerun /
18683 laneside xcheck). Pins were re-typed from the groundwork README
prose and checked node-exactly against the raw files; the two NEW
pins (r1995, r1994) and the four re-verified staged pins (r842, r912,
r835, r914) are all covered.

Two modes:
- default (mount): reads each row from its producing lane's output dir
  under MOUNT_ROOT (default /home/user/knowledge/kyouen-research).
- RAW_DIR env: self-contained mode against a flat directory holding
  the copied raws (the kit input/ dir), no knowledge mount needed.

Deterministic, stdlib only. No verdicts consumed; 11x11 UNKNOWN.
"""
import os
import sys

MOUNT_ROOT = os.environ.get(
    "MOUNT_ROOT", "/home/user/knowledge/kyouen-research")
RAW_DIR = os.environ.get("RAW_DIR")  # self-contained mode if set
BUDGET = "15000000"

# (row, partner_class, lane_dir, key, legal, gate_pin, third_pin)
PINS = [
    ("842", "16901", "_n11-153rd-class16901-lane",
     "1152921642045800448:66112", "86", ("2", "6115460"), ("2", "7010880")),
    ("912", "19749", "_n11-153rd-class19749-lane",
     "1152922741557428224:66048", "84", ("2", "2448637"), ("2", "2748333")),
    ("835", "16901", "_n11-153rd-class16901-lane",
     "1155454779414020096:131072", "90", ("2", "5755092"), ("2", "6623275")),
    ("914", "19749", "_n11-153rd-class19749-lane",
     "1153062243168944128:589824", "82", ("2", "2731189"), ("2", "3078646")),
    ("1994", "16686", "_n11-208th-class16686-lane",
     "1155173304437309440:131328", "94", ("2", "5181462"), ("2", "5984537")),
    ("1995", "16686", "_n11-208th-class16686-lane",
     "1154047541952643072:66048", "92", ("2", "4159179"), ("2", "4778031")),
]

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
    mode = "RAW_DIR=%s (self-contained)" % RAW_DIR if RAW_DIR else \
        "mount MOUNT_ROOT=%s" % MOUNT_ROOT
    print("# verify_20417_20423_pins.py -- mode: %s" % mode)
    for row, pcls, lane, key, legal, gate_pin, third_pin in PINS:
        tag = "r%s (class %s)" % (row, pcls)
        d = RAW_DIR if RAW_DIR else os.path.join(MOUNT_ROOT, lane, "output")
        gate = parse_done(os.path.join(d, "r%s.done" % row))
        if gate is None:
            bad("%s gate .done absent/unparsable" % tag)
            continue
        if gate == (gate_pin[0], gate_pin[1], BUDGET):
            ok("%s gate done %s %s %s == groundwork pin"
               % (tag, gate_pin[0], gate_pin[1], BUDGET))
        else:
            bad("%s gate done %s != pin %s -- WIN/LOSS or node CONFLICT"
                % (tag, gate, gate_pin))
        errs = []
        for k in (1, 2, 3, 4):
            rp = line_of(os.path.join(d, "r%s.%s.pp%d.out" % (row, BUDGET, k)),
                         "replay,")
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
        ta = line_of(os.path.join(d, "r%s.third.A.%s" % (row, BUDGET)), "third,")
        tb = line_of(os.path.join(d, "r%s.third.B.%s" % (row, BUDGET)), "third,")
        td = parse_third_done(os.path.join(d, "r%s.third.done" % row))
        terrs = []
        if ta is None or tb is None:
            bad("%s third A/B not both present" % tag)
            continue
        if ta[6] != tb[6]:
            terrs.append("third A nodes %s != B %s" % (ta[6], tb[6]))
        if (ta[5], tb[5]) != (gate_pin[0], gate_pin[0]):
            terrs.append("third result %s/%s != gate %s"
                         % (ta[5], tb[5], gate_pin[0]))
        if "%s:%s" % (ta[9], ta[10]) != key:
            terrs.append("third key %s:%s != %s" % (ta[9], ta[10], key))
        if ta[3] != ta[4]:
            terrs.append("third legalA %s != legalB %s" % (ta[3], ta[4]))
        if td is None:
            terrs.append("third.done malformed")
        elif (td[0], td[1], td[2]) != (third_pin[0], third_pin[1], BUDGET):
            terrs.append("third.done %s != pin %s %s %s"
                         % (td, third_pin[0], third_pin[1], BUDGET))
        elif td[1] != ta[6]:
            terrs.append("third.done nodes %s != third.A %s" % (td[1], ta[6]))
        if terrs:
            bad("%s third battery: %s" % (tag, terrs))
        else:
            ok("%s third A/B pair-identical nodes %s == third.done == pin"
               % (tag, third_pin[1]))
    print("FINAL20417XCHECK_OK=%d BAD=%d" % (OK, BAD))
    return 0 if BAD == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
