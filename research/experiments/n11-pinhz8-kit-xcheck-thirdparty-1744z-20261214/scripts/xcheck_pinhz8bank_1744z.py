#!/usr/bin/env python3
"""Independent third-party xcheck of the 1731z batch-8 pin-horizon bank
(1744z session, 2026-12-14). Zero import from the owner's verifier:
all expectations re-derived from the published claim (d7019977) and
the partner lane raws on the knowledge mount."""
import hashlib, os, sys

BANK = "/home/user/knowledge/kyouen-research/_n11-pinhorizon8-side-1731z-20261214-bank"
WORKLIST = "/home/user/knowledge/kyouen-research/_census-11490kit-reparse-20261208-work/input/probe-worklist.csv"
WORKLIST_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
LANES = {
    964: "/home/user/knowledge/kyouen-research/_n11-154th-class23482-lane/output",
    939: "/home/user/knowledge/kyouen-research/_n11-154th-class23482-lane/output",
    962: "/home/user/knowledge/kyouen-research/_n11-154th-class23482-lane/output",
    2092: "/home/user/knowledge/kyouen-research/_n11-212th-class23960-lane/output",
    893: "/home/user/knowledge/kyouen-research/_n11-153rd-class19749-lane/output",
    2035: "/home/user/knowledge/kyouen-research/_n11-210th-class22637-lane/output",
}
# (row, partner, lo, hi, legal, claim_gate_f4_8, claim_third_f3_8_10)
ROWS = [
    (52541, 964, "1152922604185583616", "16778240", 101,
     "101,0,15000000,2,2702095",
     "5,101,101,2,3071934,1790477,1152922604185583616,16778240,clean,quads=95670,ttOverwrites=45888,memoPower=22"),
    (44406, 939, "1152921573595283456", "16", 96,
     "96,0,15000000,2,2731538",
     "5,96,96,2,3080874,1846606,1152921573595283456,16,clean,quads=95670,ttOverwrites=43770,memoPower=22"),
    (40470, 2092, "1152921505210826752", "66560", 101,
     "101,0,15000000,2,2744489",
     "5,101,101,2,3101253,1858283,1152921505210826752,66560,clean,quads=95670,ttOverwrites=49252,memoPower=22"),
    (31277, 893, "1152922123115692032", "32", 83,
     "83,0,15000000,2,2772419",
     "5,83,83,2,3128318,1872800,1152922123115692032,32,clean,quads=95670,ttOverwrites=56672,memoPower=22"),
    (40447, 2035, "1152921504908840960", "16", 98,
     "98,0,15000000,2,2779714",
     "5,98,98,2,3141323,1846409,1152921504908840960,16,clean,quads=95670,ttOverwrites=53829,memoPower=22"),
    (54221, 962, "1157425104234217474", "269484032", 101,
     "101,0,15000000,2,2796857",
     "5,101,101,2,3222232,1781333,1157425104234217474,269484032,clean,quads=95670,ttOverwrites=65621,memoPower=22"),
]
CLAIM_TIME = "17:47:28Z"
START_LINE_PREFIX = "2026-12-14 17:48:11 PINHZ8_START"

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
ck(len(bank_files) == 82, f"X0.bank_file_count ({len(bank_files)})")
for row, partner, lo, hi, legal, _, _ in ROWS:
    for i in (1, 2, 3, 4):
        ck(f"r{row}.15000000.pp{i}.out" in bank_files, f"X0.pp{i}_out_{row}")
        ck(f"r{row}.15000000.pp{i}.err" in bank_files, f"X0.pp{i}_err_{row}")
    for suf in ("done", "gate.fields4-8", "third.A.15000000", "third.B.15000000", "third.done"):
        ck(f"r{row}.{suf}" in bank_files, f"X0.{suf}_{row}")
ck("measure.log" in bank_files, "X0.measure_log")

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
    # cross-row: batch third ledger fields (excluding row id) == partner third ledger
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
# erratum check: r66+r960 form their own exactly-2 group on key ...473
m473 = [ln.split(",")[0] for ln in wl
        if ln.split(",")[2:5] == ["1157425104234217473", "269484032", "80"]]
ck(sorted(m473, key=int) == ["66", "960"], f"X4.erratum_group_r66_r960 (got {m473})")

# ---------- X5: claim ordering ----------
log = rdt(f"{BANK}/measure.log")
ck(log.startswith(START_LINE_PREFIX), "X5.start_line")
ck("17:48:11" in log.splitlines()[0], "X5.start_after_claim")

# ---------- X6: hygiene ----------
ck(log.count("PINHZ8_START") == 1, "X6.single_start")
for row, *_ in ROWS:
    ck(log.count(f"START r{row} ") == 1, f"X6.single_row_start_{row}")
    ck(f"r{row} GATE_PARTNER_MATCH" in log, f"X6.gate_match_line_{row}")
    ck(f"r{row} THIRD_PARTNER_MATCH" in log, f"X6.third_match_line_{row}")
    ck(f"r{row} SKIP (done)" in log, f"X6.skip_tail_{row}")
for tok in ("PINHZ_CONFLICT", "HARD_ERROR", "NOT_NODE_EXACT", "PAIR_MISMATCH", "INCIDENT"):
    ck(tok not in log, f"X6.no_{tok}")
ck(log.count("PINHZ8_DONE") == 2, "X6.two_done_blocks")
ck(log.strip().splitlines()[-1] == "18:12:03 PINHZ8_DONE (6 rows)", "X6.log_tail")

# ---------- X7: input CSVs vs worklist lines (kit input scope) ----------
KIT = "/home/user/kwork/xcheck8/kit8"
for row, partner, lo, hi, legal, _, _ in ROWS:
    csv_exp = f"target,0,5,{lo},{hi},{legal},0,0,0,0,0\n"
    ck(rdt(f"{KIT}/input/r{row}.input.csv") == csv_exp, f"X7.input_csv_{row}")
    wlf = [p for p in os.listdir(f"{KIT}/input") if p.startswith("worklist-lines-") and p.endswith(f"-r{row}.txt")]
    ck(len(wlf) == 1, f"X7.wl_file_found_{row}")
    wll = rdt(f"{KIT}/input/{wlf[0]}").strip().splitlines()
    ck(wll[0].startswith("probe_order,"), f"X7.wl_header_{row}")
    members = [ln.split(",")[0] for ln in wll[1:]]
    ck(sorted(members, key=int) == sorted([str(row), str(partner)], key=int),
       f"X7.wl_members_{row}")
    for ln in wll[1:]:
        f = ln.split(",")
        ck(f[2] == lo and f[3] == hi and f[4] == str(legal), f"X7.wl_fields_{f[0]}")
    # witness file == partner lane third.A (byte-exact)
    wit = f"{KIT}/input/r{partner}.third.A.15000000.witness"
    ck(rd(wit) == rd(f"{LANES[partner]}/r{partner}.third.A.15000000"), f"X7.witness_vs_lane_{partner}")

print(f"XCHECKPINHZ8BANK_OK checks={n_checks} BAD={n_bad}" if n_bad == 0
      else f"XCHECKPINHZ8BANK_BAD checks={n_checks} BAD={n_bad}")
sys.exit(0 if n_bad == 0 else 1)
