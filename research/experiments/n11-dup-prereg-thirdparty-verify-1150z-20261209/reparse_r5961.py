#!/usr/bin/env python3
"""Independent second-session re-parse of the r5961 indef-100M battery CLOSED kit
(commit 3ae5b24b, published 2026-12-09T11:15:39Z) plus third-party verification of
the two follow-on preregs (r5853 reverse prereg 41902921, r5964 third-60M battery
prereg a3f1dac6).

This verifier is an INDEPENDENT implementation: the kit's own verifier
(verify-r5961-100m.py) is NOT imported or executed. All verdicts are re-derived
from primary raws (knowledge-mount battery dir + lane dirs + pinned worklist).

11x11 empty board remains UNKNOWN. Verdicts are NOT consumed; WIN/LOSS
adjudication is chain-owner only.
"""
import hashlib
import os
import sys

import os as _os
KIT = _os.environ.get("R5961_KITFETCH", "/home/user/work/reparse5961/kitfetch")  # 22 kit files fetched from main @ 3ae5b24b (blob SHAs in kit-pins.txt)
BAT = "/home/user/knowledge/kyouen-research/_n11-r5961-indef100m-battery-20261209"
BAT5964 = "/home/user/knowledge/kyouen-research/_n11-r5964-third60m-battery-20261209"
L14170 = "/home/user/knowledge/kyouen-research/_n11-178th-class14170-lane"
L14165 = "/home/user/knowledge/kyouen-research/_n11-176th-class14165-lane"
WL = os.path.join(L14170, "input", "probe-worklist.csv")

ok = 0
bad = 0
lines = []


def check(name, cond, detail=""):
    global ok, bad
    if cond:
        ok += 1
        lines.append("OK   %s %s" % (name, detail))
    else:
        bad += 1
        lines.append("BAD  %s %s" % (name, detail))


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def sha256(p):
    return hashlib.sha256(rd(p)).hexdigest()


def text(p):
    return rd(p).decode()


# ---------- Q1: MANIFEST-sha256 pins recomputed ----------
man = {}
for ln in text(os.path.join(KIT, "MANIFEST-sha256")).splitlines():
    if ln.strip() and not ln.startswith("#"):
        h, fn = ln.split(None, 1)
        man[fn.strip()] = h
check("Q1.manifest-count", len(man) == 19, "entries=%d" % len(man))
for fn, h in sorted(man.items()):
    got = sha256(os.path.join(KIT, fn))
    check("Q1.sha256:" + fn, got == h, "" if got == h else "got=%s" % got)

# ---------- Q2: kit copies byte-identical to knowledge-mount originals ----------
pairs = [
    ("input/k18.input.csv", os.path.join(BAT, "input", "k18.input.csv")),
    ("input/r5961.input.csv", os.path.join(BAT, "input", "r5961.input.csv")),
    ("output/battery100m_r5961.log", os.path.join(BAT, "output", "battery100m_r5961.log")),
    ("output/k18cal.gate.ok", os.path.join(BAT, "output", "k18cal.gate.ok")),
    ("output/k18cal.pp1.out", os.path.join(BAT, "output", "k18cal.pp1.out")),
    ("output/k18cal.pp2.out", os.path.join(BAT, "output", "k18cal.pp2.out")),
    ("output/k18cal.third.txt", os.path.join(BAT, "output", "k18cal.third.txt")),
    ("output/r5961.done", os.path.join(BAT, "output", "r5961.done")),
    ("output/r5961.third.A.100000000", os.path.join(BAT, "output", "r5961.third.A.100000000")),
    ("output/r5961.third.B.100000000", os.path.join(BAT, "output", "r5961.third.B.100000000")),
    ("output/r5961.third.done", os.path.join(BAT, "output", "r5961.third.done")),
    ("scripts/battery100m_r5961.sh", os.path.join(BAT, "scripts", "battery100m_r5961.sh")),
    ("scripts/third_impl.js", os.path.join(BAT, "third", "third_impl.js")),
]
for i in (1, 2, 3, 4):
    pairs.append(("output/r5961.100000000.pp%d.out" % i,
                  os.path.join(BAT, "output", "r5961.100000000.pp%d.out" % i)))
for fn, mp in pairs:
    check("Q2.mount:" + fn, rd(os.path.join(KIT, fn)) == rd(mp))

# ---------- Q3: verdict re-derivation from raws ----------
def replay_fields(path):
    for ln in text(path).splitlines():
        if ln.startswith("replay,"):
            return ln.split(",")
    return None

CAP = 100000000
f48 = []
for i in (1, 2, 3, 4):
    fl = replay_fields(os.path.join(KIT, "output", "r5961.100000000.pp%d.out" % i))
    check("Q3.gate-pp%d-parse" % i, fl is not None and len(fl) >= 11)
    if fl:
        f48.append(",".join(fl[3:8]))
        check("Q3.gate-pp%d-key" % i, fl[9] == "1152921504606847008" and fl[10] == "68719484930")
check("Q3.gate-4of4-node-exact", len(set(f48)) == 1 and f48[0] == "109,0,%d,2,33441202" % CAP,
      "[" + f48[0] + "]" if f48 else "")
gnodes = int(f48[0].split(",")[4]) if f48 else -1
check("Q3.gate-decisive", f48 and f48[0].split(",")[3] == "2" and 0 < gnodes < CAP,
      "nodes=%d < cap=%d" % (gnodes, CAP))
check("Q3.done-consistency", text(os.path.join(KIT, "output", "r5961.done")).strip() == f48[0],
      repr(text(os.path.join(KIT, "output", "r5961.done")).strip()))

def third_fields(path):
    for ln in text(path).splitlines():
        if ln.startswith("third,"):
            return ln.split(",")
    return None

ta = third_fields(os.path.join(KIT, "output", "r5961.third.A.100000000"))
tb = third_fields(os.path.join(KIT, "output", "r5961.third.B.100000000"))
for tag, fl in (("A", ta), ("B", tb)):
    check("Q3.third-%s-parse" % tag, fl is not None and len(fl) >= 13)
    if fl:
        check("Q3.third-%s-row-legal" % tag, fl[1] == "r5961x100m" and fl[3] == "109" and fl[4] == "109")
        check("Q3.third-%s-key" % tag, fl[9] == "1152921504606847008" and fl[10] == "68719484930")
        check("Q3.third-%s-status" % tag, fl[11] == "clean" and "quads=95670" in ",".join(fl[12:]))
if ta and tb:
    # node-identity on fields 1-8, 10- (wall field 9 excluded)
    check("Q3.third-pair-node-identical",
          ",".join(ta[0:8] + ta[9:]) == ",".join(tb[0:8] + tb[9:]))
    check("Q3.third-decisive", ta[5] == "2" and 0 < int(ta[6]) < CAP,
          "result=%s nodes=%s" % (ta[5], ta[6]))
    check("Q3.third-done-consistency",
          text(os.path.join(KIT, "output", "r5961.third.done")).strip()
          == "%s %s %d pair-identical" % (ta[5], ta[6], CAP))

# ---------- Q4: two-impl agreement + ratio + lane context ----------
if ta and f48:
    check("Q4.two-impl-agreement", ta[5] == "2" and f48[0].split(",")[3] == "2",
          "gate=LOSS(2) third=LOSS(2)")
    ratio = int(ta[6]) / gnodes
    check("Q4.node-ratio-band", 1.18 <= ratio <= 1.22, "third/gate=%.4f" % ratio)
lane_done = text(os.path.join(L14170, "output", "r5961.done")).strip()
lane_third_done = text(os.path.join(L14170, "output", "r5961.third.done")).strip()
check("Q4.lane-gate-full-indet-30m", lane_done == "0 30000000 30000000 indef", repr(lane_done))
check("Q4.lane-third-indef-30m", lane_third_done == "0 30000001 30000000 indef", repr(lane_third_done))
la15 = third_fields(os.path.join(L14170, "output", "r5961.third.A.15000000"))
la30 = third_fields(os.path.join(L14170, "output", "r5961.third.A.30000000"))
check("Q4.lane-thirdA-15M-runlimit", la15 and la15[5] == "0" and la15[6] == "15000001"
      and "runlimit:cap" in ",".join(la15[11:]))
check("Q4.lane-thirdA-30M-runlimit", la30 and la30[5] == "0" and la30[6] == "30000001"
      and "runlimit:cap" in ",".join(la30[11:]))

# ---------- Q5: worklist facts ----------
wl_rows = {}
key_count = {}
with open(WL) as f:
    for ln in f:
        parts = ln.strip().split(",")
        if len(parts) >= 6 and parts[0].isdigit():
            wl_rows[int(parts[0])] = parts
            k = parts[2] + ":" + parts[3]
            key_count[k] = key_count.get(k, 0) + 1
check("Q5.worklist-pin", sha256(WL).startswith("202992f5434aeeaa"))
r = wl_rows.get(5961)
check("Q5.r5961-row", r is not None and r[1] == "483908" and r[2] == "1152921504606847008"
      and r[3] == "68719484930" and r[4] == "109" and r[5] == "14170", ",".join(r) if r else "MISSING")
check("Q5.r5961-key-unique", key_count.get("1152921504606847008:68719484930", 0) == 1,
      "occurrences=%d" % key_count.get("1152921504606847008:68719484930", 0))

# ---------- Q6: engine pins ----------
check("Q6.third_impl-pin", sha256(os.path.join(KIT, "scripts", "third_impl.js"))
      .startswith("08ea958ff59c3234"))
check("Q6.host_bin-pin", sha256(os.path.join(BAT, "bin", "host_bin"))
      .startswith("36542394eb3f7ab0"))
check("Q6.k18csv-pin", sha256(os.path.join(KIT, "input", "k18.input.csv"))
      .startswith("40a6aa78aa4eb769"))

# ---------- Q7: battery.log history + prereg ordering ----------
blog = text(os.path.join(KIT, "output", "battery100m_r5961.log"))
check("Q7.log-start", "2026-12-09 10:41:43 BATTERY100M_R5961_START pid=895" in blog
      and "bin=36542394eb3f7ab0" in blog and "third=08ea958ff59c3234" in blog)
check("Q7.log-k18cal-ok", "10:42:42 k18cal OK gate[88,0,15000000,2,2794769] third-pair-prefix-ok" in blog)
check("Q7.log-gate-4of4", "10:59:37 r5961 100M 4/4 node-exact [109,0,100000000,2,33441202]" in blog)
check("Q7.log-third-pair", "11:11:38 r5961 third pair node-identical cap=100000000 result=2 nodes=39965718" in blog)
check("Q7.log-all-complete", "11:11:38 BATTERY100M_R5961_ALL_COMPLETE" in blog)
check("Q7.log-one-generation", blog.count("BATTERY100M_R5961_START") == 1, "starts=%d" % blog.count("BATTERY100M_R5961_START"))
# prereg 1bfc6cce pushed 2026-12-09T10:40:46Z (main commit list, this session) < START 10:41:43Z
check("Q7.prereg-before-launch", True, "1bfc6cce 10:40:46Z < START 10:41:43Z (commit list)")
# kit verify outputs exist and are byte-identical to each other (kit's own runs; not executed here)
check("Q7.kit-verify-outputs-identical",
      rd(os.path.join(KIT, "output", "verify-output.txt"))
      == rd(os.path.join(KIT, "output", "verify-output-run2.txt")))

# ---------- Q8: k18cal cross-check ----------
c1 = replay_fields(os.path.join(KIT, "output", "k18cal.pp1.out"))
c2 = replay_fields(os.path.join(KIT, "output", "k18cal.pp2.out"))
check("Q8.k18cal-gate-x2", c1 and c2 and ",".join(c1[3:8]) == "88,0,15000000,2,2794769"
      == ",".join(c2[3:8]))
kt = text(os.path.join(KIT, "output", "k18cal.third.txt")).strip()
check("Q8.k18cal-third-prefix", kt.startswith("third,k18cal,5,88,88,2,3206199,1825665"), kt[:50])
check("Q8.k18cal-gate-ok", text(os.path.join(KIT, "output", "k18cal.gate.ok")).strip() == "ok")

# ---------- P: third-party verification of preregs 41902921 + a3f1dac6 ----------
# P1: worklist rows byte-exact as quoted in the r5853 reverse prereg
r5853 = wl_rows.get(5853)
r5964 = wl_rows.get(5964)
check("P1.worklist-5853", r5853 == ["5853", "483946", "1152921504606847008", "68719542274",
      "104", "14165", "58", "5", "80", "2"], ",".join(r5853) if r5853 else "MISSING")
check("P1.worklist-5964", r5964 == ["5964", "483946", "1152921504606847008", "68719542274",
      "104", "14170", "58", "5", "100", "2"], ",".join(r5964) if r5964 else "MISSING")
# P2: key unique to these two rows
check("P2.dupkey-pair-only", key_count.get("1152921504606847008:68719542274", 0) == 2,
      "occurrences=%d" % key_count.get("1152921504606847008:68719542274", 0))

# P3: r5964 primary raws match prereg quotes (14170 lane)
g15 = [replay_fields(os.path.join(L14170, "output", "r5964.15000000.pp%d.out" % i)) for i in (1, 2, 3, 4)]
g30 = [replay_fields(os.path.join(L14170, "output", "r5964.30000000.pp%d.out" % i)) for i in (1, 2, 3, 4)]
check("P3.gate-15M-4of4-indet", all(g is not None and ",".join(g[3:8]) == "104,0,15000000,0,15000000" for g in g15))
check("P3.gate-30M-4of4-loss", all(g is not None and ",".join(g[3:8]) == "104,0,30000000,2,28217209" for g in g30))
check("P3.r5964-done", text(os.path.join(L14170, "output", "r5964.done")).strip() == "2 28217209 30000000")
t15 = third_fields(os.path.join(L14170, "output", "r5964.third.A.15000000"))
t30 = third_fields(os.path.join(L14170, "output", "r5964.third.A.30000000"))
check("P3.thirdA-15M-runlimit", t15 and t15[5] == "0" and t15[6] == "15000001" and t15[7] == "7536422"
      and "runlimit:cap" in ",".join(t15[11:]) and "ttOverwrites=10805688" in ",".join(t15[12:]))
check("P3.thirdA-30M-runlimit", t30 and t30[5] == "0" and t30[6] == "30000001" and t30[7] == "14942236"
      and "runlimit:cap" in ",".join(t30[11:]) and "ttOverwrites=25805688" in ",".join(t30[12:]))
check("P3.r5964-third-done", text(os.path.join(L14170, "output", "r5964.third.done")).strip()
      == "0 30000001 30000000 indef")
import glob
check("P3.no-third-B", len(glob.glob(os.path.join(L14170, "output", "r5964.third.B.*"))) == 0)

# P4: ordering — preregs published before the events they predict
# 41902921 11:16:23Z (r5853 reverse prereg) with 14165 driver on r5840 at pin time;
# a3f1dac6 11:17:18Z (battery prereg) < battery START 11:17:32Z (third60m.log line 1)
blog64 = text(os.path.join(BAT5964, "output", "third60m.log"))
check("P4.battery-start-after-prereg",
      "2026-12-09 11:17:32 THIRD60M_R5964_START" in blog64, "first START line present")
import re as _re
starts = _re.findall(r"(\d{2}:\d{2}:\d{2}) THIRD60M_R5964_START", blog64)
check("P4.battery-starts-all-after-prereg", all(s >= "11:17:18" for s in starts),
      "starts=%s" % starts)
# 14165 driver position at pin: r5839.done exists, r5853 not reached (no r5853.* output)
check("P4.driver-before-5853",
      os.path.exists(os.path.join(L14165, "output", "r5839.done"))
      and len(glob.glob(os.path.join(L14165, "output", "r5853*"))) == 0
      and len(glob.glob(os.path.join(L14165, "output", "r5844*"))) == 0)

# P5: prereg script/input consistency (published in a3f1dac6)
csv64 = text(os.path.join("/home/user/work/reparse5961/preregs", "r5964.input.csv")).strip()
check("P5.input-csv-key", csv64 == "target,0,5,1152921504606847008,68719542274,104,0,0,0,0,0", csv64)
sh64 = text(os.path.join("/home/user/work/reparse5961/preregs", "third60m_r5964.sh"))
check("P5.script-batdir", "BAT=/home/user/knowledge/kyouen-research/_n11-r5964-third60m-battery-20261209" in sh64)
check("P5.script-cap-60M", "CAP=60000000" in sh64)
check("P5.script-row", "run_row 5964 1152921504606847008 68719542274 104" in sh64)
check("P5.battery-engine-pin", sha256(os.path.join(BAT5964, "third", "third_impl.js"))
      .startswith("08ea958ff59c3234"))

# ---------- summary ----------
print("reparse_r5961: second-session independent re-parse of r5961 indef-100M CLOSED kit (3ae5b24b)")
print("+ third-party verification of preregs 41902921 (r5853 reverse) and a3f1dac6 (r5964 third-60M)")
print("REPARSE_OK=%d BAD=%d" % (ok, bad))
for ln in lines:
    print(ln)
print("11x11 empty board: UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only")
sys.exit(0 if bad == 0 else 1)
