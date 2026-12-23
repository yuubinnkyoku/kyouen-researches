#!/usr/bin/env python3
"""reg_xcheck_4933.py -- post-state kid set vs the 62 class-4933 keys."""
import csv, os
ROOT = "/home/user/work/repo-mirror"
CHAIN = [
    ("research/experiments/n11-published-winchild-registry-0900z-20261222/output/published-verdict-rows.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum-1450z-20261222/output/new-verdict-rows-addendum.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum2-1500z-20261222/output/new-verdict-rows-addendum2.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum3-1650z-20261222/output/new-verdict-rows-addendum3.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum3-1720z-20261222/output/new-verdict-rows-addendum3.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum4-1750z-b-20261222/output/new-verdict-rows-addendum4.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum5-1720z-20261222/output/new-verdict-rows-addendum5.csv", "reg"),
    ("research/experiments/n11-published-winchild-registry-addendum6-2020z-20261222/output/new-verdict-rows-addendum6.csv", "reg"),
    ("research/experiments/n11-16246-battery-1550z-20261222/output/costchild-verdict-16246.csv", "costchild16246"),
]
DELTA = "research/experiments/n11-published-winchild-registry-addendum7-2350z-20261222/output/new-verdict-rows-addendum7.csv"

kids = set()
def read_rows(rel, kind):
    with open(os.path.join(ROOT, rel), newline="") as f:
        if kind == "reg":
            for r in csv.DictReader(f):
                yield r["kid"], r["kit_class"], r["kit"], int(r["verdict"])
        else:
            for r in csv.DictReader(f):
                yield r["row"], "16246", "n11-16246-battery-1550z-20261222", int(r["verdict"])
for rel, kind in CHAIN:
    for kid, kc, kit, v in read_rows(rel, kind):
        kids.add(kid)
for kid, kc, kit, v in read_rows(DELTA, "reg"):
    kids.add(kid)
print("post-state kids:", len(kids))
assert len(kids) == 2132

keys62 = []
with open("/home/user/work/kit4933/input/keys-4933.txt") as f:
    for ln in f:
        if ln.strip():
            keys62.append(ln.split()[0])
print("keys62:", len(keys62))
hits = [k for k in keys62 if k in kids]
print("pre-measured hits:", len(hits), hits)
# dual-service kids 185847/143718 must not have WIN rows in the post-state
win_kids = set()
for rel, kind in CHAIN:
    for kid, kc, kit, v in read_rows(rel, kind):
        if v == 1: win_kids.add(kid)
for kid, kc, kit, v in read_rows(DELTA, "reg"):
    if v == 1: win_kids.add(kid)
print("post-state WIN kids:", len(win_kids))
print("185847 in WIN kids:", "185847" in win_kids, " 143718 in WIN kids:", "143718" in win_kids)
print("REG-XCHECK-4933:", "PASS" if len(hits) == 0 else "FAIL")
