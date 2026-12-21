#!/usr/bin/env python3
"""verify_r7026_duppin.py <kit-dir> -- self-contained verification of the
r2328==r7026 forward dup-pin side measurement (1230z kit).

Re-derives every claim from the kit's own files (no lane mount, no
network): dup-key identity from the pinned worklist lines, gate 4-pass
node-exactness at 15M, third A/B pair identity, cross-implementation
node-exact agreement with the r2328 lane raws (included as reference
inputs, copied verbatim from the 174th class-4137 lane mount), marker
consistency, and measurement-log hygiene.

Expected ledger (r2328, 174th class-4137 lane):
  gate   fields 4-8 = "90,0,15000000,1,3771369"  (result=1 @3,771,369 @15M)
  third  result=1 nodes=4,391,254 pair-identical @15M

Prints R7026DUPPIN_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os
import re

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
        "input/r7026.input.csv",
        "input/worklist-lines-r2328-r7026.txt",
        "input/r2328-facts-line.txt",
        "input/r2328-reference/r2328.input.csv",
        "input/r2328-reference/r2328.done",
        "input/r2328-reference/r2328.third.done",
        "input/r2328-reference/r2328.third.A.15000000",
        "input/r2328-reference/r2328.third.B.15000000",
        "output/measure.log",
        "output/r7026.done",
        "output/r7026.third.done",
        "output/r7026.gate.fields4-8",
        "scripts/measure_r7026.sh",
        "scripts/verify_r7026_duppin.py",
        "README.md",
        "MANIFEST-sha256",
    ]
    for i in (1, 2, 3, 4):
        files.append(f"output/r7026.15000000.pp{i}.out")
        files.append(f"output/r7026.15000000.pp{i}.err")
        files.append(f"input/r2328-reference/r2328.15000000.pp{i}.out")
    for p in files:
        ok(os.path.isfile(os.path.join(kit, p)), f"S0 missing {p}")

    LO = "3459327463775010816"
    HI = "68719476736"
    LEGAL = "90"
    GATE_F48 = "90,0,15000000,1,3771369"
    THIRD_NODES = "4391254"

    # ---- S1: dup-key identity from the pinned worklist lines ----
    wl = rdt("input/worklist-lines-r2328-r7026.txt").strip().split("\n")
    ok(len(wl) == 3 and wl[0].startswith("probe_order,"), "S1 worklist header")
    rows = {}
    for line in wl[1:]:
        f = line.strip().split(",")
        rows[f[0]] = f
    ok(set(rows) == {"2328", "7026"}, "S1 worklist rows {2328,7026}")
    r2328, r7026 = rows["2328"], rows["7026"]
    ok(r2328[2] == LO and r2328[3] == HI and r2328[4] == LEGAL, "S1 r2328 key/legal")
    ok(r7026[2] == LO and r7026[3] == HI and r7026[4] == LEGAL, "S1 r7026 key/legal")
    ok(r2328[2:5] == r7026[2:5], "S1 dup key lo/hi/legal identical")
    ok(r2328[1] == r7026[1], "S1 same s5_index (153612)")
    ok(r2328[5] == "4137" and r7026[5] == "5842", "S1 serving classes 4137/5842")
    facts = rdt("input/r2328-facts-line.txt").strip()
    ok(facts == f"2328,{LO}:{HI},{LEGAL}", "S1 r2328 facts line")
    incsv = rdt("input/r7026.input.csv")
    ok(incsv == f"target,0,5,{LO},{HI},{LEGAL},0,0,0,0,0\n", "S1 r7026 input csv bytes")
    ok(incsv == rdt("input/r2328-reference/r2328.input.csv"),
       "S1 input csv byte-identical to r2328 lane input (dup-key witness)")

    # ---- S2: r7026 gate raws ----
    def gate_fields(path):
        txt = rdt(path)
        lines = [l for l in txt.split("\n") if l.startswith("replay,")]
        if len(lines) != 1:
            return None, None
        f = lines[0].split(",")
        return ",".join(f[3:8]), f

    g7026 = []
    for i in (1, 2, 3, 4):
        p = f"output/r7026.15000000.pp{i}.out"
        f48, f = gate_fields(p)
        ok(f48 == GATE_F48, f"S2 r7026 pp{i} fields4-8")
        ok(f is not None and f[9] == LO and f[10] == HI, f"S2 r7026 pp{i} key in replay line")
        ok("# replay_done" in rdt(p), f"S2 r7026 pp{i} replay_done marker")
        ok(rd(f"output/r7026.15000000.pp{i}.err") == b"", f"S2 r7026 pp{i} empty stderr")
        g7026.append(f48)
    ok(len(set(g7026)) == 1, "S2 r7026 gate 4/4 node-exact")

    # ---- S3: r2328 reference gate + cross-lane agreement ----
    g2328 = []
    for i in (1, 2, 3, 4):
        p = f"input/r2328-reference/r2328.15000000.pp{i}.out"
        f48, f = gate_fields(p)
        ok(f48 == GATE_F48, f"S3 r2328 pp{i} fields4-8")
        g2328.append(f48)
    ok(len(set(g2328)) == 1, "S3 r2328 gate 4/4 node-exact")
    ok(set(g7026) == set(g2328), "S3 cross-row gate node-exact agreement (dup pin)")

    # ---- S4: r7026 third pair ----
    def third_fields(path):
        f = rdt(path).strip().split(",")
        return f

    ta = third_fields("output/r7026.third.A.15000000")
    tb = third_fields("output/r7026.third.B.15000000")
    ok(len(ta) >= 15 and ta[0] == "third", "S4 third.A shape")
    ok(ta[1] == "7026" and tb[1] == "7026", "S4 row id 7026")
    ok(ta[2] == "5" and ta[3] == LEGAL and ta[4] == LEGAL, "S4 stones/legal fields")
    ok(ta[5] == "1", "S4 third result=1 (WIN-form gate agreement)")
    ok(ta[6] == THIRD_NODES, "S4 third nodes=4391254")
    ok(ta[9] == LO and ta[10] == HI, "S4 third key fields")
    ok(ta[11] == "clean", "S4 third clean marker")
    ok(ta[12] == "quads=95670", "S4 quads field")
    ok(ta[13] == "ttOverwrites=488311" and ta[14] == "memoPower=22", "S4 tt/memo fields")
    ok(",".join(ta[:8] + ta[9:]) == ",".join(tb[:8] + tb[9:]),
       "S4 third A/B pair node-identical (fields 1-8,10-, wallS excluded)")

    # ---- S5: cross-row third agreement with r2328 ----
    ref_a = third_fields("input/r2328-reference/r2328.third.A.15000000")
    ref_b = third_fields("input/r2328-reference/r2328.third.B.15000000")
    ok(ref_a[1] == "2328", "S5 r2328 third row id")
    ok(",".join(ref_a[:8] + ref_a[9:]) == ",".join(ref_b[:8] + ref_b[9:]),
       "S5 r2328 third A/B pair node-identical")
    ok(ta[0:1] + ta[2:8] + ta[9:] == ref_a[0:1] + ref_a[2:8] + ref_a[9:],
       "S5 cross-row third node-exact agreement (row id + wallS excluded)")

    # ---- S6: markers ----
    ok(rdt("output/r7026.done") == "1 3771369 15000000\n", "S6 r7026.done marker")
    ok(rdt("output/r7026.third.done") == "1 4391254 15000000 pair-identical\n",
       "S6 r7026.third.done marker")
    ok(rdt("output/r7026.gate.fields4-8").strip() == GATE_F48, "S6 gate fields file")
    ok(rdt("input/r2328-reference/r2328.done") == "1 3771369 15000000\n", "S6 r2328.done marker")
    ok(rdt("input/r2328-reference/r2328.third.done") == "1 4391254 15000000 pair-identical\n",
       "S6 r2328.third.done marker")

    # ---- S7: measurement log hygiene ----
    log = rdt("output/measure.log")
    ok("R7026_START" in log and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S7 START line with pin prefixes")
    ok("r7026 15M 4/4 node-exact result=1 nodes=3771369" in log, "S7 gate log line")
    ok("r7026 third pair node-identical cap=15000000 result=1 nodes=4391254" in log,
       "S7 third log line")
    ok("R7026_DONE" in log, "S7 DONE line")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH", "PIN_FAIL"):
        ok(tok not in log, f"S7 no {tok}")

    # ---- S8: driver script disclosure sanity ----
    drv = rdt("scripts/measure_r7026.sh")
    ok("--exact-replay-budget=15000000" in drv, "S8 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S8 driver 15M third cap")
    ok("HARD_ERROR" in drv, "S8 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S8 driver BIN pin")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"R7026DUPPIN_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"R7026DUPPIN_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
