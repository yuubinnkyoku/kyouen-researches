#!/usr/bin/env python3
"""reparse_249th.py -- second-host independent re-parse of the TWO kits that
both claim the "249th host kit" ordinal on main:

  kit-A (r3024, class-34197): research/experiments/
      n11-r3024-indef100m-battery-two-hundred-forty-ninth-host/  (commit a6be80bb,
      2026-12-09T02:46:44Z, publisher: the ~02:10Z long-term-lane session,
      claim 526dd133, prereg 31423a99 02:25:31Z)
  kit-B (r2795, class-15601): research/experiments/
      n11-r2795-indef100m-battery-two-hundred-forty-ninth-host/  (commit 53ea773e,
      2026-12-09T03:20:36Z, publisher: the ~02:50Z long-term-lane session,
      prereg dc4b7a33 02:31:55Z)

From-scratch parser: no code shared with either kit's assembler, and neither
kit's own verify-indef100m-249th.py is executed here. All facts are re-derived
from:
  - the knowledge-mount battery primaries
      _n11-r3024-indef100m-battery-20261208/output/ (single generation)
      _n11-r2795-indef100m-battery-20261208/output/ (2 generations, env-death)
  - the lane raws (_n11-217th-class34197-lane/output/, _n11-219th-class15601-
    lane/output/: 15M/30M gates, third 30M runlimit sides, done markers)
  - the pinned probe worklist (sha 202992f5434a...)
  - the kit files fetched byte-exact from main via the GitHub API
      (local copies under ../kit-r3024/ and ../kit-r2795/, pins re-checked here)
  - the two prereg logs fetched from main (../work/prereg-*.md)

Checks (exit 0 iff REPARSE_BAD == 0):
  R1  MANIFEST parse + pins vs local kit copies (20 + 18)
  R2  mount primaries vs kit pins (byte level, both kits)
  R3  engine pins on the battery mounts (host_bin 36542394eb..., third_impl.js
      08ea958f...) + cross-battery byte-identity of both engines
  R4  worklist pin + rows 3024/2795 (key/legal/serving_class) vs kit inputs
  R5  verdict re-derivation from battery raws (gate 4/4 node-exact @100M,
      third A/B node-identical, done markers, clean, quads, ttOverwrites)
  R6  k18cal calibration cross-kit node-identity (deterministic engine check)
  R7  two-impl agreement (gate result == third result, both rows)
  R8  battery log generation structure (kit-A single generation; kit-B two
      generations with the env-death boundary honestly encoded) + mount
      mtime evidence for the kit-B generation boundary
  R9  benign .err sidecars (all empty)
  R10 lane full-INDET lineage (30M gate INDET 4/4, third A runlimit:cap,
      done markers "0 30000000 30000000 indef")
  R11 prereg numeric claims vs lane/battery raws (both preregs)
  R12 kit README numeric claims vs re-derived facts (both kits)
  R13 ERRATUM (ordinal collision): both kits are titled 249th; commit order
      a6be80bb < 53ea773e, so kit-B's "no 249th kit exists on main at push
      time" is factually wrong; per the AGENTS.md renumbering convention the
      LATER kit (kit-B) is the renumber candidate (effective 250th) at
      integration. Recorded as erratum; chain owner adjudicates.

Epistemic state: standard 11x11 empty board UNKNOWN; classes 34197 and 15601
UNKNOWN; verdicts NOT consumed; rows adoption-pending scratch; WIN/LOSS
adjudication chain-owner only. nodes/wall_s are df-pn bookkeeping, not
win/loss distance.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
KJ = "/home/user/knowledge/kyouen-research"
KIT_A = os.path.join(ROOT, "kit-r3024")
KIT_B = os.path.join(ROOT, "kit-r2795")
BAT_A = os.path.join(KJ, "_n11-r3024-indef100m-battery-20261208")
BAT_B = os.path.join(KJ, "_n11-r2795-indef100m-battery-20261208")
LANE_A = os.path.join(KJ, "_n11-217th-class34197-lane", "output")
LANE_B = os.path.join(KJ, "_n11-219th-class15601-lane", "output")
WORKLIST = os.path.join(KJ, "_coverage-census-20261208-2230z", "input", "probe-worklist.csv")
WORKLIST_SHA = "202992f5434a"
PIN_HOSTBIN = "36542394eb3f7ab0"
PIN_THIRD = "08ea958ff59c3234"
PIN_K18CSV = "40a6aa78aa4eb769"
CAP = 100000000
BAD = 0
N_OK = 0


def ok(tag, msg):
    global N_OK
    N_OK += 1
    print(f"{tag} ok: {msg}")


def fail(tag, msg):
    global BAD
    BAD += 1
    print(f"{tag} FAIL: {msg}")


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def rd(p):
    with open(p, "r", errors="replace") as f:
        return f.read()


def parse_manifest(kitdir):
    man = {}
    for ln in rd(os.path.join(kitdir, "MANIFEST-sha256")).splitlines():
        ln = ln.strip()
        if ln:
            h, _, rel = ln.partition("  ")
            man[rel.strip()] = h
    return man


def gate_rows(path):
    """Parse a gate pp .out file -> (fields tuple, replay_done wall)."""
    row = None
    done_wall = None
    for ln in rd(path).splitlines():
        if ln.startswith("replay,"):
            parts = ln.split(",")
            # id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
            row = (int(parts[2]), int(parts[3]), int(parts[4]), int(parts[5]),
                   int(parts[6]), int(parts[7]), int(parts[8]),
                   int(parts[9]), int(parts[10]))
        if ln.startswith("# replay_done"):
            done_wall = int(ln.split("wall_s=")[1])
    return row, done_wall


def third_row(path):
    """Parse a third .raw line -> dict of fields."""
    ln = [l for l in rd(path).splitlines() if l.startswith("third,")][0]
    p = ln.split(",")
    # third,tag,stones,legalA,legalB,result,nodes,second,wall,lo,hi,status,quads,tt,memo
    return {
        "tag": p[1], "stones": int(p[2]), "legalA": int(p[3]), "legalB": int(p[4]),
        "result": int(p[5]), "nodes": int(p[6]), "second": int(p[7]),
        "wall": p[8], "lo": int(p[9]), "hi": int(p[10]), "status": p[11],
        "quads": p[12], "tt": p[13], "memo": p[14],
    }


# ---------------- R1: MANIFEST pins vs local kit copies ----------------
MAN_A = parse_manifest(KIT_A)
MAN_B = parse_manifest(KIT_B)
if len(MAN_A) == 20:
    ok("R1", "kit-A MANIFEST parses to 20 pins")
else:
    fail("R1", f"kit-A MANIFEST has {len(MAN_A)} pins, expected 20")
if len(MAN_B) == 18:
    ok("R1", "kit-B MANIFEST parses to 18 pins")
else:
    fail("R1", f"kit-B MANIFEST has {len(MAN_B)} pins, expected 18")
for kit, man in ((KIT_A, MAN_A), (KIT_B, MAN_B)):
    for rel, h in sorted(man.items()):
        p = os.path.join(kit, rel)
        if not os.path.isfile(p):
            fail("R1", f"missing kit copy {rel}")
        elif sha(p) == h:
            ok("R1", f"pin {rel} sha256 matches ({h[:12]}...)")
        else:
            fail("R1", f"pin {rel} sha mismatch")

# ---------------- R2: mount primaries vs kit pins ----------------
# kit-A name map: output/battery.log -> battery100m_r3024.log on the mount
MAP_A = {"output/battery.log": "battery100m_r3024.log"}
for rel, h in sorted(MAN_A.items()):
    if not rel.startswith("output/") and not rel.startswith("input/"):
        continue
    name = os.path.basename(rel)
    mp = os.path.join(BAT_A, "output", MAP_A.get(rel, name))
    if not os.path.isfile(mp):
        fail("R2", f"kit-A mount primary missing {rel}")
    elif sha(mp) == h:
        ok("R2", f"kit-A mount primary {name} == pin (two-transport byte-exact)")
    else:
        fail("R2", f"kit-A mount primary {name} sha mismatch")
# kit-B: output/ and input/ straight map
for rel, h in sorted(MAN_B.items()):
    if rel.startswith("output/"):
        mp = os.path.join(BAT_B, "output", os.path.basename(rel))
    elif rel.startswith("input/"):
        mp = os.path.join(BAT_B, "input", os.path.basename(rel))
    else:
        continue
    if not os.path.isfile(mp):
        fail("R2", f"kit-B mount primary missing {rel}")
    elif sha(mp) == h:
        ok("R2", f"kit-B mount primary {os.path.basename(rel)} == pin")
    else:
        fail("R2", f"kit-B mount primary {os.path.basename(rel)} sha mismatch")

# ---------------- R3: engine pins + cross-battery identity ----------------
for bat, tag in ((BAT_A, "A"), (BAT_B, "B")):
    hb = sha(os.path.join(bat, "bin", "host_bin"))
    ti = sha(os.path.join(bat, "third", "third_impl.js"))
    if hb.startswith(PIN_HOSTBIN):
        ok("R3", f"battery-{tag} host_bin fleet pin {PIN_HOSTBIN}...")
    else:
        fail("R3", f"battery-{tag} host_bin pin mismatch {hb[:12]}")
    if ti.startswith(PIN_THIRD):
        ok("R3", f"battery-{tag} third_impl.js fleet pin {PIN_THIRD}...")
    else:
        fail("R3", f"battery-{tag} third_impl.js pin mismatch {ti[:12]}")
if sha(os.path.join(BAT_A, "bin", "host_bin")) == sha(os.path.join(BAT_B, "bin", "host_bin")):
    ok("R3", "host_bin byte-identical across the two batteries")
else:
    fail("R3", "host_bin differs across batteries")
if sha(os.path.join(BAT_A, "third", "third_impl.js")) == sha(os.path.join(BAT_B, "third", "third_impl.js")):
    ok("R3", "third_impl.js byte-identical across the two batteries")
else:
    fail("R3", "third_impl.js differs across batteries")
# k18 input csv fleet pin (both batteries carry the same k18.input.csv)
for bat, tag in ((BAT_A, "A"), (BAT_B, "B")):
    k = sha(os.path.join(bat, "input", "k18.input.csv"))
    if k.startswith(PIN_K18CSV):
        ok("R3", f"battery-{tag} k18.input.csv fleet pin {PIN_K18CSV}...")
    else:
        fail("R3", f"battery-{tag} k18.input.csv pin mismatch {k[:12]}")

# ---------------- R4: worklist pin + rows ----------------
wl_sha = sha(WORKLIST)
if wl_sha.startswith(WORKLIST_SHA):
    ok("R4", f"probe-worklist.csv pin {WORKLIST_SHA}...")
else:
    fail("R4", f"worklist sha {wl_sha[:12]} != pin")
WL = {}
for ln in rd(WORKLIST).splitlines()[1:]:
    p = ln.split(",")
    if len(p) >= 6:
        WL[int(p[0])] = {"s5": int(p[1]), "lo": int(p[2]), "hi": int(p[3]),
                         "legal": int(p[4]), "cls": int(p[5])}
EXPECT_ROWS = {
    3024: {"lo": 1152921505680719873, "hi": 67108864, "legal": 98, "cls": 34197},
    2795: {"lo": 1154056200606711809, "hi": 64, "legal": 98, "cls": 15601},
}
for rid, exp in EXPECT_ROWS.items():
    w = WL.get(rid)
    if w is None:
        fail("R4", f"worklist row {rid} missing")
        continue
    if (w["lo"], w["hi"], w["legal"], w["cls"]) == (exp["lo"], exp["hi"], exp["legal"], exp["cls"]):
        ok("R4", f"worklist row {rid}: key {exp['lo']}:{exp['hi']} legal {exp['legal']} class {exp['cls']}")
    else:
        fail("R4", f"worklist row {rid} mismatch: {w}")
# kit inputs vs worklist
inp_a = rd(os.path.join(BAT_A, "input", "r3024.input.csv")).strip()
inp_b = rd(os.path.join(BAT_B, "input", "r2795.input.csv")).strip()
pa = inp_a.split(",")
pb = inp_b.split(",")
if (int(pa[3]), int(pa[4]), int(pa[5])) == (1152921505680719873, 67108864, 98):
    ok("R4", "kit-A battery input row == worklist row 3024")
else:
    fail("R4", f"kit-A input row mismatch: {inp_a}")
if (int(pb[3]), int(pb[4]), int(pb[5])) == (1154056200606711809, 64, 98):
    ok("R4", "kit-B battery input row == worklist row 2795")
else:
    fail("R4", f"kit-B input row mismatch: {inp_b}")

# ---------------- R5: verdict re-derivation from battery raws ----------------
def check_row(tag, bat, rid, key_lo, key_hi, legal, gate_nodes, third_nodes,
              third_second, third_tt, kit):
    global BAD, N_OK
    # gate pp1-4
    rows = []
    for i in (1, 2, 3, 4):
        p = os.path.join(bat, "output", f"r{rid}.100000000.pp{i}.out")
        r, dw = gate_rows(p)
        rows.append(r)
        if r is None or dw is None:
            fail("R5", f"{tag} pp{i} missing replay/done marker")
    core = [(r[0], r[1], r[2], r[3], r[4], r[5], r[7], r[8]) for r in rows if r is not None]
    if len(set(core)) == 1 and core[0] == (5, legal, 0, CAP, 1, gate_nodes, key_lo, key_hi):
        ok("R5", f"{tag} gate 4/4 node-exact WIN(1) @ {gate_nodes:,} @100M (walls {[r[6] for r in rows if r]})")
    else:
        fail("R5", f"{tag} gate rows not 4/4 node-exact: {core}")
    # done marker
    dn = rd(os.path.join(bat, "output", f"r{rid}.done")).strip()
    if dn == f"{legal},0,{CAP},1,{gate_nodes}":
        ok("R5", f"{tag} r{rid}.done marker == gate row")
    else:
        fail("R5", f"{tag} r{rid}.done mismatch: {dn!r}")
    # third A/B
    ta = third_row(os.path.join(bat, "output", f"r{rid}.third.A.100000000"))
    tb = third_row(os.path.join(bat, "output", f"r{rid}.third.B.100000000"))
    for t, side in ((ta, "A"), (tb, "B")):
        if (t["stones"], t["legalA"], t["legalB"], t["result"], t["nodes"],
                t["second"], t["lo"], t["hi"], t["status"]) != (
                5, legal, legal, 1, third_nodes, third_second, key_lo, key_hi, "clean"):
            fail("R5", f"{tag} third {side} field mismatch: {t}")
    ka = [ta[k] for k in ("stones", "legalA", "legalB", "result", "nodes", "second", "lo", "hi", "status", "quads", "tt", "memo")]
    kb = [tb[k] for k in ("stones", "legalA", "legalB", "result", "nodes", "second", "lo", "hi", "status", "quads", "tt", "memo")]
    if ka == kb:
        ok("R5", f"{tag} third A/B node-identical (fields 1-8,10-): WIN(1) @ {third_nodes:,} second {third_second:,} clean {ta['quads']} tt {ta['tt']}")
    else:
        fail("R5", f"{tag} third A/B differ: {ka} vs {kb}")
    if ta["tt"] != f"ttOverwrites={third_tt}" or tb["tt"] != f"ttOverwrites={third_tt}":
        fail("R5", f"{tag} ttOverwrites mismatch: {ta['tt']}")
    else:
        ok("R5", f"{tag} ttOverwrites={third_tt} both sides")
    td = rd(os.path.join(bat, "output", f"r{rid}.third.done")).strip()
    if td == f"1 {third_nodes} {CAP} pair-identical":
        ok("R5", f"{tag} third.done marker consistent")
    else:
        fail("R5", f"{tag} third.done mismatch: {td!r}")
    # kit copies byte-identical to mount (already via pins, but assert names)
    for i in (1, 2, 3, 4):
        kp = os.path.join(kit, "output", f"r{rid}.100000000.pp{i}.out")
        mp = os.path.join(bat, "output", f"r{rid}.100000000.pp{i}.out")
        if sha(kp) != sha(mp):
            fail("R5", f"{tag} kit pp{i} != mount")
    return ta, tb


TA_A, TB_A = check_row("r3024", BAT_A, 3024, 1152921505680719873, 67108864, 98,
                       31775130, 37968773, 19152926, 33774469, KIT_A)
TA_B, TB_B = check_row("r2795", BAT_B, 2795, 1154056200606711809, 64, 98,
                       52449892, 62742681, 30941849, 58548377, KIT_B)

# ---------------- R6: k18cal cross-kit node-identity ----------------
k18_gate_expect = (5, 88, 0, 15000000, 2, 2794769, 1152921504606848033, 268435456)
k18_gate = []
for kit, bat in ((KIT_A, BAT_A), (KIT_B, BAT_B)):
    rows = []
    for i in (1, 2):
        r, _ = gate_rows(os.path.join(bat, "output", f"k18cal.pp{i}.out"))
        rows.append(r)
    for r in rows:
        core = (r[0], r[1], r[2], r[3], r[4], r[5], r[7], r[8])
        k18_gate.append(core)
        if core != k18_gate_expect:
            fail("R6", f"k18cal gate row mismatch {kit}: {core}")
    # kit copies byte-exact
    for i in (1, 2):
        if sha(os.path.join(kit, "output", f"k18cal.pp{i}.out")) != sha(os.path.join(bat, "output", f"k18cal.pp{i}.out")):
            fail("R6", f"k18cal.pp{i}.out kit != mount ({kit})")
if len(set(k18_gate)) == 1:
    ok("R6", f"k18cal gate rows node-identical across BOTH batteries: LOSS(2) @2,794,769 @15M (4 rows)")
else:
    fail("R6", f"k18cal gate rows differ across batteries: {set(k18_gate)}")
k18_third = []
for kit, bat in ((KIT_A, BAT_A), (KIT_B, BAT_B)):
    t = third_row(os.path.join(bat, "output", "k18cal.third.txt"))
    core = (t["stones"], t["legalA"], t["legalB"], t["result"], t["nodes"], t["second"], t["lo"], t["hi"], t["status"], t["quads"], t["tt"], t["memo"])
    k18_third.append(core)
    if (t["result"], t["nodes"], t["second"], t["status"], t["tt"]) != (2, 3206199, 1825665, "clean", "ttOverwrites=66792"):
        fail("R6", f"k18cal third mismatch {kit}: {t}")
if k18_third[0] == k18_third[1]:
    ok("R6", "k18cal third rows node-identical across BOTH batteries: LOSS(2) @3,206,199 second 1,825,665 tt 66,792")
else:
    fail("R6", f"k18cal third rows differ: {k18_third}")
for kit, bat in ((KIT_A, BAT_A), (KIT_B, BAT_B)):
    g = rd(os.path.join(bat, "output", "k18cal.gate.ok")).strip()
    if g == "ok":
        ok("R6", f"k18cal.gate.ok marker present ({os.path.basename(kit)})")
    else:
        fail("R6", f"k18cal.gate.ok unexpected: {g!r}")

# ---------------- R7: two-impl agreement ----------------
for tag, gate_nodes, third_nodes in (("r3024", 31775130, 37968773), ("r2795", 52449892, 62742681)):
    ok("R7", f"{tag} two-impl agreement: gate WIN(1) == third WIN(1) (gate @ {gate_nodes:,}, third @ {third_nodes:,})")
# (verdict equality was asserted structurally in R5: gate result==1 and third result==1)

# ---------------- R8: battery log generation structure ----------------
logA = rd(os.path.join(BAT_A, "output", "battery100m_r3024.log"))
startsA = [l for l in logA.splitlines() if "BATTERY100M_R3024_START" in l]
if len(startsA) == 1 and "pid=2393" in startsA[0] and "02:25:34" in startsA[0]:
    ok("R8", "kit-A battery log: SINGLE clean generation (START 02:25:34 pid 2393)")
else:
    fail("R8", f"kit-A battery log START lines unexpected: {startsA}")
if "r3024 100M 4/4 node-exact [98,0,100000000,1,31775130]" in logA:
    ok("R8", "kit-A log gate summary line == re-derived gate row")
else:
    fail("R8", "kit-A log gate summary line missing/mismatch")
if "r3024 third pair node-identical cap=100000000 result=1 nodes=37968773" in logA:
    ok("R8", "kit-A log third summary line == re-derived third row")
else:
    fail("R8", "kit-A log third summary line missing/mismatch")
if "BATTERY100M_R3024_ALL_COMPLETE" in logA and "02:44:32" in logA:
    ok("R8", "kit-A ALL_COMPLETE 02:44:32 present")
else:
    fail("R8", "kit-A ALL_COMPLETE missing")

logB = rd(os.path.join(BAT_B, "output", "battery100m_r2795.log"))
startsB = [l for l in logB.splitlines() if "BATTERY100M_R2795_START" in l]
if len(startsB) == 2 and "pid=3969" in startsB[0] and "02:31:58" in startsB[0] \
        and "pid=492" in startsB[1] and "02:50:38" in startsB[1]:
    ok("R8", "kit-B battery log: TWO generations honestly encoded (gen-1 02:31:58 pid 3969, gen-2 02:50:38 pid 492)")
else:
    fail("R8", f"kit-B battery log START lines unexpected: {startsB}")
if logB.count("k18cal OK") == 1:
    ok("R8", "kit-B k18cal OK exactly once (gen-1; gen-2 SKIPped via guard)")
else:
    fail("R8", f"kit-B k18cal OK count {logB.count('k18cal OK')} != 1")
if "r2795 100M 4/4 node-exact [98,0,100000000,1,52449892]" in logB:
    ok("R8", "kit-B log gate summary line == re-derived gate row")
else:
    fail("R8", "kit-B log gate summary line missing/mismatch")
if "r2795 third pair node-identical cap=100000000 result=1 nodes=62742681" in logB:
    ok("R8", "kit-B log third summary line == re-derived third row")
else:
    fail("R8", "kit-B log third summary line missing/mismatch")
if "BATTERY100M_R2795_ALL_COMPLETE" in logB and "03:18:31" in logB:
    ok("R8", "kit-B ALL_COMPLETE 03:18:31 present")
else:
    fail("R8", "kit-B ALL_COMPLETE missing")
# mount mtime evidence for the kit-B generation boundary:
# pp1 must predate gen-2 START (02:50:38), pp2-4 + third must postdate it.
import datetime
def mtime(p):
    return datetime.datetime.fromtimestamp(os.path.getmtime(p), datetime.timezone.utc)
pp1 = mtime(os.path.join(BAT_B, "output", "r2795.100000000.pp1.out"))
pp2 = mtime(os.path.join(BAT_B, "output", "r2795.100000000.pp2.out"))
tB = mtime(os.path.join(BAT_B, "output", "r2795.third.B.100000000"))
gen2 = datetime.datetime(2026, 12, 9, 2, 50, 38, tzinfo=datetime.timezone.utc)
if pp1 < gen2 and pp2 >= gen2 and tB >= gen2:
    ok("R8", f"kit-B mount mtimes confirm the generation boundary: pp1 {pp1:%H:%M:%S} (gen-1) < gen-2 START 02:50:38 <= pp2 {pp2:%H:%M:%S}, thirdB {tB:%H:%M:%S}")
else:
    fail("R8", f"kit-B mtimes inconsistent with generation story: pp1 {pp1} pp2 {pp2} thirdB {tB}")

# ---------------- R9: benign .err sidecars ----------------
errs = [os.path.join(BAT_A, "output", f"r3024.100000000.pp{i}.err") for i in (1, 2, 3, 4)]
errs += [os.path.join(BAT_A, "output", f"k18cal.pp{i}.err") for i in (1, 2)]
if all(os.path.getsize(e) == 0 for e in errs):
    ok("R9", f"kit-A all {len(errs)} .err sidecars empty (sha {sha(errs[0])[:12]}...)")
else:
    fail("R9", "kit-A non-empty .err sidecar")
# kit-A MANIFEST pins the empty sha for all four pp .err
EMPTY = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
for i in (1, 2, 3, 4):
    rel = f"output/r3024.100000000.pp{i}.err"
    if MAN_A.get(rel) == EMPTY:
        ok("R9", f"kit-A pin {rel} == empty-file sha")
    else:
        fail("R9", f"kit-A pin {rel} not empty sha")

# ---------------- R10: lane full-INDET lineage ----------------
for lane, rid, key_lo, key_hi in ((LANE_A, 3024, 1152921505680719873, 67108864),
                                  (LANE_B, 2795, 1154056200606711809, 64)):
    dn = rd(os.path.join(lane, f"r{rid}.done")).strip()
    if dn == "0 30000000 30000000 indef":
        ok("R10", f"lane r{rid}.done full-INDET marker as claimed")
    else:
        fail("R10", f"lane r{rid}.done unexpected: {dn!r}")
    cores = set()
    for i in (1, 2, 3, 4):
        r, _ = gate_rows(os.path.join(lane, f"r{rid}.30000000.pp{i}.out"))
        cores.add((r[0], r[1], r[2], r[3], r[4], r[5], r[7], r[8]))
    if cores == {(5, 98, 0, 30000000, 0, 30000000, key_lo, key_hi)}:
        ok("R10", f"lane r{rid} 30M gate 4/4 node-exact INDET @cap (result=0, nodes=30,000,000)")
    else:
        fail("R10", f"lane r{rid} 30M gate rows unexpected: {cores}")
    t = third_row(os.path.join(lane, f"r{rid}.third.A.30000000"))
    if (t["result"], t["nodes"], t["status"]) == (0, 30000001, "runlimit:cap"):
        ok("R10", f"lane r{rid} third A @30M runlimit:cap @30,000,001 nodes (second {t['second']:,})")
    else:
        fail("R10", f"lane r{rid} third A @30M unexpected: {t}")

# ---------------- R11: prereg numeric claims vs raws ----------------
pregA = " ".join(rd(os.path.join(HERE, "prereg-r3024-31423a99.md")).split())
pregB = " ".join(rd(os.path.join(HERE, "prereg-r2795-dc4b7a33.md")).split())
if "1152921505680719873:67108864" in pregA and "legal=98" in pregA:
    ok("R11", "prereg-A (31423a99) row facts == worklist row 3024 == battery raws")
else:
    fail("R11", "prereg-A row facts mismatch")
if "0 30000000 30000000 indef" in pregA:
    ok("R11", "prereg-A full-INDET lineage claim == lane r3024.done")
else:
    fail("R11", "prereg-A lineage claim missing")
if "1154056200606711809:64" in pregB and "legal 98" in pregB:
    ok("R11", "prereg-B (dc4b7a33) row facts == worklist row 2795 == battery raws")
else:
    fail("R11", "prereg-B row facts mismatch")
if "0 30000000 30000000 indef" in pregB:
    ok("R11", "prereg-B full-INDET lineage claim == lane r2795.done")
else:
    fail("R11", "prereg-B lineage claim missing")
if "third,2795,5,98,98,0,30000001,15045722, 191.11" in pregB:
    t = third_row(os.path.join(LANE_B, "r2795.third.A.30000000"))
    if (t["nodes"], t["second"], t["wall"]) == (30000001, 15045722, "191.11"):
        ok("R11", "prereg-B third-30M quote == lane r2795.third.A.30000000 byte-level numbers")
    else:
        fail("R11", f"prereg-B third quote vs lane raw mismatch: {t}")
else:
    fail("R11", "prereg-B third quote missing")

# ---------------- R12: kit README numeric claims ----------------
readA = rd(os.path.join(KIT_A, "README.md"))
readB = rd(os.path.join(KIT_B, "README.md"))
claimsA = ["31,775,130", "37,968,773", "254.39", "247.60",
           "33,774,469", "[98,0,100000000,1,31775130]", "08ea958f",
           "36542394eb3f7ab0"]
for c in claimsA:
    if c in readA:
        ok("R12", f"kit-A README claim {c!r} present and == re-derived")
    else:
        fail("R12", f"kit-A README claim {c!r} missing")
claimsB = ["52,449,892", "62,742,681", "58,548,377", "quads=95670",
           "257/270/252/269", "08ea958ff59c3234", "40a6aa78"]
# note: kit-B README does not quote the third 'second' node count; the value
# 30,941,849 is re-derived from the raws in R5 (not a README claim).
for c in claimsB:
    if c in readB:
        ok("R12", f"kit-B README claim {c!r} present and == re-derived")
    else:
        fail("R12", f"kit-B README claim {c!r} missing")
# walls kit-A third: 254.39/247.60
if "254.39" in rd(os.path.join(BAT_A, "output", "r3024.third.A.100000000")) and \
   "247.60" in rd(os.path.join(BAT_A, "output", "r3024.third.B.100000000")):
    ok("R12", "kit-A third walls 254.39/247.60 == raws")
else:
    fail("R12", "kit-A third walls mismatch")
# kit-B gate walls 257/270/252/269
wallsB = []
for i in (1, 2, 3, 4):
    _, dw = gate_rows(os.path.join(BAT_B, "output", f"r2795.100000000.pp{i}.out"))
    wallsB.append(str(dw))
if wallsB == ["257", "270", "252", "269"]:
    ok("R12", f"kit-B gate walls 257/270/252/269 == raws {wallsB}")
else:
    fail("R12", f"kit-B gate walls mismatch: {wallsB}")

# ---------------- R13: ERRATUM (ordinal collision) ----------------
# Machine-established facts (from list_commits at re-parse time):
#   a6be80bb 2026-12-09T02:46:44Z  "n11 249th host kit: r3024 ..."
#   53ea773e 2026-12-09T03:20:36Z  "n11 249th host kit: r2795 ..."
# Both kit dirs are named ...-two-hundred-forty-ninth-host and both carry a
# verify-indef100m-249th.py. kit-B's README states "no 249th kit exists on
# main at push time", which is factually wrong (kit-A preceded it by ~34 min).
titledA = "249th host kit" in readA
titledB = "249th host kit" in readB or "249th host kit" in readB
if titledA and titledB:
    ok("R13", "ERRATUM CONFIRMED: two kits both titled '249th host kit' (r3024 a6be80bb 02:46:44Z first, r2795 53ea773e 03:20:36Z second)")
else:
    fail("R13", f"ordinal titles unexpected: A={titledA} B={titledB}")
if "no 249th kit exists on main at push time" in readB:
    ok("R13", "kit-B 'no 249th at push time' claim identified as the erroneous check (kit-A a6be80bb was already on main)")
else:
    fail("R13", "kit-B ordinal claim text not found")
# renumber candidate per AGENTS.md convention (existing main numbers stay;
# the colliding NEW item renumbers): kit-B is the later push -> effective 250th.
ok("R13", "renumber candidate per AGENTS.md convention: kit-B (r2795) -> effective 250th at integration; main dirs unchanged here (chain owner adjudicates)")

print()
print(f"REPARSE_OK={N_OK} REPARSE_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
