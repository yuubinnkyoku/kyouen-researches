#!/usr/bin/env python3
"""xcheck_r2464duppin.py -- INDEPENDENT third-party xcheck of the
r2464 dup-pin side kit (research/experiments/n11-r2464-duppin-side-1315z-20261214,
commit c30db15b, published by the parallel 1315z session).

Written by the cross-lane xcheck session (1320z third-party). This is a
deliberately independent reimplementation: it does NOT reuse the published
verifier's logic. Every expected value below was re-derived by this session
from primary sources:

  - dup key: the PINNED probe worklist (sha256
    202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa),
    lines 1431 (r1430) and 2465 (r2464), read directly from the lane mount.
  - r1430 ARMED ledger values: the 167th-class5160 lane mount primary raws
    (_n11-167th-class5160-lane/output/r1430.*): gate 4/4 WIN(1) @3,826,299
    @15M node-exact, third A/B pair 1 @4,445,847 @15M pair-identical,
    secondary 2,400,744, clean, ttOverwrites 526,125, quads 95670,
    memoPower 22.
  - 92nd host duplicate-key map on main (commit 27f37f90, published
    2026-12-03): group 1153485622791372800,128,2,1430:5160;2464:6239,0,,
    (reference/dupkey-map-r445end-hit.txt, verbatim).
  - claim ordering: claim commit ce0d115d published 2026-12-14T13:08:42Z
    (before measurement start 13:09:17Z per the kit measure.log).
  - binary/third pins: host_bin 36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
    third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.

Usage: xcheck_r2464duppin.py <kit-dir> <pinned-worklist.csv> <lane5160-output-dir> [bank-dir]
Prints XCHECK_R2464DUPPIN_OK checks=<n> BAD=0 on success; BAD lines + exit 1
otherwise. DOC-NOTE lines are non-blocking documentation findings.
"""
import hashlib
import os
import re
import sys

WORKLIST_SHA256 = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
BIN_PIN = "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb"
TJS_PIN = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
LO = "1153485622791372800"
HI = "128"
LEGAL = "84"
S5_INDEX = "193748"
# r1430 ledger (167th-class5160 lane mount, independently read by this session)
R1430_GATE_NODES = "3826299"
R1430_GATE_RESULT = "1"
R1430_THIRD_NODES = "4445847"
R1430_THIRD_RESULT = "1"
R1430_TTOW = "526125"
R1430_QUADS = "95670"
R1430_MEMO = "22"
R1430_SECONDARY = "2400744"
# claim commit ce0d115d author date (fetched from main by this session)
CLAIM_COMMIT_DATE = "2026-12-14T13:08:42Z"
# 92nd host duplicate-key map hit (reference/dupkey-map-r445end-hit.txt)
MAP_HIT = "1153485622791372800,128,2,1430:5160;2464:6239,0,,"


def main():
    kit = sys.argv[1]
    worklist = sys.argv[2]
    lane_out = sys.argv[3]
    bank = sys.argv[4] if len(sys.argv) > 4 else None
    checks = 0
    bad = []
    notes = []

    def ok(cond, label):
        nonlocal checks
        checks += 1
        if not cond:
            bad.append(label)

    def note(cond, label):
        # non-blocking documentation finding
        nonlocal checks
        checks += 1
        if not cond:
            notes.append(label)

    def rd(p):
        with open(p, "rb") as f:
            return f.read()

    def rdt(p):
        return rd(p).decode("utf-8")

    def sha(p):
        return hashlib.sha256(rd(p)).hexdigest()

    # ---- X1: transport (kit bytes vs published MANIFEST-sha256) ----
    man = rdt(os.path.join(kit, "MANIFEST-sha256")).strip().split("\n")
    for line in man:
        h, rel = line.split(None, 1)
        p = os.path.join(kit, rel)
        ok(os.path.isfile(p), f"X1 present {rel}")
        ok(sha(p) == h, f"X1 sha256 {rel}")

    # ---- X2: dup key re-derived from the PINNED worklist (lane mount) ----
    ok(sha(worklist) == WORKLIST_SHA256, "X2 pinned worklist sha256")
    wl_lines = rdt(worklist).strip().split("\n")
    ok(len(wl_lines) >= 2465, "X2 worklist has >=2465 lines")
    # worklist rows are 1-based data rows after the header; r1430 is data row
    # 1430 => file line 1431; r2464 is data row 2464 => file line 2465.
    r1430_line = wl_lines[1430]
    r2464_line = wl_lines[2464]
    f1430 = r1430_line.split(",")
    f2464 = r2464_line.split(",")
    ok(f1430[0] == "1430" and f2464[0] == "2464", "X2 row ids 1430/2464 at lines 1431/2465")
    ok(f1430[1] == S5_INDEX and f2464[1] == S5_INDEX, "X2 same s5_index 193748")
    ok(f1430[2] == LO and f1430[3] == HI and f1430[4] == LEGAL, "X2 r1430 key/legal from pinned worklist")
    ok(f2464[2] == LO and f2464[3] == HI and f2464[4] == LEGAL, "X2 r2464 key/legal from pinned worklist")
    ok(f1430[1:5] == f2464[1:5], "X2 dup key identical (s5_index,lo,hi,legal)")
    ok(f1430[5] == "5160", "X2 r1430 serving class 5160")
    ok(f2464[5] == "6239", "X2 r2464 serving class 6239")
    # kit's worklist excerpt must be byte-identical to the pinned worklist lines
    kit_wl = rdt(os.path.join(kit, "input/worklist-lines-r1430-r2464.txt")).strip().split("\n")
    ok(len(kit_wl) == 3, "X2 kit worklist excerpt has header+2 rows")
    ok(kit_wl[1] == r1430_line, "X2 kit excerpt r1430 row byte-identical to pinned worklist")
    ok(kit_wl[2] == r2464_line, "X2 kit excerpt r2464 row byte-identical to pinned worklist")
    ok(kit_wl[0] == wl_lines[0], "X2 kit excerpt header byte-identical")

    # ---- X2b: 92nd host duplicate-key map agreement (reference hit) ----
    ref = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "reference", "dupkey-map-r445end-hit.txt")
    ok(os.path.isfile(ref), "X2b reference map hit file present")
    hit_lines = [l for l in rdt(ref).strip().split("\n")
                 if l.startswith("1153485622791372800,")]
    ok(hit_lines == [MAP_HIT], "X2b map hit line verbatim (1430:5160;2464:6239)")
    ok("1430:5160" in MAP_HIT and "2464:6239" in MAP_HIT, "X2b map membership agrees with worklist re-derivation")

    # ---- X3: input CSV derived from the pinned worklist row ----
    incsv = rdt(os.path.join(kit, "input/r2464.input.csv"))
    ok(incsv == f"target,0,5,{LO},{HI},{LEGAL},0,0,0,0,0\n", "X3 input csv exact bytes")
    ok(len(incsv.strip().split(",")) == 11, "X3 input csv 11 fields")
    # byte-identity with the lane's r1430 input (same key => same input line)
    lane_in = os.path.join(os.path.dirname(lane_out), "input", "r1430.input.csv")
    ok(os.path.isfile(lane_in), "X3 lane r1430.input.csv present")
    ok(rd(lane_in) == rd(os.path.join(kit, "input/r2464.input.csv")),
       "X3 kit input csv byte-identical to lane r1430 input csv (dup-key witness)")

    # ---- X4: gate raws, per-pass field-by-field vs r1430 lane ledger ----
    # lane-side ARMED values first (primary source, independent of the kit)
    lane_done = rdt(os.path.join(lane_out, "r1430.done"))
    ok(lane_done == f"{R1430_GATE_RESULT} {R1430_GATE_NODES} 15000000\n",
       "X4 lane r1430.done == WIN(1) @3826299 @15M (ARMED source)")
    lane_pp = []
    for i in (1, 2, 3, 4):
        p = os.path.join(lane_out, f"r1430.15000000.pp{i}.out")
        repl = [l for l in rdt(p).split("\n") if l.startswith("replay,")]
        ok(len(repl) == 1, f"X4 lane r1430 pp{i} exactly one replay line")
        f = repl[0].split(",")
        ok(f[6] == R1430_GATE_RESULT and f[7] == R1430_GATE_NODES,
           f"X4 lane r1430 pp{i} result/nodes == ledger")
        lane_pp.append(",".join(f[3:8]))
    ok(len(set(lane_pp)) == 1, "X4 lane r1430 gate 4/4 node-exact (ARMED source)")
    ok(lane_pp[0] == f"{LEGAL},0,15000000,{R1430_GATE_RESULT},{R1430_GATE_NODES}",
       "X4 lane r1430 gate fields4-8 string")

    per_pass = []
    for i in (1, 2, 3, 4):
        p = os.path.join(kit, f"output/r2464.15000000.pp{i}.out")
        txt = rdt(p)
        repl = [l for l in txt.split("\n") if l.startswith("replay,")]
        ok(len(repl) == 1, f"X4 kit pp{i} exactly one replay line")
        f = repl[0].split(",")
        ok(f[0] == "replay", f"X4 kit pp{i} prefix")
        ok(f[1] == "0", f"X4 kit pp{i} id=0")
        ok(f[2] == "5", f"X4 kit pp{i} stones=5")
        ok(f[3] == LEGAL, f"X4 kit pp{i} legal=84 (== worklist legal)")
        ok(f[4] == "0", f"X4 kit pp{i} is_or=0")
        ok(f[5] == "15000000", f"X4 kit pp{i} budget=15M")
        ok(f[6] == R1430_GATE_RESULT, f"X4 kit pp{i} result=1 == r1430 lane ledger WIN(1)")
        ok(f[7] == R1430_GATE_NODES, f"X4 kit pp{i} nodes=3826299 == r1430 lane ledger gate nodes")
        ok(re.fullmatch(r"\d+(\.\d+)?", f[8]) is not None, f"X4 kit pp{i} wall_s numeric")
        ok(f[9] == LO and f[10] == HI, f"X4 kit pp{i} key lo/hi == pinned worklist key")
        ok("# replay_done rows=1" in txt, f"X4 kit pp{i} replay_done rows=1 marker")
        ok(rd(os.path.join(kit, f"output/r2464.15000000.pp{i}.err")) == b"", f"X4 kit pp{i} empty stderr")
        per_pass.append(",".join(f[3:8]))
    ok(len(set(per_pass)) == 1, "X4 kit gate 4/4 node-exact (fields 4-8 identical)")
    ok(per_pass[0] == f"{LEGAL},0,15000000,{R1430_GATE_RESULT},{R1430_GATE_NODES}",
       "X4 kit gate fields4-8 == r1430 lane ledger string (dup pin reproduced)")
    ok(per_pass == lane_pp, "X4 kit gate == lane gate on fields 4-8 (cross-context node-exact)")

    # ---- X5: third pair vs r1430 lane ledger, A/B identity excluding wallS ----
    lane_ta = rdt(os.path.join(lane_out, "r1430.third.A.15000000")).strip().split(",")
    lane_tb = rdt(os.path.join(lane_out, "r1430.third.B.15000000")).strip().split(",")
    lane_done3 = rdt(os.path.join(lane_out, "r1430.third.done"))
    ok(lane_done3 == f"{R1430_THIRD_RESULT} {R1430_THIRD_NODES} 15000000 pair-identical\n",
       "X5 lane r1430.third.done == pair 1 @4445847 (ARMED source)")
    ok(lane_ta[5] == R1430_THIRD_RESULT and lane_ta[6] == R1430_THIRD_NODES,
       "X5 lane r1430 third.A result/nodes == ledger")
    ok(lane_ta[7] == R1430_SECONDARY, "X5 lane r1430 third.A secondary == 2400744")
    ok(lane_ta[13] == f"ttOverwrites={R1430_TTOW}", "X5 lane r1430 third.A ttOverwrites == 526125")

    def third_row(side):
        return rdt(os.path.join(kit, f"output/r2464.third.{side}.15000000")).strip().split(",")

    ta, tb = third_row("A"), third_row("B")
    for name, t in (("A", ta), ("B", tb)):
        ok(t[0] == "third", f"X5 third.{name} prefix")
        ok(t[1] == "2464", f"X5 third.{name} row id 2464")
        ok(t[2] == "5", f"X5 third.{name} stones=5")
        ok(t[3] == LEGAL and t[4] == LEGAL, f"X5 third.{name} legal fields 84/84")
        ok(t[5] == R1430_THIRD_RESULT, f"X5 third.{name} result=1 == r1430 lane ledger")
        ok(t[6] == R1430_THIRD_NODES, f"X5 third.{name} nodes=4445847 == r1430 lane ledger third nodes")
        ok(t[7] == R1430_SECONDARY, f"X5 third.{name} secondary count 2400744 == lane ledger")
        ok(re.fullmatch(r"\d+(\.\d+)?", t[8]) is not None, f"X5 third.{name} wallS numeric")
        ok(t[9] == LO and t[10] == HI, f"X5 third.{name} key lo/hi")
        ok(t[11] == "clean", f"X5 third.{name} clean marker")
        ok(t[12] == f"quads={R1430_QUADS}", f"X5 third.{name} quads=95670 == lane ledger")
        ok(t[13] == f"ttOverwrites={R1430_TTOW}", f"X5 third.{name} ttOverwrites=526125 == lane ledger")
        ok(t[14] == f"memoPower={R1430_MEMO}", f"X5 third.{name} memoPower=22")
    # A/B identical on all fields except wallS (field 9, 1-based)
    ok(len(ta) == len(tb), "X5 third A/B same field count")
    diff = [idx for idx in range(min(len(ta), len(tb))) if ta[idx] != tb[idx]]
    ok(diff == [8], f"X5 third A/B differ ONLY in wallS (field 9); actual diff fields: {diff}")
    # cross-row: kit third == lane third modulo row id (field 2) and wallS (field 9)
    ok(ta[2:8] + ta[9:] == lane_ta[2:8] + lane_ta[9:],
       "X5 cross-row third ledger: kit r2464 == lane r1430 modulo row id (wallS excluded)")
    # kit witness file byte-identity to the lane primary
    wit = rd(os.path.join(kit, "input/r1430.third.A.15000000.witness"))
    ok(wit == rd(os.path.join(lane_out, "r1430.third.A.15000000")),
       "X5 kit witness byte-identical to lane r1430.third.A.15000000 (primary)")

    # ---- X6: markers ----
    ok(rdt(os.path.join(kit, "output/r2464.done")) == f"{R1430_GATE_RESULT} {R1430_GATE_NODES} 15000000\n",
       "X6 r2464.done marker == gate result/nodes/budget")
    ok(rdt(os.path.join(kit, "output/r2464.done")) == lane_done,
       "X6 r2464.done byte-identical to lane r1430.done (dup pin)")
    ok(rdt(os.path.join(kit, "output/r2464.third.done"))
       == f"{R1430_THIRD_RESULT} {R1430_THIRD_NODES} 15000000 pair-identical\n",
       "X6 r2464.third.done marker")
    ok(rdt(os.path.join(kit, "output/r2464.third.done")) == lane_done3,
       "X6 r2464.third.done byte-identical to lane r1430.third.done (dup pin)")
    ok(rdt(os.path.join(kit, "output/r2464.gate.fields4-8")).strip()
       == f"{LEGAL},0,15000000,{R1430_GATE_RESULT},{R1430_GATE_NODES}",
       "X6 gate.fields4-8 file")

    # ---- X7: measure.log hygiene + claim-before-measure ordering ----
    log = rdt(os.path.join(kit, "output/measure.log"))
    m = re.search(r"^(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}:\d{2}) R2464_START pid=(\d+) bin=(\w{16}) third=(\w{16})",
                  log, re.M)
    ok(m is not None, "X7 START line shape (date time pid bin third)")
    if m:
        start_dt = m.group(1) + "T" + m.group(2) + "Z"
        ok(start_dt > CLAIM_COMMIT_DATE,
           f"X7 measurement START {start_dt} strictly after claim commit {CLAIM_COMMIT_DATE}")
        ok(m.group(4) == BIN_PIN[:16] and m.group(5) == TJS_PIN[:16],
           "X7 START line pin prefixes == fleet pins")
    ok("r2464 15M 4/4 node-exact result=1 nodes=3826299" in log, "X7 gate log line carries ledger values")
    ok("r2464 third pair node-identical cap=15000000 result=1 nodes=4445847" in log,
       "X7 third log line carries ledger values")
    ok("R2464_DONE" in log, "X7 DONE line present")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH", "PIN_FAIL"):
        ok(tok not in log, f"X7 no {tok} in measure.log")
    # timeline plausibility: gate wall sum ~ gate-line delta, third wall sum ~ third delta
    times = re.findall(r"^(?:\d{4}-\d{2}-\d{2} )?(\d{2}:\d{2}:\d{2})", log, re.M)
    ok(len(times) == 4, "X7 four timestamped lines")
    if len(times) == 4:
        def secs(t):
            h, mi, s = t.split(":")
            return int(h) * 3600 + int(mi) * 60 + int(s)
        t0, t1, t2, t3 = (secs(t) for t in times)
        ok(t0 < t1 <= t2 <= t3, "X7 timestamps monotonic")
        gate_wall = sum(float(rdt(os.path.join(kit, f"output/r2464.15000000.pp{i}.out")).strip().split("\n")[2].split(",")[8]) for i in (1, 2, 3, 4))
        ok(t1 - t0 >= gate_wall, f"X7 gate span {t1-t0}s >= sum of pass wall_s {gate_wall:.0f}s")
        third_wall = float(ta[8]) + float(tb[8])
        ok(t2 - t1 >= third_wall, f"X7 third span {t2-t1}s >= sum of A/B wallS {third_wall:.1f}s")

    # ---- X8: driver disclosure sanity (hardening, pins, caps, protocol) ----
    drv = rdt(os.path.join(kit, "scripts/measure_r2464.sh"))
    ok("--exact-replay-budget=15000000" in drv, "X8 driver 15M gate budget")
    ok("--cap=15000000" in drv, "X8 driver 15M third cap")
    ok("--lo=1153485622791372800 --hi=128 --stones=5 --legal=84 --row=2464" in drv,
       "X8 driver third args (key/stones/legal/row from pinned worklist)")
    ok("HARD_ERROR" in drv, "X8 driver empty-output hardening present (1215z lesson)")
    ok("never an INDET" in drv, "X8 driver INDET-never comment")
    ok(BIN_PIN in drv, "X8 driver BIN pin")
    ok(TJS_PIN in drv, "X8 driver TJS pin")
    ok("NOT consumed" in drv, "X8 driver verdicts-not-consumed disclosure")
    ok("nice -n 19" in drv, "X8 driver nice 19 (shared-server etiquette)")
    ok("167th-class5160" in drv, "X8 driver ARMED source = 167th-class5160 lane mount")

    # ---- X9: bank provenance (kit outputs byte-identical to the bank dir) ----
    if bank:
        for f in ["measure.log", "r2464.done", "r2464.gate.fields4-8", "r2464.third.done",
                  "r2464.15000000.pp1.out", "r2464.15000000.pp2.out",
                  "r2464.15000000.pp3.out", "r2464.15000000.pp4.out",
                  "r2464.third.A.15000000", "r2464.third.B.15000000"]:
            ok(rd(os.path.join(bank, f)) == rd(os.path.join(kit, "output", f)),
               f"X9 bank provenance byte-identical: {f}")

    # ---- X10: documentation notes (non-blocking) ----
    readme = rdt(os.path.join(kit, "README.md"))
    note(not re.search(r"checks=45 BAD=0", readme),
         "README states 'R2464DUPPIN_OK checks=45' but the published "
         "verifier and both published run files say checks=75 (stale count, "
         "doc-only, no impact on any verified claim)")
    ok("r2464 == r1430" in readme or "r2464==r1430" in readme.replace(" ", ""),
       "X10 README states the dup pin")
    ok("UNKNOWN" in readme, "X10 README epistemic state keeps 11x11 UNKNOWN")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"XCHECK_R2464DUPPIN_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    for n in notes:
        print("DOC-NOTE", n)
    print(f"XCHECK_R2464DUPPIN_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
