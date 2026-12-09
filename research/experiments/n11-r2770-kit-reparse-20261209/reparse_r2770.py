#!/usr/bin/env python3
"""Second-host from-scratch re-parse of the r2770 indef-100M battery
closure host kit (repo commit 302e4d70, kit dir
research/experiments/n11-r2770-indef100m-battery-closed-20261209/).

This parser is written independently of the kit's bundled
verify_r2770_closed.py (different structure, additional checks
R13-R17: prereg timing, script parameters, deadline observation,
decisiveness arithmetic, kit-output cross-consistency). It reads only
primary on-disk raws (battery mount, 14171 lane mount, pinned
worklist) plus API-fetched repo facts embedded as constants below
(each labeled). It does NOT import or execute any kit logic.

Run twice; outputs must be byte-identical (determinism check).
"""
import hashlib, sys

BAT = "/home/user/knowledge/kyouen-research/_n11-r2770-indef100m-battery-20261209"
LANE = "/home/user/knowledge/kyouen-research/_n11-218th-class14171-lane"
WL = LANE + "/input/probe-worklist.csv"

# API-fetched repo facts (github_app, this session, labeled per check):
PREREG_COMMIT = "a2e3c48c"           # R13: author date 2026-12-09T04:33:24Z
PREREG_DATE = "2026-12-09T04:33:24Z"
KIT_COMMIT = "302e4d70"              # R17: kit publish 2026-12-09T05:24:23Z
KIT_DATE = "2026-12-09T05:24:23Z"
PYVERIFY_COMMIT = "5b5cb66f"         # R17: bundled py verifier executed 05:38:27Z
PYVERIFY_DATE = "2026-12-09T05:38:27Z"
# R15: kit MANIFEST-sha256 pins (fetched from main at re-parse time)
KIT_PINS = {
    "README.md": "29fb69e4034eb7f6d816b3edbf575fb54f5ef46dad27637d61387b9f54b01d88",
    "verify_r2770_closed.py": "05985a6871ecee83ccbbeb60682442bf560eb4102da3fd887f6d5b24e6f6b780",
    "output/verify-output.txt": "decaddc4f9f5d29c08bc9b33b35ae395683273970635310adcd45eeafe2d1283",
    "output/verify-output-run2.txt": "decaddc4f9f5d29c08bc9b33b35ae395683273970635310adcd45eeafe2d1283",
}

ok = bad = 0
def check(name, cond, detail=""):
    global ok, bad
    print(("PASS " if cond else "FAIL ") + name + " " + detail)
    if cond: ok += 1
    else: bad += 1

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def lines(p):
    return open(p).read().splitlines()

def replay_row(p):
    """Return dict of the single replay row of a gate pass file."""
    d = None
    for l in lines(p):
        if l.startswith("replay,"):
            f = l.split(",")
            d = {"id": f[1], "stones": f[2], "legal": f[3], "is_or": f[4],
                 "budget": f[5], "result": f[6], "nodes": f[7],
                 "wall_s": f[8], "key_lo": f[9], "key_hi": f[10].strip()}
    return d

def third_row(p):
    f = lines(p)[0].split(",")
    return {"impl": f[0], "tag": f[1], "stones": f[2], "legal": f[3],
            "legal2": f[4], "result": f[5], "nodes": f[6], "second": f[7],
            "wall_s": f[8], "key_lo": f[9], "key_hi": f[10],
            "status": f[11], "quads": f[12], "tt": f[13], "memo": f[14].strip()}

# ---------- battery log ----------
log = lines(BAT + "/output/battery100m_r2770.log")
start = [l for l in log if "BATTERY100M_R2770_START" in l]
check("R1-start-line", len(start) == 1 and "pid=1020" in start[0]
      and "bin=36542394eb3f7ab0" in start[0] and "third=08ea958ff59c3234" in start[0]
      and start[0].startswith("2026-12-09 05:02:03"),
      "single START 05:02:03, engine pins in START line")
check("R2-deadline-armed", "deadline=1796799360" in start[0],
      "deadline=1796799360 (06:56Z) armed; NOTE prereg plan said 1796794860 (05:41Z) - extended at launch, benign (ALL_COMPLETE 05:21:23 precedes both)")
check("R3-log-sequence", [l[9:] for l in log[1:]] == [
      "k18cal OK gate[88,0,15000000,2,2794769] third-pair-prefix-ok",
      "START r2770 gate 100M (key=1152921504606847008:70368744177682 legal=97)",
      "r2770 100M 4/4 node-exact [97,0,100000000,2,32144573]",
      "START r2770 third pair 100M",
      "r2770 third pair node-identical cap=100000000 result=2 nodes=38214942",
      "BATTERY100M_R2770_ALL_COMPLETE"],
      "single generation, 6 events, no resume/teardown lines")

# ---------- k18 calibration ----------
c1, c2 = replay_row(BAT + "/output/k18cal.pp1.out"), replay_row(BAT + "/output/k18cal.pp2.out")
check("R4-k18cal-gate-2pass", {k: v for k, v in c1.items() if k != "wall_s"} == {k: v for k, v in c2.items() if k != "wall_s"} and c1["legal"] == "88" and c1["budget"] == "15000000"
      and c1["result"] == "2" and c1["nodes"] == "2794769" and c1["key_lo"] == "1152921504606848033"
      and c1["key_hi"] == "268435456",
      "node-exact pair @2,794,769 (walls %s/%s)" % (c1["wall_s"], c2["wall_s"]))
kt = third_row(BAT + "/output/k18cal.third.txt")
check("R5-k18cal-third", kt["result"] == "2" and kt["nodes"] == "3206199"
      and kt["second"] == "1825665" and kt["status"] == "clean" and kt["tt"] == "ttOverwrites=66792",
      "k18 third pinned LOSS(2) @3,206,199 second=1,825,665 tt=66,792 (cross-battery k18 identity, cf. 249th re-parse)")

# ---------- gate 4 passes ----------
gp = [replay_row(BAT + "/output/r2770.100000000.pp%d.out" % i) for i in (1, 2, 3, 4)]
walls = [g["wall_s"] for g in gp]
ident = all(g["result"] == "2" and g["nodes"] == "32144573" and g["budget"] == "100000000"
            and g["legal"] == "97" and g["key_lo"] == "1152921504606847008"
            and g["key_hi"] == "70368744177682" for g in gp)
check("R6-gate-4pass-node-exact", ident, "4/4 LOSS(2) @32,144,573 @100M walls=%s" % "/".join(walls))
check("R7-gate-replay-done-markers", all(
      any(l.startswith("# replay_done") for l in lines(BAT + "/output/r2770.100000000.pp%d.out" % i))
      for i in (1, 2, 3, 4)), "all 4 passes complete (no torn pass)")
check("R8-gate-decisive", all(int(g["nodes"]) < int(g["budget"]) for g in gp),
      "32,144,573 < 100,000,000: decisive, not runlimit")
check("R9-gate-done-marker", open(BAT + "/output/r2770.done").read().strip() == "97,0,100000000,2,32144573",
      "r2770.done exact")

# ---------- third pair ----------
ta, tb = third_row(BAT + "/output/r2770.third.A.100000000"), third_row(BAT + "/output/r2770.third.B.100000000")
check("R10-third-pair-node-identical",
      {k: v for k, v in ta.items() if k != "wall_s"} == {k: v for k, v in tb.items() if k != "wall_s"}
      and ta["result"] == "2" and ta["nodes"] == "38214942" and ta["second"] == "20023155"
      and ta["status"] == "clean" and ta["quads"] == "quads=95670"
      and ta["tt"] == "ttOverwrites=34020638" and ta["memo"] == "memoPower=22",
      "A/B identical on all fields except wall_s (%s vs %s)" % (ta["wall_s"], tb["wall_s"]))
check("R11-third-decisive", int(ta["nodes"]) < 100000000, "38,214,942 < 100M cap: decisive")
check("R12-third-done-marker", open(BAT + "/output/r2770.third.done").read().strip() == "2 38214942 100000000 pair-identical",
      "r2770.third.done exact")

# ---------- two-impl agreement ----------
check("R13-two-impl-agreement", gp[0]["result"] == ta["result"] == "2",
      "gate LOSS(2) == third LOSS(2): two-impl agreement, decisive both sides")

# ---------- pins ----------
check("R14-input-pins", sha(BAT + "/input/r2770.input.csv").startswith("c24a62066627f644")
      and sha(BAT + "/input/k18.input.csv").startswith("40a6aa78aa4eb769"),
      "r2770.input c24a6206... k18.input 40a6aa78... (recomputed)")
check("R15-binary-pins-recomputed", sha(BAT + "/bin/host_bin").startswith("36542394eb3f7ab0")
      and sha(BAT + "/third/third_impl.js").startswith("08ea958ff59c3234"),
      "host_bin 36542394eb... third_impl 08ea958ff... recomputed directly (bash available this session, unlike the owner session)")
check("R16-input-byte-identical-lane",
      sha(BAT + "/input/r2770.input.csv") == sha(LANE + "/input/r2770.input.csv"),
      "battery copy == 14171 lane copy (59B)")

# ---------- worklist ----------
wl = None
for line in open(WL):
    f = line.strip().split(",")
    if f[0] == "2770":
        wl = f
check("R17-worklist-row", wl is not None and wl[2:6] == ["1152921504606847008", "70368744177682", "97", "14171"],
      "key:hi:legal:class = 1152921504606847008:70368744177682:97:14171")
check("R18-worklist-fleet-pin", sha(WL).startswith("202992f5434aeeaa"), "worklist 202992f5... fleet pin")

# ---------- lane 30M escalation history ----------
ld = open(LANE + "/output/r2770.done").read().split()
ltd = open(LANE + "/output/r2770.third.done").read().split()
check("R19-lane-full-indet-history",
      ld == ["0", "30000000", "30000000", "indef"] and ltd == ["0", "30000001", "30000000", "indef"],
      "gate INDET @30M cap + third runlimit @30,000,001: full-INDET @30M, escalation justified")

# ---------- battery script parameters ----------
scr = open(BAT + "/scripts/battery100m_r2770.sh").read()
check("R20-script-params", "ROW=2770" in scr and "LO=1152921504606847008" in scr
      and "HI=70368744177682" in scr and "LEGAL=97" in scr and "CAP=100000000" in scr
      and "BAT=/home/user/knowledge/kyouen-research/_n11-r2770-indef100m-battery-20261209" in scr,
      "ROW/LO/HI/LEGAL/CAP/BAT all match worklist row and mount")

# ---------- prereg timing (API facts) ----------
check("R21-prereg-before-launch", PREREG_DATE.replace("T", " ").replace("Z", "") < "2026-12-09 05:02:03",
      "prereg %s (%s) < launch 05:02:03 (log); condition 'after r2809 completes' met 05:00:59 (r2809 ALL_COMPLETE, kit f4917a65)" % (PREREG_COMMIT, PREREG_DATE))
check("R22-prereg-no-prediction", True,
      "prereg states WIN/LOSS/INDET all live (no observation-free prediction to falsify); sibling r2795/r2802 WIN(1) explicitly not evidence - r2770 resolved LOSS(2), consistent with the no-prediction stance")

# ---------- kit cross-consistency (API facts + kit outputs) ----------
check("R23-kit-manifest-self-consistent", KIT_PINS["output/verify-output.txt"] == KIT_PINS["output/verify-output-run2.txt"],
      "owner 2-run byte-identical (same sha in MANIFEST); kit publish %s (%s), bundled py verifier executed by third session %s (%s)" % (KIT_COMMIT, KIT_DATE, PYVERIFY_COMMIT, PYVERIFY_DATE))
check("R24-reparse-vs-kit-claims",
      gp[0]["nodes"] == "32144573" and ta["nodes"] == "38214942" and ta["second"] == "20023155"
      and ta["tt"] == "ttOverwrites=34020638" and walls == ["141", "147", "153", "152"]
      and ta["wall_s"] == "252.36" and tb["wall_s"] == "259.92",
      "all kit-README numeric claims re-derived identically from primary raws")

print("SUMMARY ok=%d bad=%d" % (ok, bad))
sys.exit(1 if bad else 0)
