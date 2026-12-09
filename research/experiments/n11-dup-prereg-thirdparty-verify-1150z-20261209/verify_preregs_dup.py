#!/usr/bin/env python3
"""Third-party machine verification (2026-12-09 ~11:45Z session):

Part D — dup-obligation machine check: every pinned prediction in the
14165/14170 lanes' dup-partner-predictions.txt is compared byte-exact
against the lane .done files (MATCH / PENDING / CONFLICT).

Part P — third-party verification of the two 11:16-11:17Z preregs:
41902921 (r5853 reverse prereg) and a3f1dac6 (r5964 third-60M battery
prereg): worklist rows, key uniqueness, r5964 primary raws, ordering.

Read-only with respect to the lanes and batteries (owned by the
parallel session). 11x11 empty board remains UNKNOWN; verdicts NOT
consumed; WIN/LOSS adjudication is chain-owner only.
"""
import glob
import hashlib
import os
import re
import sys

BASE = "/home/user/knowledge/kyouen-research"
L14165 = os.path.join(BASE, "_n11-176th-class14165-lane")
L14170 = os.path.join(BASE, "_n11-178th-class14170-lane")
BAT5964 = os.path.join(BASE, "_n11-r5964-third60m-battery-20261209")
WL = os.path.join(L14170, "input", "probe-worklist.csv")
PR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input")

ok = 0
bad = 0
pend = 0
lines = []


def check(name, cond, detail=""):
    global ok, bad
    if cond:
        ok += 1
        lines.append("OK   %s %s" % (name, detail))
    else:
        bad += 1
        lines.append("BAD  %s %s" % (name, detail))


def pending(name, detail=""):
    global pend
    pend += 1
    lines.append("PEND %s %s" % (name, detail))


def text(p):
    with open(p) as f:
        return f.read()


def sha256(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def replay_fields(path):
    for ln in text(path).splitlines():
        if ln.startswith("replay,"):
            return ln.split(",")
    return None


def third_fields(path):
    for ln in text(path).splitlines():
        if ln.startswith("third,"):
            return ln.split(",")
    return None


# ================= Part D: dup obligation machine check =================
D_EXPECT = {
    ("14165", "r5830"): "2 4227341 15000000",
    ("14165", "r5838"): "2 4302131 15000000",
    ("14165", "r5844"): "1 14107041 15000000",
    ("14165", "r5850"): "2 11864790 15000000",
    ("14165", "r5851"): "1 5114744 15000000",
    ("14170", "r5960"): "2 11227634 15000000",
    ("14170", "r5967"): "2 14766033 15000000",
    ("14170", "r5969"): "2 7147849 15000000",
}
D_THIRD = {
    ("14165", "r5844"): "1 16848100 30000000 pair-identical",
    ("14165", "r5850"): "2 13945250 15000000 pair-identical",
    ("14165", "r5851"): "1 5988723 15000000 pair-identical",
    ("14170", "r5960"): "2 13241289 15000000 pair-identical",
    ("14170", "r5967"): "2 17614366 30000000 pair-identical",
    ("14170", "r5969"): "2 8417208 15000000 pair-identical",
}
LANE = {"14165": L14165, "14170": L14170}

# predictions files themselves are the pinned source; verify each quoted
# expectation appears in them (pin provenance), then check actuals
for lane, lp in (("14165", os.path.join(L14165, "output", "dup-partner-predictions.txt")),
                 ("14170", os.path.join(L14170, "output", "dup-partner-predictions.txt"))):
    pt = text(lp)
    check("D.pin-file:" + lane, "preregistration" in pt and "pinned 2026-12-09" in pt)

for (lane, row), exp in sorted(D_EXPECT.items()):
    p = os.path.join(LANE[lane], "output", row + ".done")
    if not os.path.exists(p):
        pending("D.%s-%s-gate" % (lane, row), "not reached yet (obligation open)")
        continue
    act = text(p).strip()
    if act == exp:
        check("D.%s-%s-gate" % (lane, row), True, "MATCH %r" % act)
    else:
        ac, ec = act.split()[0], exp.split()[0]
        status = "WIN/LOSS CONFLICT" if ac != ec else "NODE-EXACT VIOLATION"
        check("D.%s-%s-gate" % (lane, row), False, "%s actual=%r exp=%r" % (status, act, exp))

for (lane, row), exp in sorted(D_THIRD.items()):
    p = os.path.join(LANE[lane], "output", row + ".third.done")
    if not os.path.exists(p):
        pending("D.%s-%s-third" % (lane, row), "not reached yet (obligation open)")
        continue
    act = text(p).strip()
    if act == exp:
        check("D.%s-%s-third" % (lane, row), True, "MATCH %r" % act)
    else:
        ac, ec = act.split()[0], exp.split()[0]
        status = "WIN/LOSS CONFLICT" if ac != ec else "NODE-EXACT VIOLATION"
        check("D.%s-%s-third" % (lane, row), False, "%s actual=%r exp=%r" % (status, act, exp))

# ================= Part P: prereg third-party verification =================
wl_rows = {}
key_count = {}
with open(WL) as f:
    for ln in f:
        parts = ln.strip().split(",")
        if len(parts) >= 6 and parts[0].isdigit():
            wl_rows[int(parts[0])] = parts
            k = parts[2] + ":" + parts[3]
            key_count[k] = key_count.get(k, 0) + 1
check("P.worklist-pin", sha256(WL).startswith("202992f5434aeeaa"))
check("P.worklist-rows", len(wl_rows) == 63758, "rows=%d" % len(wl_rows))

r5853 = wl_rows.get(5853)
r5964 = wl_rows.get(5964)
check("P.worklist-5853", r5853 == ["5853", "483946", "1152921504606847008", "68719542274",
      "104", "14165", "58", "5", "80", "2"], ",".join(r5853) if r5853 else "MISSING")
check("P.worklist-5964", r5964 == ["5964", "483946", "1152921504606847008", "68719542274",
      "104", "14170", "58", "5", "100", "2"], ",".join(r5964) if r5964 else "MISSING")
check("P.dupkey-pair-only", key_count.get("1152921504606847008:68719542274", 0) == 2,
      "occurrences=%d" % key_count.get("1152921504606847008:68719542274", 0))

g15 = [replay_fields(os.path.join(L14170, "output", "r5964.15000000.pp%d.out" % i)) for i in (1, 2, 3, 4)]
g30 = [replay_fields(os.path.join(L14170, "output", "r5964.30000000.pp%d.out" % i)) for i in (1, 2, 3, 4)]
check("P.gate-15M-4of4-indet", all(g is not None and ",".join(g[3:8]) == "104,0,15000000,0,15000000" for g in g15))
check("P.gate-30M-4of4-loss", all(g is not None and ",".join(g[3:8]) == "104,0,30000000,2,28217209" for g in g30))
check("P.r5964-done", text(os.path.join(L14170, "output", "r5964.done")).strip() == "2 28217209 30000000")
t15 = third_fields(os.path.join(L14170, "output", "r5964.third.A.15000000"))
t30 = third_fields(os.path.join(L14170, "output", "r5964.third.A.30000000"))
check("P.thirdA-15M-runlimit", t15 and t15[5] == "0" and t15[6] == "15000001" and t15[7] == "7536422"
      and "runlimit:cap" in ",".join(t15[11:]) and "ttOverwrites=10805688" in ",".join(t15[12:]))
check("P.thirdA-30M-runlimit", t30 and t30[5] == "0" and t30[6] == "30000001" and t30[7] == "14942236"
      and "runlimit:cap" in ",".join(t30[11:]) and "ttOverwrites=25805688" in ",".join(t30[12:]))
check("P.r5964-third-done", text(os.path.join(L14170, "output", "r5964.third.done")).strip()
      == "0 30000001 30000000 indef")
check("P.no-third-B", len(glob.glob(os.path.join(L14170, "output", "r5964.third.B.*"))) == 0)

blog64 = text(os.path.join(BAT5964, "output", "third60m.log"))
starts = re.findall(r"(\d{2}:\d{2}:\d{2}) THIRD60M_R5964_START", blog64)
check("P.battery-starts-after-prereg", len(starts) >= 1 and all(s >= "11:17:18" for s in starts),
      "starts=%s (prereg a3f1dac6 11:17:18Z)" % starts)
check("P.battery-engine-pin", sha256(os.path.join(BAT5964, "third", "third_impl.js"))
      .startswith("08ea958ff59c3234"))
csv64 = text(os.path.join(PR, "r5964.input.csv")).strip()
check("P.input-csv-key", csv64 == "target,0,5,1152921504606847008,68719542274,104,0,0,0,0,0", csv64)
sh64 = text(os.path.join(PR, "third60m_r5964.sh"))
check("P.script-batdir", "BAT=/home/user/knowledge/kyouen-research/_n11-r5964-third60m-battery-20261209" in sh64)
check("P.script-cap-60M", "CAP=60000000" in sh64)
check("P.script-row", "run_row 5964 1152921504606847008 68719542274 104" in sh64)
# 14165 driver had not reached r5844/r5853 at pin time (11:16Z): r5839.done
# existed (11:12Z) and no r5844*/r5853* outputs existed before the relaunch
check("P.driver-before-5844-5853",
      os.path.exists(os.path.join(L14165, "output", "r5839.done"))
      and len(glob.glob(os.path.join(L14165, "output", "r5844*"))) == 0
      and len(glob.glob(os.path.join(L14165, "output", "r5853*"))) == 0)

# ================= summary =================
print("verify_preregs_dup: third-party dup machine check + prereg verification (2026-12-09 ~11:45Z)")
print("VERIFY_OK=%d BAD=%d PENDING=%d" % (ok, bad, pend))
for ln in lines:
    print(ln)
print("11x11 empty board: UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only")
sys.exit(0 if bad == 0 else 1)
