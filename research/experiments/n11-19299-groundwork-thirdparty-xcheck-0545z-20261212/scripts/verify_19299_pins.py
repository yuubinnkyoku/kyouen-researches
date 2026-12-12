#!/usr/bin/env python3
"""verify_19299_pins.py -- third-party verification of the three
backward value pins registered/re-verified by the 19299 prereg
groundwork kit (n11-19299-prereg-groundwork-0530z-20261212, commit
23e88c8f), against PRIMARY lane raws.

Independently authored by the third-party session (0545z, 2026-12-12;
same session as the 18683 prereg rerun, the post-drain census rerun,
the 18683 laneside xcheck, and the 20417/20423 groundwork xcheck).
Pins were re-typed from the groundwork README prose and checked
node-exactly against the raw files: the NEW stale-README-correction
pin r6791==r1973 and the two re-verified staged pins r6793==r862,
r6822==r894. The pending pin r6810==r6701 (in-flight 18683 lane) is
NOT claimed here.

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
    ("1973", "16686", "_n11-208th-class16686-lane",
     "1153203529356148736:32", "92", ("2", "4408264"), ("2", "5058506")),
    ("862", "16901", "_n11-153rd-class16901-lane",
     "1152922054379438080:288", "82", ("2", "3531578"), ("2", "4022698")),
    ("894", "19749", "_n11-153rd-class19749-lane",
     "1152922123098914816:32", "90", ("2", "3240501"), ("2", "3679363")),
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
    print("# verify_19299_pins.py -- mode: %s" % mode)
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
    print("FINAL19299XCHECK_OK=%d BAD=%d" % (OK, BAD))
    return 0 if BAD == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
