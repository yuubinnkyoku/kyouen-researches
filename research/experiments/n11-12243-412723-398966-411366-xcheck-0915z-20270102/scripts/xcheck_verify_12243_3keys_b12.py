#!/usr/bin/env python3
"""xcheck_verify_12243_3keys_b12.py -- machine verification of the
cross-lane remeasure xcheck batch 11 (skip-ahead) of three published
n11-12243 battery keys (412723, 398966 and 411366; done rows:
KEY_DONE 412723 capres=15000000 res15=2 11:24:25Z,
KEY_DONE 398966 capres=15000000 res15=2 02:36:49Z,
KEY_DONE 411366 capres=15000000 res15=2 09:59:27Z; all standard @15M
archetype: gate 4/4 resolve at 15M, third at 15M, no escalation).

Skip-ahead note: the 0845z lane's batch 10 README named
361029+410159+347118 as the next-lightest trio; this batch
deliberately skips ahead past them (0545z-lane precedent) because the
0845z lane was presumed still in session and likely to take its own
designated trio next. These are ranking-note ranks 7-9.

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
    "398966": {"legal": "110", "gnodes": "8124846",
               "third": ("2", "9742468", "4868915"), "ttov": "5548167",
               "lo": "1152921504875284480", "hi": "34359738369"},
    "411366": {"legal": "114", "gnodes": "8147404",
               "third": ("2", "9480256", "4828610"), "ttov": "5285956",
               "lo": "1152921573326325760", "hi": "34359738369"},
    "412723": {"legal": "113", "gnodes": "8073489",
               "third": ("2", "9661132", "4806733"), "ttov": "5466832",
               "lo": "1152921504606857216", "hi": "34359738369"},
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
