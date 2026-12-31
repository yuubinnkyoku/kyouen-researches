#!/usr/bin/env python3
"""xcheck_20116_wincand.py -- third-party re-verification of the published
n11-20116 battery WIN(1) candidates, keys 556613 (dual {16635, 20116}
p143) and 634916 (dual {18958, 20116} p145), plus the LOSS(2) context
key 655221 (dual {19659, 20116} p144), from published main raws only.
No local/unpublished state used.

The 20116 battery is STOPPED at 3/63 (STOP_AT_WIN fired on its first
key 556613; the marker-race launch 634916 then also resolved WIN(1) at
15M; ck1/ck2 published by the 1700z lane, commits 76abee56 /
ec9b3298); chain-owner adjudication of both WIN candidates is
pending. This xcheck does NOT consume the verdicts: it re-verifies
the published evidence package so the adjudication decision can rest
on independently checked raws. Precedents: the 15540 524576 xcheck
(105/0, 1455z lane), the 14711 144692 xcheck (130/0, 1555z lane) and
the 16081 542699 xcheck (204/0, 1700z lane, 6e537b88). This is the
first two-WIN-candidate xcheck in the series.

Inputs (byte-exact copies of the published 20116-kit files on main,
research/experiments/n11-20116-battery-1700z-20261231, fetched from
main HEAD of this xcheck session; the source kit MANIFEST-sha256 is
START-era and does not pin the ck1/ck2 raws, so input fidelity is
verified by fetch-back against the main tree at publish time -- see
the log entry):
  input/keys-20116.txt            63-key priority file (sha256 pinned
                                  in claim.md: 9dcaf5b1...)
  input/claim-20116.md            kit claim (stake narrative)
  input/ck1-log-20116.md          ck1 publish log (WIN-candidate 1)
  input/ck2-log-20116.md          ck2 publish log (WIN-candidate 2 +
                                  context LOSS key)
  input/perkey/*                  per-key raws for 556613 / 634916 /
                                  655221 (gate/third/legal/done/slice),
                                  stop-first-win.txt, audit-ck1/ck2
                                  logs, runner-r1 log
  input/k18cal/raw-k18cal-*.txt   k18cal START bracket
  input/k18cal/k18cal-start-1700z.log

Checks (fail-closed; every check counts and must PASS):
  G1  keys-file rows: 63 keys; 556613 / 634916 / 655221 each exactly
      once with legal 96 and pinned key fields; keys sha256 pinned.
  G2  legal probes: legalDerived == 96 for all 3 keys, runlimit:cap
      probe, key fields pinned.
  G3  gate 556613: pp1-pp4 @15M 4/4, budget exact, result=1 (WIN at
      15M, no 30M battery rows), node-exact 3,437,913, legal 96
      every row, key fields pinned, one replay row per pass.
  G4  third 556613: A/B pair @15M, pair-identical excluding tag and
      wall_s, result=1, nodes 4,028,218, ttHits 2,066,348,
      ttOverwrites 307,348, clean, legalA=legalB=96.
  G5  gate-third WIN concordance for 556613: same resolving cap 15M,
      same result 1; done marker capres=15000000 res15=1.
  G6  stop-first-win: single STOP_FIRST_WIN 556613 line, timestamp
      == done-marker timestamp (STOP_AT_WIN protocol honored; the
      published file is the ck1-era runner-level snapshot -- the
      slice-level marker of the second WIN candidate lives in its
      slice log, see G12 and NOTES).
  G7  slice log 556613: full ONE_START -> ... -> ONE_END sequence,
      no 30M battery / no third escalation (consistent with res15=1),
      monotone order.
  G8  gate 634916: pp1-pp4 @15M 4/4, budget exact, result=1, no
      battery rows, node-exact 6,373,924, legal 96 every row.
  G9  third 634916: A/B pair @15M pair-identical, result=1, nodes
      7,474,851, ttHits 3,894,186, ttOverwrites 3,281,353, clean.
  G10 gate-third WIN concordance for 634916; done marker
      capres=15000000 res15=1; slice log carries the slice-level
      STOP_FIRST_WIN 634916 line with timestamp == done marker (the
      measure script's tee -a slice-level marker; the runner-level
      stop-first-win.txt on main is the ck1 snapshot and correctly
      does not contain it).
  G11 slice log 634916: full ONE_START -> ... -> ONE_END sequence,
      ONE_START second == the runner's race-launch second 17:01:50Z,
      no battery / no escalation.
  G12 context key 655221: 15M gate 4/4 node-exact 13,326,404
      result=2; third A/B @15M INDET budget-exact 15,000,001
      runlimit:cap pair-identical -> A30/B30 @30M pair-identical
      result=2 nodes 15,698,928 ttHits 8,424,571 ttOverwrites
      11,504,624 clean (third-escalation record, A30 result ==
      gate result); done capres=15000000 res15=2; slice sequence
      with THIRD_INDET_AT_CAP escalation, no STOP_FIRST_WIN line.
  G13 runner log: SLICE_START -> first-wave launches 556613 +
      655221 -> race launch 634916 at the stop-marker second
      17:01:50Z -> STOP_AT_WIN_PRESENT 17:01:50Z -> SLICE_END
      17:12:43Z done=3/63 elapsed=864 (race disclosure concordant,
      16081 ck1 542602 / 15540 ck1 524382 precedent); 3 launches,
      maxpar 2.
  G14 audit tripwires: ck1 FAIL is exactly the 556613
      WIN-gate-row/WIN-third-row tripwire, 1 key PASS=0 FAIL=1,
      REMAINING 62 (contains 634916+655221, not 556613); ck2 FAILs
      are exactly 556613 and 634916, PASS line for 655221
      (capres=15000000 res15=2 result=2 nodes=13326404), 3 keys
      PASS=1 FAIL=2, REMAINING 60 (contains none of the 3).
  G15 WIN scan: in the 3-key published raw set, result=1 rows belong
      to 556613 and 634916 only (4 gate + 2 third each, 12 rows).
  G16 k18cal START bracket: gate pp1/pp2 node-exact 2,794,769
      result=2 legal 88; third 3,206,199 / ttHits 1,825,665 /
      ttOverwrites 66,792 clean; K18CAL_START 16:58:16Z.
  G17 narrative concordance: ck1 log numbers == raws (3,437,913 /
      4,028,218 / 2,066,348 / 307,348 / legal 96 / 17:01:50Z /
      {16635, 20116} p143 / 3m31s / race disclosure 634916+665386);
      ck2 log numbers == raws (6,373,924 / 7,474,851 / 3,894,186 /
      3,281,353 / 13,326,404 / 15,698,928 / 8,424,571 / 11,504,624 /
      10,805,686 / 15,000,001 / SLICE_END 17:12:43Z / 3/63 /
      elapsed 864 / PASS=1 FAIL=2 / duals {18958, 20116} p145 and
      {19659, 20116} p144); claim.md pins 556613 / 16635 /
      STOP_AT_WIN / viable_rank 234 / keys sha256 9dcaf5b1 /
      k18cal pins. Wall_s figures are non-deterministic and excluded
      from narrative concordance.
  G18 file hygiene: every input file ends with a newline, no NUL
      bytes (publish-truncation guard, 6526-D1 class).

Exit 0 iff 0 issues. Verdicts are NOT consumed by this script; all rows
stay adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's exclusive right. 11x11 empty board UNKNOWN.
"""
import hashlib
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(BASE, "input")

WIN1 = "556613"
WIN2 = "634916"
CTX = "655221"
KEYS = {
    WIN1: ("1152921504607895552", "131168", "96"),
    WIN2: ("1152921504607895552", "67239968", "96"),
    CTX: ("1152921504607895552", "196640", "96"),
}
KEYS_SHA = "9dcaf5b1fa61ea800b0fdd1d4b8c5e1b95cb3a2c1b68101900c52b5bf82b855c"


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


def norm(t):
    return tuple(t[:2] + t[3:11] + t[12:])


def seq_check(ck, text, seq, label):
    pos = -1
    for s in seq:
        idx = text.find(s, pos + 1)
        ck(idx > pos, "%s-seq-missing/unordered: %s" % (label, s))
        if idx > pos:
            pos = idx


def main():
    issues = []
    checks = [0]

    def ck(cond, msg):
        checks[0] += 1
        if not cond:
            issues.append(msg)

    # ---------- G1: keys rows ----------
    keys = {}
    nkeys = 0
    for line in rd("keys-20116.txt").split("\n"):
        line = line.strip()
        if not line:
            continue
        nkeys += 1
        kid, key, legal = line.split()
        ck(kid not in keys, "keys-dup-%s" % kid)
        keys[kid] = (key, legal)
    ck(nkeys == 63, "keys-count=%d" % nkeys)
    for kid, (lo, hi, legal) in KEYS.items():
        ck(keys.get(kid) == (lo + ":" + hi, legal),
           "keys-row-%s=%r" % (kid, keys.get(kid)))
    with open(os.path.join(IN, "keys-20116.txt"), "rb") as f:
        kdata = f.read()
    ck(hashlib.sha256(kdata).hexdigest() == KEYS_SHA, "keys-sha256-mismatch")

    # ---------- G2: legal probes ----------
    for kid, (lo, hi, legal) in KEYS.items():
        ltxt = rd("perkey", "legal-%s.txt" % kid)
        lrow = [l for l in ltxt.split("\n") if l.startswith("third,")]
        ck(len(lrow) == 1, "legal-probe-rows-%s=%d" % (kid, len(lrow)))
        lf = lrow[0].split(",")
        ck(lf[1] == kid, "legal-probe-kid-%s" % kid)
        ck(lf[4] == legal, "legal-derived-%s=%s" % (kid, lf[4]))
        ck("runlimit:cap" in lrow[0], "legal-probe-no-runlimit-%s" % kid)
        ck(lf[9] == lo and lf[10] == hi, "legal-key-fields-%s" % kid)

    # ---------- G3: gate 556613 ----------
    g1txt = rd("perkey", "gate-%s.txt" % WIN1)
    g1 = rows(g1txt, 3, "replay")
    pp1 = [g for g in g1 if g[2].startswith("pp")]
    b1 = [g for g in g1 if g[2].startswith("b")]
    ck(len(g1) == 4, "gate-%s-rows=%d" % (WIN1, len(g1)))
    ck(len(pp1) == 4, "gate-pp-rows-%s=%d" % (WIN1, len(pp1)))
    ck(len(b1) == 0, "gate-battery-rows-unexpected-%s=%d" % (WIN1, len(b1)))
    ck({g[2] for g in pp1} == {"pp1", "pp2", "pp3", "pp4"}, "gate-pp-tags-%s" % WIN1)
    ck(all(g[1] == "15000000" for g in pp1), "gate-cap-not-15M-%s" % WIN1)
    ck(all(g[8] == "15000000" for g in pp1), "gate-budget-not-exact-%s" % WIN1)
    ck(all(g[9] == "1" for g in pp1), "gate-result-not-1-%s=%s" % (WIN1, [g[9] for g in pp1]))
    ck({g[10] for g in pp1} == {"3437913"}, "gate-nodes-%s=%s" % (WIN1, sorted({g[10] for g in pp1})))
    ck(all(g[6] == "96" for g in pp1), "gate-legal-mismatch-%s" % WIN1)
    ck(all(g[12] == KEYS[WIN1][0] and g[13] == KEYS[WIN1][1] for g in pp1), "gate-key-fields-%s" % WIN1)
    ck(all(g[5] == "5" and g[7] == "0" for g in pp1), "gate-stones/is_or-%s" % WIN1)
    for tag in ["pp1", "pp2", "pp3", "pp4"]:
        ck(g1txt.count("," + tag + ",replay,") == 1, "gate-replay-row-dup/missing-%s:%s" % (WIN1, tag))

    # ---------- G4: third 556613 ----------
    t1txt = rd("perkey", "third-%s.txt" % WIN1)
    t1 = rows(t1txt, 3, "third")
    ab1 = [t for t in t1 if t[2] in ("A", "B")]
    ck(len(t1) == 2, "third-%s-rows=%d" % (WIN1, len(t1)))
    ck(len(ab1) == 2 and {t[2] for t in ab1} == {"A", "B"}, "third-AB-rows-%s=%d" % (WIN1, len(ab1)))
    ck(all(t[1] == "15000000" for t in ab1), "third-cap-not-15M-%s" % WIN1)
    ck(len({norm(t) for t in ab1}) == 1, "third-AB-not-pair-identical-%s" % WIN1)
    ck(all(t[8] == "1" for t in ab1), "third-result-not-1-%s" % WIN1)
    ck(all(t[9] == "4028218" for t in ab1), "third-nodes-%s=%s" % (WIN1, [t[9] for t in ab1]))
    ck(all(t[10] == "2066348" for t in ab1), "third-ttHits-%s=%s" % (WIN1, [t[10] for t in ab1]))
    ck(all("ttOverwrites=307348" in t[16] for t in ab1), "third-ttOverwrites-%s" % WIN1)
    ck(all(t[14] == "clean" for t in ab1), "third-not-clean-%s" % WIN1)
    ck(all(t[6] == "96" and t[7] == "96" for t in ab1), "third-legal-fields-%s" % WIN1)
    ck(all(t[12] == KEYS[WIN1][0] and t[13] == KEYS[WIN1][1] for t in ab1), "third-key-fields-%s" % WIN1)

    # ---------- G5: concordance + done 556613 ----------
    ck({g[9] for g in pp1} == {t[8] for t in ab1} == {"1"}, "gate-third-result-discord-%s" % WIN1)
    ck({g[1] for g in pp1} == {t[1] for t in ab1}, "gate-third-cap-discord-%s" % WIN1)
    d1 = rd("perkey", "done-%s.txt" % WIN1)
    ck("KEY_DONE %s capres=15000000 res15=1" % WIN1 in d1, "done-marker-%s=%r" % (WIN1, d1))

    # ---------- G6: stop-first-win ----------
    stxt = rd("perkey", "stop-first-win.txt")
    slines = [l for l in stxt.split("\n") if l.strip()]
    ck(len(slines) == 1, "stop-first-win-lines=%d" % len(slines))
    ck(slines[0].startswith("STOP_FIRST_WIN %s " % WIN1), "stop-first-win-line=%r" % slines[0])
    d1_ts = [w for w in d1.split() if w.endswith("Z")][0]
    ck(slines[0].split()[2] == d1_ts, "stop-vs-done-timestamp")
    ck(WIN2 not in stxt, "stop-first-win-contains-second-win (ck1-snapshot invariant)")

    # ---------- G7: slice log 556613 ----------
    s1 = rd("perkey", "slice-%s.log" % WIN1)
    seq_check(ck, s1, [
        "ONE_START %s" % WIN1,
        "LEGAL %s derived=96 expected=96" % WIN1,
        "GATE %s pp1 done" % WIN1, "GATE %s pp2 done" % WIN1,
        "GATE %s pp3 done" % WIN1, "GATE %s pp4 done" % WIN1,
        "THIRD %s A done" % WIN1, "THIRD %s B done" % WIN1,
        "KEY_DONE %s capres=15000000 res15=1" % WIN1,
        "STOP_FIRST_WIN %s" % WIN1,
        "ONE_END %s" % WIN1,
    ], "slice-%s" % WIN1)
    ck("BATTERY30M" not in s1, "slice-unexpected-battery30m-%s" % WIN1)
    ck("THIRD_INDET_AT_CAP" not in s1, "slice-unexpected-escalation-%s" % WIN1)

    # ---------- G8: gate 634916 ----------
    g2txt = rd("perkey", "gate-%s.txt" % WIN2)
    g2 = rows(g2txt, 3, "replay")
    pp2 = [g for g in g2 if g[2].startswith("pp")]
    b2 = [g for g in g2 if g[2].startswith("b")]
    ck(len(g2) == 4, "gate-%s-rows=%d" % (WIN2, len(g2)))
    ck(len(pp2) == 4, "gate-pp-rows-%s=%d" % (WIN2, len(pp2)))
    ck(len(b2) == 0, "gate-battery-rows-unexpected-%s=%d" % (WIN2, len(b2)))
    ck({g[2] for g in pp2} == {"pp1", "pp2", "pp3", "pp4"}, "gate-pp-tags-%s" % WIN2)
    ck(all(g[1] == "15000000" and g[8] == "15000000" for g in pp2), "gate-cap/budget-%s" % WIN2)
    ck(all(g[9] == "1" for g in pp2), "gate-result-not-1-%s=%s" % (WIN2, [g[9] for g in pp2]))
    ck({g[10] for g in pp2} == {"6373924"}, "gate-nodes-%s=%s" % (WIN2, sorted({g[10] for g in pp2})))
    ck(all(g[6] == "96" for g in pp2), "gate-legal-mismatch-%s" % WIN2)
    ck(all(g[12] == KEYS[WIN2][0] and g[13] == KEYS[WIN2][1] for g in pp2), "gate-key-fields-%s" % WIN2)
    ck(all(g[5] == "5" and g[7] == "0" for g in pp2), "gate-stones/is_or-%s" % WIN2)
    for tag in ["pp1", "pp2", "pp3", "pp4"]:
        ck(g2txt.count("," + tag + ",replay,") == 1, "gate-replay-row-dup/missing-%s:%s" % (WIN2, tag))

    # ---------- G9: third 634916 ----------
    t2txt = rd("perkey", "third-%s.txt" % WIN2)
    t2 = rows(t2txt, 3, "third")
    ab2 = [t for t in t2 if t[2] in ("A", "B")]
    ck(len(t2) == 2, "third-%s-rows=%d" % (WIN2, len(t2)))
    ck(len(ab2) == 2 and {t[2] for t in ab2} == {"A", "B"}, "third-AB-rows-%s=%d" % (WIN2, len(ab2)))
    ck(all(t[1] == "15000000" for t in ab2), "third-cap-not-15M-%s" % WIN2)
    ck(len({norm(t) for t in ab2}) == 1, "third-AB-not-pair-identical-%s" % WIN2)
    ck(all(t[8] == "1" for t in ab2), "third-result-not-1-%s" % WIN2)
    ck(all(t[9] == "7474851" for t in ab2), "third-nodes-%s=%s" % (WIN2, [t[9] for t in ab2]))
    ck(all(t[10] == "3894186" for t in ab2), "third-ttHits-%s=%s" % (WIN2, [t[10] for t in ab2]))
    ck(all("ttOverwrites=3281353" in t[16] for t in ab2), "third-ttOverwrites-%s" % WIN2)
    ck(all(t[14] == "clean" for t in ab2), "third-not-clean-%s" % WIN2)
    ck(all(t[6] == "96" and t[7] == "96" for t in ab2), "third-legal-fields-%s" % WIN2)
    ck(all(t[12] == KEYS[WIN2][0] and t[13] == KEYS[WIN2][1] for t in ab2), "third-key-fields-%s" % WIN2)

    # ---------- G10: concordance + done 634916 ----------
    ck({g[9] for g in pp2} == {t[8] for t in ab2} == {"1"}, "gate-third-result-discord-%s" % WIN2)
    ck({g[1] for g in pp2} == {t[1] for t in ab2}, "gate-third-cap-discord-%s" % WIN2)
    d2 = rd("perkey", "done-%s.txt" % WIN2)
    ck("KEY_DONE %s capres=15000000 res15=1" % WIN2 in d2, "done-marker-%s=%r" % (WIN2, d2))
    d2_ts = [w for w in d2.split() if w.endswith("Z")][0]

    # ---------- G11: slice log 634916 ----------
    s2 = rd("perkey", "slice-%s.log" % WIN2)
    seq_check(ck, s2, [
        "ONE_START %s" % WIN2,
        "LEGAL %s derived=96 expected=96" % WIN2,
        "GATE %s pp1 done" % WIN2, "GATE %s pp2 done" % WIN2,
        "GATE %s pp3 done" % WIN2, "GATE %s pp4 done" % WIN2,
        "THIRD %s A done" % WIN2, "THIRD %s B done" % WIN2,
        "KEY_DONE %s capres=15000000 res15=1" % WIN2,
        "STOP_FIRST_WIN %s" % WIN2,
        "ONE_END %s" % WIN2,
    ], "slice-%s" % WIN2)
    ck("BATTERY30M" not in s2, "slice-unexpected-battery30m-%s" % WIN2)
    ck("THIRD_INDET_AT_CAP" not in s2, "slice-unexpected-escalation-%s" % WIN2)
    m2 = [l for l in s2.split("\n") if l.startswith("STOP_FIRST_WIN %s " % WIN2)]
    ck(len(m2) == 1, "slice-stop-marker-rows-%s=%d" % (WIN2, len(m2)))
    if len(m2) == 1:
        ck(m2[0].split()[2] == d2_ts, "slice-stop-vs-done-timestamp-%s" % WIN2)
    o2 = [l for l in s2.split("\n") if l.startswith("ONE_START %s " % WIN2)]
    ck(len(o2) == 1 and o2[0].split()[2] == "17:01:50Z",
       "slice-one-start-second-%s=%r" % (WIN2, o2))

    # ---------- G12: context key 655221 ----------
    g3 = rows(rd("perkey", "gate-%s.txt" % CTX), 3, "replay")
    pp3 = [g for g in g3 if g[2].startswith("pp")]
    ck(len(g3) == 4 and len(pp3) == 4, "%s-gate-rows=%d/%d" % (CTX, len(g3), len(pp3)))
    ck({g[9] for g in pp3} == {"2"}, "%s-gate-result" % CTX)
    ck({g[10] for g in pp3} == {"13326404"}, "%s-gate-nodes" % CTX)
    ck(all(g[1] == "15000000" and g[8] == "15000000" for g in pp3), "%s-gate-cap/budget" % CTX)
    ck(all(g[6] == "96" for g in g3), "%s-gate-legal" % CTX)
    ck(all(g[12] == KEYS[CTX][0] and g[13] == KEYS[CTX][1] for g in g3), "%s-gate-key-fields" % CTX)
    t3 = rows(rd("perkey", "third-%s.txt" % CTX), 3, "third")
    ab3 = [t for t in t3 if t[2] in ("A", "B") and t[1] == "15000000"]
    esc3 = [t for t in t3 if t[2] in ("A30", "B30")]
    ck(len(t3) == 4, "%s-third-rows=%d" % (CTX, len(t3)))
    ck(len(ab3) == 2, "%s-third-AB-rows=%d" % (CTX, len(ab3)))
    ck(len(esc3) == 2, "%s-A30B30-rows=%d" % (CTX, len(esc3)))
    if len(ab3) == 2:
        ck(len({norm(t) for t in ab3}) == 1, "%s-third-AB-pair-identity" % CTX)
        ck(all(t[8] == "0" for t in ab3), "%s-third-AB-indet" % CTX)
        ck(all(t[9] == "15000001" for t in ab3), "%s-third-AB-budget-exact" % CTX)
        ck(all("runlimit:cap" in t[14] for t in ab3), "%s-third-AB-runlimit" % CTX)
        ck(all("ttOverwrites=10805686" in t[16] for t in ab3), "%s-third-AB-ttOv" % CTX)
    if len(esc3) == 2:
        ck(len({norm(t) for t in esc3}) == 1, "%s-A30B30-pair-identity" % CTX)
        ck(all(t[8] == "2" for t in esc3), "%s-A30B30-result" % CTX)
        ck(all(t[9] == "15698928" for t in esc3), "%s-A30B30-nodes" % CTX)
        ck(all(t[10] == "8424571" for t in esc3), "%s-A30B30-ttHits" % CTX)
        ck(all("ttOverwrites=11504624" in t[16] for t in esc3), "%s-A30B30-ttOv" % CTX)
        ck(all(t[14] == "clean" for t in esc3), "%s-A30B30-clean" % CTX)
        ck(all(t[1] == "30000000" for t in esc3), "%s-A30B30-cap" % CTX)
    ck({t[8] for t in esc3} == {g[9] for g in pp3} if esc3 else False,
       "%s-A30-result-vs-gate" % CTX)
    d3 = rd("perkey", "done-%s.txt" % CTX)
    ck("KEY_DONE %s capres=15000000 res15=2" % CTX in d3, "%s-done-marker" % CTX)
    d3_ts = [w for w in d3.split() if w.endswith("Z")][0]
    s3 = rd("perkey", "slice-%s.log" % CTX)
    seq_check(ck, s3, [
        "ONE_START %s" % CTX,
        "LEGAL %s derived=96 expected=96" % CTX,
        "GATE %s pp1 done" % CTX, "GATE %s pp2 done" % CTX,
        "GATE %s pp3 done" % CTX, "GATE %s pp4 done" % CTX,
        "THIRD %s A done" % CTX, "THIRD %s B done" % CTX,
        "THIRD_INDET_AT_CAP %s escalating A30/B30 @30M" % CTX,
        "THIRD %s A30 done" % CTX, "THIRD %s B30 done" % CTX,
        "KEY_DONE %s capres=15000000 res15=2" % CTX,
        "ONE_END %s" % CTX,
    ], "slice-%s" % CTX)
    ck("BATTERY30M" not in s3, "%s-slice-unexpected-battery30m" % CTX)
    ck("STOP_FIRST_WIN" not in s3, "%s-slice-unexpected-stop-marker" % CTX)

    # ---------- G13: runner log ----------
    rlog = rd("perkey", "runner-r1-1700z.log")
    seq_check(ck, rlog, [
        "P20116_SLICE_START 16:58:19Z budget=100000 maxpar=2",
        "P20116_LAUNCH %s 16:58:19Z" % WIN1,
        "P20116_LAUNCH %s 16:58:19Z" % CTX,
        "P20116_LAUNCH %s 17:01:50Z" % WIN2,
        "P20116_STOP_AT_WIN_PRESENT 17:01:50Z",
        "P20116_SLICE_END 17:12:43Z done=3/63 elapsed=864",
    ], "runner")
    ck(rlog.count("P20116_LAUNCH") == 3, "runner-launch-count")
    ck("maxpar=2" in rlog, "runner-maxpar")
    ck("P20116_BUDGET_STOP" not in rlog, "runner-unexpected-budget-stop")
    ck(d3_ts == "17:12:43Z", "ctx-done-ts-vs-slice-end")

    # ---------- G14: audit tripwires ----------
    a1 = rd("perkey", "audit-ck1-1705z.log")
    a2 = rd("perkey", "audit-ck2-1713z.log")
    ck("FAIL %s: WIN-gate-row; WIN-third-row" % WIN1 in a1, "ck1-tripwire-line")
    ck("AUDIT done-keys=1 PASS=0 FAIL=1" in a1, "ck1-audit-summary")
    ck("REMAINING 62 keys:" in a1, "ck1-remaining-count")
    rem1 = a1.split("REMAINING 62 keys:")[1].split()
    ck(WIN2 in rem1 and CTX in rem1 and WIN1 not in rem1, "ck1-remaining-membership")
    ck(len(rem1) == 62, "ck1-remaining-len=%d" % len(rem1))
    ck("FAIL %s: WIN-gate-row; WIN-third-row" % WIN1 in a2, "ck2-tripwire-line-1")
    ck("FAIL %s: WIN-gate-row; WIN-third-row" % WIN2 in a2, "ck2-tripwire-line-2")
    ck("PASS %s capres=15000000 res15=2 result=2 nodes=13326404" % CTX in a2,
       "ck2-pass-%s" % CTX)
    ck("AUDIT done-keys=3 PASS=1 FAIL=2" in a2, "ck2-audit-summary")
    ck("REMAINING 60 keys:" in a2, "ck2-remaining-count")
    rem2 = a2.split("REMAINING 60 keys:")[1].split()
    ck(WIN1 not in rem2 and WIN2 not in rem2 and CTX not in rem2, "ck2-remaining-membership")
    ck(len(rem2) == 60, "ck2-remaining-len=%d" % len(rem2))
    ck(set(rem1) - set(rem2) == {WIN2, CTX}, "ck1-ck2-remaining-delta")

    # ---------- G15: WIN scan ----------
    win_rows = []
    for kid in KEYS:
        for g in rows(rd("perkey", "gate-%s.txt" % kid), 3, "replay"):
            if g[9] == "1":
                win_rows.append(("gate", kid, g[2]))
        for t in rows(rd("perkey", "third-%s.txt" % kid), 3, "third"):
            if t[8] == "1":
                win_rows.append(("third", kid, t[2]))
    ck(all(w[1] in (WIN1, WIN2) for w in win_rows),
       "win-rows-outside-candidates=%r" % win_rows)
    ck(len(win_rows) == 12, "win-row-count=%d" % len(win_rows))
    ck({(w[0], w[1], w[2]) for w in win_rows} == {
        ("gate", WIN1, "pp1"), ("gate", WIN1, "pp2"), ("gate", WIN1, "pp3"), ("gate", WIN1, "pp4"),
        ("third", WIN1, "A"), ("third", WIN1, "B"),
        ("gate", WIN2, "pp1"), ("gate", WIN2, "pp2"), ("gate", WIN2, "pp3"), ("gate", WIN2, "pp4"),
        ("third", WIN2, "A"), ("third", WIN2, "B"),
    }, "win-row-tags=%r" % win_rows)

    # ---------- G16: k18cal bracket ----------
    kg = rows(rd("k18cal", "raw-k18cal-gate.txt"), 3, "replay")
    ck(len(kg) == 2, "k18cal-gate-rows=%d" % len(kg))
    ck(all(g[0] == "k18cal" for g in kg), "k18cal-gate-kid")
    ck(all(g[9] == "2" for g in kg), "k18cal-gate-result")
    ck({g[10] for g in kg} == {"2794769"}, "k18cal-gate-nodes")
    ck(all(g[6] == "88" for g in kg), "k18cal-gate-legal")
    ck(all(g[1] == "15000000" and g[8] == "15000000" for g in kg), "k18cal-gate-cap/budget")
    kt = rows(rd("k18cal", "raw-k18cal-third.txt"), 3, "third")
    ck(len(kt) == 1, "k18cal-third-rows=%d" % len(kt))
    ck(all(t[8] == "2" for t in kt), "k18cal-third-result")
    ck({t[9] for t in kt} == {"3206199"}, "k18cal-third-nodes")
    ck({t[10] for t in kt} == {"1825665"}, "k18cal-third-ttHits")
    ck(all("ttOverwrites=66792" in t[16] for t in kt), "k18cal-third-ttOv")
    ck(all(t[14] == "clean" for t in kt), "k18cal-third-clean")
    ck(all(t[6] == "88" and t[7] == "88" for t in kt), "k18cal-third-legal")
    kstart = rd("k18cal", "k18cal-start-1700z.log")
    ck("K18CAL_START 16:58:16Z" in kstart, "k18cal-start-line")

    # ---------- G17: narrative concordance ----------
    ck1 = rd("ck1-log-20116.md")
    for tok in ["3,437,913", "4,028,218", "2,066,348", "ttOverwrites=307348",
                "legal 96", "17:01:50Z", "{16635, 20116} p143",
                "STOP_FIRST_WIN marker written 17:01:50Z",
                "3m31s", "634916", "665386", "STOP_AT_WIN"]:
        ck(tok in ck1, "ck1-narrative-missing: %s" % tok)
    ck2 = rd("ck2-log-20116.md")
    for tok in ["6,373,924", "7,474,851", "3,894,186", "3,281,353",
                "13,326,404", "15,698,928", "8,424,571", "11,504,624",
                "10,805,686", "15,000,001", "17:08:52Z", "17:12:43Z",
                "SLICE_END 17:12:43Z", "3/63", "elapsed=864",
                "PASS=1 FAIL=2", "7m02s", "14m24s",
                "{18958, 20116} p145", "{19659, 20116} p144"]:
        ck(tok in ck2, "ck2-narrative-missing: %s" % tok)
    claim = rd("claim-20116.md")
    for tok in [WIN1, "16635", "18958", "19659", "STOP_AT_WIN", "viable_rank 234",
                KEYS_SHA, "2,794,769", "3,206,199", "1,825,665", "66,792"]:
        ck(tok in claim, "claim-narrative-missing: %s" % tok)

    # ---------- G18: file hygiene ----------
    for root, _, fs in os.walk(IN):
        for fn in fs:
            p = os.path.join(root, fn)
            with open(p, "rb") as f:
                data = f.read()
            ck(data.endswith(b"\n") and b"\x00" not in data, "hygiene: %s" % p)

    print("XCHECK20116 checks=%d issues=%d" % (checks[0], len(issues)))
    for i in issues:
        print("ISSUE " + i)
    print("RESULT " + ("PASS" if not issues else "FAIL"))
    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    main()
