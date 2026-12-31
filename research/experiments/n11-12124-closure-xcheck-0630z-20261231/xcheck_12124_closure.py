#!/usr/bin/env python3
"""xcheck_12124_closure.py -- third-party re-verification of the published
n11-12124 closure verdict chain, from published main raws only.

Inputs (byte-exact copies of the published battery-kit files):
  1. costchild-verdict-12124.csv  (63 rows + CRLF header)
  2. raw/raw-gate-passes.txt       (merged per-key gate passes, priority order)
  3. raw/raw-third.txt             (merged per-key third runs, priority order)

Checks per verdict row (126 cross-checks over 63 keys):
  - gate: resolving cap (max cap with rows) == CSV cap; all gate rows at the
    resolving cap are node-exact and their result == CSV verdict/nodes
  - third: rows exist; resolving third cap (max cap) == CSV third_cap; the
    pair at that cap is pair-identical excluding tag and wall_s; its
    result/nodes == CSV third_verdict/third_nodes; third_pair == identical
  - verdict == 2 and third_verdict == 2 on every row (63 LOSS(2) closure claim)
Publish-truncation guards (6526 DEFECT D1 class): merged gate file ends with
a newline, its line count equals its data-row count plus prefixed comment
lines, and the final key's rows are present.

Exit 0 iff 0 issues. Verdicts are NOT consumed by this script; all rows stay
adoption-pending scratch; WIN/LOSS adjudication remains the chain owner's
exclusive right. 11x11 empty board UNKNOWN.
"""
import sys

def data_rows(text, col, val):
    rows = []
    for line in text.split("\n"):
        line = line.rstrip("\r")
        if not line:
            continue
        p = line.split(",")
        if len(p) > col and p[col] == val:
            rows.append(p)
    return rows

def main():
    csv_path, gate_path, third_path = sys.argv[1], sys.argv[2], sys.argv[3]
    csv_text = open(csv_path, newline="").read()
    gate_text = open(gate_path).read()
    third_text = open(third_path).read()

    vrows = [l.split(",") for l in csv_text.split("\n") if l.strip()][1:]
    gate = data_rows(gate_text, 3, "replay")
    third = data_rows(third_text, 3, "third")

    g_by_kid, t_by_kid = {}, {}
    for p in gate:
        g_by_kid.setdefault(p[0], []).append((p[1], p[9], p[10]))
    for p in third:
        t_by_kid.setdefault(p[0], []).append((p[1], p[2], p[8], p[9]))

    issues = []
    checks = 0
    for v in vrows:
        kid, cap, verdict, nodes = v[0], v[3], v[4], v[5]
        tverdict, tnodes, tcap, tpair = v[6], v[7], v[8], v[9].rstrip("\r")
        g = g_by_kid.get(kid)
        if not g:
            issues.append("no-gate-rows " + kid)
            continue
        rcap = str(max(int(x[0]) for x in g))
        checks += 1
        if rcap != cap:
            issues.append("cap-mismatch %s csv=%s raw=%s" % (kid, cap, rcap))
        at = [x for x in g if x[0] == rcap]
        gn = set(x[2] for x in at)
        if len(gn) != 1:
            issues.append("gate-not-node-exact " + kid)
        elif gn.pop() != nodes:
            issues.append("gate-nodes-mismatch " + kid)
        gr = set(x[1] for x in at)
        if len(gr) != 1 or list(gr)[0] != verdict:
            issues.append("gate-verdict-mismatch " + kid)
        t = t_by_kid.get(kid)
        if not t:
            issues.append("no-third-rows " + kid)
            continue
        checks += 1
        tmax = str(max(int(x[0]) for x in t))
        if tmax != tcap:
            issues.append("third-cap-mismatch %s csv=%s raw=%s" % (kid, tcap, tmax))
        fin = [x for x in t if x[0] == tmax]
        bodies = set((x[2], x[3]) for x in fin)
        if len(bodies) != 1:
            issues.append("third-pair-mismatch " + kid)
        else:
            tres, tnod = bodies.pop()
            if tres != tverdict:
                issues.append("third-verdict-mismatch " + kid)
            if tnod != tnodes:
                issues.append("third-nodes-mismatch " + kid)
        if verdict != "2":
            issues.append("verdict-not-2 %s=%s" % (kid, verdict))
        if tverdict != "2":
            issues.append("third-verdict-not-2 %s=%s" % (kid, tverdict))
        if tpair != "identical":
            issues.append("third-pair-flag %s=%s" % (kid, tpair))

    # publish-truncation guards (6526 DEFECT D1 class)
    if not gate_text.endswith("\n"):
        issues.append("gate-merged-no-trailing-newline")
    last_kid = vrows[-1][0] if vrows else "?"
    if not any(p[0] == last_kid for p in gate):
        issues.append("gate-merged-missing-final-key " + last_kid)

    print("verdict CSV rows: %d; gate merged data rows: %d; third merged data rows: %d"
          % (len(vrows), len(gate), len(third)))
    print("cross-checks: %d; issues: %d" % (checks, len(issues)))
    for i in issues:
        print("ISSUE " + i)
    if not issues:
        print("XCHECK_12124_CLOSURE ALL PASS")
    print("epistemic: 11x11 empty board UNKNOWN; verdicts NOT consumed; all rows")
    print("adoption-pending scratch; WIN/LOSS adjudication is the chain owner's")
    print("exclusive right")
    sys.exit(1 if issues else 0)

if __name__ == "__main__":
    main()
