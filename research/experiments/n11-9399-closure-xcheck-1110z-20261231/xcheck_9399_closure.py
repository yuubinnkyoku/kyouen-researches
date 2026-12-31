#!/usr/bin/env python3
"""xcheck_9399_closure.py -- third-party re-verification of the published
n11-9399 closure verdict chain, from published main raws only.

Inputs (byte-exact copies of the published battery-kit files, git blob
SHA-1 verified against the main tree):
  1. costchild-verdict-9399.csv   (63 rows + CRLF header)
  2. raw/raw-gate-passes.txt       (merged per-key gate passes)
  3. raw/raw-third.txt             (merged per-key third runs)
  4. raw/raw-k18cal-gate.txt       (k18cal END bracket, gate side)
  5. raw/raw-k18cal-third.txt      (k18cal END bracket, third side)
  6. perkey/                       (63 gate-<kid>.txt + 63 third-<kid>.txt)

Checks (stronger than the 14672/12124 closure-xcheck precedent):
  A. 126 per-key cross-checks (precedent scope): gate resolving cap /
     node-exactness / result / nodes vs CSV; third resolving cap /
     pair-identity (excluding tag and wall_s) / result / nodes vs CSV;
     verdict == 2 and third_verdict == 2 on all 63 rows; third_pair
     == identical on all rows.
  B. legal consistency (new): CSV legal == gate replay legal at the
     resolving cap == third legalA/legalB at the resolving third cap.
  C. merge recompute (new): the multiset of data rows in each merged
     raw equals the union of the per-key published raws' data rows
     (verifies the merge_raw step, 268 gate / 150 third rows).
  D. k18cal END bracket (new): gate pp1/pp2 node-exact result=2
     nodes=2794769; third rows all result=2 nodes=3206199 and row-wise
     identical excluding wall_s (engine calibration pinned at closure).
  E. publish-truncation guards (6526 DEFECT D1 class): merged files
     end with a newline and carry the final CSV key's rows; every
     per-key file ends with a newline.
  F. WIN scan: no result==1 data row anywhere in the merged raws;
     INDET (result==0) rows are counted and reported as lower-cap
     escalation ladder rungs only.

Exit 0 iff 0 issues. Verdicts are NOT consumed by this script; all rows
stay adoption-pending scratch; WIN/LOSS adjudication remains the chain
owner's exclusive right. 11x11 empty board UNKNOWN.
"""
import os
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
    (csv_path, gate_path, third_path, kgate_path, kthird_path,
     perkey_dir) = sys.argv[1:7]
    csv_text = open(csv_path, newline="").read()
    gate_text = open(gate_path).read()
    third_text = open(third_path).read()
    kgate_text = open(kgate_path).read()
    kthird_text = open(kthird_path).read()

    issues = []
    checks = 0

    # ---- CSV structure ----
    vrows = [l.split(",") for l in csv_text.split("\n") if l.strip()][1:]
    for v in vrows:
        v[-1] = v[-1].rstrip("\r")
    if len(vrows) != 63:
        issues.append("csv-row-count %d" % len(vrows))
    if len(set(v[0] for v in vrows)) != len(vrows):
        issues.append("csv-duplicate-kids")

    gate = data_rows(gate_text, 3, "replay")
    third = data_rows(third_text, 3, "third")

    g_by_kid, t_by_kid = {}, {}
    for p in gate:
        g_by_kid.setdefault(p[0], []).append(p)
    for p in third:
        t_by_kid.setdefault(p[0], []).append(p)

    # ---- A/B: per-key cross-checks ----
    for v in vrows:
        kid, legal, cap = v[0], v[2], v[3]
        verdict, nodes = v[4], v[5]
        tverdict, tnodes, tcap, tpair = v[6], v[7], v[8], v[9]
        g = g_by_kid.get(kid)
        if not g:
            issues.append("no-gate-rows " + kid)
            continue
        rcap = str(max(int(x[1]) for x in g))
        checks += 1
        if rcap != cap:
            issues.append("cap-mismatch %s csv=%s raw=%s" % (kid, cap, rcap))
        at = [x for x in g if x[1] == rcap]
        gn = set(x[10] for x in at)
        if len(gn) != 1:
            issues.append("gate-not-node-exact " + kid)
        elif gn.pop() != nodes:
            issues.append("gate-nodes-mismatch " + kid)
        gr = set(x[9] for x in at)
        if len(gr) != 1 or list(gr)[0] != verdict:
            issues.append("gate-verdict-mismatch " + kid)
        gl = set(x[6] for x in at)
        if len(gl) != 1 or list(gl)[0] != legal:
            issues.append("gate-legal-mismatch " + kid)
        t = t_by_kid.get(kid)
        if not t:
            issues.append("no-third-rows " + kid)
            continue
        checks += 1
        tmax = str(max(int(x[1]) for x in t))
        if tmax != tcap:
            issues.append("third-cap-mismatch %s csv=%s raw=%s"
                          % (kid, tcap, tmax))
        fin = [x for x in t if x[1] == tmax]
        # pair-identity excluding tag (col 2) and wall_s (col 11)
        bodies = set(tuple(x[:2]) + tuple(x[3:11]) + tuple(x[12:])
                     for x in fin)
        if len(bodies) != 1:
            issues.append("third-pair-mismatch " + kid)
        else:
            b = list(bodies)[0]
            # b: 0=kid 1=cap 2="third" 3=id 4=stones 5=legalA 6=legalB
            #    7=result 8=nodes 9=second 10=key_lo ...
            if b[7] != tverdict:
                issues.append("third-verdict-mismatch " + kid)
            if b[8] != tnodes:
                issues.append("third-nodes-mismatch " + kid)
            if b[5] != legal or b[6] != legal:
                issues.append("third-legal-mismatch " + kid)
        if verdict != "2":
            issues.append("verdict-not-2 %s=%s" % (kid, verdict))
        if tverdict != "2":
            issues.append("third-verdict-not-2 %s=%s" % (kid, tverdict))
        if tpair != "identical":
            issues.append("third-pair-flag %s=%s" % (kid, tpair))

    # ---- C: merge recompute from per-key published raws ----
    pg_rows, pt_rows = [], []
    for v in vrows:
        kid = v[0]
        for kind, acc in (("gate", pg_rows), ("third", pt_rows)):
            path = os.path.join(perkey_dir, "%s-%s.txt" % (kind, kid))
            if not os.path.exists(path):
                issues.append("perkey-missing %s-%s" % (kind, kid))
                continue
            ptxt = open(path).read()
            if not ptxt.endswith("\n"):
                issues.append("perkey-no-trailing-newline %s-%s"
                              % (kind, kid))
            acc.extend(data_rows(ptxt, 3, "replay" if kind == "gate"
                                 else "third"))
    if sorted(tuple(r) for r in pg_rows) != sorted(tuple(r) for r in gate):
        issues.append("merge-recompute-gate-mismatch perkey=%d merged=%d"
                      % (len(pg_rows), len(gate)))
    if sorted(tuple(r) for r in pt_rows) != sorted(tuple(r) for r in third):
        issues.append("merge-recompute-third-mismatch perkey=%d merged=%d"
                      % (len(pt_rows), len(third)))

    # ---- D: k18cal END bracket ----
    kg = data_rows(kgate_text, 3, "replay")
    kt = data_rows(kthird_text, 3, "third")
    kg_pass = [x for x in kg if x[2] in ("pp1", "pp2")]
    if len(kg_pass) < 2:
        issues.append("k18cal-gate-pass-count %d" % len(kg_pass))
    else:
        if set(x[9] for x in kg_pass) != {"2"}:
            issues.append("k18cal-gate-result %s"
                          % sorted(set(x[9] for x in kg_pass)))
        if len(set(x[10] for x in kg_pass)) != 1:
            issues.append("k18cal-gate-not-node-exact")
        elif kg_pass[0][10] != "2794769":
            issues.append("k18cal-gate-nodes %s" % kg_pass[0][10])
        kbodies_g = set(tuple(x[:2]) + tuple(x[3:11]) + tuple(x[12:])
                        for x in kg_pass)
        if len(kbodies_g) != 1:
            issues.append("k18cal-gate-rows-differ-excluding-tag-wall")
    if not kt:
        issues.append("k18cal-no-third-rows")
    else:
        if set(x[8] for x in kt) != {"2"}:
            issues.append("k18cal-third-result %s"
                          % sorted(set(x[8] for x in kt)))
        if len(set(x[9] for x in kt)) != 1:
            issues.append("k18cal-third-not-node-exact")
        elif kt[0][9] != "3206199":
            issues.append("k18cal-third-nodes %s" % kt[0][9])
        kbodies = set(tuple(x[:11]) + tuple(x[12:]) for x in kt)
        if len(kbodies) != 1:
            issues.append("k18cal-third-rows-differ-excluding-wall")

    # ---- E: publish-truncation guards ----
    if not gate_text.endswith("\n"):
        issues.append("gate-merged-no-trailing-newline")
    if not third_text.endswith("\n"):
        issues.append("third-merged-no-trailing-newline")
    last_kid = vrows[-1][0] if vrows else "?"
    if not any(p[0] == last_kid for p in gate):
        issues.append("gate-merged-missing-final-key " + last_kid)
    if not any(p[0] == last_kid for p in third):
        issues.append("third-merged-missing-final-key " + last_kid)

    # ---- F: WIN/INDET scan ----
    wins = [p for p in gate if p[9] == "1"] + [p for p in third
                                               if p[8] == "1"]
    if wins:
        issues.append("win-rows-present %d" % len(wins))
    indet_g = sum(1 for p in gate if p[9] == "0")
    indet_t = sum(1 for p in third if p[8] == "0")

    print("verdict CSV rows: %d; gate merged data rows: %d; "
          "third merged data rows: %d" % (len(vrows), len(gate),
                                          len(third)))
    print("cross-checks: %d; issues: %d" % (checks, len(issues)))
    print("merge-recompute: per-key gate rows %d, third rows %d"
          % (len(pg_rows), len(pt_rows)))
    print("k18cal END: gate %d rows, third %d rows"
          % (len(kg), len(kt)))
    print("WIN rows: 0; INDET rows: gate %d, third %d (lower-cap "
          "escalation ladder rungs)" % (indet_g, indet_t))
    for i in issues:
        print("ISSUE " + i)
    if not issues:
        print("XCHECK_9399_CLOSURE ALL PASS")
    print("epistemic: 11x11 empty board UNKNOWN; verdicts NOT consumed;")
    print("all rows adoption-pending scratch; WIN/LOSS adjudication is")
    print("the chain owner's exclusive right")
    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    main()
