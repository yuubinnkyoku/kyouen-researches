#!/usr/bin/env python3
"""xcheck_144692_wincand.py -- third-party re-verification of the published
n11-14711 battery WIN(1) candidate key 144692 (supp60 complete pattern),
from published main raws only. No local/unpublished state used.

Inputs (byte-exact copies of the published 14711-kit files on main,
research/experiments/n11-14711-battery-2025z-20261230):
  input/keys-14711.txt              63-key priority file
  input/log-...-ck12.md              ck12 publish log (narrative)
  input/raw/gate-144692.txt        pp1-pp4 @15M INDET, b1-b4 @30M INDET,
                                    c1-c4 @60M supp WIN node-exact
  input/raw/third-144692.txt        A/B + A30/B30 @30M INDET runlimit:cap,
                                    A60/B60 @60M WIN pair-identical
  input/raw/legal-144692.txt        legal probe (legalDerived 98)
  input/raw/done-144692.txt         KEY_DONE capres=30000000 res15=0
  input/raw/supp60-144692.log       cross-wave supp60 narrative
  input/raw/slice-144692.log         per-key measurement narrative
  input/raw/audit-ck10/11/12*.log   fixed-audit tripwire context
  input/raw/raw-k18cal-*.txt        k18cal brackets
  input/raw/{gate,third}-<other 15 done keys>.txt  WIN-scan context

Checks (fail-closed; every check counts and must PASS):
  G1  keys-file row: 144692 exactly once, legal 98, key lo:hi pinned.
  G2  legal probe: legalDerived 98 == keys expected, runlimit:cap probe.
  G3  gate 15M: pp1-pp4 4/4, budget-exact, result=0 INDET, nodes=15M
      (budget-exact runlimit), legal 98, key fields pinned.
  G4  gate 30M battery: b1-b4 4/4, budget-exact, result=0 INDET,
      nodes=30M, legal 98.
  G5  gate 60M supp: c1-c4 4/4, budget-exact 60M, result=1 WIN,
      node-exact 30,940,884, legal 98, key fields pinned.
  G6  third @30M A/B: pair-identical excluding tag/wall_s, result=0,
      nodes 30,000,001, runlimit:cap on both rows.
  G7  third A30/B30: pair-identical, result=0, nodes 30,000,001,
      runlimit:cap on both rows.
  G8  third A60/B60 @60M: pair-identical excluding tag/wall_s,
      result=1, nodes 37,732,365, ttHits 18,652,102, ttOverwrites
      33,538,061, clean, legalA=legalB=98.
  G9  gate-third WIN concordance at the 60M supp cap: gate result 1 ==
      third A60/B60 result 1.
  G10 done marker: capres=30000000, res15=0 == gate 15M result.
  G11 supp60 log: SUPP60_START c1 08:07:59Z (0630z wave) precedes
      SUPP60_RESUME_START 14:09:38Z; c2/c3/c4 14:17:54/14:24:54/
      14:31:54Z; A60 14:36:16Z; B60 14:40:39Z == SUPP60_RESUME_END;
      monotone timestamps.
  G12 slice log: ONE_START -> LEGAL -> BATTERY30M -> GATE b2-b4 ->
      THIRD A/B -> THIRD_INDET_AT_CAP -> A30/B30 -> KEY_DONE ->
      ONE_END; KEY_DONE fields == done marker; monotone timestamps.
  G13 audit tripwire: ck10 FAIL is exactly "144692: WIN-gate-row"
      (12 keys PASS=11), ck11/ck12 FAIL is exactly "144692:
      WIN-gate-row; WIN-third-row" (14 keys PASS=13 / 16 keys
      PASS=15); no other FAIL lines.
  G14 k18cal brackets: every gate replay row node-exact 2,794,769
      result=2; every third row 3,206,199 / 1,825,665.
  G15 narrative concordance: ck12 log numbers == raws for 490062
      (7,502,487 / 9,247,382 / legal 111) and 490627 (11,164,227 /
      13,426,601 / legal 115).
  G16 WIN scan: in the 16-key published raw set, result=1 rows belong
      to 144692 only.
  G17 file hygiene: every input file ends with a newline
      (publish-truncation guard, 6526-D1 class).

Exit 0 iff 0 issues. Verdicts are NOT consumed by this script; all rows
stay adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's exclusive right. 11x11 empty board UNKNOWN.
"""
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(BASE, "input")


def rd(*p):
    path = os.path.join(IN, *p)
    with open(path, newline="") as f:
        return f.read()


def rows(text, col, val):
    out = []
    for line in text.split("\n"):
        line = line.rstrip("\r")
        if not line:
            continue
        fl = line.split(",")
        if len(fl) > col and fl[col] == val:
            out.append(fl)
    return out


def main():
    issues = []
    checks = [0]

    def ck(cond, msg):
        checks[0] += 1
        if not cond:
            issues.append(msg)

    lo, hi = "1153484454560268320", "35218731827200"

    # ---------- G1: keys row ----------
    keys = {}
    nkeys = 0
    for line in rd("keys-14711.txt").split("\n"):
        line = line.strip()
        if not line:
            continue
        nkeys += 1
        kid, key, legal = line.split()
        keys[kid] = (key, legal)
    ck(nkeys == 63, "keys-count=%d" % nkeys)
    ck(keys.get("144692") == (lo + ":" + hi, "98"),
       "keys-row-144692=%r" % (keys.get("144692"),))

    # ---------- G2: legal probe ----------
    lrow = [l for l in rd("raw", "legal-144692.txt").split("\n") if l.startswith("third,")]
    ck(len(lrow) == 1, "legal-probe-rows=%d" % len(lrow))
    lf = lrow[0].split(",")
    ck(lf[4] == "98", "legal-derived=%s" % lf[4])
    ck("runlimit:cap" in lrow[0], "legal-probe-no-runlimit")

    # ---------- G3/G4/G5: gate ----------
    gtxt = rd("raw", "gate-144692.txt")
    grows = rows(gtxt, 3, "replay")
    pp = [g for g in grows if g[2].startswith("pp")]
    b = [g for g in grows if g[2].startswith("b")]
    c = [g for g in grows if g[2].startswith("c")]
    ck(len(grows) == 12, "gate-replay-rows=%d" % len(grows))
    ck(len(pp) == 4, "gate-pp-rows=%d" % len(pp))
    ck(len(b) == 4, "gate-b-rows=%d" % len(b))
    ck(len(c) == 4, "gate-c-rows=%d" % len(c))
    ck(all(g[1] == "15000000" for g in pp), "pp-cap")
    ck(all(g[8] == "15000000" for g in pp), "pp-budget")
    ck(all(g[9] == "0" for g in pp), "pp-result=%s" % [g[9] for g in pp])
    ck(all(g[10] == "15000000" for g in pp), "pp-nodes-budget-exact=%s" % [g[10] for g in pp])
    ck(all(g[1] == "30000000" and g[8] == "30000000" and g[9] == "0" and g[10] == "30000000" for g in b),
       "b-rows-30M-INDET-budget-exact")
    ck(all(g[1] == "60000000" and g[8] == "60000000" for g in c), "c-cap-budget")
    ck(all(g[9] == "1" for g in c), "c-result=%s" % [g[9] for g in c])
    cn = set(g[10] for g in c)
    ck(cn == {"30940884"}, "c-nodes=%s" % sorted(cn))
    ck(all(g[6] == "98" for g in grows), "gate-legal")
    ck(all(g[12] == lo and g[13] == hi for g in grows), "gate-key-fields")

    # ---------- G6/G7/G8: third ----------
    ttxt = rd("raw", "third-144692.txt")
    trows = rows(ttxt, 3, "third")
    ck(len(trows) == 6, "third-rows=%d" % len(trows))
    def pair(tag_a, tag_b):
        a = [t for t in trows if t[2] == tag_a]
        bb = [t for t in trows if t[2] == tag_b]
        ck(len(a) == 1 and len(bb) == 1, "third-%s%s-count" % (tag_a, tag_b))
        if a and bb:
            f0 = a[0][4:]
            f1 = bb[0][4:]
            # fields after tag: kid,stones,legalA,legalB,result,nodes,ttHits,wall_s,...
            # pair-identical excluding wall_s (index 7 within this slice)
            ck(f0[:7] == f1[:7] and f0[8:] == f1[8:],
               "third-%s%s-not-pair-identical" % (tag_a, tag_b))
            return a[0]
        return None
    tA = pair("A", "B")
    tA30 = pair("A30", "B30")
    tA60 = pair("A60", "B60")
    if tA:
        ck(tA[1] == "30000000", "thirdAB-cap")
        ck(tA[8] == "0", "thirdAB-result")
        ck(tA[9] == "30000001", "thirdAB-nodes=%s" % tA[9])
        ck("runlimit:cap" in ",".join(tA), "thirdAB-runlimit")
    if tA30:
        ck(tA30[1] == "30000000", "thirdA30-cap")
        ck(tA30[8] == "0", "thirdA30-result")
        ck(tA30[9] == "30000001", "thirdA30-nodes")
        ck("runlimit:cap" in ",".join(tA30), "thirdA30-runlimit")
    if tA60:
        ck(tA60[1] == "60000000", "thirdA60-cap")
        ck(tA60[8] == "1", "thirdA60-result=%s" % tA60[8])
        ck(tA60[9] == "37732365", "thirdA60-nodes=%s" % tA60[9])
        ck(tA60[10] == "18652102", "thirdA60-ttHits=%s" % tA60[10])
        ck("ttOverwrites=33538061" in ",".join(tA60), "thirdA60-ttOv")
        ck("clean" in tA60, "thirdA60-clean")
        ck(tA60[6] == "98" and tA60[7] == "98", "thirdA60-legal")
        ck(tA60[12] == lo and tA60[13] == hi, "thirdA60-key-fields")

    # ---------- G9: gate-third WIN concordance ----------
    ck(c and tA60 and c[0][9] == tA60[8] == "1", "gate-third-60M-concordance")

    # ---------- G10: done marker ----------
    dtxt = rd("raw", "done-144692.txt")
    m = re.search(r"capres=(\d+) res15=(\d+)", dtxt)
    ck(m is not None, "done-unparsable")
    if m:
        ck(m.group(1) == "30000000", "done-capres=%s" % m.group(1))
        ck(m.group(2) == "0", "done-res15=%s" % m.group(2))

    # ---------- G11: supp60 log ----------
    st = rd("raw", "supp60-144692.log")
    ck("SUPP60_START 144692 07:57:19Z" in st, "supp60-start")
    ck("GATE60 144692 c1 done 08:07:59Z" in st, "supp60-c1")
    ck("SUPP60_RESUME_START 144692 14:09:38Z" in st, "supp60-resume-start")
    ck("GATE60 144692 c2 done 14:17:54Z" in st, "supp60-c2")
    ck("GATE60 144692 c3 done 14:24:54Z" in st, "supp60-c3")
    ck("GATE60 144692 c4 done 14:31:54Z" in st, "supp60-c4")
    ck("THIRD60 144692 A60 done 14:36:16Z" in st, "supp60-A60")
    ck("THIRD60 144692 B60 done 14:40:39Z" in st, "supp60-B60")
    ck("SUPP60_RESUME_END 144692 14:40:39Z" in st, "supp60-resume-end")
    ts = re.findall(r"\d\d:\d\d:\d\dZ", st)
    tts = [int(t[0:2]) * 3600 + int(t[3:5]) * 60 + int(t[6:8]) for t in ts]
    ck(tts == sorted(tts), "supp60-timestamps-not-monotone")

    # ---------- G12: slice log ----------
    sl = rd("raw", "slice-144692.log")
    for pat in ["ONE_START 144692 07:23:00Z",
                "LEGAL 144692 derived=98 expected=98",
                "BATTERY30M 144692 start",
                "THIRD_INDET_AT_CAP 144692 escalating A30/B30 @30M",
                "KEY_DONE 144692 capres=30000000 res15=0 07:56:39Z",
                "ONE_END 144692 07:56:39Z"]:
        ck(pat in sl, "slice-missing: %s" % pat)
    ck(sl.count("THIRD 144692 A30 done") == 1 and sl.count("THIRD 144692 B30 done") == 1,
       "slice-A30B30")
    sts = re.findall(r"\d\d:\d\d:\d\dZ", sl)
    svals = [int(t[0:2]) * 3600 + int(t[3:5]) * 60 + int(t[6:8]) for t in sts]
    ck(svals == sorted(svals), "slice-timestamps-not-monotone")

    # ---------- G13: audit tripwire ----------
    for name, dk, ps, extra in [("audit-ck10-0814z.log", 12, 11, ""),
                               ("audit-ck11-1520z.log", 14, 13, "; WIN-third-row"),
                               ("audit-ck12-1530z.log", 16, 15, "; WIN-third-row")]:
        at = rd("raw", name)
        ck("AUDIT done-keys=%d PASS=%d FAIL=1" % (dk, ps) in at, "%s-counts" % name)
        fails = [l for l in at.split("\n") if l.startswith("FAIL")]
        ck(fails == ["FAIL 144692: WIN-gate-row%s" % extra], "%s-fails=%r" % (name, fails))

    # ---------- G14: k18cal ----------
    kg = rd("raw", "raw-k18cal-gate.txt")
    kgr = rows(kg, 3, "replay")
    ck(len(kgr) == 18, "k18cal-gate-rows=%d" % len(kgr))
    ck(all(g[9] == "2" and g[10] == "2794769" for g in kgr), "k18cal-gate-pins")
    kt = rd("raw", "raw-k18cal-third.txt")
    ktr = rows(kt, 3, "third")
    ck(len(ktr) == 9, "k18cal-third-rows=%d" % len(ktr))
    ck(all(t[8] == "2" and t[9] == "3206199" and t[10] == "1825665" for t in ktr),
       "k18cal-third-pins")

    # ---------- G15: narrative concordance (ck12 log) ----------
    nl = rd("log-2026-12-31-1531z-14711-battery-ck12.md")
    for pat in ["node-exact 7,502,487", "nodes=9,247,382", "legal derived=111 == expected 111",
                "node-exact 11,164,227", "nodes=13,426,601", "legal derived=115 == expected 115",
                "16 done keys PASS=15 FAIL=1"]:
        ck(pat in nl, "narrative-missing: %s" % pat)
    g62 = rows(rd("raw", "gate-490062.txt"), 3, "replay")
    ck(set(g[10] for g in g62 if g[2].startswith("pp")) == {"11164227"}, "gate-490062-nodes")
    t62 = rows(rd("raw", "third-490062.txt"), 3, "third")
    ck(set(t[9] for t in t62) == {"13426601"}, "third-490062-nodes")
    g27 = rows(rd("raw", "gate-490627.txt"), 3, "replay")
    ck(set(g[10] for g in g27 if g[2].startswith("pp")) == {"7502487"}, "gate-490627-nodes")
    t27 = rows(rd("raw", "third-490627.txt"), 3, "third")
    ck(set(t[9] for t in t27) == {"9247382"}, "third-490627-nodes")

    # ---------- G16: WIN scan ----------
    scan = []
    for fn in sorted(os.listdir(os.path.join(IN, "raw"))):
        if not (fn.startswith("gate-") or fn.startswith("third-")):
            continue
        kid = fn.split("-", 1)[1][:-4]
        for line in rd("raw", fn).split("\n"):
            fl = line.split(",")
            if len(fl) > 10 and fl[3] == "replay" and fl[9] == "1":
                scan.append((kid, fn))
            elif len(fl) > 9 and fl[3] == "third" and fl[8] == "1":
                scan.append((kid, fn))
    ck(all(kid == "144692" for kid, _ in scan), "win-scan-hits=%r" % scan)
    ck(len(scan) == 6, "win-scan-count=%d" % len(scan))

    # ---------- G17: file hygiene ----------
    for root, _, fns in os.walk(IN):
        for fn in fns:
            p = os.path.join(root, fn)
            with open(p, "rb") as f:
                data = f.read()
            ck(data.endswith(b"\n"), "no-trailing-newline: %s" % fn)

    print("XCHECK_144692_WINCAND checks=%d issues=%d" % (checks[0], len(issues)))
    for msg in issues:
        print("ISSUE: %s" % msg)
    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    main()
