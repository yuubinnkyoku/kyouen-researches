#!/usr/bin/env python3
"""Publish-path xcheck of the n11-12016 battery closure (0250z, 0115z lane).

Re-derives the full 63-key verdict chain from the PUBLISHED closure
artifacts only (raw-gate-passes.txt, raw-third.txt,
costchild-verdict-12016.csv, audit-closure-0210z.log,
raw-k18cal-gate.txt, raw-k18cal-third.txt, keys-12016.txt), fetched
byte-exact from main after the closure commits (33b8da16/41176839).
Scratch parser, independent of the kit's build_verdict/audit scripts.
Checks X1-X13 (see output log). Same-lane verification of the closure
publish path; a fully independent cross-lane xcheck remains open per
the 9399/12124/14672/6526/34848 precedent.

NOT a stake claim, NOT an adjudication. 11x11 empty board UNKNOWN.
Verdicts NOT consumed. WIN/LOSS adjudication is the chain owner's
exclusive right.
"""
import csv, re, sys
from collections import defaultdict

fails = []
def X(n, cond, msg=""):
    print(("PASS " if cond else "FAIL ") + n + (" " + msg if msg else ""))
    if not cond: fails.append(n)

keys = {}
for line in open("keys-12016.txt"):
    p = line.split()
    if len(p) == 3: keys[p[0]] = (p[1], p[2])
X("X1 keys=63", len(keys) == 63, str(len(keys)))

gate = defaultdict(dict)
for line in open("raw-gate-passes.txt"):
    if ",replay," not in line: continue
    r = line.split(",")
    gate[r[0]][r[2]] = (r[1], r[9], r[10])
X("X2 gate kids=63", len(gate) == 63, str(len(gate)))

third = defaultdict(dict)
for line in open("raw-third.txt"):
    p = line.rstrip("\n").split(",")
    if len(p) > 12 and p[3] == "third":
        third[p[0]][p[2]] = p[3:]

rows = {}
for kid in gate:
    tags = gate[kid]
    if "b1" in tags: cap, gtag = "30000000", "b1"
    else: cap, gtag = "15000000", "pp1"
    gres, gnodes = tags[gtag][1], tags[gtag][2]
    same = set((t[1], t[2]) for t in tags.values() if t[0] == cap)
    tA, tB = third[kid].get("A"), third[kid].get("B")
    tcap = cap
    if tA is None or tA[5] == "0":
        tA, tB = third[kid].get("A30"), third[kid].get("B30"); tcap = "30000000"
    if tA is None or tA[5] == "0":
        tA, tB = third[kid].get("A60"), third[kid].get("B60"); tcap = "60000000"
    assert tA and tB, kid
    pair = (tA[:8] + tA[9:]) == (tB[:8] + tB[9:])
    rows[kid] = (kid, keys[kid][0], keys[kid][1], cap, gres, gnodes, tA[5], tA[6], tcap,
                 "identical" if pair else "MISMATCH", len(same) == 1)

bad_ne = [k for k in rows if not rows[k][10]]
X("X3 resolving-cap node-exact all 63", not bad_ne, str(bad_ne[:5]))
X("X4 third pairs identical all 63", all(r[9] == "identical" for r in rows.values()))
X("X5 gate==third verdict all 63", all(r[4] == r[6] for r in rows.values()))
X("X6 all LOSS(2) (result=2), 0 WIN", all(r[4] == "2" for r in rows.values()))

pub = list(csv.reader(open("costchild-verdict-12016.csv", newline="")))
X("X7 CSV rows=63+header", len(pub) == 64, str(len(pub)))
mism = []
for r in pub[1:]:
    kid = r[0]
    if [str(x) for x in rows[kid][:10]] != r: mism.append(kid)
X("X8 CSV matches re-derivation 63/63", not mism, str(mism[:5]))

ap = 0
for line in open("audit-closure-0210z.log"):
    m = re.match(r"PASS (\d+) capres=(\d+) res15=(\d+) result=(\d+) nodes=(\d+)", line)
    if m:
        kid = m.group(1); mine = rows[kid]
        if m.group(2) != mine[3] or m.group(4) != mine[4] or m.group(5) != mine[5]: mism.append("audit:"+kid)
        ap += 1
X("X9 audit 63 PASS consistent", ap == 63 and not mism, f"{ap} rows")

kg = [l.split(",") for l in open("raw-k18cal-gate.txt") if ",replay," in l]
last2 = kg[-2:]
X("X10 k18cal END gate pins 2,794,769 result=2", all(r[10] == "2794769" and r[9] == "2" for r in last2))
kt = [l.rstrip("\n").split(",") for l in open("raw-k18cal-third.txt") if ",third," in l]
last = kt[-1]
ok11 = (last[8] == "2" and last[9] == "3206199" and last[10] == "1825665"
        and any("ttOverwrites=66792" in f for f in last) and any("clean" in f for f in last))
X("X11 k18cal END third pin 3,206,199/1,825,665 ttOv=66,792 clean", ok11)

w = [l.split(",")[0] for l in open("raw-gate-passes.txt") if ",replay," in l and l.split(",")[9] == "1"]
wt = [l.split(",")[0] for l in open("raw-third.txt") if ",third," in l and l.split(",")[8] == "1"]
X("X12 zero WIN rows in all raws", not w and not wt, f"gate={w} third={wt}")

allok = all(r[9] == "3206199" and r[10] == "1825665" for r in kt)
X("X13 all %d k18cal third rows pin-consistent" % len(kt), allok)

print()
print("XCHECK:", "ALL PASS 13/13" if not fails else "FAILED " + str(fails))
sys.exit(1 if fails else 0)
