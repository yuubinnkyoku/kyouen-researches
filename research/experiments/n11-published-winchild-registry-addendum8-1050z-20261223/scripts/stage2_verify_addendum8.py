#!/usr/bin/env python3
"""stage2_verify_addendum8.py -- in-repo full-chain verification for the
addendum-8 delta (1050z session, 2026-12-23).

Stage 1 (build_addendum8.py) is self-contained on the kit input. This
stage-2 script re-derives the full published-chain assertions against the
published files inside the repository:

  - baseline (addendum-7 post-state) reproduces as 2,182 pair-unique
    rows / 2,132 unique kids / 101 WIN / 110 distinct kit names;
  - the 10 in-chain duplicate pairs (addendum4-1750z-b re-publishes the
    two addendum3 files) all agree on verdict (0 conflicts);
  - the addendum-8 delta (62 rows) has 0 duplicate pairs, 0 overlap
    with the baseline union, 62 new kids, 0 dual-service verdict
    disagreements;
  - post-state: 2,244 pair-unique rows / 2,194 unique kids / 101 WIN /
    111 distinct kit names.

Run inside the repository root (or pass --root). All assertions are
hard gates. The 1050z session ran it against byte-exact local copies
(git blob-SHA verified) of the same published files.
"""
import argparse
import csv
import os
import sys

CHAIN = [
    ("research/experiments/n11-published-winchild-registry-0900z-20261222/output/published-verdict-rows.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum-1450z-20261222/output/new-verdict-rows-addendum.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum2-1500z-20261222/output/new-verdict-rows-addendum2.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum3-1650z-20261222/output/new-verdict-rows-addendum3.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum3-1720z-20261222/output/new-verdict-rows-addendum3.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum4-1750z-b-20261222/output/new-verdict-rows-addendum4.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum5-1720z-20261222/output/new-verdict-rows-addendum5.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum6-2020z-20261222/output/new-verdict-rows-addendum6.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum7-2350z-20261222/output/new-verdict-rows-addendum7.csv", "reg"),
    ("research/experiments/n11-16246-battery-1550z-20261222/output/costchild-verdict-16246.csv", "costchild16246"),
]
DELTA = "research/experiments/n11-published-winchild-registry-addendum8-1050z-20261223/output/new-verdict-rows-addendum8.csv"


def read_rows(root, rel, kind):
    with open(os.path.join(root, rel), newline="") as f:
        if kind == "reg":
            for r in csv.DictReader(f):
                yield r["kid"], r["kit_class"], r["kit"], int(r["verdict"])
        else:
            for r in csv.DictReader(f):
                yield r["row"], "16246", "n11-16246-battery-1550z-20261222", int(r["verdict"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    args = ap.parse_args()

    union = {}
    kids = set()
    kits = set()
    dups = 0
    conflicts = []
    for rel, kind in CHAIN:
        for kid, kc, kit, v in read_rows(args.root, rel, kind):
            key = (kid, kc)
            if key in union:
                dups += 1
                if union[key] != v:
                    conflicts.append((rel, key, union[key], v))
            else:
                union[key] = v
            kids.add(kid)
            kits.add(kit)
    assert len(union) == 2182, ("baseline pairs", len(union))
    assert len(kids) == 2132, ("baseline kids", len(kids))
    assert sum(1 for v in union.values() if v == 1) == 101, "baseline WIN"
    assert len(kits) == 110, ("baseline kits", len(kits))
    assert dups == 10, ("chain dups (addendum4 superset)", dups)
    assert not conflicts, ("chain verdict conflicts", conflicts)

    delta = list(read_rows(args.root, DELTA, "reg"))
    assert len(delta) == 62, ("delta rows", len(delta))
    pairs = [(k, kc) for k, kc, _, _ in delta]
    assert len(pairs) == len(set(pairs)), "delta duplicate pairs"
    assert not (set(pairs) & set(union)), "delta overlaps baseline union"
    new_kids = [k for k, _, _, _ in delta if k not in kids]
    assert len(new_kids) == 62, ("new kids", len(new_kids))
    dual = []
    for kid, kc, _, v in delta:
        for (bkid, bkc), bv in union.items():
            if bkid == kid:
                dual.append((kid, sorted({bkc}), bv))
    assert not dual, ("dual-service kids (expected 0)", dual)
    assert all(v == 2 for _, _, _, v in delta), "delta verdicts (expected all 2)"

    for kid, kc, kit, v in delta:
        union[(kid, kc)] = v
        kids.add(kid)
        kits.add(kit)
    assert len(union) == 2244, ("post pairs", len(union))
    assert len(kids) == 2194, ("post kids", len(kids))
    assert sum(1 for v in union.values() if v == 1) == 101, "post WIN"
    assert len(kits) == 111, ("post kits", len(kits))

    print("STAGE2-ADDENDUM8: PASS")
    print("  baseline: 2182 pairs / 2132 kids / 101 WIN / 110 kits (10 in-chain dups, 0 conflicts)")
    print("  delta: 62 rows (6653 closure, all LOSS(2)), 0 dups, 0 baseline overlap, 62 new kids, 0 dual-service conflicts")
    print("  post-state: 2244 pairs / 2194 kids / 101 WIN / 111 kits")


if __name__ == "__main__":
    sys.exit(main())
