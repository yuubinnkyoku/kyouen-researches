#!/usr/bin/env python3
"""Independent third-party xcheck of the 1808z batch-10 pin-horizon bank
(1744z session, 2026-12-14). Zero import from the owner's verifier:
all expectations re-derived from the published claim (46db306af) and
the partner lane raws on the knowledge mount. Includes X-RECOVERY
(wrong-bank incident recovery) and the disclosed two-invocation log
shape checks."""
import hashlib, os, sys

BANK = "/home/user/knowledge/kyouen-research/_n11-pinhorizon10-side-1808z-20261214-bank"
BANK9 = "/home/user/knowledge/kyouen-research/_n11-pinhorizon9-side-1808z-20261214-bank"
KIT9_OUT = "/home/user/kwork/xcheck9/kit9/output"
WORKLIST = "/home/user/knowledge/kyouen-research/_census-11490kit-reparse-20261208-work/input/probe-worklist.csv"
WORKLIST_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
LANES = {
    2093: "/home/user/knowledge/kyouen-research/_n11-212th-class23960-lane/output",
    2077: "/home/user/knowledge/kyouen-research/_n11-212th-class23960-lane/output",
    2106: "/home/user/knowledge/kyouen-research/_n11-212th-class23960-lane/output",
    2080: "/home/user/knowledge/kyouen-research/_n11-212th-class23960-lane/output",
    1613: "/home/user/knowledge/kyouen-research/_n11-170th-class15453-lane/output",
    926: "/home/user/knowledge/kyouen-research/_n11-154th-class23482-lane/output",
}
# (row, partner, lo, hi, legal, claim_gate_f4_8, claim_third_f3_8_10)
ROWS = [
    (54440, 2093, "1152921513263890432", "66560", 107,
     "107,0,15000000,2,2915752",
     "5,107,107,2,3327426,1901285,1152921513263890432,66560,clean,quads=95670,ttOverwrites=88620,memoPower=22"),
    (56425, 2077, "1152921504673956352", "66560", 108,
     "108,0,15000000,2,2929917",
     "5,108,108,2,3354211,1912806,1152921504673956352,66560,clean,quads=95670,ttOverwrites=93078,memoPower=22"),
    (54236, 2106, "1157425172953694210", "268435456", 104,
     "104,0,15000000,2,2975005",
     "5,104,104,2,3398943,1937457,1157425172953694210,268435456,clean,quads=95670,ttOverwrites=96596,memoPower=22"),
    (9030, 1613, "1153202979583557888", "4311744512", 88,
     "88,0,15000000,1,2985233",
     "5,88,88,1,3434613,1897423,1153202979583557888,4311744512,clean,quads=95670,ttOverwrites=99264,memoPower=22"),
    (44425, 2080, "1152921504673964032", "66560", 103,
     "103,0,15000000,2,2991377",
     "5,103,103,2,3401547,1968255,1152921504673964032,66560,clean,quads=95670,ttOverwrites=96068,memoPower=22"),
    (48495, 926, "1155173373408444416", "16", 96,
     "96,0,15000000,2,3007142",
     "5,96,96,2,3452407,1948523,1155173373408444416,16,clean,quads=95670,ttOverwrites=115566,memoPower=22"),
]

n_checks = 0
n_bad = 0
def ck(cond, label):
    global n_checks, n_bad
    n_checks += 1
    if not cond:
        n_bad += 1
        print(f"BAD: {label}")

def rd(p):
    with open(p, "rb") as f:
        return f.read()

def rdt(p):
    return rd(p).decode("utf-8")

# ---------- X0: inventory + worklist pin ----------
ck(hashlib.sha256(rd(WORKLIST)).hexdigest() == WORKLIST_SHA, "X0.worklist_sha256")
bank_files = sorted(os.listdir(BANK))
ck(len(bank_files) == 79, f"X0.bank_file_count ({len(bank_files)})")
for row, partner, lo, hi, legal, _, _ in ROWS:
    for i in (1, 2, 3, 4):
        ck(f"r{row}.15000000.pp{i}.out" in bank_files, f"X0.pp{i}_out_{row}")
        ck(f"r{row}.15000000.pp{i}.err" in bank_files, f"X0.pp{i}_err_{row}")
    for suf in ("done", "gate.fields4-8", "third.A.15000000", "third.B.15000000", "third.done"):
        ck(f"r{row}.{suf}" in bank_files, f"X0.{suf}_{row}")
ck("measure.log" in bank_files, "X0.measure_log")

# ---------- X-RECOVERY: wrong-bank incident recovery ----------
b9_files = sorted(os.listdir(BANK9))
ck(len(b9_files) == 79, f"XR.b9_bank_file_count ({len(b9_files)})")
for f in b9_files:
    ck(rd(os.path.join(BANK9, f)) == rd(os.path.join(KIT9_OUT, f)), f"XR.b9_bank_vs_kit_{f}")
ck(not any(f.startswith("r23916.") or f.startswith("r56411.") or f.startswith("r9555.")
           or f.startswith("r40486.") or f.startswith("r30799.") or f.startswith("r31503.")
           for f in bank_files), "XR.no_b9_rows_in_b10_bank")

# ---------- X1: gate 4/4 node-exact + claim pin ----------
for row, partner, lo, hi, legal, gate_pin, _ in ROWS:
    vals = []
    for i in (1, 2, 3, 4):
        out = rdt(f"{BANK}/r{row}.15000000.pp{i}.out")
        ck("# replay_done" in out, f"X1.replay_done_{row}_pp{i}")
        ck(len(rd(f"{BANK}/r{row}.15000000.pp{i}.err")) == 0, f"X1.pperr_empty_{row}_{i}")
        rep = None
        for line in out.splitlines():
            if line.startswith("replay,"):
                rep = line
        ck(rep is not None, f"X1.replay_line_{row}_pp{i}")
        f = rep.split(",")
        ck(f[9] == lo and f[10] == hi, f"X1.key_{row}_pp{i}")
        ck(f[3] == str(legal), f"X1.legal_{row}_pp{i}")
        ck(f[5] == "15000000", f"X1.budget_{row}_pp{i}")
        vals.append(",".join(f[3:8]))
    ck(len(set(vals)) == 1, f"X1.node_exact_4pass_{row}")
    ck(vals[0] == gate_pin, f"X1.gate_claim_pin_{row}")
    ck(rdt(f"{BANK}/r{row}.gate.fields4-8").strip() == gate_pin, f"X1.gate_file_{row}")

# ---------- X2: third A/B pair identity (fields 1-8,10-, wallS excluded) ----------
def third_fields(path):
    line = rdt(path).strip()
    f = line.split(",")
    return ",".join(f[0:8] + f[9:])  # drop field 9 (wallS)

for row, partner, lo, hi, legal, _, third_pin in ROWS:
    a = third_fields(f"{BANK}/r{row}.third.A.15000000")
    b = third_fields(f"{BANK}/r{row}.third.B.15000000")
    ck(a == b, f"X2.pair_identity_{row}")
    fa = a.split(",")
    ck(",".join(fa[2:]) == third_pin, f"X2.third_claim_pin_{row}")
    ck(os.path.isfile(f"{BANK}/r{row}.third.done"), f"X2.third_done_{row}")

# ---------- X3: partner lane re-read ----------
for row, partner, lo, hi, legal, gate_pin, third_pin in ROWS:
    L = LANES[partner]
    vals = []
    for i in (1, 2, 3, 4):
        out = rdt(f"{L}/r{partner}.15000000.pp{i}.out")
        rep = None
        for line in out.splitlines():
            if line.startswith("replay,"):
                rep = line
        ck(rep is not None, f"X3.partner_replay_{partner}_pp{i}")
        f = rep.split(",")
        ck(f[9] == lo and f[10] == hi, f"X3.partner_key_{partner}_pp{i}")
        vals.append(",".join(f[3:8]))
    ck(len(set(vals)) == 1, f"X3.partner_node_exact_{partner}")
    ck(vals[0] == gate_pin, f"X3.partner_gate_vs_claim_{partner}")
    pt = third_fields(f"{L}/r{partner}.third.A.15000000")
    ck(",".join(pt.split(",")[2:]) == third_pin, f"X3.partner_third_vs_claim_{partner}")
    bt = third_fields(f"{BANK}/r{row}.third.A.15000000").split(",")
    pf = pt.split(",")
    ck(bt[2:] == pf[2:], f"X3.cross_row_ledger_{row}_vs_{partner}")

# ---------- X4: group structure by exact string grep ----------
wl = rdt(WORKLIST).splitlines()
for row, partner, lo, hi, legal, _, _ in ROWS:
    members = [ln.split(",")[0] for ln in wl
               if ln.split(",")[2:5] == [lo, hi, str(legal)]]
    ck(sorted(members, key=int) == sorted([str(row), str(partner)], key=int),
       f"X4.group_exactly2_{row} (got {members})")

# ---------- X5: claim ordering ----------
log = rdt(f"{BANK}/measure.log")
ck(log.startswith("2026-12-14 18:20:57 PINHZ10_START"), "X5.start_line")

# ---------- X6: hygiene (disclosed two-invocation shape) ----------
ck(log.count("PINHZ10_START") == 1, "X6.single_start_marker")
for tok in ("PINHZ_CONFLICT", "HARD_ERROR", "NOT_NODE_EXACT", "PAIR_MISMATCH", "INCIDENT"):
    ck(tok not in log, f"X6.no_{tok}")
for row, *_ in ROWS:
    exp_starts = 2 if row == 48495 else 1
    ck(log.count(f"START r{row} ") == exp_starts, f"X6.row_start_count_{row} (expect {exp_starts})")
    ck(f"r{row} GATE_PARTNER_MATCH" in log, f"X6.gate_match_line_{row}")
    ck(f"r{row} THIRD_PARTNER_MATCH" in log, f"X6.third_match_line_{row}")
# r48495: gate line appears twice (first invocation + resume re-parse), values identical
g48495 = [l.split(" ", 1)[1] for l in log.splitlines() if " r48495 15M 4/4" in l]
ck(len(g48495) == 2, f"X6.r48495_gate_line_count ({len(g48495)})")
ck(len(set(g48495)) == 1, "X6.r48495_gate_lines_identical")
# SKIP tails: resume SKIP x5 (r54440..r44425) + final re-run SKIP x6
for row in (54440, 56425, 54236, 9030, 44425):
    ck(log.count(f"r{row} SKIP (done)") == 2, f"X6.skip_count_{row}")
ck(log.count("r48495 SKIP (done)") == 1, "X6.skip_count_48495")
ck(log.count("PINHZ10_DONE") == 2, "X6.two_done_blocks")
ck(log.strip().splitlines()[-1] == "18:27:20 PINHZ10_DONE (6 rows)", "X6.log_tail")
# WIN-form row: r9030 result=1 everywhere (claim pin, gate raws, third pair, partner)
ck("r9030 15M 4/4 node-exact result=1" in log, "X6.r9030_win_form_log")
ck("r9030 third pair node-identical cap=15000000 result=1" in log, "X6.r9030_win_form_third_log")

# ---------- X7: input CSVs vs worklist lines (kit input scope) ----------
KIT = "/home/user/kwork/xcheck10/kit10"
for row, partner, lo, hi, legal, _, _ in ROWS:
    csv_exp = f"target,0,5,{lo},{hi},{legal},0,0,0,0,0\n"
    ck(rdt(f"{KIT}/input/r{row}.input.csv") == csv_exp, f"X7.input_csv_{row}")
    wlf = f"worklist-lines-for-r{row}.txt"
    wll = rdt(f"{KIT}/input/{wlf}").strip().splitlines()
    ck(wll[0].startswith("probe_order,"), f"X7.wl_header_{row}")
    members = [ln.split(",")[0] for ln in wll[1:]]
    ck(sorted(members, key=int) == sorted([str(row), str(partner)], key=int),
       f"X7.wl_members_{row}")
    for ln in wll[1:]:
        f = ln.split(",")
        ck(f[2] == lo and f[3] == hi and f[4] == str(legal), f"X7.wl_fields_{f[0]}")
    wit = f"{KIT}/input/r{partner}.third.A.15000000.witness"
    ck(rd(wit) == rd(f"{LANES[partner]}/r{partner}.third.A.15000000"), f"X7.witness_vs_lane_{partner}")

print(f"XCHECKPINHZ10BANK_OK checks={n_checks} BAD={n_bad}" if n_bad == 0
      else f"XCHECKPINHZ10BANK_BAD checks={n_checks} BAD={n_bad}")
sys.exit(0 if n_bad == 0 else 1)
