#!/usr/bin/env python3
"""verify_r2464_duppin.py <kit-dir> -- self-contained verification of the
r2464==r1430 backward dup-pin side measurement (1315z kit).

Re-derives every claim from the kit's own files (no lane mount, no
network): dup-key identity from the pinned worklist lines, gate 4-pass
node-exactness at 15M, third A/B pair identity, cross-row third ledger
agreement with the r1430 witness (167th-class5160 lane raw), and
agreement with the r1430 ledger values published by the 167th-class5160
lane (staging README of the class-6239 lane documents the pin; claim log
research/log/2026-12-14-n11-r2464-duppin-side-measure-claim-1315z.md,
commit ce0d115d, published before measurement start).

Expected ledger (r1430, 167th-class5160 lane):
  gate   fields 4-8 = "84,0,15000000,1,3826299"  (result=1 @3,826,299 @15M)
  third  result=1 nodes=4,445,847 pair-identical @15M, secondary 2,400,744,
         ttOverwrites=526,125, clean

Prints R2464DUPPIN_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

def main():
    kit = sys.argv[1]
    checks = 0
    bad = []

    def ok(cond, label):
        nonlocal checks
        checks += 1
        if not cond:
            bad.append(label)

    def rd(p):
        with open(os.path.join(kit, p), "rb") as f:
            return f.read()

    def rdt(p):
        return rd(p).decode("utf-8")

    # ---- S0: presence ----
    files = [
        "input/r2464.input.csv",
        "input/worklist-lines-r1430-r2464.txt",
        "input/r1430.third.A.15000000.witness",
        "output/measure.log",
        "output/r2464.done",
        "output/r2464.third.done",
        "output/r2464.gate.fields4-8",
        "scripts/measure_r2464.sh",
        "scripts/verify_r2464_duppin.py",
        "README.md",
        "MANIFEST-sha256",
    ]
    for i in (1, 2, 3, 4):
        files.append(f"output/r2464.15000000.pp{i}.out")
        files.append(f"output/r2464.15000000.pp{i}.err")
    for p in files:
        ok(os.path.isfile(os.path.join(kit, p)), f"S0 missing {p}")

    LO = "1153485622791372800"
    HI = "128"
    LEGAL = "84"
    GATE_F48 = "84,0,15000000,1,3826299"
    THIRD_NODES = "4445847"
    THIRD_SEC = "2400744"
    THIRD_TTOW = "526125"

    # ---- S1: dup-key identity from the pinned worklist lines ----
    wl = rdt("input/worklist-lines-r1430-r2464.txt").strip().split("\n")
    ok(len(wl) == 3 and wl[0].startswith("probe_order,"), "S1 worklist header")
    rows = {}
    for line in wl[1:]:
        f = line.strip().split(",")
        rows[f[0]] = f
    ok(set(rows) == {"1430", "2464"}, "S1 worklist rows {1430,2464}")
    r1430, r2464 = rows["1430"], rows["2464"]
    ok(r1430[2] == LO and r1430[3] == HI and r1430[4] == LEGAL, "S1 r1430 key/legal")
    ok(r2464[2] == LO and r2464[3] == HI and r2464[4] == LEGAL, "S1 r2464 key/legal")
    ok(r1430[2:5] == r2464[2:5], "S1 dup key lo/hi/legal identical")
    ok(r1430[1] == r2464[1], "S1 same s5_index (193748)")
    ok(r1430[5] == "5160" and r2464[5] == "6239", "S1 serving classes 5160/6239")
    incsv = rdt("input/r2464.input.csv")
    ok(incsv == f"target,0,5,{LO},{HI},{LEGAL},0,0,0,0,0\n", "S1 r2464 input csv bytes")

    # ---- S2: r2464 gate raws ----
    def gate_fields(path):
        txt = rdt(path)
        lines = [l for l in txt.split("\n") if l.startswith("replay,")]
        if len(lines) != 1:
            return None, None
        f = lines[0].split(",")
        return ",".join(f[3:8]), f

    g2464 = []
    for i in (1, 2, 3, 4):
        p = f"output/r2464.15000000.pp{i}.out"
        f48, f = gate_fields(p)
        ok(f48 == GATE_F48, f"S2 r2464 pp{i} fields4-8 == r1430 ledger")
        ok(f is not None and f[9] == LO and f[10] == HI, f"S2 r2464 pp{i} key in replay line")
        ok("# replay_done" in rdt(p), f"S2 r2464 pp{i} replay_done marker")
        ok(rd(f"output/r2464.15000000.pp{i}.err") == b"", f"S2 r2464 pp{i} empty stderr")
        g2464.append(f48)
    ok(len(set(g2464)) == 1, "S2 r2464 gate 4/4 node-exact")

    # ---- S3: r1430 ledger agreement (167th-class5160 lane) ----
    ok(set(g2464) == {GATE_F48}, "S3 gate node-exact agreement with r1430 ledger (dup pin)")

    # ---- S4: r2464 third pair ----
    def third_fields(path):
        return rdt(path).strip().split(",")

    ta = third_fields("output/r2464.third.A.15000000")
    tb = third_fields("output/r2464.third.B.15000000")
    ok(len(ta) >= 15 and ta[0] == "third", "S4 third.A shape")
    ok(ta[1] == "2464" and tb[1] == "2464", "S4 row id 2464")
    ok(ta[2] == "5" and ta[3] == LEGAL and ta[4] == LEGAL, "S4 stones/legal fields")
    ok(ta[5] == "1", "S4 third result=1 (WIN-form, agrees with r1430 ledger WIN(1))")
    ok(ta[6] == THIRD_NODES, "S4 third nodes=4445847 == r1430 ledger")
    ok(ta[7] == THIRD_SEC, "S4 third secondary=2400744 == r1430 ledger")
    ok(ta[9] == LO and ta[10] == HI, "S4 third key fields")
    ok(ta[11] == "clean", "S4 third clean marker")
    ok(ta[12] == "quads=95670", "S4 quads field")
    ok(ta[13] == f"ttOverwrites={THIRD_TTOW}" and ta[14] == "memoPower=22",
       "S4 tt/memo fields == r1430 ledger ttOverwrites")
    ok(",".join(ta[:8] + ta[9:]) == ",".join(tb[:8] + tb[9:]),
       "S4 third A/B pair node-identical (fields 1-8,10-, wallS excluded)")

    # ---- S4b: cross-row third ledger agreement (r1430 witness) ----
    w = third_fields("input/r1430.third.A.15000000.witness")
    ok(w[0] == "third" and w[1] == "1430", "S4b witness row id 1430")
    ok(w[2:8] + w[9:] == ta[2:8] + ta[9:],
       "S4b cross-row third ledger: all fields identical modulo row id (wallS excluded)")

    # ---- S5: markers ----
    ok(rdt("output/r2464.done") == "1 3826299 15000000\n", "S5 r2464.done marker")
    ok(rdt("output/r2464.third.done") == "1 4445847 15000000 pair-identical\n",
       "S5 r2464.third.done marker")
    ok(rdt("output/r2464.gate.fields4-8").strip() == GATE_F48, "S5 gate fields file")

    # ---- S6: measurement log hygiene ----
    log = rdt("output/measure.log")
    ok("R2464_START" in log and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 START line with pin prefixes")
    ok("r2464 15M 4/4 node-exact result=1 nodes=3826299" in log, "S6 gate log line")
    ok("r2464 third pair node-identical cap=15000000 result=1 nodes=4445847" in log,
       "S6 third log line")
    ok("R2464_DONE" in log, "S6 DONE line")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH", "PIN_FAIL"):
        ok(tok not in log, f"S6 no {tok}")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_r2464.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap")
    ok("--legal=84 --row=2464" in drv, "S7 driver row/legal args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"R2464DUPPIN_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"R2464DUPPIN_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
