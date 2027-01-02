#!/usr/bin/env python3
"""xcheck_verify_12243_3keys_b10.py -- machine verification of the 0845z
cross-lane remeasure xcheck batch 10 of three published n11-12243
battery keys (414108, 413812 and 367896; done rows:
KEY_DONE 414108 capres=15000000 res15=2 01:54:56Z,
KEY_DONE 413812 capres=15000000 res15=2 00:42:11Z,
KEY_DONE 367896 capres=15000000 res15=2 02:03:38Z; all standard @15M
archetype: gate 4/4 resolve at 15M, third at 15M, no escalation).

These are the three lightest un-xchecked keys by published gate nodes
after batch 9 (n11-12243-413619-349939-395741-xcheck-0800z-20270102):
414108 (7183193) < 413812 (7450221) < 367896 (7462686). Note: the
batch 5/8/9 README chain called 395741 (7200668) "lightest un-xchecked
next" but 414108 at 7183193 nodes is lighter; that key was simply
overlooked in those READMEs' next-key lists, so this batch takes it
first per the published priority order.

Fail-closed, stdlib only. Per kid K:
  G1  legal derived == published legal
  G2  gate g1-g4 @15M: 4 rows, result=2, 4/4 node-exact == published
  G3  third X/Y @15M: pair-identical result=2, expansion/ttHits/ttOv
      == published, status clean
  G4  no WIN rows anywhere
  G5  published-vs-xcheck field-exact: every replay field and every
      third field except tag and wall_s identical to the published
      battery rows
Exit 0 iff all gates pass for all kids; exit 1 with a FAIL line
otherwise.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")
PUB = os.path.join(ROOT, "published")

EXPECT = {
    "413812": {"legal": "107", "gnodes": "7450221",
               "third": ("2", "9326120", "4781266"), "ttov": "5131828",
               "lo": "1152921504606849026", "hi": "34359738369"},
    "414108": {"legal": "114", "gnodes": "7183193",
               "third": ("2", "8575124", "4437984"), "ttov": "4380856",
               "lo": "1152921504615237632", "hi": "34359738369"},
    "367896": {"legal": "112", "gnodes": "7462686",
               "third": ("2", "8993821", "4512898"), "ttov": "4799527",
               "lo": "1161928703861590016", "hi": "34359738369"},
}

fails = 0


def fail(msg):
    global fails
    fails += 1
    print("FAIL " + msg)


def rows(path, kid, kind):
    out = []
    with open(path) as f:
        for line in f:
            fl = line.rstrip("\n").split(",")
            if len(fl) >= 4 and fl[0] == kid and fl[3] == kind:
                out.append(fl)
    return out


for kid, exp in sorted(EXPECT.items()):
    # G1 legal
    with open(os.path.join(OUT, "legal-%s.txt" % kid)) as f:
        first = f.readline().rstrip("\n").split(",")
    derived = first[4] if len(first) > 4 else None
    if derived != exp["legal"]:
        fail("G1 %s legal derived=%s expected=%s" % (kid, derived, exp["legal"]))
    else:
        print("PASS G1 legal %s=%s" % (kid, exp["legal"]))

    grows = rows(os.path.join(OUT, "xcheck-gate-%s.txt" % kid), kid, "replay")
    g15 = [r for r in grows if r[1] == "15000000"]

    # G2 gate deciding tier @15M
    if sorted(r[2] for r in g15) != ["g1", "g2", "g3", "g4"]:
        fail("G2 %s gate@15M tags=%s" % (kid, [r[2] for r in g15]))
    else:
        gnodes = {r[10] for r in g15}
        gres = {r[9] for r in g15}
        glegal = {r[6] for r in g15}
        gkey = {(r[12], r[13]) for r in g15}
        if gnodes != {exp["gnodes"]}:
            fail("G2 %s gate@15M nodes %s != %s" % (kid, sorted(gnodes), exp["gnodes"]))
        elif gres != {"2"}:
            fail("G2 %s gate@15M result %s" % (kid, sorted(gres)))
        elif glegal != {exp["legal"]}:
            fail("G2 %s gate@15M legal %s" % (kid, sorted(glegal)))
        elif gkey != {(exp["lo"], exp["hi"])}:
            fail("G2 %s gate@15M key %s" % (kid, sorted(gkey)))
        else:
            print("PASS G2 %s gate@15M 4/4 node-exact %s result=2" % (kid, exp["gnodes"]))

    # G3 third
    trows = rows(os.path.join(OUT, "xcheck-third-%s.txt" % kid), kid, "third")
    if sorted(r[2] for r in trows) != ["X", "Y"] or {r[1] for r in trows} != {"15000000"}:
        fail("G3 %s third tags/caps %s" % (kid, [(r[2], r[1]) for r in trows]))
    else:
        pair = [(r[8], r[9], r[10]) for r in trows]
        if pair[0] != pair[1]:
            fail("G3 %s third not pair-identical %s" % (kid, pair))
        elif pair[0] != exp["third"]:
            fail("G3 %s third %s != published %s" % (kid, pair[0], exp["third"]))
        else:
            print("PASS G3 %s third@15M pair-identical result=2 %s/%s" % (kid, exp["third"][1], exp["third"][2]))
        ttov = {r[16].split("=")[1] for r in trows if r[16].startswith("ttOverwrites=")}
        stat = {r[14] for r in trows}
        if ttov != {exp["ttov"]}:
            fail("G3 %s third ttOverwrites %s != %s" % (kid, sorted(ttov), exp["ttov"]))
        if stat != {"clean"}:
            fail("G3 %s third status %s" % (kid, sorted(stat)))

    # G4 no WIN rows
    for r in grows:
        if r[9] == "1":
            fail("G4 WIN gate row %s" % kid)
    for r in trows:
        if r[8] == "1":
            fail("G4 WIN third row %s" % kid)

    # G5 published-vs-xcheck field-exact (exclude tag idx2 and wall_s idx11)
    pg = rows(os.path.join(PUB, "gate-%s.txt" % kid), kid, "replay")
    pt = rows(os.path.join(PUB, "third-%s.txt" % kid), kid, "third")
    if len(pg) != 4 or len(pt) != 2:
        fail("G5 %s published row counts gate=%d third=%d" % (kid, len(pg), len(pt)))
    else:
        ok = True
        idxs = [0, 1] + list(range(3, 11)) + [12, 13]
        for x, p in zip(sorted(g15, key=lambda r: r[2]), sorted(pg, key=lambda r: r[2])):
            if [x[i] for i in idxs] != [p[i] for i in idxs]:
                fail("G5 %s gate field mismatch %s vs %s" % (kid, x, p))
                ok = False
        tidxs = [0, 1] + list(range(3, 11)) + list(range(12, 18))
        for x, p in zip(sorted(trows, key=lambda r: r[2]), sorted(pt, key=lambda r: r[2])):
            if [x[i] for i in tidxs] != [p[i] for i in tidxs]:
                fail("G5 %s third field mismatch %s vs %s" % (kid, x, p))
                ok = False
        if ok:
            print("PASS G5 %s published-vs-xcheck field-exact (gate 4/4, third 2/2, tag+wall_s excluded)" % kid)

if fails:
    print("XCHECK VERIFY FAIL=%d" % fails)
    sys.exit(1)
print("XCHECK VERIFY ALL GATES PASS (G1..G5, kids %s)" % " ".join(sorted(EXPECT)))
