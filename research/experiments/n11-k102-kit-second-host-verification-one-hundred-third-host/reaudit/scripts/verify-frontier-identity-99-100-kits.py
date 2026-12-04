#!/usr/bin/env python3
"""one-hundred-third host addendum (section H): close the last
cross-kit byte-level consistency holes for the other two next-battery
segments. The 102nd script verified byte-identity of its own inputs
(rows 545..650) with the 99th frontier-inputs lines; rows 529..544
(99th kit next-battery inputs) and rows 651..703 (100th kit 16513
battery inputs) had not been checked at that level by any host.

Checks, published bytes only:
  1. git-blob-sha1 identity of every fetched kit file against main's
     directory listings (69 inputs + 2 manifests);
  2. byte-identity of every input line with the corresponding
     frontier-inputs-529-703.csv line (rows 529..544 and 651..703);
  3. manifest sha256 per file (99th input-sha256.txt format and 100th
     manifest format), s5 index / key / legal vs the r528end facts CSV
     (100th manifest), serving class, and chain absence in the pinned
     r528-end chain.

Usage: verify-frontier-identity-99-100-kits.py <repo_root>

Standard 11x11 empty board: UNKNOWN. All rows adoption-pending.
"""
import csv
import hashlib
import os
import re
import sys

FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("FAIL:", msg)
    return cond


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def rkey(row):
    p = row.split(",")
    return (len(p[1]), p[1], len(p[2]), p[2])


def main():
    root = sys.argv[1]
    kit99 = os.path.join(root, "research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/next-battery-inputs-529-544")
    kit100 = os.path.join(root, "research/experiments/n11-class16513-651-703-battery-kit-one-hundredth-host/input")

    # --- 1. blob-level identity against main's directory listings ---
    listing = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "output", "remote-listing-99-100.txt")
    nblob = 0
    for line in open(listing):
        path, sha, size = line.strip().rsplit(" ", 2)
        data = open(os.path.join(root, path), "rb").read()
        blob = hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()
        if check(blob == sha and len(data) == int(size), "blob mismatch %s" % path):
            nblob += 1
    print("blob-level: %d/71 files git-blob-sha1-identical to main" % nblob)

    # --- chain (pinned r528-end) for absence checks ---
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "."))
    # reuse the 102nd script's rebuild (unchanged, already replayed on this host)
    k102 = os.path.join(root, "research/experiments/n11-next-battery-input-kits-one-hundred-second-host/reaudit/scripts/build-and-verify-k102-next-battery-inputs.py")
    import importlib.util
    spec = importlib.util.spec_from_file_location("k102", k102)
    k102mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(k102mod)
    header, rows, present = k102mod.rebuild_chain(root)
    pins = __import__("json").load(open(os.path.join(
        root, "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/scen/extension-pins.json")))
    check(sha256(k102mod.serialize(header, rows)) == pins["r528-end"][0][0], "r528-end rebuild pin")
    print("chain rebuilt: rows=%d (r528-end pin MATCH via unchanged 102nd rebuild)" % len(rows))

    facts = {int(r["probe_order"]): r for r in csv.DictReader(open(os.path.join(
        root, "research/experiments/n11-r528-end-chain-extension-kit-ninety-seventh-host/output/worklist-facts-492-703-r528end.csv")))}
    frontier = [l for l in open(os.path.join(
        root, "research/experiments/n11-r528-end-cross-host-audit-kit-ninety-ninth-host/output/frontier-inputs-529-703.csv")).read().split("\n") if l.strip()]
    check(len(frontier) == 175, "frontier rows %d" % len(frontier))
    frontier_by_row = {529 + i: l for i, l in enumerate(frontier)}

    fmt = re.compile(r"^target,0,5,(\d+),(\d+),(\d+),0,0,0,0,0\n$")

    # --- 2+3. 99th kit rows 529..544 ---
    man99 = {}
    for line in open(os.path.join(kit99, "input-sha256.txt")):
        h, n = line.split()
        man99[n] = h
    check(len(man99) == 16, "99th input-sha256 entries %d" % len(man99))
    for row in range(529, 545):
        name = "r%d.input.csv" % row
        raw = open(os.path.join(kit99, name), "rb").read()
        m = fmt.match(raw.decode())
        check(m is not None, "99th %s malformed" % name)
        if not m:
            continue
        lo, hi, legal = m.group(1), m.group(2), m.group(3)
        f = facts[row]
        check(lo == f["lo"] and hi == f["hi"] and legal == f["legal"], "99th %s vs facts" % name)
        check(f["in_chain_r528end"] == "0", "99th %s facts in_chain" % name)
        check(rkey("s5verdict,%s,%s,5,2,0" % (lo, hi)) not in present, "99th %s in chain" % name)
        check(man99.get(name) == sha256(raw), "99th %s manifest sha256" % name)
        expect = "target,0,5,%s,%s,%s,0,0,0,0,0" % (lo, hi, legal)
        check(frontier_by_row[row] == expect, "99th %s != frontier line" % name)
    print("99th kit rows 529..544: 16/16 byte-identical to frontier-inputs lines (manifest sha256, facts, chain-absent)")

    # --- 2+3. 100th kit rows 651..703 ---
    man100 = {}
    for line in open(os.path.join(kit100, "input-manifest-651-703.txt")):
        m = re.match(r"^r(\d+)\.input\.csv sha256=([0-9a-f]{64}) s5=(\d+) lo=(\d+) hi=(\d+) legal=(\d+)\n$", line)
        check(m is not None, "100th manifest line malformed: %r" % line)
        if m:
            man100[int(m.group(1))] = m.groups()
    check(sorted(man100) == list(range(651, 704)), "100th manifest row set")
    for row in range(651, 704):
        name = "r%d.input.csv" % row
        raw = open(os.path.join(kit100, name), "rb").read()
        m = fmt.match(raw.decode())
        check(m is not None, "100th %s malformed" % name)
        if not m:
            continue
        lo, hi, legal = m.group(1), m.group(2), m.group(3)
        f = facts[row]
        check(lo == f["lo"] and hi == f["hi"] and legal == f["legal"], "100th %s vs facts" % name)
        check(f["serving_class"] == "16513", "100th %s serving class %s" % (name, f["serving_class"]))
        check(f["in_chain_r528end"] == "0", "100th %s facts in_chain" % name)
        check(rkey("s5verdict,%s,%s,5,2,0" % (lo, hi)) not in present, "100th %s in chain" % name)
        ent = man100.get(row)
        check(ent is not None, "100th %s missing from manifest" % name)
        if ent:
            check(ent[1] == sha256(raw), "100th %s manifest sha256" % name)
            check(ent[2] == f["s5_index"], "100th %s manifest s5 index" % name)
            check(ent[3] == lo and ent[4] == hi and ent[5] == legal, "100th %s manifest key/legal" % name)
        expect = "target,0,5,%s,%s,%s,0,0,0,0,0" % (lo, hi, legal)
        check(frontier_by_row[row] == expect, "100th %s != frontier line" % name)
    print("100th kit rows 651..703: 53/53 byte-identical to frontier-inputs lines (manifest sha256+s5, facts, serving class 16513, chain-absent)")

    print("FAILURES: %d" % len(FAIL))
    if FAIL:
        sys.exit(1)
    print("FRONTIER-IDENTITY 99TH+100TH KITS PASS")


if __name__ == "__main__":
    main()
