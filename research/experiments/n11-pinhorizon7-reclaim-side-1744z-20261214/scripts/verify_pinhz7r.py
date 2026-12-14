#!/usr/bin/env python3
"""Self-contained verifier for the n11 pin-horizon batch-7 RECLAIM kit
(1744z session, 2026-12-14). Reads only kit files (no lane mount, no
network). Expected partner ledgers are pinned verbatim from the reclaim
claim (765beff5, 18:11:42Z) and were re-verified from the partner lane
raws on the knowledge mount before the measurement.

Rows: r36064==r2094, r10559==r1499, r30048==r2081, r54025==r2101,
r27537/r39956==r2255 (3-member group; both unmeasured members measured
here, closing the group).

Verdicts are NOT consumed; all rows remain adoption-pending scratch.
Standard 11x11 empty board remains UNKNOWN.
"""
import hashlib
import sys

KIT = sys.argv[1] if len(sys.argv) > 1 else "."
OK = "PINHZ7R_OK"
checks = 0
bad = []


def ck(cond, label):
    global checks
    checks += 1
    if not cond:
        bad.append(label)


def rd(p):
    with open(p, "r") as f:
        return f.read()


def rdb(p):
    with open(p, "rb") as f:
        return f.read()


# (row, lo, hi, legal, expected gate fields4-8, expected third fields3-8,10-)
EXP = [
    (36064, "1152921521853825024", "66560", 103,
     "103,0,15000000,2,2636256",
     "5,103,103,2,3000839,1740770,1152921521853825024,66560,clean,quads=95670,ttOverwrites=41247,memoPower=22"),
    (10559, "1154047404513755136", "67108865", 96,
     "96,0,15000000,2,2642909",
     "5,96,96,2,3017063,1725055,1154047404513755136,67108865,clean,quads=95670,ttOverwrites=40743,memoPower=22"),
    (30048, "1152921504673972224", "66560", 90,
     "90,0,15000000,2,2654298",
     "5,90,90,2,2989764,1785203,1152921504673972224,66560,clean,quads=95670,ttOverwrites=37355,memoPower=22"),
    (54025, "1152956689046044672", "66560", 102,
     "102,0,15000000,2,2667932",
     "5,102,102,2,3031034,1756075,1152956689046044672,66560,clean,quads=95670,ttOverwrites=40881,memoPower=22"),
    (27537, "1153064475478196224", "128", 86,
     "86,0,15000000,2,2688370",
     "5,86,86,2,3040151,1803822,1153064475478196224,128,clean,quads=95670,ttOverwrites=40472,memoPower=22"),
    (39956, "1153064475478196224", "128", 86,
     "86,0,15000000,2,2688370",
     "5,86,86,2,3040151,1803822,1153064475478196224,128,clean,quads=95670,ttOverwrites=40472,memoPower=22"),
]
WORKLIST_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
ORIGINAL_CLAIM = "2026-12-14T17:25:19Z"   # 732867d28 (1620z, dead)
RECLAIM_CLAIM = "2026-12-14T18:11:42Z"    # 765beff5 (1744z)
START_TIME = "18:13:20"                  # PINHZ7R_START (first attempt)

# ---------- S0: MANIFEST ----------
try:
    man = rd(KIT + "/MANIFEST-sha256").splitlines()
    ck(len(man) >= 1, "S0.manifest_nonempty")
    for line in man:
        h, p = line.split(" ", 1)[0], line.split(" ", 1)[1].strip()
        try:
            a = hashlib.sha256(rdb(KIT + "/" + p)).hexdigest()
        except FileNotFoundError:
            a = None
        ck(a == h, f"S0.manifest_pin {p}")
except FileNotFoundError:
    ck(False, "S0.manifest_present")

# ---------- S1: worklist lines (dup groups) ----------
wl_files = {
    36064: "input/worklist-lines-r2094-r36064.txt",
    10559: "input/worklist-lines-r1499-r10559.txt",
    30048: "input/worklist-lines-r2081-r30048.txt",
    54025: "input/worklist-lines-r2101-r54025.txt",
    27537: "input/worklist-lines-r2255-r27537-r39956.txt",
    39956: "input/worklist-lines-r2255-r27537-r39956.txt",
}
PARTNER = {36064: 2094, 10559: 1499, 30048: 2081, 54025: 2101, 27537: 2255, 39956: 2255}
for row, lo, hi, legal, _g, _t in EXP:
    wll = rd(KIT + "/" + wl_files[row]).splitlines()
    members = {}
    for ln in wll:
        fl = ln.split(",")
        members[fl[0]] = fl
    if row in (27537, 39956):
        ck(sorted(members.keys(), key=int) == ["2255", "27537", "39956"], "S1.group_3member")
    else:
        ck(sorted(members.keys(), key=int) == sorted([str(row), str(PARTNER[row])], key=int), f"S1.group_{row}")
    for m, fl in members.items():
        ck(fl[2] == lo and fl[3] == hi, f"S1.key_{m}")
        ck(fl[4] == str(legal), f"S1.legal_{m}")

# ---------- S2: input CSVs ----------
for row, lo, hi, legal, _g, _t in EXP:
    csv_exp = f"target,0,5,{lo},{hi},{legal},0,0,0,0,0\n"
    ck(rd(KIT + f"/input/r{row}.input.csv") == csv_exp, f"S2.input_csv_{row}")

# ---------- S3/S4/S5: raws ----------
for row, lo, hi, legal, egate, ethird in EXP:
    gates = []
    for i in (1, 2, 3, 4):
        out = rd(KIT + f"/output/r{row}.15000000.pp{i}.out")
        ck("# replay_done" in out, f"S3.replay_done_{row}_pp{i}")
        ck(len(rdb(KIT + f"/output/r{row}.15000000.pp{i}.err")) == 0, f"S3.pperr_empty_{row}_{i}")
        g = None
        for line in out.splitlines():
            if line.startswith("replay,"):
                g = ",".join(line.split(",")[3:8])
        gates.append(g)
    ck(all(g == gates[0] for g in gates), f"S3.gate4_node_exact_{row}")
    ck(gates[0] == egate, f"S3.gate_partner_match_{row}")
    ck(rd(KIT + f"/output/r{row}.gate.fields4-8").strip() == egate, f"S3.gatefile_{row}")
    fl = egate.split(",")
    ck(rd(KIT + f"/output/r{row}.done").strip() == f"{fl[3]} {fl[4]} 15000000", f"S5.done_{row}")
    ta = rd(KIT + f"/output/r{row}.third.A.15000000").strip().split(",")
    tb = rd(KIT + f"/output/r{row}.third.B.15000000").strip().split(",")
    ck(ta[0:8] + ta[9:] == tb[0:8] + tb[9:], f"S4.third_pair_identical_{row}")
    ck(ta[2:8] + ta[9:] == ethird.split(","), f"S4.third_partner_match_{row}")
    ck(ta[5] == fl[3], f"S4.gate_third_agree_{row}")
    ck(rd(KIT + f"/output/r{row}.third.done").strip() == f"{ta[5]} {ta[6]} 15000000 pair-identical", f"S5.thirddone_{row}")

# 3-member group: both members identical to the same partner
e27537 = [e for e in EXP if e[0] == 27537][0]
e39956 = [e for e in EXP if e[0] == 39956][0]
ck(e27537[4] == e39956[4] and e27537[5] == e39956[5], "S4.3member_same_partner_values")

# ---------- S6: claim ordering ----------
mlog = rd(KIT + "/output/measure.log")
ck(ORIGINAL_CLAIM < RECLAIM_CLAIM, "S6.original_before_reclaim")
ck(RECLAIM_CLAIM[11:] < START_TIME, "S6.reclaim_before_start")
ck(f"PINHZ7R_START" in mlog and START_TIME in mlog.splitlines()[0], "S6.start_line")
ck("bin=36542394eb3f7ab0" in mlog.splitlines()[0] and "third=08ea958ff59c3234" in mlog.splitlines()[0], "S6.start_pins")

# ---------- S7: measure.log hygiene (with disclosed incident) ----------
lines = mlog.splitlines()
ck(lines[0].startswith("2026-12-14 " + START_TIME + " PINHZ7R_START"), "S7.first_line")
ck(any("INCIDENT" in l and "double-driver" in l for l in lines), "S7.incident_disclosed")
ck(any(l.endswith("PINHZ7R_DONE (6 rows)") for l in lines), "S7.done_line")
ck("PINHZ_CONFLICT" not in mlog and "HARD_ERROR" not in mlog and "CORRUPT" not in mlog, "S7.no_conflict")
ck("DEADLINE_STOP" not in mlog, "S7.no_deadline_stop")
# post-incident row blocks: each row has exactly one clean quintuple after the incident line
inc_idx = next(i for i, l in enumerate(lines) if "INCIDENT" in l)
post = lines[inc_idx + 1:]
ck(len(post) == 6 * 5 + 1, "S7.post_incident_line_count")  # 6x5 per-row lines + DONE
order = [36064, 10559, 30048, 54025, 27537, 39956]
idx = 0
for row in order:
    l0, l1, l2, l3, l4 = post[idx:idx + 5]
    ck(f"START r{row} key=" in l0, f"S7.start_{row}")
    ck(f"r{row} 15M 4/4 node-exact" in l1, f"S7.gate_{row}")
    ck(f"r{row} GATE_PARTNER_MATCH" in l2, f"S7.gpm_{row}")
    ck(f"r{row} third pair node-identical" in l3, f"S7.third_{row}")
    ck(f"r{row} THIRD_PARTNER_MATCH" in l4, f"S7.tpm_{row}")
    idx += 5

# quarantine present and documented
import os
ck(os.path.isdir(KIT + "/output/quarantine-doublestart"), "S7.quarantine_dir")
ck(len(os.listdir(KIT + "/output/quarantine-doublestart")) == 8, "S7.quarantine_8files")

print((OK if not bad else "PINHZ7R_BAD") + f" checks={checks} BAD={len(bad)}")
for b in bad:
    print("BAD:", b)
sys.exit(0 if not bad else 1)
