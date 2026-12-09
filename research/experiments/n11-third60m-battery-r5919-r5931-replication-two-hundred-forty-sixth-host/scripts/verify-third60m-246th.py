#!/usr/bin/env python3
"""verify-third60m-246th.py -- independent re-parse and verification of the
r5919/r5931 third-60M replication battery (acc00d42 prereg, 246th host kit).

Re-derives everything from this kit's files alone:
  V1  output line well-formedness + facts agreement (key/legal vs pinned row facts)
  V2  A/B pair node-identity per row (fields 1-8,10-, wallS excluded)
  V3  verdict/nodes/status gates (result in {1,2}, clean, nodes < 60M cap)
  V4  cross-kit node-identity vs the published 237th (r5919) and 239th (r5931)
      host-kit outputs on main (expected field strings pinned below, fetched
      from latest main at kit-build time 2026-12-09 ~00:2xZ)
  V5  benign stderr sidecars (UNDICI experimental-warning only, 0-byte allowed)
  V6  battery.log consistency (single START 23:17:49Z prior generation,
      RESUME 00:09:44Z this generation, 3 SKIP lines, 4 done lines,
      summary block, single BATTERY_END)

Exit code 0 iff VERIFY_BAD == 0. Standard 11x11 empty board: UNKNOWN.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
OUT = os.path.join(KIT, "output")
CAP = 60000000
BAD = 0


def fail(gate, msg):
    global BAD
    BAD += 1
    print(f"{gate} FAIL: {msg}")


def ok(gate, msg):
    print(f"{gate} ok: {msg}")


# pinned row facts (probe worklist sha 202992f5434aeeaa..., class 14170)
FACTS = {
    5919: ("1152921504606847009", "68719476738", 97),
    5931: ("1152921504606851104", "68719476738", 104),
}

# published cross-kit expectations (fields 1-8,10-; wallS field 9 excluded),
# fetched from latest main 2026-12-09 ~00:2xZ:
#   237th kit 59b7128c output/r5919.third.{A,B}.60000000
#   239th kit 69f265d7 output/r5931.third.{A,B}.60000000
XKIT = {
    (5919, "A"): "third,5919,5,97,97,1,30483305,15459509,1152921504606847009,68719476738,clean,quads=95670,ttOverwrites=26289001,memoPower=22",
    (5931, "A"): "third,5931,5,104,104,1,31921560,16071825,1152921504606851104,68719476738,clean,quads=95670,ttOverwrites=27727256,memoPower=22",
}
# published gate verdicts (14170 lane record, preverify 8da547d8):
GATE = {5919: (1, 24981947), 5931: (1, 266656768)}

raws = {}
for row in (5919, 5931):
    for side in ("A", "B"):
        path = os.path.join(OUT, f"r{row}.third.{side}.{CAP}")
        if not os.path.isfile(path) or os.path.getsize(path) == 0:
            fail("V1", f"missing/empty {path}")
            continue
        with open(path, "r", errors="replace") as f:
            line = f.read().strip()
        raws[(row, side)] = line
        fields = line.split(",")
        if len(fields) != 15:
            fail("V1", f"r{row}{side}: field count {len(fields)} != 15")
            continue
        lo, hi, legal = FACTS[row]
        checks = [
            (fields[0] == "third", "prefix"),
            (fields[1] == str(row), "row"),
            (fields[2] == "5", "stones"),
            (fields[3] == str(legal), "legalA"),
            (fields[4] == str(legal), "legalB"),
            (fields[5] in ("1", "2"), "verdict"),
            (fields[9] == lo, "lo"),
            (fields[10] == hi, "hi"),
            (fields[11] == "clean", "status"),
            (fields[12] == "quads=95670", "quads"),
            (fields[14] == "memoPower=22", "memoPower"),
        ]
        bad = [name for cond, name in checks if not cond]
        if bad:
            fail("V1", f"r{row}{side}: bad fields {bad}")
        else:
            ok("V1", f"r{row}{side} well-formed, facts agree (key {lo}:{hi} legal {legal})")

# V2 pair identity
for row in (5919, 5931):
    a = raws.get((row, "A"))
    b = raws.get((row, "B"))
    if a is None or b is None:
        fail("V2", f"r{row}: missing side(s)")
        continue
    fa = ",".join(a.split(",")[0:8] + a.split(",")[9:])
    fb = ",".join(b.split(",")[0:8] + b.split(",")[9:])
    if fa == fb:
        ok("V2", f"r{row} A/B node-identical (fields 1-8,10-), wallS excluded")
    else:
        fail("V2", f"r{row} pair mismatch:\n  A {fa}\n  B {fb}")

# V3 verdict/nodes/status
for row in (5919, 5931):
    a = raws.get((row, "A"))
    if a is None:
        continue
    f = a.split(",")
    verdict, nodes = int(f[5]), int(f[6])
    if nodes < CAP and f[11] == "clean":
        ok("V3", f"r{row} decisive result={verdict} nodes={nodes} < cap {CAP}, clean")
    else:
        fail("V3", f"r{row} non-decisive or unclean: result={verdict} nodes={nodes} status={f[11]}")
    gv, gn = GATE[row]
    if verdict == gv:
        ok("V3", f"r{row} two-impl agreement: third result={verdict} matches published gate WIN({gv}) @ {gn}")
    else:
        fail("V3", f"r{row} TWO-IMPL CONFLICT: third {verdict} vs gate {gv}")

# V4 cross-kit identity
for (row, side), expect in XKIT.items():
    got = raws.get((row, side))
    if got is None:
        fail("V4", f"r{row}{side}: missing raw")
        continue
    got_nw = ",".join(got.split(",")[0:8] + got.split(",")[9:])
    if got_nw == expect:
        ok("V4", f"r{row}{side} node-identical to published kit raw (237th/239th), wallS excluded")
    else:
        fail("V4", f"r{row}{side} cross-kit mismatch:\n  kit {got_nw}\n  pub {expect}")
# B sides must match the published B sides too (node fields; wall differs)
XPUB_B = {
    5919: "third,5919,5,97,97,1,30483305,15459509,1152921504606847009,68719476738,clean,quads=95670,ttOverwrites=26289001,memoPower=22",
    5931: "third,5931,5,104,104,1,31921560,16071825,1152921504606851104,68719476738,clean,quads=95670,ttOverwrites=27727256,memoPower=22",
}
for row, expect in XPUB_B.items():
    got = raws.get((row, "B"))
    if got is None:
        continue
    got_nw = ",".join(got.split(",")[0:8] + got.split(",")[9:])
    if got_nw == expect:
        ok("V4", f"r{row}B node-identical to published kit B raw, wallS excluded")
    else:
        fail("V4", f"r{row}B cross-kit mismatch:\n  kit {got_nw}\n  pub {expect}")

# V5 benign stderr
for row in (5919, 5931):
    for side in ("A", "B"):
        p = os.path.join(OUT, f"r{row}.third.{side}.{CAP}.err")
        if not os.path.isfile(p):
            fail("V5", f"missing {p}")
            continue
        with open(p, "r", errors="replace") as f:
            txt = f.read()
        allowed = all(
            ("UNDICI-EHPA" in ln or "trace-warnings" in ln or ln.strip() == "")
            for ln in txt.splitlines()
        )
        if allowed:
            ok("V5", f"r{row}{side}.err benign ({len(txt)} bytes)")
        else:
            fail("V5", f"r{row}{side}.err non-benign content: {txt[:200]!r}")

# V6 battery log consistency
logp = os.path.join(OUT, "battery.log")
with open(logp, "r", errors="replace") as f:
    log = f.read()
need = [
    "BATTERY_START pid=1057 engine=08ea958ff59c3234 cap=60000000 rows=5919,5931 prereg=acc00d42",
    "23:26:59 r5919 A done:",
    "23:35:02 r5919 B done:",
    "23:44:07 r5931 A done:",
    "BATTERY_RESUME pid=936",
    "claim 04f5c9e1 lineage acc00d42",
    "00:09:45 r5919 A SKIP (done)",
    "00:09:45 r5919 B SKIP (done)",
    "00:09:45 r5931 A SKIP (done)",
    "r5931 B done:",
    "third-60m summary (r5919, r5931)",
    "r5919 third pair node-identical",
    "r5931 third pair node-identical",
    "BATTERY_END",
]
for frag in need:
    if frag in log:
        ok("V6", f"log contains {frag[:60]!r}")
    else:
        fail("V6", f"log missing {frag!r}")
if log.count("BATTERY_START") != 1 or log.count("BATTERY_END") != 1 or log.count("BATTERY_RESUME") != 1:
    fail("V6", "START/RESUME/END multiplicity wrong")
else:
    ok("V6", "exactly one START, one RESUME (this generation), one END")

# engine pin
eng = os.path.join(HERE, "third_impl.js")
h = hashlib.sha256(open(eng, "rb").read()).hexdigest()
if h == "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998":
    ok("PIN", "third_impl.js sha256 matches fleet pin 08ea958ff59c3234...")
else:
    fail("PIN", f"engine sha mismatch {h}")

print(f"VERIFY_BAD={BAD}")
sys.exit(0 if BAD == 0 else 1)
