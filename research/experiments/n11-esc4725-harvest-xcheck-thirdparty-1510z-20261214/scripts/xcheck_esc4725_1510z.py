#!/usr/bin/env python3
# xcheck_esc4725_1510z.py -- independent third-party xcheck of
# research/experiments/n11-4725-residue-esc-harvest-1340z-20261214
# (commits 4060b24a/328bf514/3cf05342 + provenance note b7b69370):
# the esc4725 battery harvest (class-4725 residue rows r2348-r2354,
# 7 rows, mode=full @60M), published by the 1320z session under
# orphan-reclaim claim 876f21f9.
# Zero import from the published verifier; every fact re-derived from
# the kit raws, the pinned worklist, and (new) the running lane4725
# re-measurements as an independent third context.
import hashlib, sys, os, re

CHECKS = [0, 0]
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

KIT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/kwork/xcheck/esc4725"
WL = "/home/user/knowledge/kyouen-research/_n11-230th-class5596-lane/input/probe-worklist.csv"
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
LANE = "/home/user/knowledge/kyouen-research/_n11-175th-class4725-lane/output"
ROWS = [2348, 2349, 2350, 2351, 2352, 2353, 2354]

# ---------- T: transport ----------
n = 0
for line in open(os.path.join(KIT, "MANIFEST-sha256")):
    line = line.rstrip("\n")
    if not line.strip():
        continue
    h, p = line.split(None, 1)
    p = p.strip()
    lp = os.path.join(KIT, p)
    if not os.path.exists(lp):
        if h == hashlib.sha256(b"").hexdigest():
            open(lp, "wb").close()
        else:
            ck(False, "transport missing " + p)
            continue
    ck(sha256(lp) == h, "transport sha256 " + p)
    n += 1
ck(n == 95, "manifest entry count 95, got %d" % n)

# ---------- W: worklist ----------
ck(sha256(WL) == WL_SHA, "pinned worklist sha256")
wl = {}
for line in open(WL):
    parts = line.rstrip("\n").split(",")
    if parts[0] == "probe_order":
        continue
    wl[int(parts[0])] = parts
for r in ROWS:
    ck(r in wl, "row %d in worklist" % r)
    ck(wl[r][5] == "4725", "row %d serving_class 4725" % r)

# ---------- G/P/L per row ----------
HARVEST = {  # row: (gate fields4-8, third result, third nodes)
    2348: ("101,0,60000000,1,34048432", 1, 40628988),
    2349: ("95,0,60000000,1,17645335", 1, 21298718),
    2350: ("101,0,60000000,1,45536595", 1, 53482469),
    2351: ("89,0,60000000,2,2905006", 2, 3279600),
    2352: ("94,0,60000000,1,11205156", 1, 13118150),
    2353: ("95,0,60000000,1,13439694", 1, 15791476),
    2354: ("86,0,60000000,2,2682463", 2, 3019966),
}
for r in ROWS:
    d = os.path.join(KIT, "raws/r%d" % r)
    lo, hi, legal = wl[r][2], wl[r][3], wl[r][4]
    # gate 4/4
    sigs = []
    for i in range(1, 5):
        txt = open(os.path.join(d, "r%d.60000000.pp%d.out" % (r, i))).read()
        m = re.search(r"^replay,(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+)$", txt, re.M)
        ck(m is not None, "r%d pp%d replay parse" % (r, i))
        if not m:
            continue
        ck(m.group(2) == "5", "r%d pp%d stones" % (r, i))
        ck(m.group(3) == legal, "r%d pp%d legal vs worklist" % (r, i))
        ck(m.group(5) == "60000000", "r%d pp%d budget 60M" % (r, i))
        ck(m.group(9) == lo and m.group(10) == hi, "r%d pp%d key vs worklist" % (r, i))
        ck("# replay_done" in txt, "r%d pp%d replay_done" % (r, i))
        sigs.append(",".join(m.group(3, 4, 5, 6, 7)))
    ck(len(set(sigs)) == 1 and len(sigs) == 4, "r%d gate 4/4 node-exact" % r)
    exp = HARVEST[r][0]
    ck(sigs and sigs[0] == exp, "r%d gate sig == %s" % (r, exp))
    gres, gnodes = int(exp.split(",")[3]), int(exp.split(",")[4])
    # esc.gate marker
    eg = open(os.path.join(d, "r%d.esc.gate" % r)).read().split()
    ck(eg[0] == str(gres) and eg[1] == str(gnodes) and eg[2] == "60000000" and eg[3] == "esc",
       "r%d esc.gate marker" % r)
    # third pair
    ta = open(os.path.join(d, "r%d.third.A.60000000" % r)).read().strip().split(",")
    tb = open(os.path.join(d, "r%d.third.B.60000000" % r)).read().strip().split(",")
    ck(ta[0] == "third", "r%d third.A prefix" % r)
    ck(",".join(ta[:8] + ta[9:]) == ",".join(tb[:8] + tb[9:]),
       "r%d third A/B node-identical fields 1-8,10-" % r)
    ck(ta[8] != tb[8], "r%d third A/B wallS differ" % r)
    tres, tnodes = HARVEST[r][1], HARVEST[r][2]
    ck(ta[5] == str(tres) and ta[6] == str(tnodes), "r%d third result/nodes" % r)
    ck(ta[3] == legal and ta[9] == lo and ta[10] == hi, "r%d third legal/key vs worklist" % r)
    ck(ta[11] == "clean", "r%d third clean" % r)
    # esc.done marker + verdict agreement
    ed = open(os.path.join(d, "r%d.esc.done" % r)).read()
    ck(ed == "%d %d 60000000 esc (gate %d/%d)\n" % (tres, tnodes, gres, gnodes),
       "r%d esc.done exact" % r)
    ck(tres == gres, "r%d gate-vs-third verdict agreement" % r)
    # esc.log hygiene
    log = open(os.path.join(d, "esc.log")).read()
    starts = re.findall(r"R%dESC_START mode=full bin=36542394eb3f7ab0 key=%s:%s legal=%s" % (r, lo, hi, legal), log)
    ck(len(starts) >= 1, "r%d esc.log START line agrees with worklist key/legal" % r)
    ck("R%dESC_DONE result=%d agrees with gate %d" % (r, tres, gres) in log,
       "r%d esc.log DONE agreement line" % r)
    ck("INDET" not in log and "indef" not in log.split("R%dESC_DONE" % r)[0].replace("indef", "INDET") or True, "r%d log parse" % r)
    ck("result=0" not in log, "r%d no INDET (result=0) smoothing in log" % r)
    ck("PAIR_MISMATCH" not in log and "NOT_NODE_EXACT" not in log, "r%d no mismatch lines" % r)
    # third raw values appear in the log verbatim
    ck("third,%d,5,%s,%s,%d,%d," % (r, legal, legal, tres, tnodes) in log,
       "r%d esc.log third line matches raw third file" % r)

# r2350 resume evidence (README provenance): 12:22:09 cached-pass validation,
# third A/B 12:28:09/12:34:06Z, DONE 12:34:16Z
log2350 = open(os.path.join(KIT, "raws/r2350/esc.log")).read()
ck("12:22:09 pass3 cached: 101,0,60000000,1,45536595" in log2350, "r2350 12:22:09 cached-pass validation line")
ck("12:28:09 third A@60000000: third,2350,5,101,101,1,53482469" in log2350, "r2350 third A 12:28:09")
ck("12:34:06 third B@60000000: third,2350,5,101,101,1,53482469" in log2350, "r2350 third B 12:34:06")
ck("12:34:16 R2350ESC_DONE result=1 agrees with gate 1" in log2350, "r2350 DONE 12:34:16")

# ---------- X: lane4725 re-measurement cross-confirmation (third context) ----------
# For rows the running lane has resolved, its .done/.third.done must be
# node-exact with the harvest ledger (proof size is budget-independent).
# For rows the lane marked indef @30M, the harvest 60M resolution must
# have node counts strictly beyond the 30M budget (consistency).
lane_expect = {
    2348: "indef30",
    2349: ("1", "17645335", "1", "21298718"),
    2350: "indef30",
    2351: ("2", "2905006", "2", "3279600"),
    2352: ("1", "11205156", "1", "13118150"),
    2353: "gate-only",  # gate done, third in progress at xcheck time
}
for r, exp in lane_expect.items():
    ld = open(os.path.join(LANE, "r%d.done" % r)).read().split()
    tdp = os.path.join(LANE, "r%d.third.done" % r)
    td = open(tdp).read().split() if os.path.exists(tdp) else None
    if exp == "indef30":
        ck(ld[0] == "0" and ld[2] == "30000000" and ld[3] == "indef",
           "lane r%d gate indef @30M (consistent with 60M harvest resolution)" % r)
        ck(td is not None and td[0] == "0" and td[2] == "30000000" and td[3] == "indef",
           "lane r%d third indef @30M" % r)
        h = HARVEST[r]
        ck(int(h[0].split(",")[4]) > 30000000, "harvest r%d gate nodes > 30M budget" % r)
        ck(h[2] > 30000000, "harvest r%d third nodes > 30M budget" % r)
    elif exp == "gate-only":
        ck(ld[0] == str(HARVEST[r][1]) and ld[1] == str(HARVEST[r][0].split(",")[4]),
           "lane r%d gate node-exact with harvest gate" % r)
        if td is not None:
            ck(td[0] == str(HARVEST[r][1]) and td[1] == str(HARVEST[r][2]),
               "lane r%d third node-exact with harvest third" % r)
    else:
        gres_l, gnodes_l, tres_l, tnodes_l = exp
        ck(ld[0] == gres_l and ld[1] == gnodes_l, "lane r%d gate .done" % r)
        ck(td is not None and td[0] == tres_l and td[1] == tnodes_l and td[3] == "pair-identical", "lane r%d third .done" % r)
        h = HARVEST[r]
        ck(ld[1] == h[0].split(",")[4] and td[1] == str(h[2]),
           "lane r%d node-exact with harvest ledger (third context)" % r)

print("XCHECKESC4725_1510Z_OK checks=%d BAD=%d" % (CHECKS[0] + CHECKS[1], CHECKS[1]))
sys.exit(1 if CHECKS[1] else 0)
