#!/usr/bin/env python3
"""done_snapshot_20423_crosscheck.py -- FINDING-1 partial mitigation:
cross-check the class-20423 lane completion kit's results CSV (1000z,
whose per-row gate raws and gather are NOT published in the repo --
FINDING-1 of the 1615z session) against the independent third-party
raw-done-snapshot published in the 0830z planalign census kit
(input/raw-done-snapshot.txt.part6of6, section
"### DIR _n11-183rd-class20423-lane/output").

The snapshot was taken 2026-12-13 ~08:30Z by the planalign census
session (a third party to the 20423 lane); the completion kit CSV was
published ~10:00Z by the lane owner. Agreement between the two is an
independent in-repo validation of the CSV's verdict/nodes values at
.done level, for every row the lane had completed by snapshot time
(r6898..r6929, 32 of 58 rows).

Standard 11x11 empty board: UNKNOWN. No verdict is consumed; all rows
remain adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only; nodes are df-pn bookkeeping, not win/loss distance.
"""
import hashlib
import re
import sys

IN = "/home/user/inrepo1630"

OK = 0
BAD = 0


def check(name, cond, detail=""):
    global OK, BAD
    if cond:
        OK += 1
        print("ok: " + name + ((" -- " + detail) if detail else ""))
    else:
        BAD += 1
        print("BAD: " + name + ((" -- " + detail) if detail else ""))


def sha256_file(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def blob_sha1(path):
    data = open(path, "rb").read()
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(data))
    h.update(data)
    return h.hexdigest()


def lines(path):
    return open(path, "r").read().splitlines()


# ---------------------------------------------------------------- S0 pins
print("== S0 transport pins ==")
check("S0 snapshot part6 sha256 == planalign MANIFEST pin",
      sha256_file(IN + "/raw-done-snapshot-part6.txt")
      == "2ea80d0a4f26252515139d03ef1c1d95e28a1b914c01763e2df275d76e483950")
check("S0 20423 kit CSV git blob SHA-1",
      blob_sha1(IN + "/results-gate-20423.csv")
      == "a87beea5a97a2bc96fcd1c8280e3a6f154e4ba1b")

# ------------------------------------------------- parse snapshot section
snap_txt = open(IN + "/raw-done-snapshot-part6.txt").read()
m = re.search(r"### DIR _n11-183rd-class20423-lane/output\n(.*?)(?=### DIR |\Z)",
              snap_txt, re.DOTALL)
check("S0 snapshot 20423 section present", m is not None)
section = m.group(1)
snap = {}
cur = None
for ln in section.splitlines():
    hm = re.match(r"^==> r(\d+)\.(done|third\.done) <==$", ln)
    if hm:
        cur = (int(hm.group(1)), hm.group(2))
        continue
    dm = re.match(r"^(\d+) (\d+) (\d+)(?: (pair-identical))?$", ln)
    if dm and cur:
        snap[cur] = (int(dm.group(1)), int(dm.group(2)), int(dm.group(3)),
                     dm.group(4) or "")
        cur = None
check("S0 snapshot section has 64 .done entries (32 rows x 2)",
      len(snap) == 64, "entries=" + str(len(snap)))
rows_snap = sorted({r for r, _ in snap})
check("S0 snapshot rows are r6898..r6929 contiguous",
      rows_snap == list(range(6898, 6930)),
      "n=%d first=%d last=%d" % (len(rows_snap), rows_snap[0], rows_snap[-1]))

# ------------------------------------------------- parse kit CSV
csv = {}
for ln in lines(IN + "/results-gate-20423.csv")[1:]:
    f = ln.split(",")
    if len(f) != 10:
        continue
    csv[int(f[0])] = {"key": f[1], "legal": int(f[2]), "cap": int(f[3]),
                      "verdict": int(f[4]), "nodes": int(f[5]),
                      "third_verdict": int(f[6]), "third_nodes": int(f[7]),
                      "third_cap": int(f[8]), "third_pair": f[9]}
check("S0 kit CSV has 58 rows (r6898..r6955)",
      len(csv) == 58 and sorted(csv) == list(range(6898, 6956)),
      "n=%d" % len(csv))

# ------------------------------------------------- S1 cross-check
print("== S1 .done / .third.done cross-check (snapshot vs kit CSV) ==")
for row in rows_snap:
    d = snap[(row, "done")]
    c = csv[row]
    check("S1 r%d gate verdict/nodes/cap" % row,
          d[0] == c["verdict"] and d[1] == c["nodes"] and d[2] == c["cap"],
          "snap=%d %d %d csv=%d %d %d" % (d[0], d[1], d[2], c["verdict"], c["nodes"], c["cap"]))
    td = snap[(row, "third.done")]
    check("S1 r%d third verdict/nodes/cap/pair" % row,
          td[0] == c["third_verdict"] and td[1] == c["third_nodes"]
          and td[2] == c["third_cap"] and td[3] == "pair-identical"
          and c["third_pair"] == "identical",
          "snap=%d %d %d %s csv=%d %d %d %s" % (
              td[0], td[1], td[2], td[3] or "-",
              c["third_verdict"], c["third_nodes"], c["third_cap"], c["third_pair"]))
    check("S1 r%d two-impl agreement (gate verdict == third verdict)" % row,
          c["verdict"] == c["third_verdict"])

# rows in the CSV but not in the snapshot (completed after 0830Z) --
# honest scope note, no claim
missing = sorted(set(csv) - set(rows_snap))
print("note: %d CSV rows completed after the 0830Z snapshot and are not "
      "checkable this way: r%d..r%d (their grounding remains the 1615z "
      "sweep's per-row raws in 3 other kits + the kit's own raw-third)"
      % (len(missing), missing[0], missing[-1]))

print()
print("XCHECK_OK=%d XCHECK_BAD=%d" % (OK, BAD))
if BAD:
    sys.exit(1)
