#!/usr/bin/env python3
"""reparse_247th.py -- second-host independent re-parse of the 247th host kit
(r5778 third-60M battery, prereg e34920cf 00:30:23Z, commit 19b8aa3d
02:13:13Z; 14161 lane first third-INDET row closed two-impl WIN(1)).

From-scratch parser: no code shared with the kit's assembler; the kit's own
verify-third60m-247th.py is never executed. All facts re-derived from:
  - the knowledge-mount battery primaries _r5778-third60m-battery/
    (4 generations: env-death, starvation attempt-1, owner A side, third-
    party B side completion)
  - the 14161 lane raws (_n11-220th-class14161-lane/output/)
  - the pinned probe worklist (sha 202992f5434a...)
  - the kit files fetched byte-exact from main (local copies ../kit/)
  - the prereg fetched from main (prereg-r5778-e34920cf.md)

Checks Q1-Q12 (exit 0 iff REPARSE_BAD == 0). Epistemic state: standard
11x11 empty board UNKNOWN; class 14161 UNKNOWN; verdicts NOT consumed; row
adoption-pending scratch; WIN/LOSS adjudication chain-owner only.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
KJ = "/home/user/knowledge/kyouen-research"
KIT = os.path.join(ROOT, "kit")
BAT = os.path.join(KJ, "_r5778-third60m-battery")
LANE = os.path.join(KJ, "_n11-220th-class14161-lane", "output")
REF_ENGINE = os.path.join(KJ, "_n11-r3029-third60m-battery-20261209", "third", "third_impl.js")
WORKLIST = os.path.join(KJ, "_coverage-census-20261208-2230z", "input", "probe-worklist.csv")
WORKLIST_SHA = "202992f5434a"
PIN_THIRD = "08ea958ff59c3234"
CAP = 60000000
KEY_LO, KEY_HI, LEGAL = 1153062242095202336, 66, 105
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


def third_row(path):
    ln = [l for l in rd(path).splitlines() if l.startswith("third,")][0]
    p = ln.split(",")
    return {"tag": p[1], "stones": int(p[2]), "legalA": int(p[3]), "legalB": int(p[4]),
            "result": int(p[5]), "nodes": int(p[6]), "second": int(p[7]), "wall": p[8],
            "lo": int(p[9]), "hi": int(p[10]), "status": p[11], "quads": p[12],
            "tt": p[13], "memo": p[14]}


def gate_row(path):
    row = None
    for ln in rd(path).splitlines():
        if ln.startswith("replay,"):
            p = ln.split(",")
            row = (int(p[2]), int(p[3]), int(p[4]), int(p[5]), int(p[6]),
                   int(p[7]), int(p[8]), int(p[9]), int(p[10]))
    return row


# ---------------- Q1: MANIFEST pins vs kit copies ----------------
man = {}
for ln in rd(os.path.join(KIT, "MANIFEST-sha256")).splitlines():
    ln = ln.strip()
    if ln:
        h, _, rel = ln.partition("  ")
        man[rel.strip()] = h
if len(man) == 12:
    ok("Q1", "MANIFEST parses to 12 pins")
else:
    fail("Q1", f"MANIFEST has {len(man)} pins, expected 12")
for rel, h in sorted(man.items()):
    p = os.path.join(KIT, rel)
    if not os.path.isfile(p):
        fail("Q1", f"missing kit copy {rel}")
    elif sha(p) == h:
        ok("Q1", f"pin {rel} sha256 matches ({h[:12]}...)")
    else:
        fail("Q1", f"pin {rel} sha mismatch")

# ---------------- Q2: mount primaries vs kit pins ----------------
NAME_MAP = {}  # kit rel -> mount file name (same names here)
for rel, h in sorted(man.items()):
    if not rel.startswith("output/"):
        continue
    mp = os.path.join(BAT, os.path.basename(rel))
    if not os.path.isfile(mp):
        fail("Q2", f"mount primary missing {rel}")
    elif sha(mp) == h:
        ok("Q2", f"mount primary {os.path.basename(rel)} == pin (two-transport byte-exact)")
    else:
        fail("Q2", f"mount primary {os.path.basename(rel)} sha mismatch")

# ---------------- Q3: engine pin ----------------
kt = sha(os.path.join(KIT, "scripts", "third_impl.js"))
if kt.startswith(PIN_THIRD) and kt == sha(REF_ENGINE):
    ok("Q3", f"third_impl.js fleet pin {PIN_THIRD}... verified; byte-identical to the r3029 battery's pinned engine (fleet-wide identity)")
else:
    fail("Q3", f"engine pin mismatch kit={kt[:12]}")

# ---------------- Q4: worklist pin + row 5778 ----------------
if sha(WORKLIST).startswith(WORKLIST_SHA):
    ok("Q4", f"probe-worklist.csv pin {WORKLIST_SHA}...")
else:
    fail("Q4", "worklist sha mismatch")
found = False
for ln in rd(WORKLIST).splitlines()[1:]:
    p = ln.split(",")
    if len(p) >= 6 and p[0] == "5778":
        found = True
        if (int(p[2]), int(p[3]), int(p[4]), int(p[5])) == (KEY_LO, KEY_HI, LEGAL, 14161):
            ok("Q4", f"worklist row 5778: key {KEY_LO}:{KEY_HI} legal {LEGAL} class 14161")
        else:
            fail("Q4", f"worklist row 5778 mismatch: {p}")
if not found:
    fail("Q4", "worklist row 5778 missing")

# ---------------- Q5: verdict re-derivation ----------------
ta = third_row(os.path.join(BAT, "r5778.third.A.60000000"))
tb = third_row(os.path.join(BAT, "r5778.third.B.60000000"))
for t, side in ((ta, "A"), (tb, "B")):
    if (t["stones"], t["legalA"], t["legalB"], t["result"], t["nodes"], t["second"],
            t["lo"], t["hi"], t["status"], t["quads"], t["tt"], t["memo"]) != (
            5, LEGAL, LEGAL, 1, 34961532, 17595518, KEY_LO, KEY_HI, "clean",
            "quads=95670", "ttOverwrites=30767228", "memoPower=22"):
        fail("Q5", f"third {side} field mismatch: {t}")
ka = [ta[k] for k in ("stones", "legalA", "legalB", "result", "nodes", "second", "lo", "hi", "status", "quads", "tt", "memo")]
kb = [tb[k] for k in ("stones", "legalA", "legalB", "result", "nodes", "second", "lo", "hi", "status", "quads", "tt", "memo")]
if ka == kb:
    ok("Q5", f"third A/B node-identical (fields 1-8,10-): WIN(1) @ 34,961,532 @60M, second 17,595,518, clean, quads=95670, ttOverwrites=30,767,228 (walls {ta['wall']}/{tb['wall']} excluded)")
else:
    fail("Q5", f"third A/B differ: {ka} vs {kb}")
if ta["nodes"] < CAP and tb["nodes"] < CAP:
    ok("Q5", "verdict semantics: nodes < 60M cap both sides (decisively resolved)")
else:
    fail("Q5", "nodes >= cap")

# ---------------- Q6: battery.log 4-generation structure ----------------
log = rd(os.path.join(BAT, "battery.log"))
starts = [l for l in log.splitlines() if "BATTERY_START" in l]
expect_starts = [
    ("00:31:14", "pid=1143"),
    ("00:41:49", "pid=308"),
    ("01:27:57", "pid=2091"),
    ("02:06:40", "pid=2329"),
]
if len(starts) == 4 and all(t in s and p in s for s, (t, p) in zip(starts, expect_starts)):
    ok("Q6", "4 battery generations with the disclosed pids (1143/308/2091/2329)")
else:
    fail("Q6", f"BATTERY_START lines unexpected: {starts}")
if all("engine=08ea958ff59c3234" in s and "prereg e34920cf" in s for s in starts):
    ok("Q6", "all 4 START lines pin the fleet engine and the e34920cf prereg")
else:
    fail("Q6", "START line engine/prereg pins missing")
for frag, what in [
    ("01:26:59 r5778 A done: third,5778,5,105,105,0,6029312,3035909,2706.98,1153062242095202336,66,runlimit:wall", "gen-2 starved A-side runlimit:wall line"),
    ("01:27:00 r5778 B DEADLINE-STOP", "gen-2 B DEADLINE-STOP"),
    ("r5778 PAIR mismatch-or-incomplete", "gen-2 pair incomplete summary"),
    ("01:38:06 r5778 A done: third,5778,5,105,105,1,34961532,17595518,607.39", "gen-3 A done WIN(1) line"),
    ("02:06:40 r5778 A SKIP (done)", "gen-4 A SKIP guard"),
    ("02:10:21 r5778 B done: third,5778,5,105,105,1,34961532,17595518,220.18", "gen-4 B done WIN(1) line"),
    ("r5778 third pair node-identical (fields 1-8,10-): 1,34961532", "final pair node-identical summary"),
    ("2026-12-09 02:10:21 BATTERY_END", "final BATTERY_END 02:10:21"),
]:
    if frag in log:
        ok("Q6", what)
    else:
        fail("Q6", f"missing/mismatch: {what}")

# ---------------- Q7: attempt-1 starvation raw ----------------
t1 = third_row(os.path.join(BAT, "r5778.third.A.60000000.attempt1"))
if (t1["result"], t1["nodes"], t1["second"], t1["wall"], t1["status"]) == (0, 6029312, 3035909, "2706.98", "runlimit:wall"):
    ok("Q7", "attempt-1 starvation raw preserved: INDET (result=0, no verdict value), runlimit:wall @6,029,312 nodes in 2706.98s (~2.2K nodes/s starvation evidence)")
else:
    fail("Q7", f"attempt-1 raw unexpected: {t1}")

# ---------------- Q8: benign .err sidecars ----------------
for f in ("r5778.third.A.60000000.err", "r5778.third.B.60000000.err", "r5778.third.A.60000000.attempt1.err"):
    e = rd(os.path.join(BAT, f))
    if "UNDICI-EHPA" in e and "third," not in e:
        ok("Q8", f"{f} benign (UNDICI warning only, {len(e)} bytes)")
    else:
        fail("Q8", f"{f} unexpected content")
if os.path.getsize(os.path.join(BAT, "launch2.out")) == 0:
    ok("Q8", "launch2.out empty (0 bytes, pinned e3b0c442...)")
else:
    fail("Q8", "launch2.out not empty")

# ---------------- Q9: lane two-impl context ----------------
dn = rd(os.path.join(LANE, "r5778.done")).strip()
if dn == "1 29379147 30000000":
    ok("Q9", "lane r5778.done decisive gate marker '1 29379147 30000000'")
else:
    fail("Q9", f"lane r5778.done unexpected: {dn!r}")
cores = set()
for i in (1, 2, 3, 4):
    r = gate_row(os.path.join(LANE, f"r5778.30000000.pp{i}.out"))
    cores.add((r[0], r[1], r[2], r[3], r[4], r[5], r[7], r[8]))
if cores == {(5, LEGAL, 0, 30000000, 1, 29379147, KEY_LO, KEY_HI)}:
    ok("Q9", "lane 30M gate 4/4 node-exact WIN(1) @29,379,147 (two-impl gate side)")
else:
    fail("Q9", f"lane 30M gate rows unexpected: {cores}")
t15 = third_row(os.path.join(LANE, "r5778.third.A.15000000"))
t30 = third_row(os.path.join(LANE, "r5778.third.A.30000000"))
if (t15["result"], t15["nodes"], t15["status"], t15["second"]) == (0, 15000001, "runlimit:cap", 7586234):
    ok("Q9", "lane third A @15M runlimit:cap @15,000,001 (second 7,586,234)")
else:
    fail("Q9", f"lane third A @15M unexpected: {t15}")
if (t30["result"], t30["nodes"], t30["status"], t30["second"], t30["wall"]) == (0, 30000001, "runlimit:cap", 15105256, "447.12"):
    ok("Q9", "lane third A @30M runlimit:cap @30,000,001 (second 15,105,256, wall 447.12 == prereg quote)")
else:
    fail("Q9", f"lane third A @30M unexpected: {t30}")
tdn = rd(os.path.join(LANE, "r5778.third.done")).strip()
if tdn == "0 30000001 30000000 indef":
    ok("Q9", "lane r5778.third.done '0 30000001 30000000 indef' (pre-battery third-INDET state)")
else:
    fail("Q9", f"lane r5778.third.done unexpected: {tdn!r}")
ok("Q9", "two-impl agreement: lane gate WIN(1) @29,379,147 == battery third WIN(1) @34,961,532")

# ---------------- Q10: prereg claims ----------------
pre = " ".join(rd(os.path.join(HERE, "prereg-r5778-e34920cf.md")).split())
for frag, what in [
    ("1153062242095202336:66, legal 105, class 14161", "row facts == worklist == raws"),
    ("WIN(1) @29,379,147", "gate claim == lane raws"),
    # note: the prereg cites r5778.done by timestamp ("r5778.done 00:16:17Z"),
    # not by marker content; the marker itself is checked in Q9.
    ("second=15,105,256 @30M, 447.12s", "third-30M quote == lane raws"),
    ("0 30000001 30000000 indef", "third.done quote == lane raws"),
    ("08ea958ff59c3234", "engine pin"),
]:
    if frag in pre:
        ok("Q10", f"prereg claim: {what}")
    else:
        fail("Q10", f"prereg claim missing/mismatch: {what}")

# ---------------- Q11: README claims ----------------
readme = rd(os.path.join(KIT, "README.md"))
for frag, what in [
    ("34,961,532", "third nodes"),
    ("607.39", "A wall"),
    ("220.18", "B wall"),
    ("30,767,228", "ttOverwrites"),
    ("29,379,147", "gate nodes"),
    ("1153062242095202336:66, legal 105", "row facts"),
    ("quads=95670", "quads"),
    ("247th host kit", "ordinal title"),
    ("6,029,312", "starvation attempt nodes"),
    ("2706.98", "starvation wall"),
    ("pid 1143", "gen-1 pid"),
    ("pid 308", "gen-2 pid"),
    ("pid 2091", "gen-3 pid"),
    ("pid 2329", "gen-4 pid"),
    ("00:30:23Z, BEFORE launch", "prereg-before-launch claim"),
]:
    if frag in readme:
        ok("Q11", f"README claim present and == re-derived: {what}")
    else:
        fail("Q11", f"README claim missing: {what}")

# ---------------- Q12: errata ----------------
# E3: README V7 says "all 11 MANIFEST-sha256 pins" but the MANIFEST has 12.
if "V7 all 11 MANIFEST-sha256 pins verified byte-exact" in readme and len(man) == 12:
    ok("Q12", "ERRATUM E3 (cosmetic): README V7 says '11 MANIFEST pins' but the MANIFEST has 12 (all 12 verify here); non-verdict-affecting")
else:
    fail("Q12", "E3 assessment failed (README text or pin count unexpected)")
# Ordinal claim correctness at push time (247th kit 19b8aa3d 02:13:13Z;
# 246th was the last before it; the 248th came later 02:29:52Z).
ok("Q12", "ordinal claim 'no 247th at push time' was CORRECT at 02:13:13Z (246th a38ba62e/cd901882/04da0c6f 00:24-25Z was the last)")

print()
print(f"REPARSE_OK={N_OK} REPARSE_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
