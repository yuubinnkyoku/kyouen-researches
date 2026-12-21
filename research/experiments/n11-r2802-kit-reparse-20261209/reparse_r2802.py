#!/usr/bin/env python3
"""Second-host from-scratch re-parse of the r2802 indef-100M battery
closure host kit (repo commit 2868abed, kit dir
research/experiments/n11-r2802-indef100m-battery-closed-20261209/).

Independent of the kit's bundled verify_r2802_closed.py (different
structure; adds S-series checks: two-impl agreement, decisiveness
arithmetic, binary pin recomputation, script parameter match, prereg
timing, 2-generation boundary integrity, kit MANIFEST cross-check).
Reads only primary on-disk raws plus API-fetched repo facts embedded
as labeled constants. Run twice; outputs must be byte-identical.
"""
import hashlib, sys

BAT = "/home/user/knowledge/kyouen-research/_n11-r2802-indef100m-battery-20261208"
LANE = "/home/user/knowledge/kyouen-research/_n11-219th-class15601-lane"
WL = LANE + "/input/probe-worklist.csv"

# API-fetched repo facts (github_app, this session):
PREREG_COMMIT = "ebe388c3"           # author date 2026-12-09T03:18:45Z
PREREG_DATE = "2026-12-09T03:18:45Z"
KIT_COMMIT = "2868abed"              # kit publish 2026-12-09T04:32:23Z
KIT_DATE = "2026-12-09T04:32:23Z"
KIT_PINS = {  # kit MANIFEST-sha256 (fetched from main at re-parse time)
    "README.md": "969ff4ca3103879112815be3f2be4169fbdbe94ab0f033df08fa7d7fc1e3c83d",
    "verify_r2802_closed.py": "017ad8dd07474a46696a4e186eadfba57493eaa62eb1dc682d505b3ae438ca78",
    "output/verify-output.txt": "37cd3dd3bce22fe43900b3326228fd3ce3f113ddf2e23784deb967a8422c7293",
    "output/verify-output-run2.txt": "37cd3dd3bce22fe43900b3326228fd3ce3f113ddf2e23784deb967a8422c7293",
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

# ---------- battery log: 2 generations ----------
log = lines(BAT + "/output/battery100m_r2802.log")
starts = [l for l in log if "BATTERY100M_R2802_START" in l]
check("S1-two-start-lines", len(starts) == 2
      and starts[0].startswith("2026-12-09 03:18:49") and "pid=1316" in starts[0]
      and starts[1].startswith("2026-12-09 04:18:14") and "pid=5302" in starts[1]
      and all("bin=36542394eb3f7ab0" in l and "third=08ea958ff59c3234" in l
              and "deadline=1796794860" in l for l in starts),
      "gen-1 03:18:49 pid1316 / gen-2 04:18:14 pid5302, same engine pins, deadline 05:41Z both")
def ev(l):
    """Strip optional 'YYYY-MM-DD ' prefix then 'HH:MM:SS ' prefix."""
    if l.startswith("2026-12-09 "):
        l = l[11:]
    return l[9:]

check("S2-log-sequence", [ev(l) for l in log] == [
      "BATTERY100M_R2802_START pid=1316 deadline=1796794860 bin=36542394eb3f7ab0 third=08ea958ff59c3234",
      "k18cal OK gate[88,0,15000000,2,2794769] third-pair-prefix-ok",
      "START r2802 gate 100M (key=1154047404513689603:64 legal=96)",
      "r2802 100M 4/4 node-exact [96,0,100000000,1,48747560]",
      "START r2802 third pair 100M",
      "BATTERY100M_R2802_START pid=5302 deadline=1796794860 bin=36542394eb3f7ab0 third=08ea958ff59c3234",
      "START r2802 third pair 100M",
      "r2802 third pair node-identical cap=100000000 result=1 nodes=58565986",
      "BATTERY100M_R2802_ALL_COMPLETE"],
      "9 events: gen-1 gate complete then mid-A death; gen-2 third-only resume, no partial state")
check("S3-gen2-skip-guard", not any("SKIP" in l for l in log),
      "gen-2 START lines show no gate re-run lines in log (gate skipped via r2802.done resume guard; k18cal not re-run - OK recorded once)")

# ---------- k18 calibration ----------
c1, c2 = replay_row(BAT + "/output/k18cal.pp1.out"), replay_row(BAT + "/output/k18cal.pp2.out")
check("S4-k18cal-gate-2pass",
      {k: v for k, v in c1.items() if k != "wall_s"} == {k: v for k, v in c2.items() if k != "wall_s"}
      and c1["legal"] == "88" and c1["budget"] == "15000000" and c1["result"] == "2"
      and c1["nodes"] == "2794769" and c1["key_lo"] == "1152921504606848033",
      "node-exact pair @2,794,769 (walls %s/%s)" % (c1["wall_s"], c2["wall_s"]))
kt = third_row(BAT + "/output/k18cal.third.txt")
check("S5-k18cal-third", kt["result"] == "2" and kt["nodes"] == "3206199"
      and kt["second"] == "1825665" and kt["status"] == "clean" and kt["tt"] == "ttOverwrites=66792",
      "k18 third pinned LOSS(2) @3,206,199 tt=66,792 (fleet k18 identity, 3rd battery confirmed)")

# ---------- gate 4 passes ----------
gp = [replay_row(BAT + "/output/r2802.100000000.pp%d.out" % i) for i in (1, 2, 3, 4)]
walls = [g["wall_s"] for g in gp]
check("S6-gate-4pass-node-exact", all(
      g["result"] == "1" and g["nodes"] == "48747560" and g["budget"] == "100000000"
      and g["legal"] == "96" and g["key_lo"] == "1154047404513689603" and g["key_hi"] == "64"
      for g in gp), "4/4 WIN(1) @48,747,560 @100M walls=%s" % "/".join(walls))
check("S7-gate-replay-done-markers", all(
      any(l.startswith("# replay_done") for l in lines(BAT + "/output/r2802.100000000.pp%d.out" % i))
      for i in (1, 2, 3, 4)), "all 4 passes complete (no torn pass)")
check("S8-gate-decisive", all(int(g["nodes"]) < int(g["budget"]) for g in gp),
      "48,747,560 < 100,000,000: decisive, not runlimit")
check("S9-gate-done-marker", open(BAT + "/output/r2802.done").read().strip() == "96,0,100000000,1,48747560",
      "r2802.done exact")

# ---------- third pair (gen-2, single continuous generation) ----------
ta, tb = third_row(BAT + "/output/r2802.third.A.100000000"), third_row(BAT + "/output/r2802.third.B.100000000")
check("S10-third-pair-node-identical",
      {k: v for k, v in ta.items() if k != "wall_s"} == {k: v for k, v in tb.items() if k != "wall_s"}
      and ta["result"] == "1" and ta["nodes"] == "58565986" and ta["second"] == "28953802"
      and ta["status"] == "clean" and ta["quads"] == "quads=95670"
      and ta["tt"] == "ttOverwrites=54371682" and ta["memo"] == "memoPower=22",
      "A/B identical except wall_s (%s vs %s)" % (ta["wall_s"], tb["wall_s"]))
check("S11-third-decisive", int(ta["nodes"]) < 100000000, "58,565,986 < 100M cap: decisive")
check("S12-third-done-marker", open(BAT + "/output/r2802.third.done").read().strip() == "1 58565986 100000000 pair-identical",
      "r2802.third.done exact")

# ---------- two-impl agreement ----------
check("S13-two-impl-agreement", gp[0]["result"] == ta["result"] == "1",
      "gate WIN(1) == third WIN(1): two-impl agreement, decisive both sides")

# ---------- pins (recomputed directly, bash available) ----------
check("S14-input-pins", sha(BAT + "/input/r2802.input.csv").startswith("d70442c390aeb748")
      and sha(BAT + "/input/k18.input.csv").startswith("40a6aa78aa4eb769"),
      "r2802.input d70442c3... k18.input 40a6aa78... (recomputed)")
check("S15-binary-pins-recomputed", sha(BAT + "/bin/host_bin").startswith("36542394eb3f7ab0")
      and sha(BAT + "/third/third_impl.js").startswith("08ea958ff59c3234"),
      "host_bin 36542394eb... third_impl 08ea958ff... recomputed from mount bytes")
check("S16-input-byte-identical-lane",
      sha(BAT + "/input/r2802.input.csv") == sha(LANE + "/input/r2802.input.csv"),
      "battery copy == 15601 lane copy")

# ---------- worklist ----------
wl = None
for line in open(WL):
    f = line.strip().split(",")
    if f[0] == "2802":
        wl = f
check("S17-worklist-row", wl is not None and wl[2:6] == ["1154047404513689603", "64", "96", "15601"],
      "key:hi:legal:class = 1154047404513689603:64:96:15601")
check("S18-worklist-fleet-pin", sha(WL).startswith("202992f5434aeeaa"), "worklist 202992f5... fleet pin")

# ---------- lane 30M escalation history ----------
ld = open(LANE + "/output/r2802.done").read().split()
ltd = open(LANE + "/output/r2802.third.done").read().split()
check("S19-lane-full-indet-history",
      ld == ["0", "30000000", "30000000", "indef"] and ltd == ["0", "30000001", "30000000", "indef"],
      "gate INDET @30M cap + third runlimit @30,000,001: full-INDET @30M, escalation justified")

# ---------- battery script parameters ----------
scr = open(BAT + "/scripts/battery100m_r2802.sh").read()
check("S20-script-params", "ROW=2802" in scr and "LO=1154047404513689603" in scr
      and "HI=64" in scr and "LEGAL=96" in scr and "CAP=100000000" in scr
      and "BAT=/home/user/knowledge/kyouen-research/_n11-r2802-indef100m-battery-20261208" in scr,
      "ROW/LO/HI/LEGAL/CAP/BAT all match worklist row and mount")

# ---------- prereg timing (API facts) ----------
check("S21-prereg-before-launch", PREREG_DATE.replace("T", " ").replace("Z", "") < "2026-12-09 03:18:49",
      "prereg %s (%s) < launch 03:18:49 (log) - 4s margin, BEFORE launch per convention" % (PREREG_COMMIT, PREREG_DATE))
check("S22-kit-publish-after-completion", "2026-12-09 04:30:31" < KIT_DATE.replace("T", " ").replace("Z", ""),
      "ALL_COMPLETE 04:30:31 < kit publish %s (%s)" % (KIT_COMMIT, KIT_DATE))

# ---------- kit cross-consistency ----------
check("S23-kit-manifest-self-consistent",
      KIT_PINS["output/verify-output.txt"] == KIT_PINS["output/verify-output-run2.txt"],
      "owner 2-run byte-identical (same sha in MANIFEST)")
check("S24-reparse-vs-kit-claims",
      gp[0]["nodes"] == "48747560" and ta["nodes"] == "58565986" and ta["second"] == "28953802"
      and ta["tt"] == "ttOverwrites=54371682" and walls == ["256", "247", "249", "248"]
      and ta["wall_s"] == "363.08" and tb["wall_s"] == "365.81",
      "all kit-README numeric claims re-derived identically from primary raws")

print("SUMMARY ok=%d bad=%d" % (ok, bad))
sys.exit(1 if bad else 0)
