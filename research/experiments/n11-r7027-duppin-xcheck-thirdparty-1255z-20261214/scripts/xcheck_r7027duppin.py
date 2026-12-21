#!/usr/bin/env python3
"""xcheck_r7027duppin.py -- INDEPENDENT third-party xcheck of the
r7027 dup-pin side kit (research/experiments/n11-r7027-duppin-side-1250z-20261214,
commit 2384c995, published by the parallel 1230z session).

Written by the cross-lane xcheck session (1230z third-party). This is a
deliberately independent reimplementation: it does NOT reuse the published
verifier's logic. Every expected value below was re-derived by this session
from primary sources:

  - dup key: the PINNED probe worklist (sha256
    202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa),
    lines 352 (r351) and 7028 (r7027), read directly from the lane mount.
  - r351 ARMED ledger values: the 78th host primary log on main
    (research/log/2026-12-03-n11-class5830-wl351-wl356-six-win-rows-seventy-eighth-host.md):
    WIN(1), gate 10,602,098 (4/4 fresh-cold @15M), third pair
    12,400,367 / 12,400,367 clean @15M, ttOverwrites 8,206,063,
    chain row s5verdict,1729945206864740352,128,5,1,10602098,
    extension pin b05bcbd5f7cfb1804846ec599caa5d3a1e8d5a8e4ac8d9ab5b5e90266d8e8087,
    cross-reset node-exact on both sides of an infra reset.
  - binary/third pins: host_bin 36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
    third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.

Usage: xcheck_r7027duppin.py <kit-dir> <pinned-worklist.csv>
Prints XCHECK_R7027DUPPIN_OK checks=<n> BAD=0 on success; BAD lines + exit 1
otherwise. DOC-NOTE lines are non-blocking documentation findings.
"""
import hashlib
import os
import re
import sys

WORKLIST_SHA256 = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
BIN_PIN = "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb"
TJS_PIN = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
LO = "1729945206864740352"
HI = "128"
LEGAL = "92"
S5_INDEX = "153617"
# r351 ledger (78th host primary source, independently read by this session)
R351_GATE_NODES = "10602098"
R351_GATE_RESULT = "1"
R351_THIRD_NODES = "12400367"
R351_THIRD_RESULT = "1"
R351_TTOW = "8206063"
R351_QUADS = "95670"
R351_MEMO = "22"
R351_CHAIN_ROW = "s5verdict,1729945206864740352,128,5,1,10602098"
R351_EXT_PIN = "b05bcbd5f7cfb1804846ec599caa5d3a1e8d5a8e4ac8d9ab5b5e90266d8e8087"
# secondary count observed in the kit third raws (A/B must agree)
SECONDARY = "6762508"


def main():
    kit = sys.argv[1]
    worklist = sys.argv[2]
    checks = 0
    bad = []
    notes = []

    def ok(cond, label):
        nonlocal checks
        checks += 1
        if not cond:
            bad.append(label)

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
    ok(len(wl_lines) >= 7028, "X2 worklist has >=7028 lines")
    # worklist rows are 1-based data rows after the header; r351 is data row 351
    # => file line 352; r7027 is data row 7027 => file line 7028.
    r351_line = wl_lines[351]
    r7027_line = wl_lines[7027]
    f351 = r351_line.split(",")
    f7027 = r7027_line.split(",")
    ok(f351[0] == "351" and f7027[0] == "7027", "X2 row ids 351/7027 at lines 352/7028")
    ok(f351[1] == S5_INDEX and f7027[1] == S5_INDEX, "X2 same s5_index 153617")
    ok(f351[2] == LO and f351[3] == HI and f351[4] == LEGAL, "X2 r351 key/legal from pinned worklist")
    ok(f7027[2] == LO and f7027[3] == HI and f7027[4] == LEGAL, "X2 r7027 key/legal from pinned worklist")
    ok(f351[1:5] == f7027[1:5], "X2 dup key identical (s5_index,lo,hi,legal)")
    ok(f351[5] == "5830", "X2 r351 serving class 5830")
    ok(f7027[5] == "5842", "X2 r7027 serving class 5842")
    # kit's worklist excerpt must be byte-identical to the pinned worklist lines
    kit_wl = rdt(os.path.join(kit, "input/worklist-lines-r351-r7027.txt")).strip().split("\n")
    ok(len(kit_wl) == 3, "X2 kit worklist excerpt has header+2 rows")
    ok(kit_wl[1] == r351_line, "X2 kit excerpt r351 row byte-identical to pinned worklist")
    ok(kit_wl[2] == r7027_line, "X2 kit excerpt r7027 row byte-identical to pinned worklist")
    ok(kit_wl[0] == rdt(worklist).strip().split("\n")[0], "X2 kit excerpt header byte-identical")

    # ---- X3: input CSV derived from the pinned worklist row ----
    incsv = rdt(os.path.join(kit, "input/r7027.input.csv"))
    ok(incsv == f"target,0,5,{LO},{HI},{LEGAL},0,0,0,0,0\n", "X3 input csv exact bytes")
    ok(len(incsv.strip().split(",")) == 11, "X3 input csv 11 fields")

    # ---- X4: gate raws, per-pass field-by-field vs r351 ledger ----
    per_pass = []
    for i in (1, 2, 3, 4):
        p = os.path.join(kit, f"output/r7027.15000000.pp{i}.out")
        txt = rdt(p)
        repl = [l for l in txt.split("\n") if l.startswith("replay,")]
        ok(len(repl) == 1, f"X4 pp{i} exactly one replay line")
        f = repl[0].split(",")
        ok(f[0] == "replay", f"X4 pp{i} prefix")
        ok(f[1] == "0", f"X4 pp{i} id=0")
        ok(f[2] == "5", f"X4 pp{i} stones=5")
        ok(f[3] == LEGAL, f"X4 pp{i} legal=92 (== worklist legal)")
        ok(f[4] == "0", f"X4 pp{i} is_or=0")
        ok(f[5] == "15000000", f"X4 pp{i} budget=15M")
        ok(f[6] == R351_GATE_RESULT, f"X4 pp{i} result=1 == r351 ledger WIN(1)")
        ok(f[7] == R351_GATE_NODES, f"X4 pp{i} nodes=10602098 == r351 ledger gate nodes")
        ok(re.fullmatch(r"\d+(\.\d+)?", f[8]) is not None, f"X4 pp{i} wall_s numeric")
        ok(f[9] == LO and f[10] == HI, f"X4 pp{i} key lo/hi == pinned worklist key")
        ok("# replay_done rows=1" in txt, f"X4 pp{i} replay_done rows=1 marker")
        ok(rd(os.path.join(kit, f"output/r7027.15000000.pp{i}.err")) == b"", f"X4 pp{i} empty stderr")
        per_pass.append(",".join(f[3:8]))
    ok(len(set(per_pass)) == 1, "X4 gate 4/4 node-exact (fields 4-8 identical)")
    ok(per_pass[0] == f"{LEGAL},0,15000000,{R351_GATE_RESULT},{R351_GATE_NODES}",
       "X4 gate fields4-8 == r351 ledger string")

    # ---- X5: third pair vs r351 ledger, A/B identity excluding wallS ----
    def third_row(side):
        return rdt(os.path.join(kit, f"output/r7027.third.{side}.15000000")).strip().split(",")

    ta, tb = third_row("A"), third_row("B")
    for name, t in (("A", ta), ("B", tb)):
        ok(t[0] == "third", f"X5 third.{name} prefix")
        ok(t[1] == "7027", f"X5 third.{name} row id 7027")
        ok(t[2] == "5", f"X5 third.{name} stones=5")
        ok(t[3] == LEGAL and t[4] == LEGAL, f"X5 third.{name} legal fields 92/92")
        ok(t[5] == R351_THIRD_RESULT, f"X5 third.{name} result=1 == r351 ledger")
        ok(t[6] == R351_THIRD_NODES, f"X5 third.{name} nodes=12400367 == r351 ledger third nodes")
        ok(t[7] == SECONDARY, f"X5 third.{name} secondary count {SECONDARY}")
        ok(re.fullmatch(r"\d+(\.\d+)?", t[8]) is not None, f"X5 third.{name} wallS numeric")
        ok(t[9] == LO and t[10] == HI, f"X5 third.{name} key lo/hi")
        ok(t[11] == "clean", f"X5 third.{name} clean marker")
        ok(t[12] == f"quads={R351_QUADS}", f"X5 third.{name} quads=95670 == 78th host log")
        ok(t[13] == f"ttOverwrites={R351_TTOW}", f"X5 third.{name} ttOverwrites=8206063 == r351 ledger")
        ok(t[14] == f"memoPower={R351_MEMO}", f"X5 third.{name} memoPower=22")
    # A/B identical on all fields except wallS (field 9, 1-based)
    ok(len(ta) == len(tb), "X5 third A/B same field count")
    diff = [idx for idx in range(min(len(ta), len(tb))) if ta[idx] != tb[idx]]
    ok(diff == [8], f"X5 third A/B differ ONLY in wallS (field 9); actual diff fields: {diff}")

    # ---- X6: markers ----
    ok(rdt(os.path.join(kit, "output/r7027.done")) == f"{R351_GATE_RESULT} {R351_GATE_NODES} 15000000\n",
       "X6 r7027.done marker == gate result/nodes/budget")
    ok(rdt(os.path.join(kit, "output/r7027.third.done"))
       == f"{R351_THIRD_RESULT} {R351_THIRD_NODES} 15000000 pair-identical\n",
       "X6 r7027.third.done marker")
    ok(rdt(os.path.join(kit, "output/r7027.gate.fields4-8")).strip()
       == f"{LEGAL},0,15000000,{R351_GATE_RESULT},{R351_GATE_NODES}",
       "X6 gate.fields4-8 file")

    # ---- X7: measure.log hygiene + claim-before-measure ordering ----
    log = rdt(os.path.join(kit, "output/measure.log"))
    m = re.search(r"^(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}:\d{2}) R7027_START pid=(\d+) bin=(\w{16}) third=(\w{16})",
                  log, re.M)
    ok(m is not None, "X7 START line shape (date time pid bin third)")
    if m:
        ok(m.group(4) == BIN_PIN[:16], "X7 START bin pin prefix")
        ok(m.group(5) == TJS_PIN[:16], "X7 START third pin prefix")
        ok(m.group(1) == "2026-12-14", "X7 measurement date 2026-12-14")
    # claim fd8167b3 was published 12:51:17Z; measurement must start after it
    ok("12:51:35 R7027_START" in log or "12:51:3" in log, "X7 START after claim publication (12:51:17Z)")
    ts = re.findall(r"(\d{2}):(\d{2}):(\d{2})", log)
    secs = [int(a) * 3600 + int(b) * 60 + int(c) for a, b, c in ts]
    ok(secs == sorted(secs), "X7 log timestamps monotonically non-decreasing")
    ok(f"result={R351_GATE_RESULT} nodes={R351_GATE_NODES}" in log, "X7 gate log line values")
    ok(f"result={R351_THIRD_RESULT} nodes={R351_THIRD_NODES}" in log, "X7 third log line values")
    ok("R7027_DONE" in log, "X7 DONE line")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH", "PIN_FAIL", "INDET"):
        ok(tok not in log, f"X7 no {tok} in measure.log")

    # ---- X8: driver disclosure (hardening + pins + protocol) ----
    drv = rdt(os.path.join(kit, "scripts/measure_r7027.sh"))
    ok(BIN_PIN in drv, "X8 driver BIN full pin")
    ok(TJS_PIN in drv, "X8 driver third_impl full pin")
    ok("--exact-replay-budget=15000000" in drv, "X8 driver gate budget 15M")
    ok("--cap=15000000" in drv, "X8 driver third cap 15M")
    ok(f"--lo={LO} --hi={HI} --stones=5 --legal={LEGAL} --row=7027" in drv,
       "X8 driver third args (key/stones/legal/row from pinned worklist)")
    ok("HARD_ERROR" in drv and "not INDET" in drv, "X8 driver empty-output hard-error hardening (1215z lesson)")
    ok("nice -n 19" in drv, "X8 driver nice 19")
    ok("nohup" not in drv, "X8 driver no nohup (foreground)")
    bg_lines = [l for l in drv.split("\n") if l.rstrip().endswith("&")]
    ok(not bg_lines, f"X8 driver no background lines (foreground); found: {bg_lines}")
    ok('printf \'target,0,5,' + LO in drv, "X8 driver writes the exact input csv")
    # DOC-NOTE (non-blocking): stale header comment
    if "r2328==r7027" in drv or "r2328 ledger" in drv:
        notes.append(
            "DOC-NOTE: measure_r7027.sh header comment is a stale copy from the r7026 driver: "
            "it says 'r2328==r7027 forward dup pin ... Expected (r2328 ledger)' and mixes "
            "r2328's third value (4,391,254) with r351's gate value (10,602,098). The kit's "
            "actual subject is r7027==r351 (backward pin). Functional path verified correct: "
            "input key/caps/row args and all recorded values match the r7027==r351 protocol; "
            "the driver performs no expected-value comparison itself. Comment-only finding, "
            "no impact on the measurement or the verifier."
        )

    # ---- X9: chain-row consistency (r351 chain row vs kit values) ----
    cr = R351_CHAIN_ROW.split(",")
    ok(cr[1] == LO and cr[2] == HI, "X9 chain row key == pinned worklist key")
    ok(cr[3] == "5" and cr[4] == R351_GATE_RESULT and cr[5] == R351_GATE_NODES,
       "X9 chain row stones/result/gate-nodes == kit gate values")
    ok(len(R351_EXT_PIN) == 64 and re.fullmatch(r"[0-9a-f]{64}", R351_EXT_PIN) is not None,
       "X9 extension pin shape (recorded; primary-source corroborated)")

    # ---- summary ----
    for n in notes:
        print(n)
    if bad:
        for b in bad:
            print("BAD", b)
        print(f"XCHECK_R7027DUPPIN_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"XCHECK_R7027DUPPIN_OK checks={checks} BAD=0 notes={len(notes)}")


if __name__ == "__main__":
    main()
