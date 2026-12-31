#!/usr/bin/env python3
"""xcheck_542699_wincand.py -- third-party re-verification of the published
n11-16081 battery WIN(1) candidate key 542699 (dual {16081, 16562} p563),
from published main raws only. No local/unpublished state used.

The 16081 battery is STOPPED at 3/63 (STOP_AT_WIN fired on its second
key; ck1/ck2 published by the 1610z lane, commits f33d4b1b / aac4524f);
chain-owner adjudication of the WIN candidate is pending. This xcheck
does NOT consume the verdict: it re-verifies the published evidence
package so the adjudication decision can rest on independently checked
raws. Precedent: the 15540 524576 win-candidate xcheck (105/105, 1455z
lane) and the 14711 144692 win-candidate xcheck (130/0, 1555z lane).

Inputs (byte-exact copies of the published 16081-kit files on main,
research/experiments/n11-16081-battery-1610z-20261231, fetched from main
HEAD of this xcheck session; the source kit MANIFEST-sha256 is
START-era and does not pin the ck1/ck2 raws, so input fidelity is
verified by fetch-back against the main tree at publish time -- see
the log entry):
  input/keys-16081.txt            63-key priority file
  input/claim-16081.md            kit claim (stake narrative)
  input/ck1-log-16081.md          ck1 publish log (WIN-candidate narrative)
  input/ck2-log-16081.md          ck2 publish log (context keys narrative)
  input/perkey/*                  per-key raws for 542699 / 542409 /
                                  542602 (gate/third/legal/done/slice),
                                  stop-first-win.txt, audit-ck1/ck2
                                  logs, runner-r1 log
  input/k18cal/raw-k18cal-*.txt   k18cal START bracket

Checks (fail-closed; every check counts and must PASS):
  G1  keys-file rows: 63 keys; 542699 / 542409 / 542602 each exactly
      once with legal 104 / 108 / 106 and pinned key fields.
  G2  legal probes: legalDerived == keys expected for all 3 keys,
      runlimit:cap probe, key fields pinned.
  G3  gate 542699: pp1-pp4 @15M 4/4, budget exact, result=1 (WIN at
      15M, no 30M battery rows), node-exact 4,752,296, legal 104
      every row, key fields pinned, one replay row per pass.
  G4  third 542699: A/B pair @15M, pair-identical excluding tag and
      wall_s, result=1, nodes 5,588,678, ttHits 2,844,198,
      ttOverwrites 1,437,075, clean, legalA=legalB=104.
  G5  gate-third WIN concordance: same resolving cap 15M, same
      result 1.
  G6  done marker: capres=15000000, res15=1 == gate result at 15M.
  G7  stop-first-win: single STOP_FIRST_WIN 542699 line, timestamp
      == done-marker timestamp (STOP_AT_WIN protocol honored).
  G8  slice log 542699: full ONE_START -> ... -> ONE_END sequence,
      no 30M battery / no third escalation (consistent with
      res15=1), monotone order.
  G9  runner log: SLICE_START -> first-wave launches 542409 +
      542699 -> race launch 542602 at the stop-marker second
      16:17:08Z -> STOP_AT_WIN_PRESENT 16:17:08Z -> SLICE_END
      16:42:28Z done=3/63 (race disclosure concordant, 15540 ck1
      524382 precedent).
  G10 audit tripwire: ck1/ck2 audit FAIL is exactly the 542699
      WIN-gate-row/WIN-third-row tripwire; ck1 1 key PASS=0 FAIL=1;
      ck2 3 keys PASS=2 FAIL=1 with exact PASS lines for the two
      LOSS context keys.
  G11 context key 542409: 15M gate 4/4 INDET budget-exact ->
      30M battery b1-b4 node-exact 15,319,908 result=2; third A/B
      @30M pair-identical result=2 nodes 18,623,012 ttHits
      9,233,628 ttOverwrites 14,428,708 clean; done capres=30000000
      res15=0; slice sequence with BATTERY30M, no escalation.
  G12 context key 542602: 15M gate 4/4 node-exact 14,198,646
      result=2; third A/B @15M INDET budget-exact 15,000,001
      runlimit:cap pair-identical -> A30/B30 @30M pair-identical
      result=2 nodes 17,307,810 ttHits 8,705,669 ttOverwrites
      13,113,506 clean (third-escalation record, A30 result ==
      gate result); done capres=15000000 res15=2; slice sequence
      with THIRD_INDET_AT_CAP escalation.
  G13 WIN scan: in the 3-key published raw set, result=1 rows belong
      to 542699 only (4 gate + 2 third).
  G14 k18cal START bracket: gate pp1/pp2 node-exact 2,794,769
      result=2 legal 88; third 3,206,199 / ttHits 1,825,665 /
      ttOverwrites 66,792 clean.
  G15 narrative concordance: ck1 log numbers == raws (4,752,296 /
      5,588,678 / 2,844,198 / 1,437,075 / legal 104 / 16:17:08Z /
      dual {16081, 16562} p563); ck2 log numbers == raws
      (15,319,908 / 18,623,012 / 14,198,646 / 17,307,810 /
      SLICE_END 16:42:28Z / 3/63); claim.md pins 542699. Wall_s
      figures are non-deterministic and excluded from narrative
      concordance (see NOTES for the 3 ck2 wall typos).
  G16 file hygiene: every input file ends with a newline, no NUL
      bytes (publish-truncation guard, 6526-D1 class).

Exit 0 iff 0 issues. Verdicts are NOT consumed by this script; all rows
stay adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's exclusive right. 11x11 empty board UNKNOWN.
"""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(BASE, "input")

KID = "542699"
KEYS = {
    "542699": ("1153202979584081920", "33554688", "104"),
    "542409": ("1152921506754330625", "137438953728", "108"),
    "542602": ("1153202979584081920", "34603008", "106"),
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
    for line in rd("keys-16081.txt").split("\n"):
        line = line.strip()
        if not line:
            continue
        nkeys += 1
        kid, key, legal = line.split()
        keys[kid] = (key, legal)
    ck(nkeys == 63, "keys-count=%d" % nkeys)
    for kid, (lo, hi, legal) in KEYS.items():
        ck(keys.get(kid) == (lo + ":" + hi, legal),
           "keys-row-%s=%r" % (kid, keys.get(kid)))
    LO, HI = KEYS[KID][0], KEYS[KID][1]

    # ---------- G2: legal probes ----------
    for kid, (lo, hi, legal) in KEYS.items():
        ltxt = rd("perkey", "legal-%s.txt" % kid)
        lrow = [l for l in ltxt.split("\n") if l.startswith("third,")]
        ck(len(lrow) == 1, "legal-probe-rows-%s=%d" % (kid, len(lrow)))
        lf = lrow[0].split(",")
        ck(lf[4] == legal, "legal-derived-%s=%s" % (kid, lf[4]))
        ck("runlimit:cap" in lrow[0], "legal-probe-no-runlimit-%s" % kid)
        ck(lf[9] == lo and lf[10] == hi, "legal-key-fields-%s" % kid)

    # ---------- G3: gate 542699 ----------
    gtxt = rd("perkey", "gate-542699.txt")
    grows = rows(gtxt, 3, "replay")
    pp = [g for g in grows if g[2].startswith("pp")]
    b = [g for g in grows if g[2].startswith("b")]
    ck(len(grows) == 4, "gate-542699-rows=%d" % len(grows))
    ck(len(pp) == 4, "gate-pp-rows=%d" % len(pp))
    ck(len(b) == 0, "gate-battery-rows-unexpected=%d" % len(b))
    ck({g[2] for g in pp} == {"pp1", "pp2", "pp3", "pp4"}, "gate-pp-tags")
    ck(all(g[1] == "15000000" for g in pp), "gate-cap-not-15M")
    ck(all(g[8] == "15000000" for g in pp), "gate-budget-not-exact")
    ck(all(g[9] == "1" for g in pp), "gate-result-not-1=%s" % [g[9] for g in pp])
    ck({g[10] for g in pp} == {"4752296"}, "gate-nodes=%s" % sorted({g[10] for g in pp}))
    ck(all(g[6] == "104" for g in pp), "gate-legal-mismatch")
    ck(all(g[12] == LO and g[13] == HI for g in pp), "gate-key-fields")
    ck(all(g[5] == "5" and g[7] == "0" for g in pp), "gate-stones/is_or")
    for tag in ["pp1", "pp2", "pp3", "pp4"]:
        ck(gtxt.count("," + tag + ",replay,") == 1, "gate-replay-row-dup/missing:%s" % tag)

    # ---------- G4: third 542699 ----------
    ttxt = rd("perkey", "third-542699.txt")
    trows_ = rows(ttxt, 3, "third")
    ab = [t for t in trows_ if t[2] in ("A", "B")]
    ck(len(trows_) == 2, "third-542699-rows=%d" % len(trows_))
    ck(len(ab) == 2 and {t[2] for t in ab} == {"A", "B"}, "third-AB-rows=%d" % len(ab))
    ck(all(t[1] == "15000000" for t in ab), "third-cap-not-15M")
    norm = lambda t: tuple(t[:2] + t[3:11] + t[12:])
    ck(len({norm(t) for t in ab}) == 1, "third-AB-not-pair-identical")
    ck(all(t[8] == "1" for t in ab), "third-result-not-1")
    ck(all(t[9] == "5588678" for t in ab), "third-nodes=%s" % [t[9] for t in ab])
    ck(all(t[10] == "2844198" for t in ab), "third-ttHits=%s" % [t[10] for t in ab])
    ck(all("ttOverwrites=1437075" in t[16] for t in ab), "third-ttOverwrites")
    ck(all(t[14] == "clean" for t in ab), "third-not-clean")
    ck(all(t[6] == "104" and t[7] == "104" for t in ab), "third-legal-fields")
    ck(all(t[12] == LO and t[13] == HI for t in ab), "third-key-fields")

    # ---------- G5: concordance ----------
    ck({g[9] for g in pp} == {t[8] for t in ab} == {"1"}, "gate-third-result-discord")
    ck({g[1] for g in pp} == {t[1] for t in ab}, "gate-third-cap-discord")

    # ---------- G6: done marker ----------
    dtxt = rd("perkey", "done-542699.txt")
    ck("KEY_DONE 542699 capres=15000000 res15=1" in dtxt, "done-marker=%r" % dtxt)

    # ---------- G7: stop-first-win ----------
    stxt = rd("perkey", "stop-first-win.txt")
    lines = [l for l in stxt.split("\n") if l.strip()]
    ck(len(lines) == 1, "stop-first-win-lines=%d" % len(lines))
    ck(lines[0].startswith("STOP_FIRST_WIN 542699 "), "stop-first-win-line=%r" % lines[0])
    ck(lines[0].split()[2] == dtxt.split()[4], "stop-vs-done-timestamp")

    # ---------- G8: slice log 542699 ----------
    slog = rd("perkey", "slice-542699.log")
    seq = ["ONE_START 542699", "LEGAL 542699 derived=104 expected=104",
           "GATE 542699 pp1 done", "GATE 542699 pp2 done",
           "GATE 542699 pp3 done", "GATE 542699 pp4 done",
           "THIRD 542699 A done", "THIRD 542699 B done",
           "KEY_DONE 542699 capres=15000000 res15=1",
           "STOP_FIRST_WIN 542699", "ONE_END 542699"]
    pos = -1
    for s in seq:
        idx = slog.find(s, pos + 1)
        ck(idx > pos, "slice-seq-missing/unordered: %s" % s)
        if idx > pos:
            pos = idx
    ck("BATTERY30M" not in slog, "slice-unexpected-battery30m")
    ck("THIRD_INDET_AT_CAP" not in slog, "slice-unexpected-escalation")

    # ---------- G9: runner log ----------
    rlog = rd("perkey", "runner-r1-1610z.log")
    rseq = ["P16081_SLICE_START 16:11:18Z", "P16081_LAUNCH 542409 16:11:18Z",
            "P16081_LAUNCH 542699 16:11:18Z", "P16081_LAUNCH 542602 16:17:08Z",
            "P16081_STOP_AT_WIN_PRESENT 16:17:08Z",
            "P16081_SLICE_END 16:42:28Z done=3/63"]
    pos = -1
    for s in rseq:
        idx = rlog.find(s, pos + 1)
        ck(idx > pos, "runner-seq-missing/unordered: %s" % s)
        if idx > pos:
            pos = idx
    ck(rlog.count("P16081_LAUNCH") == 3, "runner-launch-count")
    ck("maxpar=2" in rlog, "runner-maxpar")

    # ---------- G10: audit tripwire ----------
    a1 = rd("perkey", "audit-ck1-1617z.log")
    a2 = rd("perkey", "audit-ck2-1645z.log")
    ck("FAIL 542699: WIN-gate-row; WIN-third-row" in a1, "ck1-tripwire-line")
    ck("FAIL 542699: WIN-gate-row; WIN-third-row" in a2, "ck2-tripwire-line")
    ck("AUDIT done-keys=1 PASS=0 FAIL=1" in a1, "ck1-audit-summary")
    ck("AUDIT done-keys=3 PASS=2 FAIL=1" in a2, "ck2-audit-summary")
    ck("PASS 542409 capres=30000000 res15=0 result=2 nodes=15319908" in a2,
       "ck2-pass-542409")
    ck("PASS 542602 capres=15000000 res15=2 result=2 nodes=14198646" in a2,
       "ck2-pass-542602")

    # ---------- G11: context key 542409 ----------
    g4 = rows(rd("perkey", "gate-542409.txt"), 3, "replay")
    pp4 = [g for g in g4 if g[2].startswith("pp")]
    b4 = [g for g in g4 if g[2].startswith("b")]
    ck(len(pp4) == 4, "542409-pp-rows=%d" % len(pp4))
    ck(len(b4) == 4, "542409-battery-rows=%d" % len(b4))
    ck(all(g[9] == "0" and g[10] == "15000000" for g in pp4),
       "542409-gate-15M-indet-budget-exact")
    ck({g[9] for g in b4} == {"2"}, "542409-battery-result")
    ck({g[10] for g in b4} == {"15319908"}, "542409-battery-nodes")
    ck(all(g[1] == "30000000" for g in b4), "542409-battery-cap")
    ck(all(g[6] == "108" for g in g4), "542409-gate-legal")
    ck(all(g[12] == KEYS["542409"][0] and g[13] == KEYS["542409"][1] for g in g4),
       "542409-gate-key-fields")
    t4 = rows(rd("perkey", "third-542409.txt"), 3, "third")
    ab4 = [t for t in t4 if t[2] in ("A", "B") and t[1] == "30000000"]
    ck(len(ab4) == 2, "542409-third-AB-rows=%d" % len(ab4))
    if len(ab4) == 2:
        ck(len({norm(t) for t in ab4}) == 1, "542409-third-pair-identity")
        ck(all(t[8] == "2" for t in ab4), "542409-third-result")
        ck(all(t[9] == "18623012" for t in ab4), "542409-third-nodes")
        ck(all(t[10] == "9233628" for t in ab4), "542409-third-ttHits")
        ck(all("ttOverwrites=14428708" in t[16] for t in ab4), "542409-third-ttOv")
        ck(all(t[14] == "clean" for t in ab4), "542409-third-clean")
    d4 = rd("perkey", "done-542409.txt")
    ck("KEY_DONE 542409 capres=30000000 res15=0" in d4, "542409-done-marker")
    s4 = rd("perkey", "slice-542409.log")
    seq4 = ["ONE_START 542409", "LEGAL 542409 derived=108 expected=108",
            "GATE 542409 pp1 done", "GATE 542409 pp2 done",
            "GATE 542409 pp3 done", "GATE 542409 pp4 done",
            "BATTERY30M 542409", "GATE 542409 b1 done", "GATE 542409 b2 done",
            "GATE 542409 b3 done", "GATE 542409 b4 done",
            "THIRD 542409 A done", "THIRD 542409 B done",
            "KEY_DONE 542409 capres=30000000 res15=0", "ONE_END 542409"]
    pos = -1
    for s in seq4:
        idx = s4.find(s, pos + 1)
        ck(idx > pos, "542409-slice-seq-missing/unordered: %s" % s)
        if idx > pos:
            pos = idx
    ck("THIRD_INDET_AT_CAP" not in s4, "542409-slice-unexpected-escalation")

    # ---------- G12: context key 542602 ----------
    g6 = rows(rd("perkey", "gate-542602.txt"), 3, "replay")
    pp6 = [g for g in g6 if g[2].startswith("pp")]
    ck(len(g6) == 4 and len(pp6) == 4, "542602-gate-rows=%d/%d" % (len(g6), len(pp6)))
    ck({g[9] for g in pp6} == {"2"}, "542602-gate-result")
    ck({g[10] for g in pp6} == {"14198646"}, "542602-gate-nodes")
    ck(all(g[1] == "15000000" for g in pp6), "542602-gate-cap")
    ck(all(g[6] == "106" for g in g6), "542602-gate-legal")
    ck(all(g[12] == KEYS["542602"][0] and g[13] == KEYS["542602"][1] for g in g6),
       "542602-gate-key-fields")
    t6 = rows(rd("perkey", "third-542602.txt"), 3, "third")
    ab6 = [t for t in t6 if t[2] in ("A", "B") and t[1] == "15000000"]
    esc6 = [t for t in t6 if t[2] in ("A30", "B30")]
    ck(len(ab6) == 2, "542602-third-AB-rows=%d" % len(ab6))
    ck(len(esc6) == 2, "542602-A30B30-rows=%d" % len(esc6))
    if len(ab6) == 2:
        ck(len({norm(t) for t in ab6}) == 1, "542602-third-AB-pair-identity")
        ck(all(t[8] == "0" for t in ab6), "542602-third-AB-indet")
        ck(all(t[9] == "15000001" for t in ab6), "542602-third-AB-budget-exact")
        ck(all("runlimit:cap" in t[14] for t in ab6), "542602-third-AB-runlimit")
        ck(all("ttOverwrites=10805689" in t[16] for t in ab6), "542602-third-AB-ttOv")
    if len(esc6) == 2:
        ck(len({norm(t) for t in esc6}) == 1, "542602-A30B30-pair-identity")
        ck(all(t[8] == "2" for t in esc6), "542602-A30B30-result")
        ck(all(t[9] == "17307810" for t in esc6), "542602-A30B30-nodes")
        ck(all(t[10] == "8705669" for t in esc6), "542602-A30B30-ttHits")
        ck(all("ttOverwrites=13113506" in t[16] for t in esc6), "542602-A30B30-ttOv")
        ck(all(t[14] == "clean" for t in esc6), "542602-A30B30-clean")
    ck({t[8] for t in esc6} == {g[9] for g in pp6} if esc6 else False,
       "542602-A30-result-vs-gate")
    d6 = rd("perkey", "done-542602.txt")
    ck("KEY_DONE 542602 capres=15000000 res15=2" in d6, "542602-done-marker")
    s6 = rd("perkey", "slice-542602.log")
    seq6 = ["ONE_START 542602", "LEGAL 542602 derived=106 expected=106",
            "GATE 542602 pp1 done", "GATE 542602 pp2 done",
            "GATE 542602 pp3 done", "GATE 542602 pp4 done",
            "THIRD 542602 A done", "THIRD 542602 B done",
            "THIRD_INDET_AT_CAP 542602", "THIRD 542602 A30 done",
            "THIRD 542602 B30 done",
            "KEY_DONE 542602 capres=15000000 res15=2", "ONE_END 542602"]
    pos = -1
    for s in seq6:
        idx = s6.find(s, pos + 1)
        ck(idx > pos, "542602-slice-seq-missing/unordered: %s" % s)
        if idx > pos:
            pos = idx

    # ---------- G13: WIN scan ----------
    win_rows = []
    for kid in KEYS:
        for g in rows(rd("perkey", "gate-%s.txt" % kid), 3, "replay"):
            if g[9] == "1":
                win_rows.append(("gate", kid, g[2]))
        for t in rows(rd("perkey", "third-%s.txt" % kid), 3, "third"):
            if t[8] == "1":
                win_rows.append(("third", kid, t[2]))
    ck(all(w[1] == KID for w in win_rows), "win-rows-outside-542699=%r" % win_rows)
    ck(len(win_rows) == 6, "win-row-count=%d" % len(win_rows))
    ck({(w[0], w[2]) for w in win_rows} == {("gate", "pp1"), ("gate", "pp2"),
       ("gate", "pp3"), ("gate", "pp4"), ("third", "A"), ("third", "B")},
       "win-row-tags=%r" % win_rows)

    # ---------- G14: k18cal bracket ----------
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

    # ---------- G15: narrative concordance ----------
    ck1 = rd("ck1-log-16081.md")
    for tok in ["4,752,296", "5,588,678", "2,844,198", "1,437,075",
                "legal 104", "16:17:08Z", "{16081, 16562} p563",
                "STOP_FIRST_WIN marker written 16:17:08Z",
                "524382", "30518"]:
        ck(tok in ck1, "ck1-narrative-missing: %s" % tok)
    ck2 = rd("ck2-log-16081.md")
    for tok in ["15,319,908", "18,623,012", "9,233,628", "14,198,646",
                "17,307,810", "8,705,669", "SLICE_END 16:42:28Z", "3/63",
                "PASS=2 FAIL=1", "{16081, 34636} p262", "{16081, 30518} p564"]:
        ck(tok in ck2, "ck2-narrative-missing: %s" % tok)
    claim = rd("claim-16081.md")
    for tok in ["542699", "16562", "STOP_AT_WIN", "viable_rank 229"]:
        ck(tok in claim, "claim-narrative-missing: %s" % tok)

    # ---------- G16: file hygiene ----------
    for root, _, fs in os.walk(IN):
        for fn in fs:
            p = os.path.join(root, fn)
            with open(p, "rb") as f:
                data = f.read()
            ck(data.endswith(b"\n") and b"\x00" not in data, "hygiene: %s" % p)

    print("XCHECK542699 checks=%d issues=%d" % (checks[0], len(issues)))
    for i in issues:
        print("ISSUE " + i)
    print("RESULT " + ("PASS" if not issues else "FAIL"))
    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    main()
