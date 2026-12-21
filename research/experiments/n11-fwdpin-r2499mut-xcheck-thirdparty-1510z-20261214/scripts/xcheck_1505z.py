#!/usr/bin/env python3
# xcheck_1505z.py -- independent third-party xcheck of the two 1425z-session
# n11 side kits on main:
#   A) research/experiments/n11-forwardpin-side-1405z-20261214 (commit 7557f1ba)
#      r3550==r2504 and r7149==r2549 forward dup pins of lane7791.
#   B) research/experiments/n11-r2499-mutual-side-1425z-20261214 (commit 2f5b50b8)
#      r2499==r2560 mutual dup pair side (r2499 side).
# Zero import from the published verifiers: every check re-derives facts
# from the kit files, the pinned worklist, the knowledge-mount bank copies,
# and the partner lane mounts independently.
import hashlib, sys, os, re

CHECKS = [0, 0]  # ok, bad
def ck(cond, label):
    CHECKS[0 if cond else 1] += 1
    if not cond:
        print("BAD:", label)

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

FW = "/home/user/kwork/xcheck/fwdpin"
MU = "/home/user/kwork/xcheck/r2499mut"
WL = "/home/user/knowledge/kyouen-research/_n11-230th-class5596-lane/input/probe-worklist.csv"
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
L7791 = "/home/user/knowledge/kyouen-research/_n11-224th-class7791-lane/output"
L8247 = "/home/user/knowledge/kyouen-research/_n11-222nd-class8247-lane/output"
BANK_FW = "/home/user/knowledge/kyouen-research/_n11-forwardpin-side-1405z-20261214-bank"
BANK_MU = "/home/user/knowledge/kyouen-research/_n11-r2499-mutual-side-1425z-20261214-bank"
# claim commit timestamps, fetched from list_commits at xcheck time (2026-12-14 ~15:10Z)
CLAIM_FW_TS = "2026-12-14T14:08:04Z"   # f2b7bf15
CLAIM_MU_TS = "2026-12-14T14:23:56Z"   # 7c68acfb

# ---------- T: transport (local fetched copies vs MANIFEST) ----------
def transport(kit, name):
    man = os.path.join(kit, "MANIFEST-sha256")
    n = 0
    with open(man) as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            h, p = line.split(None, 1)
            p = p.strip()
            lp = os.path.join(kit, p)
            if not os.path.exists(lp):
                # empty .err files could not be fetched via MCP; recreate empties
                if h == hashlib.sha256(b"").hexdigest():
                    open(lp, "wb").close()
                else:
                    ck(False, name + " transport missing " + p)
                    continue
            ck(sha256(lp) == h, name + " transport sha256 " + p)
            n += 1
    return n

n_fw = transport(FW, "fwdpin")
n_mu = transport(MU, "r2499mut")
ck(n_fw == 38, "fwdpin manifest entry count 38, got %d" % n_fw)
ck(n_mu == 22, "r2499mut manifest entry count 22, got %d" % n_mu)

# ---------- W: worklist re-derivation ----------
ck(sha256(WL) == WL_SHA, "pinned worklist sha256")
rows = {}  # probe_order -> dict
with open(WL) as f:
    header = f.readline().strip()
    ck(header == "probe_order,s5_index,lo,hi,legal,serving_class,class_unknown_now,closure_first,closure_third,membership_class_count",
       "worklist header")
    for line in f:
        parts = line.rstrip("\n").split(",")
        rows[int(parts[0])] = dict(zip(
            ["order","s5_index","lo","hi","legal","serving_class","cun","cf","ct","mcc"], parts))

DUPS = [
    # (lo, hi, legal, s5_index, {row: serving_class})
    ("1152921780575272960", "128", "84", "221590", {2504: "7791", 3550: "6372"}),
    ("1152921780575272960", "262144", "88", "281367", {2549: "7791", 7149: "9330"}),
    ("1152922947715858432", "128", "88", "220830", {2499: "6239", 2560: "8247"}),
]
for lo, hi, legal, s5, members in DUPS:
    grp = [r for r, d in rows.items() if d["lo"] == lo and d["hi"] == hi]
    ck(sorted(grp) == sorted(members), "dup group (%s:%s) exactly %s, got %s" % (lo, hi, sorted(members), sorted(grp)))
    for r in grp:
        ck(rows[r]["legal"] == legal, "row %d legal" % r)
        ck(rows[r]["s5_index"] == s5, "row %d s5_index" % r)
        ck(rows[r]["serving_class"] == members[r], "row %d serving_class" % r)

def wl_lines(row):
    d = rows[row]
    return "%s,%s,%s,%s,%s,%s,%s,%s,%s,%s" % (d["order"], d["s5_index"], d["lo"], d["hi"],
        d["legal"], d["serving_class"], d["cun"], d["cf"], d["ct"], d["mcc"])

for path, pair in [(FW + "/input/worklist-lines-r2504-r3550.txt", (2504, 3550)),
                   (FW + "/input/worklist-lines-r2549-r7149.txt", (2549, 7149)),
                   (MU + "/input/worklist-lines-r2560-r2499.txt", (2499, 2560))]:
    lines = [l for l in open(path).read().splitlines() if l.strip()]
    ck(lines[0] == "probe_order,s5_index,lo,hi,legal,serving_class,class_unknown_now,closure_first,closure_third,membership_class_count",
       path + " header")
    body = lines[1:]
    ck(len(body) == 2, path + " has 2 data lines")
    ck(body[0] == wl_lines(pair[0]), path + " line for r%d verbatim vs worklist" % pair[0])
    ck(body[1] == wl_lines(pair[1]), path + " line for r%d verbatim vs worklist" % pair[1])

for kit, row in [(FW, 3550), (FW, 7149), (MU, 2499)]:
    d = rows[row]
    exp = "target,0,5,%s,%s,%s,0,0,0,0,0" % (d["lo"], d["hi"], d["legal"])
    got = open(os.path.join(kit, "input/r%d.input.csv" % row)).read().strip()
    ck(got == exp, "r%d input.csv derivation" % row)

# ---------- G/P: gate + third re-parse ----------
def gate_row(kit, row, exp_fields):
    fields = []
    for i in range(1, 5):
        txt = open(os.path.join(kit, "output/r%d.15000000.pp%d.out" % (row, i))).read()
        m = re.search(r"^replay,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+)$", txt, re.M)
        ck(m is not None, "r%d pp%d replay line parse" % (row, i))
        if not m:
            return
        ck(m.group(2) == "5", "r%d pp%d stones=5" % (row, i))
        ck(m.group(5) == "15000000", "r%d pp%d budget=15M" % (row, i))
        ck(m.group(9) == rows[row]["lo"] and m.group(10) == rows[row]["hi"],
           "r%d pp%d key lo/hi vs worklist" % (row, i))
        ck("# replay_done" in txt, "r%d pp%d replay_done marker" % (row, i))
        fields.append(",".join(m.group(3, 4, 5, 6, 7)))
    ck(len(set(fields)) == 1, "r%d gate 4/4 node-exact" % row)
    ck(fields[0] == exp_fields, "r%d gate fields4-8 == %s" % (row, exp_fields))
    gf = open(os.path.join(kit, "output/r%d.gate.fields4-8" % row)).read().strip()
    ck(gf == exp_fields, "r%d gate.fields4-8 file" % row)
    res, nodes, cap = exp_fields.split(",")[3], exp_fields.split(",")[4], exp_fields.split(",")[2]
    done = open(os.path.join(kit, "output/r%d.done" % row)).read().split()
    ck(done[0] == res and done[1] == nodes and done[2] == cap, "r%d done marker" % row)
    return int(res), int(nodes)

def third_row(kit, row, cap, exp_res, exp_nodes):
    a = open(os.path.join(kit, "output/r%d.third.A.%s" % (row, cap))).read().strip()
    b = open(os.path.join(kit, "output/r%d.third.B.%s" % (row, cap))).read().strip()
    fa, fb = a.split(","), b.split(",")
    ck(fa[0] == "third" and fb[0] == "third", "r%d third prefix" % row)
    ck(fa[1] == str(row), "r%d third.A row id" % row)
    ck(",".join(fa[:8] + fa[9:]) == ",".join(fb[:8] + fb[9:]),
       "r%d third A/B node-identical on fields 1-8,10- (wallS excluded)" % row)
    ck(fa[8] != fb[8], "r%d third A/B wallS actually differ (independent runs)" % row)
    ck(fa[5] == str(exp_res) and fa[6] == str(exp_nodes), "r%d third result/nodes" % row)
    ck(fa[11] == "clean", "r%d third clean" % row)
    ck(fa[9] == rows[row]["lo"] and fa[10] == rows[row]["hi"], "r%d third lo/hi parse" % row)
    td = open(os.path.join(kit, "output/r%d.third.done" % row)).read().split()
    ck(td[0] == str(exp_res) and td[1] == str(exp_nodes) and td[2] == cap and td[3] == "pair-identical",
       "r%d third.done marker" % row)
    return fa

# fwdpin: r3550 gate 84,0,15000000,2,2589016 ; third @30M 2,2964101
r3550 = gate_row(FW, 3550, "84,0,15000000,2,2589016")
t3550 = third_row(FW, 3550, "30000000", 2, 2964101)
r7149 = gate_row(FW, 7149, "88,0,15000000,2,3322371")
t7149 = third_row(FW, 7149, "30000000", 2, 3804910)
# r2499mut: r2499 gate 88,0,15000000,1,4220602 ; third @15M 1,4836443
r2499 = gate_row(MU, 2499, "88,0,15000000,1,4220602")
t2499 = third_row(MU, 2499, "15000000", 1, 4836443)

# ---------- X: cross-context vs partner lane mounts (independent re-read) ----------
def partner_compare(kit_third, partner_path, kit_row, partner_row):
    pw = open(partner_path).read().strip().split(",")
    kt = kit_third
    ck(pw[0] == "third", "partner %s prefix" % partner_path)
    # all fields except field2 (row id) and field9 (wallS) must agree
    for idx in [0] + list(range(2, 8)) + list(range(9, len(kt))):
        if idx == 9 and False:
            continue
        ck(kt[idx] == pw[idx], "r%d vs partner field %d (%s)" % (kit_row, idx + 1, partner_path))

partner_compare(t3550, L7791 + "/r2504.third.A.30000000", 3550, 2504)
partner_compare(t7149, L7791 + "/r2549.third.A.30000000", 7149, 2549)
partner_compare(t2499, L8247 + "/r2560.third.A.15000000", 2499, 2560)

# witness files byte-identical to the partner lane raws
for w, src in [(FW + "/input/r2504.third.A.30000000.witness", L7791 + "/r2504.third.A.30000000"),
               (FW + "/input/r2549.third.A.30000000.witness", L7791 + "/r2549.third.A.30000000"),
               (MU + "/input/r2560.third.A.15000000.witness", L8247 + "/r2560.third.A.15000000")]:
    ck(open(w).read() == open(src).read(), "witness %s byte-identical to partner lane raw" % w)

# partner gate done markers agree with kit gate values
for src, res, nodes in [(L7791 + "/r2504.done", 2, 2589016), (L7791 + "/r2549.done", 2, 3322371),
                        (L8247 + "/r2560.done", 1, 4220602)]:
    d = open(src).read().split()
    ck(d[0] == str(res) and d[1] == str(nodes), "partner gate done %s" % src)

# ---------- B: bank byte-identity ----------
def bank_check(bank, kit_out):
    n = 0
    for f in sorted(os.listdir(bank)):
        ck(open(os.path.join(bank, f), "rb").read() == open(os.path.join(kit_out, f), "rb").read(),
           "bank byte-identity " + f)
        n += 1
    return n
ck(bank_check(BANK_FW, FW + "/output") == 27, "fwdpin bank file count 27")
ck(bank_check(BANK_MU, MU + "/output") == 14, "r2499mut bank file count 14")

# ---------- O: claim-before-measure ordering ----------
def first_start(kit_log, tag):
    ts = None
    for line in open(kit_log):
        m = re.match(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) " + tag + "_START", line)
        if m:
            ts = m.group(1)
            break
    return ts.replace(" ", "T") + "Z"

ck(first_start(FW + "/output/measure.log", "FWDPIN") > CLAIM_FW_TS,
   "fwdpin claim %s < measure start %s" % (CLAIM_FW_TS, first_start(FW + "/output/measure.log", "FWDPIN")))
ck(first_start(MU + "/output/measure.log", "R2499MUT") > CLAIM_MU_TS,
   "r2499mut claim %s < measure start %s" % (CLAIM_MU_TS, first_start(MU + "/output/measure.log", "R2499MUT")))

# ---------- L: log hygiene ----------
fwlog = open(FW + "/output/measure.log").read()
ck(fwlog.count("FWDPIN_START") == 2, "fwdpin two invocations (disclosed)")
ck("r3550 SKIP (done)" in fwlog, "fwdpin resume SKIP line present")
ck("FWDPIN_DONE (2 rows)" in fwlog, "fwdpin DONE line")
ck("PAIR_MISMATCH" not in fwlog and "NOT_NODE_EXACT" not in fwlog, "fwdpin no mismatch lines")
mulog = open(MU + "/output/measure.log").read()
ck(mulog.count("R2499MUT_START") == 2, "r2499mut two invocations (disclosed)")
ck(mulog.count("15M 4/4 node-exact result=1 nodes=4220602") == 2,
   "r2499mut resume re-logs gate line (README-disclosed pattern)")
ck("R2499MUT_DONE (1 row)" in mulog, "r2499mut DONE line")
ck("PAIR_MISMATCH" not in mulog and "NOT_NODE_EXACT" not in mulog, "r2499mut no mismatch lines")

# ---------- S: measure-script hygiene ----------
fwsh = open(FW + "/scripts/measure_fwdpin.sh").read()
ck("36542394eb3f7ab0" in fwsh, "fwdpin script pins host_bin sha256")
ck("08ea958ff59c3234" in fwsh, "fwdpin script pins third_impl sha256")
ck("nice -n 19" in fwsh, "fwdpin nice 19")
ck("--cap=30000000" in fwsh, "fwdpin third cap 30M (matches partner lane7791 third)")
ck("measure_row 3550 1152921780575272960 128 84" in fwsh, "fwdpin r3550 args")
ck("measure_row 7149 1152921780575272960 262144 88" in fwsh, "fwdpin r7149 args")
for wrong in ["r2328", "r2464", "r2558", "lane6239", "R2499"]:
    ck(wrong not in fwsh, "fwdpin script free of stale label " + wrong)
mush = open(MU + "/scripts/measure_r2499.sh").read()
ck("36542394eb3f7ab0" in mush, "r2499mut script pins host_bin sha256")
ck("08ea958ff59c3234" in mush, "r2499mut script pins third_impl sha256")
ck("nice -n 19" in mush, "r2499mut nice 19")
ck("--cap=15000000" in mush, "r2499mut third cap 15M (matches partner lane8247 third)")
ck("measure_row 2499 1152922947715858432 128 88" in mush, "r2499mut r2499 args")
for wrong in ["r3550", "r7149", "r2504", "r2549", "FWDPIN", "30000000"]:
    ck(wrong not in mush, "r2499mut script free of stale token " + wrong)

print("XCHECK1505Z_OK checks=%d BAD=%d" % (CHECKS[0] + CHECKS[1], CHECKS[1]))
sys.exit(1 if CHECKS[1] else 0)
