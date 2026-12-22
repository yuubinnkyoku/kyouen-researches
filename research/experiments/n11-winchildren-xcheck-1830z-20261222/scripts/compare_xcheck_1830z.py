#!/usr/bin/env python3
"""compare_xcheck_1830z.py -- field-level cross-host comparison for the
1830z winchildren xcheck (753380 / 873840 / 873751).

Compares this host's fresh-cold raws (output/raw/) against the published
closure raws (input/published/) field by field:
  gate rows (pp1..pp4): all fields except wall_s (index 11) must match.
  third rows (A/B): all fields except tag (index 2) and wall_s (index 11)
  must match -- this includes nodes, ttHits, ttOverwrites, quads,
  memoPower, clean, legal, legalD, result.
Prints one PASS/FAIL line per check and a final total; exit 1 on any FAIL.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "output", "raw")
PUB = os.path.join(ROOT, "input", "published")

KIDS = ["753380", "873840", "873751"]
P = F = 0


def check(ok, label):
    global P, F
    print(("PASS " if ok else "FAIL ") + label)
    if ok:
        P += 1
    else:
        F += 1


def rows(path, kind):
    out = []
    for line in open(path):
        p = line.rstrip("\n").split(",")
        if kind == "gate" and len(p) >= 4 and p[3] == "replay":
            out.append(p)
        if kind == "third" and len(p) > 12 and p[3] == "third":
            out.append(p)
    return out


for kid in KIDS:
    pub_g = rows(os.path.join(PUB, "gate-%s.txt" % kid), "gate")
    loc_g = rows(os.path.join(RAW, "gate-%s.txt" % kid), "gate")
    check(len(pub_g) == 4 and len(loc_g) == 4,
          "gate row counts %s pub=%d loc=%d" % (kid, len(pub_g), len(loc_g)))
    for i in range(min(len(pub_g), len(loc_g))):
        a, b = pub_g[i], loc_g[i]
        same = a[:11] == b[:11] and a[12:] == b[12:]
        check(same, "gate %s %s full-row match (excl wall_s): "
              "pub_nodes=%s loc_nodes=%s res=%s/%s"
              % (kid, a[2], a[10], b[10], a[9], b[9]))
    pub_t = rows(os.path.join(PUB, "third-%s.txt" % kid), "third")
    loc_t = rows(os.path.join(RAW, "third-%s.txt" % kid), "third")
    check(len(pub_t) == 2 and len(loc_t) == 2,
          "third row counts %s pub=%d loc=%d" % (kid, len(pub_t), len(loc_t)))
    strip = lambda r: r[:2] + r[3:11] + r[12:]
    for i in range(min(len(pub_t), len(loc_t))):
        a, b = pub_t[i], loc_t[i]
        same = strip(a) == strip(b)
        check(same, "third %s %s full-row match (excl tag+wall_s): "
              "pub nodes=%s ttHits=%s %s | loc nodes=%s ttHits=%s %s"
              % (kid, a[2], a[9], a[10], a[16], b[9], b[10], b[16]))

print()
print("CROSS-HOST XCHECK TOTAL: %d PASS / %d FAIL" % (P, F))
sys.exit(1 if F else 0)
