#!/usr/bin/env python3
"""xcheck_20116_wincand.py -- third-party re-verification of the published
n11-20116 battery WIN(1) candidates, keys 556613 (dual {16635, 20116} p143)
and 634916 (dual {18958, 20116} p145), plus the LOSS(2) context key 655221
(dual {19659, 20116} p144), from published main raws only. No local or
unpublished state is used.

The 20116 battery is STOPPED at 3/63 (STOP_AT_WIN fired on its first key
556613; the marker-race window also launched 634916, which then measured
as the battery's second WIN candidate; ck1/ck2 published by the 1700z
lane, commits 76abee56 / ec9b3298; stake d5f97cd0). Chain-owner
adjudication of both WIN candidates is pending. This xcheck does NOT
consume the verdicts: it re-verifies the published evidence package so
the adjudication decision can rest on independently checked raws.
Precedent: the 15540 524576 xcheck (105/105, 1455z lane), the 14711
144692 xcheck (130/0, 1555z lane), the 16081 542699 xcheck (204/0,
1700z lane, 6e537b88). This is the first xcheck covering TWO WIN
candidates of one battery.

Inputs (byte-exact copies of the published 20116-kit files on main,
research/experiments/n11-20116-battery-1700z-20261231, fetched from main
HEAD of this xcheck session; the source kit MANIFEST-sha256 is START-era
and does not pin the ck1/ck2 raws, so input fidelity is verified by
fetch-back against the main tree at publish time -- see the log entry):
  input/keys-20116.txt            63-key priority file
  input/claim-20116.md            kit claim (stake narrative)
  input/ck1-log-20116.md          ck1 publish log (WIN-candidate narrative)
  input/ck2-log-20116.md          ck2 publish log (2nd WIN + context key)
  input/perkey/*                  per-key raws for 556613 / 634916 /
                                  655221 (gate/third/legal/done/slice),
                                  stop-first-win.txt, audit-ck1/ck2
                                  logs, runner-r1 log
  input/k18cal/raw-k18cal-*.txt   k18cal START bracket

Checks (fail-closed; every check counts and must PASS):
  G1  keys-file rows: 63 keys; 556613 / 655221 / 634916 each exactly
      once with key fields and legal 96; they are the top-3 priority
      rows in that order (p143/p144/p145).
  G2  legal probes: legalDerived == 96 == keys expected for all 3 keys,
      runlimit:cap probe, key fields pinned.
  G3  gate 556613: pp1-pp4 @15M 4/4, budget exact, result=1 (WIN at
      15M, no 30M battery rows), node-exact 3,437,913, legal 96 every
      row, key fields pinned, one replay row per pass.
  G4  third 556613: A/B pair @15M, pair-identical excluding tag and
      wall_s, result=1, nodes 4,028,218, ttHits 2,066,348,
      ttOverwrites 307,348, clean, legalA=legalB=96.
  G5  gate-third WIN concordance 556613: same resolving cap 15M, same
      result 1.
  G6  done marker 556613: capres=15000000, res15=1 == gate result.
  G7  stop-first-win: single STOP_FIRST_WIN 556613 line, timestamp ==
      done-marker timestamp (STOP_AT_WIN protocol honored).
  G8  slice log 556613: full ONE_START -> ... -> ONE_END sequence with
      its own STOP_FIRST_WIN line, no 30M battery / no third
      escalation (consistent with res15=1).
  G9  gate 634916: pp1-pp4 @15M 4/4, budget exact, result=1, node-exact
      6,373,924, legal 96, one replay row per pass, no battery rows.
  G10 third 634916: A/B @15M pair-identical, result=1, nodes
      7,474,851, ttHits 3,894,186, ttOverwrites 3,281,353, clean.
  G11 done 634916 + slice 634916: capres=15000000 res15=1; ONE_START
      at 17:01:50Z (the marker-race second, concordant with the runner
      log), own STOP_FIRST_WIN line, no battery/escalation rows.
  G12 context key 655221: 15M gate 4/4 node-exact 13,326,404 result=2;
      third A/B @15M INDET budget-exact 15,000,001 runlimit:cap
      pair-identical -> A30/B30 @30M pair-identical result=2 nodes
      15,698,928 ttHits 8,424,571 ttOverwrites 11,504,624 clean
      (third-escalation record; A30 result == gate result); done
      capres=15000000 res15=2; slice sequence with THIRD_INDET_AT_CAP,
      no BATTERY30M, no STOP_FIRST_WIN.
  G13 runner log: SLICE_START -> first-wave launches 556613 + 655221 ->
      race launch 634916 at the stop-marker second 17:01:50Z ->
      STOP_AT_WIN_PRESENT 17:01:50Z -> SLICE_END 17:12:43Z done=3/63
      elapsed=864; exactly 3 launches, no 665386 launch (marker-race
      disclosure concordant with the ck1 log).
  G14 audit tripwire: ck1 FAIL is exactly the 556613 WIN tripwire,
      done-keys=1 PASS=0 FAIL=1, remaining 62 headed by 655221 634916;
      ck2 FAILs are exactly 556613 and 634916, PASS line for 655221
      exact, done-keys=3 PASS=1 FAIL=2, remaining 60.
  G15 WIN scan: in the 3-key published raw set, result=1 rows belong
      to 556613 and 634916 only (4 gate + 2 third each, 12 total).
  G16 k18cal START bracket: gate pp1/pp2 node-exact 2,794,769
      result=2 legal 88; third 3,206,199 / ttHits 1,825,665 /
      ttOverwrites 66,792 clean.
  G17 narrative concordance: ck1 log numbers == raws (3,437,913 /
      4,028,218 / 2,066,348 / ttOverwrites=307348 / legal 96 /
      17:01:50Z / {16635, 20116} p143); ck2 log numbers == raws
      (6,373,924 / 7,474,851 / 3,894,186 / 13,326,404 / 15,000,001 /
      10,805,686 / 15,698,928 / 8,424,571 / 11,504,624 / SLICE_END
      17:12:43Z / 3/63); claim.md pins 556613 / 634916 / 655221 /
      STOP_AT_WIN / viable_rank 234 / keys sha 9dcaf5b1. Wall_s
      figures are non-deterministic and excluded from narrative
      concordance.
  G18 file hygiene: every input file ends with a newline, no NUL bytes
      (publish-truncation guard, 6526-D1 class).

Exit 0 iff 0 issues. Verdicts are NOT consumed by this script; all rows
stay adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's exclusive right. 11x11 empty board UNKNOWN.
"""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(BASE, "input")

KIDS = ["556613", "634916", "655221"]
KEYS = {
    "556613": ("1152921504607895552", "131168", "96"),
    "634916": ("1152921504607895552", "67239968", "96"),
    "655221": ("1152921504607895552", "196640", "96"),
}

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
    # pair-identity ignoring the tag column (2) and wall_s column (11)
    return tuple(t[:2] + t[3:11] + t[12:])

def main():
    issues = []
    checks = [0]

    def ck(cond, msg):
        checks[0] += 1
        if not cond:
            issues.append(msg)

    # ---------- G1: keys rows ----------
    keys = {}
    order = []
    for line in rd("keys-20116.txt").split("\n"):
        line = line.strip()
        if not line:
            continue
        kid, key, legal = line.split()
        keys[kid] = (key, legal)
        order.append(kid)
    ck(len(keys) == 63 and len(order) == 63, "keys-count=%d/%d" % (len(keys), len(order)))
    for kid, (lo, hi, legal) in KEYS.items():
        ck(keys.get(kid) == (lo + ":" + hi, legal),
           "keys-row-%s=%r" % (kid, keys.get(kid)))
    ck(order[:3] == ["556613", "655221", "634916"],
       "keys-priority-top3=%r" % order[:3])

    # ---------- G2: legal probes ----------
    for kid, (lo, hi, legal) in KEYS.items():
        ltxt = rd("perkey", "legal-%s.txt" % kid)
        lrow = [l for l in ltxt.split("\n") if l.startswith("third,")]
        ck(len(lrow) == 1, "legal-probe-rows-%s=%d" % (kid, len(lrow)))
        lf = lrow[0].split(",")
        ck(lf[4] == legal, "legal-derived-%s=%s" % (kid, lf[4]))
        ck("runlimit:cap" in lrow[0], "legal-probe-no-runlimit-%s" % kid)
        ck(lf[9] == lo and lf[10] == hi, "legal-key-fields-%s" % kid)

    # ---------- G3: gate 556613 ----------
    def gate_checks(kid, nodes, result, legal):
        gtxt = rd("perkey", "gate-%s.txt" % kid)
        grows = rows(gtxt, 3, "replay")
        pp = [g for g in grows if g[2].startswith("pp")]
        b = [g for g in grows if g[2].startswith("b")]
        ck(len(grows) == 4, "gate-%s-rows=%d" % (kid, len(grows)))
        ck(len(pp) == 4, "gate-%s-pp-rows=%d" % (kid, len(pp)))
        ck(len(b) == 0, "gate-%s-battery-rows-unexpected=%d" % (kid, len(b)))
        ck({g[2] for g in pp} == {"pp1", "pp2", "pp3", "pp4"},
           "gate-%s-pp-tags" % kid)
        ck(all(g[1] == "15000000" for g in pp), "gate-%s-cap-not-15M" % kid)
        ck(all(g[8] == "15000000" for g in pp), "gate-%s-budget-not-exact" % kid)
        ck(all(g[9] == result for g in pp),
           "gate-%s-result-not-%s=%s" % (kid, result, [g[9] for g in pp]))
        ck({g[10] for g in pp} == {nodes},
           "gate-%s-nodes=%s" % (kid, sorted({g[10] for g in pp})))
        ck(all(g[6] == legal for g in pp), "gate-%s-legal-mismatch" % kid)
        ck(all(g[12] == KEYS[kid][0] and g[13] == KEYS[kid][1] for g in pp),
           "gate-%s-key-fields" % kid)
        ck(all(g[5] == "5" and g[7] == "0" for g in pp),
           "gate-%s-stones/is_or" % kid)
        for tag in ["pp1", "pp2", "pp3", "pp4"]:
            ck(gtxt.count("," + tag + ",replay,") == 1,
               "gate-%s-replay-row-dup/missing:%s" % (kid, tag))
        return pp

    pp13 = gate_checks("556613", "3437913", "1", "96")

    # ---------- G4: third 556613 ----------
    def third_ab(kid, cap, nodes, ttHits, ttOv, result, status):
        ttxt = rd("perkey", "third-%s.txt" % kid)
        trows_ = rows(ttxt, 3, "third")
        ab = [t for t in trows_ if t[2] in ("A", "B") and t[1] == cap]
        ck(len(ab) == 2 and {t[2] for t in ab} == {"A", "B"},
           "third-%s-AB-rows@%s=%d" % (kid, cap, len(ab)))
        if len(ab) == 2:
            ck(len({norm(t) for t in ab}) == 1,
               "third-%s-AB-not-pair-identical@%s" % (kid, cap))
            ck(all(t[8] == result for t in ab),
               "third-%s-result-not-%s@%s=%s" % (kid, result, cap, [t[8] for t in ab]))
            ck(all(t[9] == nodes for t in ab),
               "third-%s-nodes@%s=%s" % (kid, cap, [t[9] for t in ab]))
            ck(all(t[10] == ttHits for t in ab),
               "third-%s-ttHits@%s=%s" % (kid, cap, [t[10] for t in ab]))
            ck(all("ttOverwrites=" + ttOv in t[16] for t in ab),
               "third-%s-ttOverwrites@%s" % (kid, cap))
            ck(all(t[14] == status for t in ab),
               "third-%s-status@%s" % (kid, cap))
            ck(all(t[6] == "96" and t[7] == "96" for t in ab),
               "third-%s-legal-fields@%s" % (kid, cap))
            ck(all(t[12] == KEYS[kid][0] and t[13] == KEYS[kid][1] for t in ab),
               "third-%s-key-fields@%s" % (kid, cap))
        return ab

    ab13 = third_ab("556613", "15000000", "4028218", "2066348", "307348", "1", "clean")
    t13_all = rows(rd("perkey", "third-556613.txt"), 3, "third")
    ck(len(t13_all) == 2, "third-556613-total-rows=%d" % len(t13_all))

    # ---------- G5: concordance 556613 ----------
    ck({g[9] for g in pp13} == {t[8] for t in ab13} == {"1"},
       "556613-gate-third-result-discord")
    ck({g[1] for g in pp13} == {t[1] for t in ab13},
       "556613-gate-third-cap-discord")

    # ---------- G6: done marker 556613 ----------
    d13 = rd("perkey", "done-556613.txt")
    ck("KEY_DONE 556613 capres=15000000 res15=1 17:01:50Z" in d13,
       "done-marker-556613=%r" % d13)

    # ---------- G7: stop-first-win ----------
    stxt = rd("perkey", "stop-first-win.txt")
    slines = [l for l in stxt.split("\n") if l.strip()]
    ck(len(slines) == 1, "stop-first-win-lines=%d" % len(slines))
    ck(slines[0].startswith("STOP_FIRST_WIN 556613 17:01:50Z"),
       "stop-first-win-line=%r" % slines[0])
    ck(slines[0].split()[2] == d13.split()[4], "stop-vs-done-timestamp")

    # ---------- G8: slice log 556613 ----------
    def slice_seq(kid, seq, forbid):
        slog = rd("perkey", "slice-%s.log" % kid)
        pos = -1
        for s in seq:
            idx = slog.find(s, pos + 1)
            ck(idx > pos, "slice-%s-seq-missing/unordered: %s" % (kid, s))
            if idx > pos:
                pos = idx
        for f in forbid:
            ck(f not in slog, "slice-%s-unexpected:%s" % (kid, f))
        return slog

    slice_seq("556613", [
        "ONE_START 556613 16:58:19Z",
        "LEGAL 556613 derived=96 expected=96",
        "GATE 556613 pp1 done", "GATE 556613 pp2 done",
        "GATE 556613 pp3 done", "GATE 556613 pp4 done",
        "THIRD 556613 A done", "THIRD 556613 B done",
        "KEY_DONE 556613 capres=15000000 res15=1 17:01:50Z",
        "STOP_FIRST_WIN 556613 17:01:50Z",
        "ONE_END 556613 17:01:50Z",
    ], ["BATTERY30M", "THIRD_INDET_AT_CAP"])

    # ---------- G9/G10: gate + third 634916 ----------
    pp16 = gate_checks("634916", "6373924", "1", "96")
    ab16 = third_ab("634916", "15000000", "7474851", "3894186", "3281353", "1", "clean")
    t16_all = rows(rd("perkey", "third-634916.txt"), 3, "third")
    ck(len(t16_all) == 2, "third-634916-total-rows=%d" % len(t16_all))
    ck({g[9] for g in pp16} == {t[8] for t in ab16} == {"1"},
       "634916-gate-third-result-discord")

    # ---------- G11: done + slice 634916 ----------
    d16 = rd("perkey", "done-634916.txt")
    ck("KEY_DONE 634916 capres=15000000 res15=1 17:08:52Z" in d16,
       "done-marker-634916=%r" % d16)
    slice_seq("634916", [
        "ONE_START 634916 17:01:50Z",
        "LEGAL 634916 derived=96 expected=96",
        "GATE 634916 pp1 done", "GATE 634916 pp2 done",
        "GATE 634916 pp3 done", "GATE 634916 pp4 done",
        "THIRD 634916 A done", "THIRD 634916 B done",
        "KEY_DONE 634916 capres=15000000 res15=1 17:08:52Z",
        "STOP_FIRST_WIN 634916 17:08:52Z",
        "ONE_END 634916 17:08:52Z",
    ], ["BATTERY30M", "THIRD_INDET_AT_CAP"])

    # ---------- G12: context key 655221 ----------
    pp21 = gate_checks("655221", "13326404", "2", "96")
    t21 = rows(rd("perkey", "third-655221.txt"), 3, "third")
    ck(len(t21) == 4, "third-655221-total-rows=%d" % len(t21))
    ab21 = third_ab("655221", "15000000", "15000001", "8028671", "10805686", "0",
                    "runlimit:cap")
    esc21 = [t for t in t21 if t[2] in ("A30", "B30")]
    ck(len(esc21) == 2, "655221-A30B30-rows=%d" % len(esc21))
    if len(esc21) == 2:
        ck({t[1] for t in esc21} == {"30000000"}, "655221-A30B30-cap")
        ck(len({norm(t) for t in esc21}) == 1, "655221-A30B30-pair-identity")
        ck(all(t[8] == "2" for t in esc21), "655221-A30B30-result")
        ck(all(t[9] == "15698928" for t in esc21), "655221-A30B30-nodes")
        ck(all(t[10] == "8424571" for t in esc21), "655221-A30B30-ttHits")
        ck(all("ttOverwrites=11504624" in t[16] for t in esc21),
           "655221-A30B30-ttOv")
        ck(all(t[14] == "clean" for t in esc21), "655221-A30B30-clean")
    ck({t[8] for t in esc21} == {g[9] for g in pp21} if esc21 else False,
       "655221-A30-result-vs-gate")
    d21 = rd("perkey", "done-655221.txt")
    ck("KEY_DONE 655221 capres=15000000 res15=2 17:12:43Z" in d21,
       "done-marker-655221=%r" % d21)
    slice_seq("655221", [
        "ONE_START 655221 16:58:19Z",
        "LEGAL 655221 derived=96 expected=96",
        "GATE 655221 pp1 done", "GATE 655221 pp2 done",
        "GATE 655221 pp3 done", "GATE 655221 pp4 done",
        "THIRD 655221 A done", "THIRD 655221 B done",
        "THIRD_INDET_AT_CAP 655221 escalating A30/B30 @30M",
        "THIRD 655221 A30 done", "THIRD 655221 B30 done",
        "KEY_DONE 655221 capres=15000000 res15=2 17:12:43Z",
        "ONE_END 655221 17:12:43Z",
    ], ["BATTERY30M", "STOP_FIRST_WIN"])

    # ---------- G13: runner log ----------
    rlog = rd("perkey", "runner-r1-1700z.log")
    rseq = ["P20116_SLICE_START 16:58:19Z budget=100000 maxpar=2",
            "P20116_LAUNCH 556613 16:58:19Z",
            "P20116_LAUNCH 655221 16:58:19Z",
            "P20116_LAUNCH 634916 17:01:50Z",
            "P20116_STOP_AT_WIN_PRESENT 17:01:50Z",
            "P20116_SLICE_END 17:12:43Z done=3/63 elapsed=864"]
    pos = -1
    for s in rseq:
        idx = rlog.find(s, pos + 1)
        ck(idx > pos, "runner-seq-missing/unordered: %s" % s)
        if idx > pos:
            pos = idx
    ck(rlog.count("P20116_LAUNCH") == 3, "runner-launch-count")
    ck("665386" not in rlog, "runner-unexpected-665386-launch")

    # ---------- G14: audit tripwire ----------
    a1 = rd("perkey", "audit-ck1-1705z.log")
    a2 = rd("perkey", "audit-ck2-1713z.log")
    ck("FAIL 556613: WIN-gate-row; WIN-third-row" in a1, "ck1-tripwire-line")
    ck("AUDIT done-keys=1 PASS=0 FAIL=1" in a1, "ck1-audit-summary")
    ck("REMAINING 62 keys: 655221 634916" in a1, "ck1-remaining-head")
    ck("FAIL 556613: WIN-gate-row; WIN-third-row" in a2, "ck2-tripwire-556613")
    ck("FAIL 634916: WIN-gate-row; WIN-third-row" in a2, "ck2-tripwire-634916")
    ck("PASS 655221 capres=15000000 res15=2 result=2 nodes=13326404" in a2,
       "ck2-pass-655221")
    ck("AUDIT done-keys=3 PASS=1 FAIL=2" in a2, "ck2-audit-summary")
    ck("REMAINING 60 keys:" in a2, "ck2-remaining-head")
    ck("655221" not in a2.split("REMAINING 60 keys:")[1].split("\n")[0],
       "ck2-remaining-still-lists-655221")

    # ---------- G15: WIN scan ----------
    win_rows = []
    for kid in KIDS:
        for g in rows(rd("perkey", "gate-%s.txt" % kid), 3, "replay"):
            if g[9] == "1":
                win_rows.append(("gate", kid, g[2]))
        for t in rows(rd("perkey", "third-%s.txt" % kid), 3, "third"):
            if t[8] == "1":
                win_rows.append(("third", kid, t[2]))
    ck(all(w[1] in ("556613", "634916") for w in win_rows),
       "win-rows-outside-win-cands=%r" % win_rows)
    ck(len(win_rows) == 12, "win-row-count=%d" % len(win_rows))
    ck({(w[0], w[1], w[2]) for w in win_rows} == {
        ("gate", "556613", "pp1"), ("gate", "556613", "pp2"),
        ("gate", "556613", "pp3"), ("gate", "556613", "pp4"),
        ("third", "556613", "A"), ("third", "556613", "B"),
        ("gate", "634916", "pp1"), ("gate", "634916", "pp2"),
        ("gate", "634916", "pp3"), ("gate", "634916", "pp4"),
        ("third", "634916", "A"), ("third", "634916", "B")},
       "win-row-tags=%r" % sorted(win_rows))

    # ---------- G16: k18cal bracket ----------
    kg = rows(rd("k18cal", "raw-k18cal-gate.txt"), 3, "replay")
    ck(len(kg) == 2, "k18cal-gate-rows=%d" % len(kg))
    ck(all(g[9] == "2" for g in kg), "k18cal-gate-result")
    ck({g[10] for g in kg} == {"2794769"}, "k18cal-gate-nodes")
    ck(all(g[6] == "88" for g in kg), "k18cal-gate-legal")
    kt = rows(rd("k18cal", "raw-k18cal-third.txt"), 3, "third")
    ck(len(kt) == 1, "k18cal-third-rows=%d" % len(kt))
    ck(all(t[8] == "2" for t in kt), "k18cal-third-result")
    ck({t[9] for t in kt} == {"3206199"}, "k18cal-third-nodes")
    ck({t[10] for t in kt} == {"1825665"}, "k18cal-third-ttHits")
    ck(all("ttOverwrites=66792" in t[16] for t in kt), "k18cal-third-ttOv")
    ck(all(t[14] == "clean" for t in kt), "k18cal-third-clean")

    # ---------- G17: narrative concordance ----------
    ck1 = rd("ck1-log-20116.md")
    for tok in ["3,437,913", "4,028,218", "2,066,348", "ttOverwrites=307348",
                "legal 96", "17:01:50Z", "{16635, 20116} p143",
                "STOP_FIRST_WIN marker written 17:01:50Z",
                "634916", "665386", "PASS=0 FAIL=1", "f33d4b1b",
                "3m31s"]:
        ck(tok in ck1, "ck1-narrative-missing: %s" % tok)
    ck2 = rd("ck2-log-20116.md")
    for tok in ["6,373,924", "7,474,851", "3,894,186", "ttOverwrites=3,281,353",
                "13,326,404", "15,000,001", "10,805,686", "15,698,928",
                "8,424,571", "11,504,624", "SLICE_END 17:12:43Z", "3/63",
                "{18958, 20116} p145", "{19659, 20116} p144",
                "PASS=1 FAIL=2", "elapsed=864", "7m02s", "14m24s"]:
        ck(tok in ck2, "ck2-narrative-missing: %s" % tok)
    claim = rd("claim-20116.md")
    for tok in ["556613", "634916", "655221", "STOP_AT_WIN",
                "viable_rank 234", "9dcaf5b1", "16635", "18958", "19659",
                "maxpar 2"]:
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
