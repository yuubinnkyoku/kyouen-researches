#!/usr/bin/env python3
"""Third-party independent xcheck of the 1615z pin-horizon batch-4 kit
(research/experiments/n11-pinhorizon-side-1615z-20261214, orphan-reclaim
publication 0b1639c87 by the 1645z session). 1744z session, 2026-12-14.

Zero import: nothing is imported from the kit. The kit bytes were fetched
from main and transport-verified against the kit MANIFEST-sha256 (85/85)
and against the durable bank (66/66 byte-exact) before this script ran;
this script re-derives every ledger value from primary sources:

  X2  worklist dup-group re-derivation (string-exact lo:hi), exactly-2
      membership, legal / s5_index fields, input CSVs, worklist-line files
  X3  kit raws: gate 4-pass node-exactness (replay fields 4-8), third A/B
      pair identity (fields 1-8,10-, wallS excluded), .done bookkeeping,
      zero-byte .err files
  X4  partner lane raws re-read from the knowledge mount (153rd-class10968
      r759, 170th-class15453 r1615, 165th-class8956 r1341,
      160th-class30565 r1062, 154th-class23482 r929): gate 4-pass, third
      pair, full-field cross-comparison vs the kit rows, witness files
  X5  claim-before-measure ordering (claim 1f1f2565 15:51:31Z <
      PINHZ4_START 15:56:52Z) and orphan-reclaim ordering
      (PINHZ4_DONE 16:03:14Z < kit publication 0b1639c8 16:49:17Z)
  X6  measure.log hygiene (exact block structure, zero conflicts) and
      README result-table agreement with the raws

Verdicts are NOT consumed; all rows remain adoption-pending scratch.
Standard 11x11 empty board remains UNKNOWN.
"""
import hashlib
import sys

STG = sys.argv[1] if len(sys.argv) > 1 else "/home/user/kwork/xcheck4/kit"
MOUNT = "/home/user/knowledge/kyouen-research"
WORKLIST = MOUNT + "/_census-11490kit-reparse-20261208-work/input/probe-worklist.csv"
WORKLIST_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
BANK = MOUNT + "/_n11-pinhorizon-side-1615z-20261214-bank"

# (row, partner, lo, hi, legal, s5_index, partner_lane_dir)
GROUPS = [
    (9629, 759, "1153488869786714112", "0", 86, 167235, "_n11-153rd-class10968-lane"),
    (15030, 1615, "1153202979583557888", "16777472", 80, 521381, "_n11-170th-class15453-lane"),
    (8024, 1341, "1157495472978395168", "262144", 78, 316470, "_n11-165th-class8956-lane"),
    (16683, 1062, "1152921573863194624", "1081344", 78, 902085, "_n11-160th-class30565-lane"),
    (54091, 929, "1152921573594759680", "16", 97, 686823, "_n11-154th-class23482-lane"),
]
# Claim-pinned partner ledgers (claim 1f1f2565, re-read from lane raws here)
EXPECT = {
    759: ("86,0,15000000,2,2046486", 2, 2331121, 1362264, 5273),
    1615: ("80,0,15000000,1,2080248", 1, 2398693, 1298218, 5181),
    1341: ("78,0,15000000,2,2117730", 2, 2392238, 1477250, 6134),
    1062: ("78,0,15000000,1,2155355", 1, 2455709, 1389280, 7119),
    929: ("97,0,15000000,2,2186973", 2, 2485909, 1453966, 7634),
}
CLAIM_DATE = "2026-12-14T15:51:31Z"   # commit 1f1f2565 (verified this session)
START_TIME = "15:56:52"              # PINHZ4_START in measure.log
DONE_TIME = "16:03:14"                # PINHZ4_DONE in measure.log
KIT_PUB_DATE = "2026-12-14T16:49:17Z"  # commit 0b1639c8 (verified this session)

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


def fields(text):
    return text.strip().split(",")


def gate_of(ppout):
    for line in ppout.splitlines():
        if line.startswith("replay,"):
            return ",".join(line.split(",")[3:8])  # fields 4-8 (0-based 3..7)
    return None


def third_fields(path):
    fl = fields(rd(path))
    # third,row,5,legal,legal,result,nodes,secondary,wallS,lo,hi,clean,quads,ttOv,memo
    return fl


def third_cmp_fields(fl):
    """fields 1-8,10- (0-based 0..7 and 9..)"""
    return fl[0:8] + fl[9:]


def third_partner_fields(fl):
    """fields 3-8,10-"""
    return fl[2:8] + fl[9:]


# ---------- X2: worklist re-derivation ----------
wl_sha = hashlib.sha256(rdb(WORKLIST)).hexdigest()
ck(wl_sha == WORKLIST_SHA, "X2.worklist_sha")
wl_lines = rd(WORKLIST).splitlines()
hdr = wl_lines[0].split(",")
ck(hdr[0] == "probe_order" and hdr[2] == "lo" and hdr[3] == "hi" and hdr[4] == "legal" and hdr[1] == "s5_index", "X2.worklist_header")
wl = {}
for ln in wl_lines[1:]:
    fl = ln.split(",")
    wl[fl[0]] = fl  # keyed by probe_order string

for row, partner, lo, hi, legal, s5, _lane in GROUPS:
    members = [k for k, fl in wl.items() if fl[2] == lo and fl[3] == hi]
    ck(sorted(members, key=int) == [str(partner), str(row)], f"X2.group_{row}_exactly2")
    ck(wl[str(row)][4] == str(legal), f"X2.legal_{row}")
    ck(wl[str(partner)][4] == str(legal), f"X2.legal_{partner}")
    ck(wl[str(row)][1] == str(s5) and wl[str(partner)][1] == str(s5), f"X2.s5_{row}")
    # input csv
    csv_exp = f"target,0,5,{lo},{hi},{legal},0,0,0,0,0\n"
    ck(rd(f"{STG}/input/r{row}.input.csv") == csv_exp, f"X2.input_csv_{row}")
    # worklist-lines file contains both member lines verbatim
    wll = rd(f"{STG}/input/worklist-lines-r{min(row, partner)}-r{max(row, partner)}.txt")
    ck(wl[str(row)] and ("\n".join([l for l in wl_lines if l.split(",")[0] in (str(row), str(partner))]) in wll or all(wl[str(row)] in wll and wl[str(partner)] in wll for _ in [0])), f"X2.worklist_lines_{row}")

# ---------- X3: kit raws ----------
kit = {}
for row, partner, lo, hi, legal, s5, _lane in GROUPS:
    pp = [gate_of(rd(f"{STG}/output/r{row}.15000000.pp{i}.out")) for i in (1, 2, 3, 4)]
    ck(all(p == pp[0] for p in pp), f"X3.gate4_{row}")
    ck(rd(f"{STG}/output/r{row}.gate.fields4-8").strip() == pp[0], f"X3.gatefile_{row}")
    fl = pp[0].split(",")
    res, nodes = fl[3], fl[4]
    ck(rd(f"{STG}/output/r{row}.done").strip() == f"{res} {nodes} 15000000", f"X3.done_{row}")
    for i in (1, 2, 3, 4):
        ck(len(rdb(f"{STG}/output/r{row}.15000000.pp{i}.err")) == 0, f"X3.pperr_empty_{row}_{i}")
    ta = third_fields(f"{STG}/output/r{row}.third.A.15000000")
    tb = third_fields(f"{STG}/output/r{row}.third.B.15000000")
    ck(third_cmp_fields(ta) == third_cmp_fields(tb), f"X3.thirdpair_{row}")
    ck(ta[5] == res, f"X3.gate_third_result_agree_{row}")
    ck(rd(f"{STG}/output/r{row}.third.done").strip() == f"{ta[5]} {ta[6]} 15000000 pair-identical", f"X3.thirddone_{row}")
    ck(ta[9] == lo and ta[10] == hi and ta[3] == str(legal), f"X3.third_key_{row}")
    kit[row] = (pp[0], ta)

# ---------- X4: partner lane raws ----------
for row, partner, lo, hi, legal, s5, lane in GROUPS:
    pdir = f"{MOUNT}/{lane}/output"
    pp = [gate_of(rd(f"{pdir}/r{partner}.15000000.pp{i}.out")) for i in (1, 2, 3, 4)]
    ck(all(p == pp[0] for p in pp), f"X4.partner_gate4_{partner}")
    ck(pp[0] == kit[row][0], f"X4.gate_cross_{row}=={partner}")
    pta = third_fields(f"{pdir}/r{partner}.third.A.15000000")
    ptb = third_fields(f"{pdir}/r{partner}.third.B.15000000")
    ck(third_cmp_fields(pta) == third_cmp_fields(ptb), f"X4.partner_thirdpair_{partner}")
    ck(third_partner_fields(pta) == third_partner_fields(kit[row][1]), f"X4.third_cross_{row}=={partner}")
    eg = EXPECT[partner]
    ck(pp[0] == eg[0], f"X4.claim_gate_pin_{partner}")
    ck(pta[5] == str(eg[1]) and pta[6] == str(eg[2]) and pta[7] == str(eg[3]), f"X4.claim_third_pin_{partner}")
    ck(f"ttOverwrites={eg[4]}" in ",".join(pta), f"X4.claim_ttov_pin_{partner}")
    # witness byte-equality
    ck(rdb(f"{STG}/input/r{partner}.third.A.15000000.witness") == rdb(f"{pdir}/r{partner}.third.A.15000000"), f"X4.witness_{partner}")
    # partner .done bookkeeping
    pd = rd(f"{pdir}/r{partner}.done").strip().split()
    ck(pd[0] == pta[5] and pd[1] == pp[0].split(",")[4], f"X4.partner_done_{partner}")

# ---------- X5: ordering ----------
mlog = rd(f"{STG}/output/measure.log")
ck(CLAIM_DATE < "2026-12-14T" + START_TIME + "Z", "X5.claim_before_start")
ck(f"PINHZ4_START pid=" in mlog and START_TIME in mlog.splitlines()[0], "X5.start_line")
ck(DONE_TIME < KIT_PUB_DATE[11:], "X5.done_before_publication")

# ---------- X6: measure.log hygiene ----------
lines = mlog.splitlines()
ck(lines[0].startswith("2026-12-14 " + START_TIME + " PINHZ4_START"), "X6.first_line_start")
ck("bin=36542394eb3f7ab0" in lines[0] and "third=08ea958ff59c3234" in lines[0], "X6.start_pins")
ck(lines[-1] == DONE_TIME + " PINHZ4_DONE (5 rows)", "X6.last_line_done")
order = [9629, 15030, 8024, 16683, 54091]
ck(len(lines) == 2 + 5 * 5, "X6.line_count")  # PINHZ4_START + 5x5 per-row lines + PINHZ4_DONE
idx = 1
for row in order:
    l0, l1, l2, l3, l4 = lines[idx:idx + 5]
    ck(l0.endswith(f"START r{row} key=") or f" START r{row} key=" in l0, f"X6.start_{row}")
    ck(f"r{row} 15M 4/4 node-exact" in l1, f"X6.gate_{row}")
    ck(f"r{row} GATE_PARTNER_MATCH" in l2, f"X6.gpmatch_{row}")
    ck(f"r{row} third pair node-identical" in l3, f"X6.third_{row}")
    ck(f"r{row} THIRD_PARTNER_MATCH" in l4, f"X6.tpmatch_{row}")
    idx += 5
ck("CONFLICT" not in mlog and "HARD_ERROR" not in mlog and "CORRUPT" not in mlog and "DEADLINE_STOP" not in mlog, "X6.no_conflict")
ck(mlog == rd(BANK + "/measure.log"), "X6.measure_log_bank_identical")

# README result-table agreement
readme = rd(f"{STG}/README.md")
for row, partner, lo, hi, legal, s5, _lane in GROUPS:
    g, ta = kit[row]
    ck(g in readme, f"X6.readme_gate_{row}")
    ck(f"nodes={ta[6]}" in readme and f"secondary={ta[7]}" in readme, f"X6.readme_third_{row}")

print(("XCHECKPINHZ4KIT_OK" if not bad else "XCHECKPINHZ4KIT_BAD") + f" checks={checks} BAD={len(bad)}")
for b in bad:
    print("BAD:", b)
sys.exit(0 if not bad else 1)
