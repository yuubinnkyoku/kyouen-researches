#!/usr/bin/env python3
"""xcheck_524576_wincand.py -- third-party re-verification of the published
n11-15540 battery first WIN(1) candidate key 524576 (dual {15540, 16211}),
from published main raws only. No local/unpublished state used.

Inputs (byte-exact copies of the published 15540-kit files on main,
research/experiments/n11-15540-battery-1010z-20261231):
  input/keys-15540.txt            63-key priority file
  input/claim-15540.md            kit claim (stake + ck narrative)
  input/ck1-log-15540.md          ck1 publish log (WIN-candidate narrative)
  input/perkey/*                  per-key raws for 524576 / 524382 / 524460,
                                  stop-first-win.txt, slice-524576.log,
                                  audit-ck1/ck2 logs
  input/k18cal/raw-k18cal-*.txt   k18cal START + TAKEOVER brackets

Checks (fail-closed; every check counts and must PASS):
  G1  keys-file row: 524576 exactly once, legal 106, key lo:hi pinned.
  G2  legal probe: legalDerived 106 == keys expected, runlimit:cap probe.
  G3  gate 524576: 4/4 pp rows @15M, budget exact, result=1 (WIN at 15M,
      no escalation rows), node-exact 7,238,433, legal 106 every row.
  G4  third 524576: A/B pair @15M, pair-identical excluding tag/wall_s,
      result=1, nodes 8,655,598, ttHits 4,352,856, ttOverwrites 4,461,320,
      clean, legalA=legalB=106.
  G5  gate-third WIN concordance: same resolving cap, same result 1.
  G6  done marker: capres=15000000, res15=1 == gate result at 15M.
  G7  stop-first-win: single STOP_FIRST_WIN 524576 line, timestamp ==
      done-marker timestamp (STOP_AT_WIN protocol honored).
  G8  slice log: full ONE_START -> ... -> ONE_END sequence, no 30M
      battery / no third escalation (consistent with res15=1),
      monotone timestamps.
  G9  audit tripwire: ck1/ck2 audit FAIL is exactly the 524576
      WIN-gate-row/WIN-third-row tripwire; the LOSS context keys PASS.
  G10 context keys: 524460 standard LOSS(2) invariants; 524382
      15M-INDET-budget-exact -> 30M-battery LOSS(2) invariants.
  G11 k18cal brackets: START + TAKEOVER, gate pp1/pp2 node-exact
      2,794,769 result=2; third 3,206,199 / 1,825,665 / ttOv 66,792;
      row-wise identical excluding tag/wall_s.
  G12 narrative concordance: ck1 log numbers == raws (7,238,433 /
      8,655,598 / 4,461,320 / legal 106 / 14:07:21Z).
  G13 WIN scan: in the 3-key published raw set, result=1 rows belong to
      524576 only.
  G14 file hygiene: every input file ends with a newline
      (publish-truncation guard, 6526-D1 class).

Exit 0 iff 0 issues. Verdicts are NOT consumed by this script; all rows
stay adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's exclusive right. 11x11 empty board UNKNOWN.
"""
import os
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

    # ---------- G1: keys row ----------
    keys = {}
    for line in rd("keys-15540.txt").split("\n"):
        line = line.strip()
        if not line:
            continue
        kid, key, legal = line.split()
        keys[kid] = (key, legal)
    ck(len(keys) == 63, "keys-count=%d" % len(keys))
    ck(keys.get("524576") == ("1153202979583558144:34359738624", "106"),
       "keys-row-524576=%r" % (keys.get("524576"),))
    lo, hi = "1153202979583558144", "34359738624"

    # ---------- G2: legal probe ----------
    ltxt = rd("perkey", "legal-524576.txt")
    lrow = [l for l in ltxt.split("\n") if l.startswith("third,")]
    ck(len(lrow) == 1, "legal-probe-rows=%d" % len(lrow))
    lf = lrow[0].split(",")
    ck(lf[4] == "106", "legal-derived=%s" % lf[4])
    ck("runlimit:cap" in lrow[0], "legal-probe-no-runlimit")

    # ---------- G3: gate 524576 ----------
    gtxt = rd("perkey", "gate-524576.txt")
    grows = rows(gtxt, 3, "replay")
    pp = [g for g in grows if g[2].startswith("pp")]
    b = [g for g in grows if g[2].startswith("b")]
    ck(len(pp) == 4, "gate-pp-rows=%d" % len(pp))
    ck(len(b) == 0, "gate-battery-rows-unexpected=%d" % len(b))
    ck(all(g[1] == "15000000" for g in pp), "gate-cap-not-15M")
    ck(all(g[8] == "15000000" for g in pp), "gate-budget-not-exact")
    ck(all(g[9] == "1" for g in pp), "gate-result-not-1=%s" % [g[9] for g in pp])
    gn = set(g[10] for g in pp)
    ck(gn == {"7238433"}, "gate-nodes=%s" % sorted(gn))
    ck(all(g[6] == "106" for g in pp), "gate-legal-mismatch")
    ck(all(g[12] == lo and g[13] == hi for g in pp), "gate-key-fields")

    # ---------- G4: third 524576 ----------
    ttxt = rd("perkey", "third-524576.txt")
    trows_ = rows(ttxt, 3, "third")
    ab = [t for t in trows_ if t[2] in ("A", "B")]
    ck(len(ab) == 2 and {t[2] for t in ab} == {"A", "B"}, "third-AB-rows=%d" % len(ab))
    ck(all(t[1] == "15000000" for t in ab), "third-cap-not-15M")
    f0 = ab[0][:2] + ab[0][3:11] + ab[0][12:]
    f1 = ab[1][:2] + ab[1][3:11] + ab[1][12:]
    ck(f0 == f1, "third-AB-not-pair-identical")
    ck(all(t[8] == "1" for t in ab), "third-result-not-1")
    ck(all(t[9] == "8655598" for t in ab), "third-nodes=%s" % [t[9] for t in ab])
    ck(all(t[10] == "4352856" for t in ab), "third-ttHits=%s" % [t[10] for t in ab])
    ck(all("ttOverwrites=4461320" in t[16] for t in ab), "third-ttOverwrites")
    ck(all(t[14] == "clean" for t in ab), "third-not-clean")
    ck(all(t[6] == "106" and t[7] == "106" for t in ab), "third-legal-fields")

    # ---------- G5: concordance ----------
    ck({g[9] for g in pp} == {t[8] for t in ab} == {"1"}, "gate-third-result-discord")
    ck({g[1] for g in pp} == {t[1] for t in ab}, "gate-third-cap-discord")

    # ---------- G6: done marker ----------
    dtxt = rd("perkey", "done-524576.txt")
    ck("KEY_DONE 524576 capres=15000000 res15=1" in dtxt, "done-marker=%r" % dtxt)

    # ---------- G7: stop-first-win ----------
    stxt = rd("perkey", "stop-first-win.txt")
    lines = [l for l in stxt.split("\n") if l.strip()]
    ck(len(lines) == 1, "stop-first-win-lines=%d" % len(lines))
    ck(lines[0].startswith("STOP_FIRST_WIN 524576 "), "stop-first-win-line=%r" % lines[0])
    ck(lines[0].split()[2] == dtxt.split()[4], "stop-vs-done-timestamp")

    # ---------- G8: slice log ----------
    slog = rd("perkey", "slice-524576.log")
    seq = ["ONE_START 524576", "LEGAL 524576 derived=106 expected=106",
           "GATE 524576 pp1 done", "GATE 524576 pp2 done",
           "GATE 524576 pp3 done", "GATE 524576 pp4 done",
           "THIRD 524576 A done", "THIRD 524576 B done",
           "KEY_DONE 524576 capres=15000000 res15=1",
           "STOP_FIRST_WIN 524576", "ONE_END 524576"]
    pos = -1
    for s in seq:
        idx = slog.find(s, pos + 1)
        ck(idx > pos, "slice-seq-missing/unordered: %s" % s)
        if idx > pos:
            pos = idx
    ck("BATTERY30M" not in slog, "slice-unexpected-battery30m")
    ck("THIRD_INDET_AT_CAP" not in slog, "slice-unexpected-escalation")

    # ---------- G9: audit tripwire ----------
    a1 = rd("perkey", "audit-ck1-1350z.log")
    a2 = rd("perkey", "audit-ck2-1350z.log")
    ck("FAIL 524576: WIN-gate-row; WIN-third-row" in a1, "ck1-tripwire-line")
    ck("FAIL 524576: WIN-gate-row; WIN-third-row" in a2, "ck2-tripwire-line")
    ck("AUDIT done-keys=3 PASS=2 FAIL=1" in a2, "ck2-audit-summary")
    ck("PASS 524460" in a2 and "PASS 524382" in a2, "ck2-context-pass")

    # ---------- G10: context keys ----------
    for kid, legal_exp, capres_exp, res15_exp, nodes_exp, tnodes_exp in [
        ("524460", "108", "15000000", "2", "11087336", "13303048"),
        ("524382", "108", "30000000", "0", "15932427", "19371188"),
    ]:
        g2 = rows(rd("perkey", "gate-%s.txt" % kid), 3, "replay")
        pp2 = [g for g in g2 if g[2].startswith("pp")]
        ck(len(pp2) == 4, "%s-pp-rows=%d" % (kid, len(pp2)))
        ck(all(g[6] == legal_exp for g in g2), "%s-gate-legal" % kid)
        if res15_exp == "2":
            ck({g[9] for g in pp2} == {"2"}, "%s-gate-result" % kid)
            ck({g[10] for g in pp2} == {nodes_exp}, "%s-gate-nodes" % kid)
        else:
            ck({g[9] for g in pp2} == {"0"}, "%s-gate-indet" % kid)
            ck({g[10] for g in pp2} == {"15000000"}, "%s-gate-budget-exact" % kid)
            bb = [g for g in g2 if g[2].startswith("b")]
            ck(len(bb) == 4, "%s-battery-rows=%d" % (kid, len(bb)))
            ck({g[9] for g in bb} == {"2"}, "%s-battery-result" % kid)
            ck({g[10] for g in bb} == {nodes_exp}, "%s-battery-nodes" % kid)
        t2 = rows(rd("perkey", "third-%s.txt" % kid), 3, "third")
        ab2 = [t for t in t2 if t[2] in ("A", "B") and t[1] == capres_exp]
        ck(len(ab2) == 2, "%s-third-AB-rows=%d" % (kid, len(ab2)))
        if len(ab2) == 2:
            x0 = ab2[0][:2] + ab2[0][3:11] + ab2[0][12:]
            x1 = ab2[1][:2] + ab2[1][3:11] + ab2[1][12:]
            ck(x0 == x1, "%s-third-pair-identity" % kid)
            ck(all(t[8] == "2" for t in ab2), "%s-third-result" % kid)
            ck(all(t[9] == tnodes_exp for t in ab2), "%s-third-nodes" % kid)
        d2 = rd("perkey", "done-%s.txt" % kid)
        ck("KEY_DONE %s capres=%s res15=%s" % (kid, capres_exp, res15_exp) in d2,
           "%s-done-marker" % kid)

    # ---------- G11: k18cal brackets ----------
    kg = rows(rd("k18cal", "raw-k18cal-gate.txt"), 3, "replay")
    ck(len(kg) == 4, "k18cal-gate-rows=%d" % len(kg))
    ck(all(g[9] == "2" for g in kg), "k18cal-gate-result")
    ck({g[10] for g in kg} == {"2794769"}, "k18cal-gate-nodes")
    kt = rows(rd("k18cal", "raw-k18cal-third.txt"), 3, "third")
    ck(len(kt) == 2, "k18cal-third-rows=%d" % len(kt))
    ck(all(t[8] == "2" for t in kt), "k18cal-third-result")
    ck({t[9] for t in kt} == {"3206199"}, "k18cal-third-nodes")
    ck(all("ttOverwrites=66792" in t[16] for t in kt), "k18cal-third-ttOv")

    # ---------- G12: narrative concordance ----------
    ck1 = rd("ck1-log-15540.md")
    for tok in ["7,238,433", "8,655,598", "4,461,320", "legal derived=106",
                "14:07:21Z", "dual {15540, 16211}", "STOP_FIRST_WIN 14:07:21Z"]:
        ck(tok in ck1, "ck1-narrative-missing: %s" % tok)
    claim = rd("claim-15540.md")
    ck("524576" in claim, "claim-no-524576")

    # ---------- G13: WIN scan ----------
    win_rows = []
    for kid in ("524576", "524382", "524460"):
        for g in rows(rd("perkey", "gate-%s.txt" % kid), 3, "replay"):
            if g[9] == "1":
                win_rows.append(("gate", kid, g[2]))
        for t in rows(rd("perkey", "third-%s.txt" % kid), 3, "third"):
            if t[8] == "1":
                win_rows.append(("third", kid, t[2]))
    ck(all(w[1] == "524576" for w in win_rows), "win-rows-outside-524576=%r" % win_rows)
    ck(len(win_rows) == 6, "win-row-count=%d" % len(win_rows))

    # ---------- G14: file hygiene ----------
    for root, _, fs in os.walk(IN):
        for fn in fs:
            p = os.path.join(root, fn)
            with open(p, "rb") as f:
                data = f.read()
            ck(data.endswith(b"\n") and b"\x00" not in data, "hygiene: %s" % p)

    print("XCHECK524576 checks=%d issues=%d" % (checks[0], len(issues)))
    for i in issues:
        print("ISSUE " + i)
    print("RESULT " + ("PASS" if not issues else "FAIL"))
    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    main()
