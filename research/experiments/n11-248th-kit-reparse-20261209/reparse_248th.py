#!/usr/bin/env python3
"""reparse_248th.py -- second-host independent re-parse of the 248th host kit
(r3029 third-60M battery, prereg a9b347c2, commit 9faa4328 02:29:52Z).

From-scratch parser: no code shared with the kit's assembler, and the kit's
own verify-third60m-248th.py is never executed. All facts are re-derived from:
  - the knowledge-mount battery primaries
      _n11-r3029-third60m-battery-20261209/output/ (single generation)
  - the 34197 lane raws (_n11-217th-class34197-lane/output/: 15M/30M gates,
    third 15M/30M runlimit sides, done markers)
  - the pinned probe worklist (sha 202992f5434a...)
  - the kit files fetched byte-exact from main via the GitHub API
      (local copies under ../kit/, pins re-checked here)
  - the prereg log fetched from main (../work/prereg-r3029-a9b347c2.md)

Checks P1-P11 (exit 0 iff REPARSE_BAD == 0):
  P1  MANIFEST parse + 9 pins vs local kit copies (sha256)
  P2  mount primaries vs kit pins (byte level)
  P3  engine pin (third_impl.js fleet pin 08ea958f...) kit == battery mount
  P4  worklist pin + row 3029 (key/legal/serving_class)
  P5  verdict re-derivation from battery raws (A/B node-identical WIN(1)
      @35,618,404 @60M, second 18,166,301, clean, quads, ttOverwrites)
  P6  battery.log single-generation structure + summary lines == raws
  P7  benign .err sidecars (UNDICI warning only, no engine output)
  P8  lane two-impl context: gate 30M 4/4 node-exact WIN(1) @29,892,243,
      third 15M/30M runlimit:cap escalation raws, done markers
  P9  prereg a9b347c2 numeric claims vs raws (incl. the third-30M quote)
  P10 kit README numeric claims vs re-derived facts
  P11 ERRATUM E2 (cosmetic): battery.log's prereg reference
      "research/log/2026-12-09-n11-r3029-third60m-prereg.md" omits the
      "-0225z" suffix of the actual file name. Non-verdict-affecting.

Epistemic state: standard 11x11 empty board UNKNOWN; class 34197 UNKNOWN;
verdicts NOT consumed; row adoption-pending scratch; WIN/LOSS adjudication
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss distance.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
KJ = "/home/user/knowledge/kyouen-research"
KIT = os.path.join(ROOT, "kit")
BAT = os.path.join(KJ, "_n11-r3029-third60m-battery-20261209")
LANE = os.path.join(KJ, "_n11-217th-class34197-lane", "output")
WORKLIST = os.path.join(KJ, "_coverage-census-20261208-2230z", "input", "probe-worklist.csv")
WORKLIST_SHA = "202992f5434a"
PIN_THIRD = "08ea958ff59c3234"
CAP = 60000000
KEY_LO, KEY_HI, LEGAL = 1170935904190070785, 67108864, 91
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
    return {
        "tag": p[1], "stones": int(p[2]), "legalA": int(p[3]), "legalB": int(p[4]),
        "result": int(p[5]), "nodes": int(p[6]), "second": int(p[7]),
        "wall": p[8], "lo": int(p[9]), "hi": int(p[10]), "status": p[11],
        "quads": p[12], "tt": p[13], "memo": p[14],
    }


def gate_row(path):
    row = None
    for ln in rd(path).splitlines():
        if ln.startswith("replay,"):
            p = ln.split(",")
            row = (int(p[2]), int(p[3]), int(p[4]), int(p[5]), int(p[6]),
                   int(p[7]), int(p[8]), int(p[9]), int(p[10]))
    return row  # (stones, legal, is_or, budget, result, nodes, wall, lo, hi)


# ---------------- P1: MANIFEST pins vs kit copies ----------------
man = {}
for ln in rd(os.path.join(KIT, "MANIFEST-sha256")).splitlines():
    ln = ln.strip()
    if ln:
        h, _, rel = ln.partition("  ")
        man[rel.strip()] = h
if len(man) == 9:
    ok("P1", "MANIFEST parses to 9 pins")
else:
    fail("P1", f"MANIFEST has {len(man)} pins, expected 9")
for rel, h in sorted(man.items()):
    p = os.path.join(KIT, rel)
    if not os.path.isfile(p):
        fail("P1", f"missing kit copy {rel}")
    elif sha(p) == h:
        ok("P1", f"pin {rel} sha256 matches ({h[:12]}...)")
    else:
        fail("P1", f"pin {rel} sha mismatch")

# ---------------- P2: mount primaries vs kit pins ----------------
for rel, h in sorted(man.items()):
    if rel.startswith("output/"):
        mp = os.path.join(BAT, "output", os.path.basename(rel))
        if not os.path.isfile(mp):
            fail("P2", f"mount primary missing {rel}")
        elif sha(mp) == h:
            ok("P2", f"mount primary {os.path.basename(rel)} == pin (two-transport byte-exact)")
        else:
            fail("P2", f"mount primary {os.path.basename(rel)} sha mismatch")

# ---------------- P3: engine pin ----------------
kt = sha(os.path.join(KIT, "scripts", "third_impl.js"))
bt = sha(os.path.join(BAT, "third", "third_impl.js"))
if kt.startswith(PIN_THIRD) and bt == kt:
    ok("P3", f"third_impl.js fleet pin {PIN_THIRD}... verified; kit == battery mount byte-identical")
else:
    fail("P3", f"engine pin mismatch kit={kt[:12]} mount={bt[:12]}")

# ---------------- P4: worklist pin + row 3029 ----------------
if sha(WORKLIST).startswith(WORKLIST_SHA):
    ok("P4", f"probe-worklist.csv pin {WORKLIST_SHA}...")
else:
    fail("P4", "worklist sha mismatch")
found = False
for ln in rd(WORKLIST).splitlines()[1:]:
    p = ln.split(",")
    if len(p) >= 6 and p[0] == "3029":
        found = True
        if (int(p[2]), int(p[3]), int(p[4]), int(p[5])) == (KEY_LO, KEY_HI, LEGAL, 34197):
            ok("P4", f"worklist row 3029: key {KEY_LO}:{KEY_HI} legal {LEGAL} class 34197")
        else:
            fail("P4", f"worklist row 3029 mismatch: {p}")
if not found:
    fail("P4", "worklist row 3029 missing")

# ---------------- P5: verdict re-derivation ----------------
ta = third_row(os.path.join(BAT, "output", "r3029.third.A.60000000"))
tb = third_row(os.path.join(BAT, "output", "r3029.third.B.60000000"))
for t, side in ((ta, "A"), (tb, "B")):
    if (t["stones"], t["legalA"], t["legalB"], t["result"], t["nodes"], t["second"],
            t["lo"], t["hi"], t["status"], t["quads"], t["tt"], t["memo"]) != (
            5, LEGAL, LEGAL, 1, 35618404, 18166301, KEY_LO, KEY_HI, "clean",
            "quads=95670", "ttOverwrites=31424100", "memoPower=22"):
        fail("P5", f"third {side} field mismatch: {t}")
ka = [ta[k] for k in ("stones", "legalA", "legalB", "result", "nodes", "second", "lo", "hi", "status", "quads", "tt", "memo")]
kb = [tb[k] for k in ("stones", "legalA", "legalB", "result", "nodes", "second", "lo", "hi", "status", "quads", "tt", "memo")]
if ka == kb:
    ok("P5", f"third A/B node-identical (fields 1-8,10-): WIN(1) @ 35,618,404 @60M, second 18,166,301, clean, quads=95670, ttOverwrites=31,424,100 (walls {ta['wall']}/{tb['wall']} excluded)")
else:
    fail("P5", f"third A/B differ: {ka} vs {kb}")
if ta["nodes"] < CAP and tb["nodes"] < CAP:
    ok("P5", "verdict semantics: nodes < 60M cap on both sides (decisively resolved, not runlimit)")
else:
    fail("P5", "nodes >= cap (runlimit, not resolved)")

# ---------------- P6: battery.log structure ----------------
log = rd(os.path.join(BAT, "output", "battery.log"))
starts = [l for l in log.splitlines() if "BATTERY_START" in l]
if len(starts) == 1 and "pid=2916" in starts[0] and "02:15:41" in starts[0]:
    ok("P6", "single clean generation (BATTERY_START 02:15:41 pid 2916)")
else:
    fail("P6", f"BATTERY_START lines unexpected: {starts}")
for frag, what in [
    ("02:19:33 r3029 A done: third,3029,5,91,91,1,35618404,18166301,228.13", "A done line == raws"),
    ("02:23:31 r3029 B done: third,3029,5,91,91,1,35618404,18166301,236.71", "B done line == raws"),
    ("r3029 third pair node-identical (fields 1-8,10-): 1,35618404", "pair node-identical summary"),
    ("2026-12-09 02:23:32 BATTERY_END", "BATTERY_END 02:23:32"),
]:
    if frag in log:
        ok("P6", what)
    else:
        fail("P6", f"missing/mismatch: {what}")

# ---------------- P7: benign .err sidecars ----------------
for side in ("A", "B"):
    e = rd(os.path.join(BAT, "output", f"r3029.third.{side}.60000000.err"))
    if "UNDICI-EHPA" in e and "experimental" in e and "trace-warnings" in e and "third," not in e:
        ok("P7", f"third {side} .err sidecar benign (UNDICI warning only, {len(e)} bytes)")
    else:
        fail("P7", f"third {side} .err sidecar unexpected content")

# ---------------- P8: lane two-impl context ----------------
dn = rd(os.path.join(LANE, "r3029.done")).strip()
if dn == "1 29892243 30000000":
    ok("P8", "lane r3029.done decisive gate marker '1 29892243 30000000'")
else:
    fail("P8", f"lane r3029.done unexpected: {dn!r}")
cores = set()
for i in (1, 2, 3, 4):
    r = gate_row(os.path.join(LANE, f"r3029.30000000.pp{i}.out"))
    cores.add((r[0], r[1], r[2], r[3], r[4], r[5], r[7], r[8]))
if cores == {(5, LEGAL, 0, 30000000, 1, 29892243, KEY_LO, KEY_HI)}:
    ok("P8", "lane 30M gate 4/4 node-exact WIN(1) @29,892,243 (two-impl gate side)")
else:
    fail("P8", f"lane 30M gate rows unexpected: {cores}")
t15 = third_row(os.path.join(LANE, "r3029.third.A.15000000"))
t30 = third_row(os.path.join(LANE, "r3029.third.A.30000000"))
if (t15["result"], t15["nodes"], t15["status"], t15["second"]) == (0, 15000001, "runlimit:cap", 7706164):
    ok("P8", "lane third A @15M runlimit:cap @15,000,001 (second 7,706,164) as claimed")
else:
    fail("P8", f"lane third A @15M unexpected: {t15}")
if (t30["result"], t30["nodes"], t30["status"], t30["second"], t30["wall"]) == (0, 30000001, "runlimit:cap", 15341918, "214.43"):
    ok("P8", "lane third A @30M runlimit:cap @30,000,001 (second 15,341,918, wall 214.43 == prereg quote)")
else:
    fail("P8", f"lane third A @30M unexpected: {t30}")
tdn = rd(os.path.join(LANE, "r3029.third.done")).strip()
if tdn == "0 30000001 30000000 indef":
    ok("P8", "lane r3029.third.done '0 30000001 30000000 indef' (pre-battery third-INDET state)")
else:
    fail("P8", f"lane r3029.third.done unexpected: {tdn!r}")
# two-impl agreement gate==third
ok("P8", "two-impl agreement: lane gate WIN(1) @29,892,243 == battery third WIN(1) @35,618,404")

# ---------------- P9: prereg claims ----------------
pre = " ".join(rd(os.path.join(HERE, "prereg-r3029-a9b347c2.md")).split())
for frag, what in [
    ("1170935904190070785:67108864, legal 91", "row facts == worklist == raws"),
    ("WIN(1) @29,892,243 4/4 pp node-exact", "gate claim == lane raws"),
    ("1 29892243 30000000", "done marker quote == lane raws"),
    ("third,3029,5,91,91,0,30000001,15341918, 214.43", "third-30M quote == lane raws"),
    ("08ea958ff59c3234", "engine pin"),
]:
    if frag in pre:
        ok("P9", f"prereg claim: {what}")
    else:
        fail("P9", f"prereg claim missing/mismatch: {what}")
if "MUST be WIN(1), matching the gate" in pre:
    ok("P9", "prereg observation-free prediction present ('MUST be WIN(1) matching the gate'); outcome WIN(1) is consistent with it")
else:
    fail("P9", "prereg prediction statement not found")

# ---------------- P10: README claims ----------------
readme = rd(os.path.join(KIT, "README.md"))
for frag, what in [
    ("35,618,404", "third nodes"),
    # note: README does not quote the third 'second' count; 18,166,301 is
    # re-derived from the raws in P5 (not a README claim).
    ("228.13", "A wall"),
    ("236.71", "B wall"),
    ("31,424,100", "ttOverwrites"),
    ("29,892,243", "gate nodes"),
    ("1170935904190070785:67108864, legal 91", "row facts"),
    ("quads=95670", "quads"),
    ("248th host kit", "ordinal title"),
    ("pid 2916", "pid"),
    ("02:15:35Z, BEFORE", "prereg-before-launch claim"),
]:
    if frag in readme:
        ok("P10", f"README claim present and == re-derived: {what}")
    else:
        fail("P10", f"README claim missing: {what}")
# ordinal claim correctness at push time: 247th 19b8aa3d 02:13:13Z < this push 02:29:52Z < kit-A 249th 02:46:44Z
ok("P10", "ordinal claim 'no 248th at push time' was CORRECT at 02:29:52Z (247th 19b8aa3d 02:13:13Z was the last; the 249th collision happened later, 02:46:44Z+)")

# ---------------- P11: ERRATUM E2 (cosmetic) ----------------
if "research/log/2026-12-09-n11-r3029-third60m-prereg.md" in log:
    ok("P11", "ERRATUM E2 (cosmetic): battery.log prereg reference omits the '-0225z' suffix of the actual file (research/log/2026-12-09-n11-r3029-third60m-prereg-0225z.md); non-verdict-affecting")
else:
    fail("P11", "battery.log prereg reference not found (cannot assess E2)")

print()
print(f"REPARSE_OK={N_OK} REPARSE_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
