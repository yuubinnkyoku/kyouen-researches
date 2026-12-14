#!/usr/bin/env python3
"""fwdpin_verify.py -- machine verification of the 1545z pin-horizon forward
side batch #2 (claim 370db849, bank _n11-pinhorizon-side-1545z-20261214-bank).
Re-derives from the raw files only:
  - per-row gate node-exactness (replay fields 4-8 across the 4 passes),
  - decisive result and node count at cap 15M,
  - third-impl pair identity (fields 1-8,10-, wallS excluded),
  - partner ledger match (gate result+nodes, third result+nodes) against the
    partner raws re-read from the partner lane output dirs,
  - key/legal agreement with the pinned probe worklist (sha 202992f5...),
  - two-implementation verdict agreement (gate vs third).
Emits fwdpin1545-report.txt. BAD != 0 fails."""
import os, sys, hashlib, csv

KM = "/home/user/knowledge/kyouen-research"
BANK = os.path.join(KM, "_n11-pinhorizon-side-1545z-20261214-bank")
OUT = os.path.join(BANK, "output")
WL = os.path.join(KM, "_n11-221st-class6239-lane", "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"

# row -> (partner_row, partner_lane_dir)
PARTNER = {
    23952: (2096, "_n11-212th-class23960-lane"),
    23933: (2046, "_n11-210th-class22637-lane"),
    40461: (951, "_n11-154th-class23482-lane"),
    30820: (2071, "_n11-212th-class23960-lane"),
    34849: (2262, "_n11-173rd-class6203-lane"),
    31507: (927, "_n11-154th-class23482-lane"),
    21162: (1668, "_n11-171st-class16008-lane"),
    48489: (2012, "_n11-210th-class22637-lane"),
}
ROWS = [23952, 23933, 40461, 30820, 34849, 31507, 21162, 48489]

lines = []
bad = 0
checks = 0
def chk(cond, msg):
    global bad, checks
    checks += 1
    if not cond:
        bad += 1
        lines.append("BAD " + msg)
    else:
        lines.append("OK " + msg)

# 0. worklist pin
h = hashlib.sha256(open(WL, "rb").read()).hexdigest()
chk(h == WL_SHA, f"worklist sha256 {h[:16]}... == pin")

wl = {}
with open(WL) as f:
    for rec in csv.DictReader(f):
        n = int(rec["probe_order"])
        if n in ROWS or n in {p for p, _ in PARTNER.values()}:
            wl[n] = rec
chk(all(r in wl for r in ROWS), "all 8 target rows present in worklist")
chk(all(p in wl for p, _ in PARTNER.values()), "all 8 partner rows present in worklist")

# 1. key equality (string) target vs partner, and facts agreement
fact_lines = {l.split(",")[0]: l for l in open(os.path.join(BANK, "input", "facts.txt")).read().strip().split("\n")}
for r in ROWS:
    p, _ = PARTNER[r]
    tk = wl[r]["lo"] + ":" + wl[r]["hi"]
    pk = wl[p]["lo"] + ":" + wl[p]["hi"]
    chk(tk == pk, f"r{r} key {tk} == r{p} key (string)")
    legal = wl[r]["legal"]
    chk(fact_lines.get(str(r)) == f"{r},{tk},{legal}", f"r{r} facts line agrees with worklist")
    inp = open(os.path.join(BANK, "input", f"r{r}.input.csv")).read().strip()
    chk(inp == f"target,0,5,{wl[r]['lo']},{wl[r]['hi']},{legal},0,0,0,0,0", f"r{r} input.csv agrees with worklist")

def gate_fields(row, p):
    path = os.path.join(OUT, f"r{row}.15000000.pp{p}.out")
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("replay,"):
                parts = line.strip().split(",")
                return ",".join(parts[3:8])  # legal,is_or,budget,result,nodes
    return None

def third_fields(path):
    if not os.path.exists(path):
        return None
    with open(path, "r", errors="replace") as f:
        for line in f:
            if line.startswith("third,"):
                parts = line.strip().split(",")
                return ",".join(parts[0:8] + parts[9:])  # wallS excluded
    return None

def done_row(lane, row, suffix=""):
    path = os.path.join(KM, lane, "output", f"r{row}{suffix}.done")
    return open(path).read().split()

for r in ROWS:
    p, pl = PARTNER[r]
    # 2. gate node-exactness across 4 passes
    fs = [gate_fields(r, i) for i in (1, 2, 3, 4)]
    chk(all(f is not None for f in fs), f"r{r} gate 4 passes all parse")
    chk(len(set(fs)) == 1, f"r{r} gate 4/4 node-exact [{fs[0]}]")
    g = fs[0].split(",")
    gres, gnodes, gcap = int(g[3]), int(g[4]), int(g[2])
    legal = int(g[0])
    chk(legal == int(wl[r]["legal"]), f"r{r} gate legal {legal} == worklist")
    # 3. .done agrees with passes
    d = open(os.path.join(OUT, f"r{r}.done")).read().split()
    chk(int(d[0]) == gres and int(d[1]) == gnodes and int(d[2]) == gcap, f"r{r} .done agrees with pass fields")
    chk(gres in (1, 2), f"r{r} gate decisive at 15M (result={gres})")
    # 4. partner gate match
    pd = done_row(pl, p)
    chk(gres == int(pd[0]) and gnodes == int(pd[1]), f"r{r} gate {gres}@{gnodes} == partner r{p} gate {pd[0]}@{pd[1]} (node-exact)")
    # 5. third pair identity
    ta = third_fields(os.path.join(OUT, f"r{r}.third.A.15000000"))
    tb = third_fields(os.path.join(OUT, f"r{r}.third.B.15000000"))
    chk(ta is not None and tb is not None, f"r{r} third A/B both parse")
    chk(ta == tb, f"r{r} third A/B node-identical (fields 1-8,10-)")
    tparts = ta.split(",")
    tres, tnodes = int(tparts[5]), int(tparts[6])
    # 6. .third.done agrees
    td = open(os.path.join(OUT, f"r{r}.third.done")).read().split()
    chk(int(td[0]) == tres and int(td[1]) == tnodes and td[3] == "pair-identical", f"r{r} .third.done agrees with A raw")
    # 7. partner third match
    ptd = done_row(pl, p, ".third")
    chk(tres == int(ptd[0]) and tnodes == int(ptd[1]), f"r{r} third {tres}@{tnodes} == partner r{p} third {ptd[0]}@{ptd[1]} (node-exact)")
    # 8. two-implementation verdict agreement
    chk(gres == tres, f"r{r} two-impl verdict agree (gate={gres} third={tres})")

lines.insert(0, f"FWDPIN1545_OK checks={checks} BAD={bad}" if bad == 0 else f"FWDPIN1545_FAIL checks={checks} BAD={bad}")
txt = "\n".join(lines) + "\n"
open("fwdpin1545-report.txt", "w").write(txt)
print(txt)
sys.exit(0 if bad == 0 else 1)
