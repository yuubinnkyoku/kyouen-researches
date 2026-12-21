#!/usr/bin/env python3
"""Staged-lane pin-obligation refresh (2026-12-08 ~18:10Z session).

Re-derives, for every staged-unstarted n11 lane, the dup-key partners
of its segment and each partner's CURRENT measurement status, from the
published 1730Z coverage census kit
(research/experiments/n11-coverage-census-1730z-23-closed-groups-20261208/,
 local mirror _coverage-census-20261208-1730z/):
  - input/raw-done-snapshot.txt  (lane .done files: gate/third batteries)
  - input/ledger-measured-rows.csv.part{1,2}of2 (verdict ledger incl. r544end.cache)
plus the fleet-pinned probe worklist (sha256 202992f5...).
Read-only: no lane dir is modified.

Measured-row set = UNION of snapshot .done rows and ledger rows
(1,766 + 1,259 - 567 = 2,458 = the census "measured rows" headline).

status classes:
  LANE_BATTERY_PIN  gate+third .done in a lane dir -> node-exact pin
  GATE_ONLY_PIN     gate .done only -> gate node-exact pin, third is new
  LEDGER_VERDICT    verdict in published CSV/cache ledger, no lane .done
  CACHE_VERDICT     r544end.cache verdict only (no node-exact pin possible)
  UNMEASURED        no evidence anywhere

Output: output/staged-lane-pin-refresh.csv
"""
import re, os, csv

K = "/home/user/knowledge/kyouen-research"
CEN = os.path.join(K, "_coverage-census-20261208-1730z")
SNAP = os.path.join(CEN, "input/raw-done-snapshot.txt")
LEDGER = "/tmp/ledger.csv"  # concat of the two published ledger parts
WL = os.path.join(K, "_n11-179th-class8583-lane/input/probe-worklist.csv")

STAGED = [
 ("174th-class4137", 2276, 2331), ("175th-class4725", 2332, 2387),
 ("179th-class8583", 6376, 6433), ("180th-class18683", 6666, 6723),
 ("181st-class19299", 6782, 6839), ("182nd-class20417", 6840, 6897),
 ("183rd-class20423", 6898, 6955), ("184th-class8816", 2612, 2667),
 ("185th-class14102", 3284, 3339), ("186th-class9001", 7663, 7721),
 ("187th-class11426", 7781, 7839), ("188th-class11779", 7899, 7957),
]

meas = {}
cur_dir = None; cur_file = None; buf = []
def flush():
    if cur_file:
        m = re.match(r"r(\d+)\.(third\.)?done$", cur_file)
        if m:
            row = int(m.group(1)); kind = "third" if m.group(2) else "gate"
            f = buf[0].split() if buf else []
            rec = meas.setdefault(row, {})
            if len(f) >= 3:
                rec[kind] = (int(f[0]), int(f[1]), int(f[2]), cur_dir)
for line in open(SNAP):
    line = line.rstrip("\n")
    if line.startswith("### DIR "): flush(); cur_dir = line[8:].strip(); cur_file = None
    elif line.startswith("==> ") and line.endswith(" <=="): flush(); cur_file = line[4:-4].strip(); buf = []
    elif line.strip(): buf.append(line.strip())
flush()

ledger = {}
with open(LEDGER) as fh:
    r = csv.DictReader(fh)
    for row in r: ledger[int(row["probe_order"])] = (row["verdict_label"], row["sources"])

wl = {}
with open(WL) as fh:
    r = csv.reader(fh); next(r)
    for row in r:
        wl[int(row[0])] = {"s5": row[1], "key": row[2]+":"+row[3], "legal": row[4], "cls": row[5]}
by_s5 = {}
for r_, v in wl.items(): by_s5.setdefault(v["s5"], []).append(r_)

out = []
for name, lo, hi in STAGED:
    for r_ in range(lo, hi+1):
        for p in sorted(by_s5[wl[r_]["s5"]]):
            if lo <= p <= hi: continue
            rec = meas.get(p); pw = wl[p]; led = ledger.get(p)
            if rec and "gate" in rec and "third" in rec:
                g, t = rec["gate"], rec["third"]; status = "LANE_BATTERY_PIN"
                row = [name, r_, p, pw["cls"], pw["key"], pw["legal"], status,
                       g[0], g[1], g[2], t[0], t[1], t[2], g[3]]
            elif rec and "gate" in rec:
                g = rec["gate"]; status = "GATE_ONLY_PIN"
                row = [name, r_, p, pw["cls"], pw["key"], pw["legal"], status,
                       g[0], g[1], g[2], "", "", "", g[3]]
            elif led and "cache" not in led[1]:
                status = "LEDGER_VERDICT"
                row = [name, r_, p, pw["cls"], pw["key"], pw["legal"], status,
                       "", "", "", "", "", "", led[1] + " verdict=" + led[0]]
            elif led:
                status = "CACHE_VERDICT"
                row = [name, r_, p, pw["cls"], pw["key"], pw["legal"], status,
                       "", "", "", "", "", "", led[1] + " verdict=" + led[0]]
            else:
                status = "UNMEASURED"
                row = [name, r_, p, pw["cls"], pw["key"], pw["legal"], status,
                       "", "", "", "", "", "", ""]
            out.append(row)

hdr = ["lane","seg_row","partner_row","partner_class","partner_key","legal","status",
       "gate_result","gate_nodes","gate_cap","third_result","third_nodes","third_cap","source_dir"]
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output", "staged-lane-pin-refresh.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(hdr); w.writerows(out)
from collections import Counter
print("rows:", len(out), dict(Counter(o[6] for o in out)))
