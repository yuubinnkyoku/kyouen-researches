#!/usr/bin/env python3
"""xcheck_rexcheck.py -- post-1515z WIN-key re-cross-reference against the
frozen u63 children worklist (u63 citation re-xcheck, 0245z lane, 2026-12-30).

The 1515z consume-the-registry xcheck (n11-u63-citation-xcheck-1515z-20261228,
commit 86209f7c) swept the then-complete 132-key WIN universe against the
frozen u63 children CSV (git blob 607a2b14) and found 7 citation-closable
new u63 classes. Four WIN keys were published AFTER that xcheck's main tip
(d05a59fe, 2026-12-28 15:22:44Z) and were never swept against the u63 band:

  304116  8459 battery STOP_AT_WIN terminal closure d39df082 (1550z lane,
          2026-12-28 16:17:57Z), third-party xcheck a2276d4b ALL PASS.
          WIN(1) @15M two-impl: gate pp1-pp4 node-exact 9,750,497 result=1
          4/4; third A/B pair-identical 11,645,449 result=1 clean; legal 106.
  496101  29762 battery STOP_AT_WIN terminal closure ck1 f5a20a84 (1700z
          lane, 2026-12-28 18:37:29Z) + 60M supp ck2 a350afcbc (18:43:00Z).
          WIN(1) @30M gate 4/4 node-exact 25,564,878; third A60/B60 @60M
          pair-identical result=1 nodes 15,239,233; legal 100.
  885619  34070 battery STOP_AT_WIN terminal closure 9c25e41244 (2100z lane,
          2026-12-29 22:52:36Z), third-party xcheck 3061101f8c PASS=2009
          FAIL=0. WIN(1): gate b1-b4 @30M node-exact 25,239,085 result=1 4/4
          (+ supp60 c1-c4 @60M node-exact), third A60/B60 @60M 32,269,379
          result=1 clean pair-identical; legal 100.
  562666  same 34070 closure 9c25e41244 + xcheck 3061101f8c. WIN(1): gate
          b1-b4 @30M node-exact 25,183,684 result=1 4/4 (+ supp60 c1-c4 @60M
          node-exact), third A60/B60 @60M 30,566,870 result=1 clean
          pair-identical; legal 104.
  383911  10897 battery STOP_AT_WIN TERMINAL ck15 0d30d5afda (1050z lane,
          2026-12-29 12:18:54Z). WIN(1) @15M two-impl: gate pp1-pp4 node-exact
          6,310,603 result=1 4/4; third A/B pair-identical 7,289,056 result=1
          clean; legal 88; adjudication-pending (as every row).

This script re-runs the same cross-reference for exactly those 5 keys
against the SAME frozen sources as the 1515z xcheck (children CSV blob
607a2b14, per-class summary blob 95707ba7), and reports every served class
with serves_unknown_counts == 63 (the 70 new u63-band classes, viable_rank
212-281) that is not one of the 7 already-known citation-closable classes.

Read-only planning computation: no verdict is asserted or consumed; WIN/LOSS
adjudication and class-closure decisions are the chain owner's exclusive
right. 11x11 empty board UNKNOWN.

Usage: python3 xcheck_rexcheck.py [children_csv] [per_class_csv]
  (defaults: the repo checkout paths under
   research/experiments/n11-next-bracket-r6-u63-bandscan-1450z-20261228/)
Both CRLF (repo original) and LF (transport-normalized copy) input parse
identically; the parser strips a trailing \r per field.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CHILDREN = os.path.join(
    HERE, "..", "..", "n11-next-bracket-r6-u63-bandscan-1450z-20261228",
    "output", "band-scan-u63", "next-bracket-children-r6-u63.csv")
DEFAULT_PERCLASS = os.path.join(
    HERE, "..", "..", "n11-next-bracket-r6-u63-bandscan-1450z-20261228",
    "output", "band-scan-u63", "per-class-summary-r6-u63.csv")

# (kid, source-label, evidence-summary) -- all published after 2026-12-28
# 15:22:44Z (the 1515z xcheck main tip d05a59fe); see module docstring.
POST_1515Z_WIN_KEYS = [
    ("304116", "8459-closure-d39df082",
     "WIN(1) @15M two-impl; gate pp1-pp4 node-exact 9750497 result=1 4/4; "
     "third A/B pair-identical 11645449 result=1 clean; legal 106; "
     "third-party xcheck a2276d4b ALL PASS"),
    ("496101", "29762-closure-f5a20a84+a350afcbc",
     "WIN(1) @30M gate 4/4 node-exact 25564878; third A60/B60 @60M "
     "pair-identical result=1 nodes 15239233; legal 100"),
    ("885619", "34070-closure-9c25e41244",
     "WIN(1); gate b1-b4 @30M node-exact 25239085 result=1 4/4 (+supp60 c1-c4 "
     "@60M node-exact); third A60/B60 @60M 32269379 result=1 clean "
     "pair-identical; legal 100; third-party xcheck 3061101f8c PASS=2009 FAIL=0"),
    ("562666", "34070-closure-9c25e41244",
     "WIN(1); gate b1-b4 @30M node-exact 25183684 result=1 4/4 (+supp60 c1-c4 "
     "@60M node-exact); third A60/B60 @60M 30566870 result=1 clean "
     "pair-identical; legal 104; third-party xcheck 3061101f8c PASS=2009 FAIL=0"),
    ("383911", "10897-terminal-0d30d5afda",
     "WIN(1) @15M two-impl; gate pp1-pp4 node-exact 6310603 result=1 4/4; "
     "third A/B pair-identical 7289056 result=1 clean; legal 88; "
     "adjudication-pending (as every row)"),
]

# Classes already resolved/closed by their own battery (a witness hit on
# these is NOT a new citation-closable discovery).
CLOSED_CLASSES = {"8459", "10897", "29762", "34070", "14846"}

# The 7 citation-closable classes already published by the 1515z xcheck
# (commit 86209f7c, confirmed by the 1450z third-party xcheck 7ae59298).
KNOWN_CITATION_CLOSABLE = {"9486", "16211", "16865", "20114", "23768", "33006", "33879"}


def read_rows(path):
    rows = []
    with open(path, newline="") as f:
        for row in csv.reader(f):
            rows.append([c.strip() for c in row])
    return rows


def main():
    children_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_CHILDREN
    perclass_path = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_PERCLASS

    checks = []

    # A1: children CSV parse
    rows = read_rows(children_path)
    header, data = rows[0], rows[1:]
    checks.append(("A1 children CSV parse (header + data rows)",
                   header == ["priority", "s5_index", "key", "legal",
                              "serves_count", "serves_classes",
                              "serves_unknown_counts", "is_1500z_winchild_key"],
                   len(data)))

    # A2: per-class summary parse; 70 new u63 classes at unknown 63
    prows = read_rows(perclass_path)
    pheader, pdata = prows[0], prows[1:]
    rank_of = {}
    unknown_of = {}
    status_of = {}
    new63 = set()
    for r in pdata:
        rank_of[r[1]] = r[0]
        unknown_of[r[1]] = r[2]
        status_of[r[1]] = r[4]
        if r[2] == "63":
            new63.add(r[1])
    checks.append(("A2 per-class summary (281 classes, 70 at unknown 63)",
                   len(pdata) == 281 and len(new63) == 70, len(pdata)))

    # A3: all 5 post-1515z WIN keys present in the children CSV
    by_kid = {}
    for r in data:
        by_kid.setdefault(r[1], []).append(r)
    missing = [k for k, _, _ in POST_1515Z_WIN_KEYS if k not in by_kid]
    checks.append(("A3 5/5 post-1515z WIN keys in children CSV", not missing, 5 - len(missing)))

    # A4: cross-reference -- every served class with unknown 63
    sweep = []
    new_hits = []  # (class, witness kid, evidence)
    for kid, source, evidence in POST_1515Z_WIN_KEYS:
        for r in by_kid.get(kid, []):
            classes = r[5].split()
            unknowns = r[6].split()
            hits = [c for c, u in zip(classes, unknowns) if u == "63"]
            new_only = [c for c in hits
                        if c not in KNOWN_CITATION_CLOSABLE
                        and c not in CLOSED_CLASSES]
            sweep.append([kid, source, "1", r[5], r[6],
                          ";".join(hits) if hits else "",
                          ";".join(new_only) if new_only else ""])
            for c in new_only:
                new_hits.append((c, kid, source, evidence))

    # A5: new-hit classes are new u63 classes, status unknown, no winchild flag
    a5_ok = True
    for c, _, _, _ in new_hits:
        if c not in new63 or status_of.get(c) != "unknown":
            a5_ok = False
    checks.append(("A5 new-hit classes are unknown-63 new u63 classes", a5_ok,
                    len(new_hits)))

    # A6: witness legal values match the published measurements
    expected_legal = {"304116": "106", "496101": "100", "885619": "100",
                      "562666": "104", "383911": "88"}
    a6_ok = all(
        all(r[3] == expected_legal[kid] for r in by_kid[kid])
        for kid in expected_legal)
    checks.append(("A6 witness legal values match published measurements", a6_ok, 5))

    # A7: no new-hit class is claimed by an ACTIVE in-flight battery kit on
    # main (verified at publish time by commit/code search; recorded here as
    # the pre-push re-check result). Closed classes are excluded upstream.
    active = {"6526", "9399", "11868", "12016", "12124", "12166", "12243",
              "34848"}
    a7 = [c for c, _, _, _ in new_hits if c in active]
    checks.append(("A7 no new-hit class is claimed by an active battery", not a7,
                   len(a7)))

    print("== u63 citation re-xcheck (post-1515z WIN keys) ==")
    for name, ok, n in checks:
        print("%s %s (n=%s)" % ("PASS" if ok else "FAIL", name, n))
    print()
    print("kid,source,in_children_csv,serves_classes,serves_unknown_counts,new63_hits,new_citation_closable")
    for s in sweep:
        print(",".join(s))
    print()
    seen = set()
    for c, kid, source, evidence in sorted(new_hits, key=lambda x: int(rank_of.get(x[0], "0"))):
        if c in seen:
            continue
        seen.add(c)
        print("NEW_CITATION_CLOSABLE %s rank=%s witness=%s (%s): %s"
              % (c, rank_of.get(c, "?"), kid, source, evidence))

    all_pass = all(ok for _, ok, _ in checks)
    print()
    print("AUDIT %s (%d checks)" % ("ALL PASS" if all_pass else "FAIL PRESENT", len(checks)))
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
