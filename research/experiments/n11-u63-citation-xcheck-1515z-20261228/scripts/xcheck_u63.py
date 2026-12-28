#!/usr/bin/env python3
"""Reproduce the u63 consume-the-registry citation-xcheck (1515z, 2026-12-28).

Reads the published inputs from a repo checkout and rebuilds:
  - the WIN-key universe (132 keys): registry baseline + addenda 1-7 deltas
    + addendum-9 draft + the explicit post-draft closure list + the 1500z
    8816 winchild;
  - the cross-reference against the frozen u63 children worklist;
  - the 7 citation-closable new u63 classes.

Read-only. No verdict is asserted or consumed; every WIN row is
adoption-pending scratch; WIN/LOSS adjudication is the chain owner's
exclusive right. 11x11 empty board: UNKNOWN.
"""
import csv
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]  # research/experiments/<kit>/scripts -> repo root

CHILDREN = REPO / "research/experiments/n11-next-bracket-r6-u63-bandscan-1450z-20261228/output/band-scan-u63/next-bracket-children-r6-u63.csv"
PERCLASS = REPO / "research/experiments/n11-next-bracket-r6-u63-bandscan-1450z-20261228/output/band-scan-u63/per-class-summary-r6-u63.csv"
REG_BASE = REPO / "research/experiments/n11-published-winchild-registry-addendum8-1050z-20261223/input/published-verdict-rows.csv"
REG_DELTAS = REPO / "research/experiments/n11-published-winchild-registry-addendum8-1050z-20261223/input"
DRAFT9 = REPO / "research/experiments/n11-winchild-registry-addendum-9-draft-2050z-20261226/output/addendum-9-winrows-draft.csv"

# Post-draft STOP_AT_WIN closures (2026-12-27..28), verified in closure
# commit messages; 32518 is full-LOSS (no WIN child), 14791 pending-ruling.
POST_DRAFT = {
    773819: "24707 closure 0215z 12-27",
    561426: "26226 closure 0305z 12-27 (8f4b65a3)",
    556254: "26881 closure 0305z 12-27 (2e456c48)",
    495269: "29204 closure 0305z 12-27 (971f4b93)",
    892850: "29951 closure 0600z 12-27 (1fbccee6)",
    900125: "30316 closure 0600z 12-27 (b25f841f)",
    896783: "30316 closure 0600z 12-27 (b25f841f)",
    902952: "30541 closure 1947z 12-27 (d84675aa)",
    958297: "34812 closure 2351z 12-27 (39ebfb59)",
    962146: "34839 closure 0041z 12-28 (98b887a2)",
    954144: "33779 closure 0959z 12-28 (3246dd0b; third-party audit 1bef9f5a)",
}
WINCHILD_8816 = 313364  # the 1500z 8816 winchild (is_1500z_winchild_key=1)


def win_kids_from_registry(path):
    kids = set()
    with open(path, newline="") as f:
        for row in csv.reader(f):
            if not row or row[0] == "kid":
                continue
            if row[3] == "1":  # verdict == WIN
                kids.add(int(row[0]))
    return kids


def main():
    src = {}
    for k in win_kids_from_registry(REG_BASE):
        src[k] = "registry-baseline-0900z"
    for delta in sorted(REG_DELTAS.glob("new-verdict-rows-addendum*.csv")):
        for k in win_kids_from_registry(delta):
            src.setdefault(k, "registry-addendum1-7")
    with open(DRAFT9, newline="") as f:
        for row in csv.reader(f):
            if not row or row[0] in ("kid", ""):
                continue
            try:
                k = int(row[0])
            except ValueError:
                continue
            src.setdefault(k, "addendum-9-draft-2050z")
    for k, _ in POST_DRAFT.items():
        src.setdefault(k, "post-draft-closure")
    src[WINCHILD_8816] = "1500z-winchild-8816"

    # per-class summary: new classes are unknown_r6 == 63
    new_classes = {}
    with open(PERCLASS, newline="") as f:
        for row in csv.DictReader(f):
            if int(row["unknown_r6"]) == 63:
                new_classes[int(row["class_index"])] = int(row["viable_rank"])

    # cross-reference
    hits = {}
    n_in_csv = 0
    with open(CHILDREN, newline="") as f:
        for row in csv.DictReader(f):
            kid = int(row["s5_index"])
            if kid not in src:
                continue
            n_in_csv += 1
            serves = [int(x) for x in row["serves_classes"].split()]
            for c in serves:
                if c in new_classes:
                    hits.setdefault(c, []).append(kid)

    print(f"WIN keys: {len(src)}; in children CSV: {n_in_csv}")
    print(f"new classes hit: {len(hits)}")
    for c in sorted(hits):
        kids = sorted(hits[c])
        print(f"  rank {new_classes[c]:3d} class {c}: witness(es) {'+'.join(str(k) for k in kids)} [{src[kids[0]]}]")
    assert len(src) == 132 and n_in_csv == 132 and len(hits) == 7, "drift vs the published result"
    print("reproduced: 132 keys, 7 citation-closable classes (adoption-pending)")
    print("11x11 UNKNOWN; verdicts NOT consumed")


if __name__ == "__main__":
    sys.exit(main())
