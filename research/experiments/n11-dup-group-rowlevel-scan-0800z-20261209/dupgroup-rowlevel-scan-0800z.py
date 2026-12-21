#!/usr/bin/env python3
"""dupgroup-rowlevel-scan-0800z.py -- pinned, deterministic, read-only host
scan: enumerate every dup-key group whose member rows all have gate .done
markers somewhere on this host, using row-level directory resolution (no
class-to-lane map), and check gate-value agreement.

Method (two-pass, designed to stay inside the sandbox time cap):
  pass 1: filename-only index - for every top-level _n11* directory, list
          output/ once and record (row, dir, kind) for each r*.done /
          r*.third.done marker name. No file contents are read in pass 1.
  pass 2: for each dup group (pinned probe-worklist.csv) with >=2 member
          rows present in the index, read each member row's gate .done
          contents (all locations, sorted directory order) and compare.

Output: one line per both-measured group (rows with dir + gate value),
a CONFLICT line for any disagreement (across rows or across same-row
locations), and a summary. Exit 0 iff conflicts == 0 and the group count
matches the pinned expectation (40).

Run twice; byte-identical outputs expected.
"""
import hashlib
import os
import sys

K = "/home/user/knowledge/kyouen-research"
WL = os.path.join(K, "_n11-179th-class8583-lane", "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
EXPECT_GROUPS = 40


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


wl = {}
for line in open(WL):
    f = line.strip().split(",")
    if f and f[0].isdigit():
        wl[int(f[0])] = (f[2], f[3], f[5])

print("worklist sha256 %s... (fleet pin) %s"
      % (sha256_file(WL)[:16],
         "OK" if sha256_file(WL) == WL_SHA else "MISMATCH"))

# pass 1: filename-only index
index = {}
for t in sorted(n for n in os.listdir(K) if n.startswith("_n11")):
    d = os.path.join(K, t, "output")
    if not os.path.isdir(d):
        continue
    try:
        fns = os.listdir(d)
    except OSError:
        continue
    for fn in fns:
        if not fn.endswith(".done"):
            continue
        base = fn[:-5]
        row = base[:-6] if base.endswith(".third") else base
        if row.startswith("r") and row[1:].isdigit():
            index.setdefault(int(row[1:]), []).append((t, base.endswith(".third")))
print("rows with markers: %d" % len(index))

keymap = {}
for r, (lo, hi, cls) in wl.items():
    keymap.setdefault((lo, hi), []).append(r)

conflicts = 0
groups = 0
for k in sorted(keymap):
    rows = sorted(keymap[k])
    if len(rows) < 2:
        continue
    meas = [r for r in rows if r in index]
    if len(meas) < 2:
        continue
    groups += 1
    vals = []
    for r in meas:
        for (t, is_third) in sorted(index[r]):
            if is_third:
                continue
            p = os.path.join(K, t, "output", "r%d.done" % r)
            c = " ".join(open(p).read().split())
            vals.append(c)
            print("GROUP %s:%s r%d %s %s" % (k[0], k[1], r, t, c))
    if len(set(vals)) > 1:
        conflicts += 1
        print("CONFLICT %s:%s" % (k[0], k[1]))

print("SCAN groups=%d conflicts=%d" % (groups, conflicts))
ok = conflicts == 0 and groups == EXPECT_GROUPS
print("SCAN_OK=%d SCAN_BAD=%d" % (1 if ok else 0, 0 if ok else 1))
sys.exit(0 if ok else 1)
