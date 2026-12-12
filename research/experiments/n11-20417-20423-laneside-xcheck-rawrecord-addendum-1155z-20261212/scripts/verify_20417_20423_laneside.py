#!/usr/bin/env python3
# verify_20417_20423_laneside.py -- third-party lane-side verification of the
# in-flight class-20417 and class-20423 lanes' backward dup obligations
# against the pre-registered pins, reading the LIVE lane output dirs
# READ-ONLY. Deterministic, stdlib only.
#
# Pin sources (primary raws, re-read at kit build time from the local
# mount; each partner side was itself measured by a full two-implementation
# battery in its own lane):
#   20417 OB-a r6849==r842   (153rd class-16901 lane)
#   20417 OB-b r6851==r1995  (208th class-16686 lane; pin registered by the
#                             0535z groundwork kit, verified 0545z xcheck)
#   20417 OB-c r6869==r6723  (180th class-18683 lane; pin registered by the
#                             0700z groundwork kit, verified 0730z xcheck)
#   20417 OB-d r6876==r6838  (181st class-19299 lane; pin registered by the
#                             0835z kit, verified 0840z xcheck)
#   20417 OB-e r6884==r912   (153rd class-19749 lane)
#   20423 OB-a r6907==r835   (153rd class-16901 lane)
#   20423 OB-b r6909==r1994  (208th class-16686 lane; 0535z kit)
#   20423 OB-c r6927==r6717  (180th class-18683 lane; 0700z kit)
#   20423 OB-d r6936==r6837  (181st class-19299 lane; 0835z kit)
#   20423 OB-e r6942==r914   (153rd class-19749 lane)
# Mutual forward pair r6896(20417)==r6951(20423): both sides unmeasured at
# kit build time (r1717 mechanism: first-measured side creates the pin).
#
# Per obligation: the lane's fresh measurement must reproduce the partner
# side node-exactly: gate .done == "v nodes budget"; pp1-pp4 replays all
# node-exact (result+nodes+budget) and key-exact (key_lo:key_hi == the
# obligation key) with legal == the worklist legal; third.A/third.B nodes
# equal (pair-identical), key-exact, == third.done "v nodes budget
# pair-identical"; every value == the pin.
#
# A row not yet landed is reported PENDING (not BAD). A value mismatch is
# BAD and must be flagged immediately as a WIN/LOSS or node conflict.
#
# Epistemic: no verdict consumed; WIN/LOSS adjudication chain-owner only;
# nodes are df-pn ledger counts; 11x11 UNKNOWN; check.py/build.py not run.

import os
import sys

BASE = os.environ.get(
    "XCHECK_BASE",
    "/home/user/knowledge/kyouen-research")
LANE20417 = os.environ.get(
    "LANE20417_OUTPUT_DIR",
    os.path.join(BASE, "_n11-182nd-class20417-lane/output"))
LANE20423 = os.environ.get(
    "LANE20423_OUTPUT_DIR",
    os.path.join(BASE, "_n11-183rd-class20423-lane/output"))
PARTNERS = os.environ.get(
    "PARTNERS_DIR",
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                 "input", "partners"))
BUDGET = "15000000"

# (lane, row, obid, key, legal, gate_pin, third_pin, partner_row)
OBS = [
    ("20417", "6849", "OB-a", "1152921642045800448:66112", "86",
     ("2", "6115460"), ("2", "7010880"), "842"),
    ("20417", "6851", "OB-b", "1154047541952643072:66048", "92",
     ("2", "4159179"), ("2", "4778031"), "1995"),
    ("20417", "6869", "OB-c", "1152921642046849024:66048", "98",
     ("2", "4719242"), ("2", "5449443"), "6723"),
    ("20417", "6876", "OB-d", "1152921643119542272:66048", "100",
     ("2", "5873953"), ("2", "6805505"), "6838"),
    ("20417", "6884", "OB-e", "1152922741557428224:66048", "84",
     ("2", "2448637"), ("2", "2748333"), "912"),
    ("20423", "6907", "OB-a", "1155454779414020096:131072", "90",
     ("2", "5755092"), ("2", "6623275"), "835"),
    ("20423", "6909", "OB-b", "1155173304437309440:131328", "94",
     ("2", "5181462"), ("2", "5984537"), "1994"),
    ("20423", "6927", "OB-c", "1152921642046849024:67109376", "100",
     ("2", "12132825"), ("2", "14301147"), "6717"),
    ("20423", "6936", "OB-d", "1152921643119542272:67109376", "98",
     ("2", "5494263"), ("2", "6297139"), "6837"),
    ("20423", "6942", "OB-e", "1153062243168944128:589824", "82",
     ("2", "2731189"), ("2", "3078646"), "914"),
]

# mutual forward pair: (lane, row) on both sides
MUTUAL = (("20417", "6896"), ("20423", "6951"))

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


def info(msg):
    print("INFO %s" % msg)


def lane_dir(lane):
    return LANE20417 if lane == "20417" else LANE20423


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


def check_row(lane, row, obid, key, legal, gate_pin, third_pin, partner):
    tag = "%s %s(r%s)" % (lane, obid, row)
    L = lane_dir(lane)
    gate = parse_done(os.path.join(L, "r%s.done" % row))
    if gate is None:
        pend("%s gate .done absent (row not landed yet)" % tag)
        return None
    if gate == (gate_pin[0], gate_pin[1], BUDGET):
        ok("%s gate done %s %s %s == pin" % (tag, gate_pin[0], gate_pin[1], BUDGET))
    else:
        bad("%s gate done %s != pin %s -- WIN/LOSS or node CONFLICT"
            % (tag, gate, gate_pin))
    errs = []
    lane_pp = {}
    for k in (1, 2, 3, 4):
        rp = line_of(os.path.join(L, "r%s.%s.pp%d.out" % (row, BUDGET, k)), "replay,")
        if rp is None:
            errs.append("pp%d no replay line" % k)
            continue
        lane_pp[k] = rp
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
    # raw-record identity vs the partner side (gate pp1 replay fields,
    # excluding wall_s field 8): cross-lane, cross-container check.
    pp1p = line_of(os.path.join(PARTNERS, "r%s.%s.pp1.out" % (partner, BUDGET)), "replay,")
    if pp1p is not None and 1 in lane_pp:
        a = [x for i, x in enumerate(lane_pp[1]) if i != 8]
        b = [x for i, x in enumerate(pp1p) if i != 8]
        if a == b:
            ok("%s gate pp1 raw record identical to partner r%s (wall_s excl)"
               % (tag, partner))
        else:
            bad("%s gate pp1 raw record != partner r%s: %s vs %s"
                % (tag, partner, lane_pp[1], pp1p))
    ta = line_of(os.path.join(L, "r%s.third.A.%s" % (row, BUDGET)), "third,")
    tb = line_of(os.path.join(L, "r%s.third.B.%s" % (row, BUDGET)), "third,")
    td = parse_third_done(os.path.join(L, "r%s.third.done" % row))
    terrs = []
    if ta is None or tb is None:
        pend("%s third A/B not both present (third pass in flight?)" % tag)
        return None
    if ta[6] != tb[6]:
        terrs.append("third A nodes %s != B %s" % (ta[6], tb[6]))
    if (ta[5], tb[5]) != (gate_pin[0], gate_pin[0]):
        terrs.append("third result %s/%s != gate %s" % (ta[5], tb[5], gate_pin[0]))
    if "%s:%s" % (ta[9], ta[10]) != key:
        terrs.append("third key %s:%s != %s" % (ta[9], ta[10], key))
    if ta[3] != ta[4]:
        terrs.append("third legalA %s != legalB %s" % (ta[3], ta[4]))
    if ta[3] != legal:
        terrs.append("third legal %s != %s" % (ta[3], legal))
    if td is None:
        terrs.append("third.done malformed")
    elif (td[0], td[1], td[2]) != (third_pin[0], third_pin[1], BUDGET):
        terrs.append("third.done %s != pin %s %s %s" % (td, third_pin[0], third_pin[1], BUDGET))
    elif td[1] != ta[6]:
        terrs.append("third.done nodes %s != third.A %s" % (td[1], ta[6]))
    if terrs:
        bad("%s third battery: %s" % (tag, terrs))
    else:
        ok("%s third A/B pair-identical nodes %s == third.done == pin"
           % (tag, third_pin[1]))
    # raw-record identity vs the partner third.A (fields 2-7,9-, excluding
    # row id field 1 and wall_s field 8): cross-lane, cross-container check.
    tap = line_of(os.path.join(PARTNERS, "r%s.third.A.%s" % (partner, BUDGET)), "third,")
    if tap is not None:
        a = [x for i, x in enumerate(ta) if i not in (1, 8)]
        b = [x for i, x in enumerate(tap) if i not in (1, 8)]
        if a == b:
            ok("%s third.A raw record identical to partner r%s (id,wall_s excl)"
               % (tag, partner))
        else:
            bad("%s third.A raw record != partner r%s: %s vs %s"
                % (tag, partner, ta, tap))
    return gate


def read_form(lane, row):
    """Return (gate_done, third_done, key, legal) raw form or None."""
    L = lane_dir(lane)
    gate = parse_done(os.path.join(L, "r%s.done" % row))
    td = parse_third_done(os.path.join(L, "r%s.third.done" % row))
    rp = line_of(os.path.join(L, "r%s.%s.pp1.out" % (row, BUDGET)), "replay,")
    if gate is None:
        return None
    key = "%s:%s" % (rp[9], rp[10]) if rp else "?"
    legal = rp[3] if rp else "?"
    return (gate, td, key, legal)


def main():
    print("# verify_20417_20423_laneside.py -- lane-side check vs pins")
    print("# LANE20417=%s" % LANE20417)
    print("# LANE20423=%s" % LANE20423)
    print("# PARTNERS=%s" % PARTNERS)
    for lane, row, obid, key, legal, gate_pin, third_pin, partner in OBS:
        check_row(lane, row, obid, key, legal, gate_pin, third_pin, partner)
    # mutual forward pair r6896(20417) == r6951(20423)
    fa = read_form(*MUTUAL[0])
    fb = read_form(*MUTUAL[1])
    taga = "MUTUAL r6896(20417)"
    tagb = "MUTUAL r6951(20423)"
    if fa is None and fb is None:
        pend("%s / %s neither side landed yet (no pin exists yet)" % (taga, tagb))
    elif fa is not None and fb is None:
        info("%s landed first: gate %s, third %s, key %s, legal %s -- this"
             " value CREATES the r6951 reproduction obligation (r1717)"
             % (taga, " ".join(fa[0]), " ".join(fa[1]) if fa[1] else "?", fa[2], fa[3]))
        pend("%s not landed yet; must reproduce r6896 node-exactly" % tagb)
    elif fa is None and fb is not None:
        info("%s landed first: gate %s, third %s, key %s, legal %s -- this"
             " value CREATES the r6896 reproduction obligation (r1717)"
             % (tagb, " ".join(fb[0]), " ".join(fb[1]) if fb[1] else "?", fb[2], fb[3]))
        pend("%s not landed yet; must reproduce r6951 node-exactly" % taga)
    else:
        errs = []
        if fa[0] != fb[0]:
            errs.append("gate %s != %s" % (fa[0], fb[0]))
        if fa[1] != fb[1]:
            errs.append("third %s != %s" % (fa[1], fb[1]))
        if fa[2] != fb[2]:
            errs.append("key %s != %s" % (fa[2], fb[2]))
        if fa[3] != fb[3]:
            errs.append("legal %s != %s" % (fa[3], fb[3]))
        if errs:
            bad("MUTUAL r6896==r6951: %s -- WIN/LOSS or node CONFLICT" % errs)
        else:
            ok("MUTUAL r6896==r6951 both landed and node-exact: gate %s,"
               " third %s, key %s, legal %s"
               % (" ".join(fa[0]), " ".join(fa[1]), fa[2], fa[3]))
    print("FINAL2041723LANESIDE_OK=%d BAD=%d PENDING=%d" % (OK, BAD, PEND))
    sys.exit(0 if BAD == 0 else 1)


if __name__ == "__main__":
    main()
