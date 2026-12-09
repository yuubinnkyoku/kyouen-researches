#!/usr/bin/env python3
"""reparse_246th.py -- second-host independent re-parse of the 246th host kit
(r5919/r5931 third-60M replication battery, acc00d42 prereg).

From-scratch parser, written without executing or importing the kit's own
verify-third60m-246th.py. All facts are re-derived from:
  - the knowledge-mount primaries at _r5919-r5931-third60m-battery/ (gen-1/gen-2
    battery outputs, the only compute artifacts),
  - the published 237th/239th kit raws (mount copies of the external
    batteries that first resolved both rows),
  - the 14170 lane raws (_n11-178th-class14170-lane/output/: gates, pp
    replays, third 15M/30M runlimit sides, done markers),
  - the pinned probe worklist (sha 202992f5...),
  - the kit's published files (MANIFEST pins, fetched byte-exact; local
    copies under kit/, hashes re-checked here).

Checks R1-R13 (exit 0 iff REPARSE_BAD == 0):
  R1  MANIFEST parse + 14 pins vs local kit copies (sha256)
  R2  mount primaries vs MANIFEST pins (9 evidence files, byte level)
  R3  worklist pin + r5919/r5931 rows (key/legal/class)
  R4  verdict re-derivation from raws (fields, A/B node-identity, exact
      nodes/second/ttOverwrites, clean, < 60M cap)
  R5  cross-kit node-identity vs published 237th/239th raws (fields 1-8,10-)
  R6  14170 lane gate re-derivation (done markers, 4/4 pp replays node-exact,
      third.done indef, third A 15M/30M runlimit = prereg claims)
  R7  two-impl agreement (third result == gate result, both rows)
  R8  battery.log two-generation consistency (START/3x done/RESUME/3x SKIP/
      B done/summary/END, verdict strings == raws, head -c 120 truncation)
  R9  benign .err sidecars
  R10 kit verify-output.txt as data (VERIFY_BAD=0, node claims agree)
  R11 ERRATUM check: kit verify script GATE pin for r5931 (display-only
      value; comparison logic uses only the verdict field)
  R12 prereg acc00d42 numeric claims vs lane raws
  R13 kit README numeric claims vs re-derived facts

Epistemic state: standard 11x11 empty board UNKNOWN; class 14170 UNKNOWN;
verdicts NOT consumed; rows adoption-pending scratch; WIN/LOSS adjudication
chain-owner only. nodes are df-pn bookkeeping, not win/loss distance.
"""
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT = os.path.join(ROOT, "kit")
MNT = os.path.join(ROOT, "mount")
KJ = "/home/user/knowledge/kyouen-research"
BAT = os.path.join(KJ, "_r5919-r5931-third60m-battery")
K237 = os.path.join(KJ, "_n11-r5919-third60m-battery-20261208", "output")
K239 = os.path.join(KJ, "_n11-r5931-third60m-battery-20261208", "output")
LANE = os.path.join(KJ, "_n11-178th-class14170-lane", "output")
WORKLIST = os.path.join(KJ, "_coverage-census-20261208-2230z", "input", "probe-worklist.csv")
CAP = 60000000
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


# ---------------- R1: MANIFEST pins vs local kit copies ----------------
man = {}
for ln in rd(os.path.join(KIT, "MANIFEST-sha256")).splitlines():
    ln = ln.strip()
    if ln:
        h, _, rel = ln.partition("  ")
        man[rel.strip()] = h
if len(man) != 14:
    fail("R1", f"MANIFEST has {len(man)} pins, expected 14")
else:
    ok("R1", f"MANIFEST parses to 14 pins (README + 9 output + 4 scripts)")
for rel, h in sorted(man.items()):
    p = os.path.join(KIT, rel)
    if not os.path.isfile(p):
        fail("R1", f"missing local kit copy {rel}")
        continue
    if sha(p) == h:
        ok("R1", f"pin {rel} sha256 matches ({h[:16]}...)")
    else:
        fail("R1", f"pin {rel} sha mismatch: local {sha(p)} vs pin {h}")

# ---------------- R2: mount primaries vs pins ----------------
EVID = ["output/battery.log"] + [
    f"output/r{r}.third.{s}.{CAP}{e}"
    for r in (5919, 5931)
    for s in ("A", "B")
    for e in ("", ".err")
]
for rel in EVID:
    pin = man.get(rel)
    name = os.path.basename(rel)
    p = os.path.join(BAT, name)
    if pin is None:
        fail("R2", f"{rel} not pinned")
        continue
    if not os.path.isfile(p):
        fail("R2", f"mount primary missing {p}")
        continue
    if sha(p) == pin:
        ok("R2", f"mount primary {name} == pin ({pin[:16]}...)")
    else:
        fail("R2", f"mount primary {name} sha {sha(p)} != pin {pin}")
    # and the kit output copy must be byte-identical to the mount primary
    kp = os.path.join(KIT, rel)
    if os.path.isfile(kp) and sha(kp) == sha(p):
        ok("R2", f"kit copy {name} byte-identical to mount primary")
    else:
        fail("R2", f"kit copy {name} differs from mount primary")

# ---------------- R3: worklist ----------------
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
if sha(WORKLIST) == WL_SHA:
    ok("R3", f"probe worklist sha256 == pinned {WL_SHA[:16]}...")
else:
    fail("R3", f"worklist sha {sha(WORKLIST)} != pin")
WL = {}
for ln in rd(WORKLIST).splitlines():
    f = ln.split(",")
    if len(f) >= 6:
        WL[f[0]] = f
for row, keylo, keyhi, legal in (
    ("5919", "1152921504606847009", "68719476738", "97"),
    ("5931", "1152921504606851104", "68719476738", "104"),
):
    f = WL.get(row)
    if f is None:
        fail("R3", f"worklist row {row} missing")
        continue
    if f[1] == "417869" and row == "5919" or f[1] == "442274" and row == "5931":
        ok("R3", f"worklist r{row} id {f[1]}")
    else:
        fail("R3", f"worklist r{row} unexpected id {f[1]}")
    if f[2] == keylo and f[3] == keyhi and f[4] == legal and f[5] == "14170":
        ok("R3", f"worklist r{row}: key {keylo}:{keyhi} legal {legal} class 14170")
    else:
        fail("R3", f"worklist r{row} facts {f[2:6]}")

# ---------------- R4: verdict re-derivation from raws ----------------
EXPECT = {
    5919: dict(nodes="30483305", second="15459509", tt="26289001",
               lo="1152921504606847009", legal="97"),
    5931: dict(nodes="31921560", second="16071825", tt="27727256",
               lo="1152921504606851104", legal="104"),
}
raws = {}
for row in (5919, 5931):
    for side in ("A", "B"):
        p = os.path.join(BAT, f"r{row}.third.{side}.{CAP}")
        line = rd(p).strip()
        raws[(row, side)] = line
        f = line.split(",")
        if len(f) != 15:
            fail("R4", f"r{row}{side}: {len(f)} fields != 15")
            continue
        e = EXPECT[row]
        checks = [
            (f[0] == "third", "prefix"),
            (f[1] == str(row), "row"),
            (f[2] == "5", "stones"),
            (f[3] == e["legal"], "legalA"),
            (f[4] == e["legal"], "legalB"),
            (f[5] == "1", "result=1"),
            (f[6] == e["nodes"], "nodes"),
            (f[7] == e["second"], "second"),
            (f[9] == e["lo"], "lo"),
            (f[10] == "68719476738", "hi"),
            (f[11] == "clean", "clean"),
            (f[12] == "quads=95670", "quads"),
            (f[13] == f"ttOverwrites={e['tt']}", "ttOverwrites"),
            (f[14] == "memoPower=22", "memoPower"),
        ]
        bad = [n for c, n in checks if not c]
        if bad:
            fail("R4", f"r{row}{side} bad fields {bad}: {line}")
        else:
            ok("R4", f"r{row}{side} re-derived: result=1 nodes={e['nodes']} "
                      f"second={e['second']} tt={e['tt']} clean")
        if int(e["nodes"]) >= CAP:
            fail("R4", f"r{row} nodes >= cap")
for row in (5919, 5931):
    fa = raws[(row, "A")].split(",")
    fb = raws[(row, "B")].split(",")
    na = ",".join(fa[0:8] + fa[9:])
    nb = ",".join(fb[0:8] + fb[9:])
    if na == nb:
        ok("R4", f"r{row} A/B node-identical (fields 1-8,10-, wallS excluded); "
                 f"walls {fa[8]}/{fb[8]} differ (load, allowed)")
    else:
        fail("R4", f"r{row} A/B mismatch:\n  {na}\n  {nb}")

# ---------------- R5: cross-kit identity vs 237th/239th ----------------
for row, ext, tag in ((5919, K237, "237th"), (5931, K239, "239th")):
    for side in ("A", "B"):
        pe = os.path.join(ext, f"r{row}.third.{side}.{CAP}")
        if not os.path.isfile(pe):
            fail("R5", f"published {tag} raw missing {pe}")
            continue
        fe = rd(pe).strip().split(",")
        fk = raws[(row, side)].split(",")
        ne = ",".join(fe[0:8] + fe[9:])
        nk = ",".join(fk[0:8] + fk[9:])
        if ne == nk:
            ok("R5", f"r{row}{side} node-identical to published {tag} kit raw "
                     f"(walls {fe[8]}/{fk[8]} differ, load, allowed)")
        else:
            fail("R5", f"r{row}{side} cross-kit mismatch vs {tag}:\n  pub {ne}\n  kit {nk}")

# ---------------- R6: 14170 lane gate re-derivation ----------------
GATE = {5919: ("1", "24981947"), 5931: ("1", "26656768")}
for row in (5919, 5931):
    d = rd(os.path.join(LANE, f"r{row}.done")).split()
    if len(d) == 3 and (d[0], d[1], d[2]) == (GATE[row][0], GATE[row][1], "30000000"):
        ok("R6", f"r{row}.done: gate {GATE[row][0]} @ {GATE[row][1]} @30M")
    else:
        fail("R6", f"r{row}.done unexpected: {d}")
    # 4/4 pp replays node-exact
    nodes = set()
    n_pp = 0
    for pp in (1, 2, 3, 4):
        p = os.path.join(LANE, f"r{row}.30000000.pp{pp}.out")
        rep = [ln for ln in rd(p).splitlines() if ln.startswith("replay,")]
        if len(rep) != 1:
            fail("R6", f"r{row} pp{pp}: {len(rep)} replay lines")
            continue
        f = rep[0].split(",")
        n_pp += 1
        nodes.add(f[7])
        if f[3] == EXPECT[row]["legal"] and f[6] == GATE[row][0]:
            pass
        else:
            fail("R6", f"r{row} pp{pp}: legal/result {f[3]}/{f[6]}")
        if f[9] == EXPECT[row]["lo"] and f[10] == "68719476738":
            pass
        else:
            fail("R6", f"r{row} pp{pp}: key {f[9]}:{f[10]}")
    if n_pp == 4 and len(nodes) == 1 and nodes == {GATE[row][1]}:
        ok("R6", f"r{row} gate 30M 4/4 pp replays node-exact @ {GATE[row][1]}")
    else:
        fail("R6", f"r{row} pp replays: n={n_pp} nodes={nodes}")
    # third.done indef + third A 15M/30M runlimit (prereg claims)
    td = rd(os.path.join(LANE, f"r{row}.third.done")).split()
    if td == ["0", "30000001", "30000000", "indef"]:
        ok("R6", f"r{row}.third.done: 0 30000001 30000000 indef (pre-battery state)")
    else:
        fail("R6", f"r{row}.third.done unexpected: {td}")
    for cap, second in (("15000000", "7687768" if row == 5919 else "7556348"),
                        ("30000000", "15222405" if row == 5919 else "15069742")):
        p = os.path.join(LANE, f"r{row}.third.A.{cap}")
        f = rd(p).strip().split(",")
        if f[5] == "0" and f[6] == str(int(cap) + 1) and f[7] == second and f[11] == "runlimit:cap":
            ok("R6", f"r{row} third A @{cap}: runlimit nodes={f[6]} second={second} (prereg claim)")
        else:
            fail("R6", f"r{row} third A @{cap}: {f[5:8]} {f[11]}")

# ---------------- R7: two-impl agreement ----------------
for row in (5919, 5931):
    third_v = raws[(row, "A")].split(",")[5]
    if third_v == GATE[row][0] == "1":
        ok("R7", f"r{row} two-impl agreement: third result=1 == gate WIN(1) "
                 f"(third {EXPECT[row]['nodes']} ~ "
                 f"{int(EXPECT[row]['nodes']) / int(GATE[row][1]):.2f}x gate {GATE[row][1]})")
    else:
        fail("R7", f"r{row} two-impl conflict: third {third_v} vs gate {GATE[row][0]}")

# ---------------- R8: battery.log consistency ----------------
log = rd(os.path.join(BAT, "battery.log"))
need_once = [
    "2026-12-08 23:17:49 BATTERY_START pid=1057 engine=08ea958ff59c3234 cap=60000000 rows=5919,5931 prereg=acc00d42",
    "2026-12-09 00:09:44 BATTERY_RESUME pid=936",
    "(claim 04f5c9e1 lineage acc00d42)",
    "2026-12-09 00:19:24 BATTERY_END",
]
for frag in need_once:
    if log.count(frag) == 1:
        ok("R8", f"log has exactly one: {frag[:64]}")
    else:
        fail("R8", f"log count({log.count(frag)}) != 1 for {frag!r}")
for pat, n in (("SKIP (done)", 3), ("BATTERY_START", 1), ("BATTERY_RESUME", 1),
               ("BATTERY_END", 1), ("done:", 4)):
    if log.count(pat) == n:
        ok("R8", f"log {pat!r} count == {n}")
    else:
        fail("R8", f"log {pat!r} count {log.count(pat)} != {n}")
# gen-1 done lines carry the exact verdict strings (head -c 120 truncation)
for row, side, ts in ((5919, "A", "23:26:59"), (5919, "B", "23:35:02"), (5931, "A", "23:44:07")):
    frag = f"{ts} r{row} {side} done: {raws[(row, side)]}"
    if frag[:120] in log:
        ok("R8", f"gen-1 {ts} r{row} {side} done line == raw (120-char truncation ok)")
    else:
        fail("R8", f"gen-1 r{row} {side} done line mismatch: {frag[:120]!r}")
frag = f"00:19:22 r5931 B done: {raws[(5931, 'B')]}"
if frag[:120] in log:
    ok("R8", "gen-2 00:19:22 r5931 B done line == raw (120-char truncation ok)")
else:
    fail("R8", f"gen-2 r5931 B done line mismatch: {frag[:120]!r}")
for row in (5919, 5931):
    for side in ("A", "B"):
        if f"r{row} {side}: {raws[(row, side)]}" in log:
            ok("R8", f"summary line r{row} {side} == raw")
        else:
            fail("R8", f"summary line r{row} {side} mismatch")
    exp = f"r{row} third pair node-identical (fields 1-8,10-): {EXPECT[row]['nodes'][:1]},{EXPECT[row]['nodes']}"
    # summary prints cut -f6,7 => "1,<nodes>"
    if f"r{row} third pair node-identical (fields 1-8,10-): 1,{EXPECT[row]['nodes']}" in log:
        ok("R8", f"summary r{row} pair-identical line verdict/nodes 1,{EXPECT[row]['nodes']}")
    else:
        fail("R8", f"summary r{row} pair line missing/mismatch")

# ---------------- R9: benign .err ----------------
for row in (5919, 5931):
    for side in ("A", "B"):
        p = os.path.join(BAT, f"r{row}.third.{side}.{CAP}.err")
        txt = rd(p)
        if all(("UNDICI-EHPA" in ln or "trace-warnings" in ln or not ln.strip())
               for ln in txt.splitlines()):
            ok("R9", f"r{row}{side}.err benign ({len(txt)} bytes)")
        else:
            fail("R9", f"r{row}{side}.err non-benign: {txt[:120]!r}")

# ---------------- R10: kit verify-output.txt as data ----------------
vo = rd(os.path.join(KIT, "scripts", "verify-output.txt"))
if "VERIFY_BAD=0" in vo and "FAIL" not in vo:
    ok("R10", "kit verify-output.txt reports VERIFY_BAD=0, no FAIL lines")
else:
    fail("R10", "kit verify-output.txt not clean")
# the kit verify output displays nodes, gate values and sidecar sizes only
# (second/ttOverwrites/quads are checked in V1-V4 gates, not printed as values)
for needle in ("30483305", "31921560", "24981947",
               "1152921504606847009:68719476738 legal 97",
               "1152921504606851104:68719476738 legal 104",
               "benign (177 bytes)", "benign (176 bytes)"):
    if needle in vo:
        ok("R10", f"kit verify-output carries re-derived fact {needle[:44]}")
    else:
        fail("R10", f"kit verify-output missing fact {needle[:44]}")
# the kit output displays the GATE pin value for r5931 (see R11)
if "@ 266656768" in vo:
    ok("R10", "kit verify-output V3 r5931 line displays pinned GATE value 266656768 (see R11 erratum)")
else:
    fail("R10", "kit verify-output r5931 gate display not found")

# ---------------- R11: ERRATUM - kit verify script GATE pin ----------------
vs = rd(os.path.join(KIT, "scripts", "verify-third60m-246th.py"))
import re
m = re.search(r"GATE = \{5919: \(1, (\d+)\), 5931: \(1, (\d+)\)\}", vs)
if m:
    g5919, g5931 = m.group(1), m.group(2)
    if g5919 == GATE[5919][1]:
        ok("R11", f"kit GATE pin r5919 == machine-derived {g5919}")
    else:
        fail("R11", f"kit GATE pin r5919 {g5919} != {GATE[5919][1]}")
    if g5931 == GATE[5931][1]:
        ok("R11", f"kit GATE pin r5931 == machine-derived {g5931}")
    else:
        # verdict-affecting? the script compares only gv (verdict); gn is display-only
        uses = re.search(r"gv, gn = GATE\[row\]", vs) and not re.search(r"gn ==|int\(gn\)", vs)
        if g5931 == "266656768" and uses:
            print(f"R11 ERRATUM (cosmetic, non-verdict-affecting): kit verify script "
                  f"GATE pin for r5931 nodes is {g5931}; machine-derived lane value is "
                  f"{GATE[5931][1]} (r5931.done + 4/4 pp replays). The script's comparison "
                  f"logic uses only the verdict field gv; gn appears solely in the ok/fail "
                  f"display string, so VERIFY_BAD=0 is unaffected. Echoed in "
                  f"verify-output.txt V3 r5931 line.")
            ok("R11", "erratum recorded: GATE r5931 display pin 266656768 vs true 26656768; logic unaffected")
        else:
            fail("R11", f"kit GATE pin r5931 {g5931} != {GATE[5931][1]} and usage unclear")
else:
    fail("R11", "GATE dict not found in kit verify script")

# ---------------- R12: prereg numeric claims vs lane raws ----------------
pr = rd(os.path.join(KIT, "prereg-2320z.md"))
claims = [
    ("WIN(1) @24,981,947", "r5919 gate"),
    ("WIN(1) @26,656,768", "r5931 gate"),
    ("nodes=15,000,001 second=7,687,768 @15M", "r5919 third 15M"),
    ("nodes=30,000,001 second=15,222,405 @30M", "r5919 third 30M"),
    ("second=7,556,348 @15M", "r5931 third 15M"),
    ("second=15,069,742 @30M", "r5931 third 30M"),
    ("1152921504606847009:68719476738, legal 97", "r5919 key"),
    ("1152921504606851104:68719476738, legal 104", "r5931 key"),
    ("0 30000001 30000000 indef", "r5919 third.done"),
]
for frag, what in claims:
    if frag in pr:
        ok("R12", f"prereg claim present and machine-agreed: {what} ({frag})")
    else:
        fail("R12", f"prereg claim missing: {what} ({frag})")
# prereg gate values must equal the lane-derived gates (comma-formatted)
if "@24,981,947" in pr and GATE[5919][1] == "24981947":
    ok("R12", "prereg r5919 gate value == lane raw (24,981,947)")
else:
    fail("R12", "prereg r5919 gate mismatch")
if "@26,656,768" in pr and GATE[5931][1] == "26656768":
    ok("R12", "prereg r5931 gate value == lane raw (26,656,768; note kit verify script pin typo in R11)")
else:
    fail("R12", "prereg r5931 gate mismatch")

# ---------------- R13: kit README numeric claims ----------------
rm = rd(os.path.join(KIT, "README.md"))
readme_claims = [
    ("result=1 @30,483,305, clean", "r5919 third"),
    ("result=1 @31,921,560, clean", "r5931 third"),
    ("result=1 @24,981,947", "r5919 gate"),
    ("result=1 @26,656,768", "r5931 gate"),
    ("r5919 545.94 A / 481.85 B", "r5919 walls"),
    ("542.62 A / 573.91 B", "r5931 walls"),
    ("26,289,001 for r5919, 27,727,256 for r5931", "ttOverwrites"),
    ("202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa", "worklist pin"),
    ("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998", "engine pin"),
]
for frag, what in readme_claims:
    if frag in rm:
        ok("R13", f"README claim present and machine-agreed: {what}")
    else:
        fail("R13", f"README claim missing: {what} ({frag[:40]}...)")
for row, side, wall in ((5919, "A", "545.94"), (5919, "B", "481.85"),
                        (5931, "A", "542.62"), (5931, "B", "573.91")):
    if raws[(row, side)].split(",")[8] == wall:
        ok("R13", f"README wall r{row}{side} {wall} == raw")
    else:
        fail("R13", f"README wall r{row}{side} != raw {raws[(row, side)].split(',')[8]}")
# README commit-time claims: 237th 18:54:26Z (erratum: API author=committer
# 18:54:19Z), 239th 19:46:34Z (API-exact), prereg 23:17:34Z (API-exact).
# Timeline claim (both kits precede the prereg) holds under either reading.
if "18:54:26Z" in rm:
    print("R13 ERRATUM (cosmetic): README cites 237th kit commit time 18:54:26Z; "
          "GitHub API author=committer date is 18:54:19Z (7s off). Does not affect "
          "the duplication timeline (still ~4.4h before prereg acc00d42 23:17:34Z).")
    ok("R13", "erratum recorded: README 237th commit time 18:54:26Z vs API 18:54:19Z")
else:
    fail("R13", "README 237th time claim not found")
if "19:46:34Z" in rm:
    ok("R13", "README 239th commit time 19:46:34Z == API committer date")
else:
    fail("R13", "README 239th time claim not found")

print(f"REPARSE_OK={N_OK} REPARSE_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
