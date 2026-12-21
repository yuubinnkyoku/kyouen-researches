#!/usr/bin/env python3
"""verify_r7027_duppin.py <kit-dir> -- self-contained verification of the
r7027==r351 backward dup-pin side measurement (1250z kit).

Re-derives every claim from the kit's own files (no lane mount, no
network): dup-key identity from the pinned worklist lines, gate 4-pass
node-exactness at 15M, third A/B pair identity, and agreement with the
r351 ledger values published by the 78th host (2026-12-03, log
research/log/2026-12-03-n11-class5830-wl351-wl356-six-win-rows-seventy-eighth-host.md,
cross-reset node-exact on both sides of an infra reset, chain row
`s5verdict,1729945206864740352,128,5,1,10602098`, extension pin
b05bcbd5f7cfb1804846ec599caa5d3a1e8d5a8e4ac8d9ab5b5e90266d8e8087).

Expected ledger (r351, 78th host):
  gate   fields 4-8 = "92,0,15000000,1,10602098"  (result=1 @10,602,098 @15M)
  third  result=1 nodes=12,400,367 pair-identical @15M, ttOverwrites=8,206,063

Prints R7027DUPPIN_OK checks=<n> BAD=0 on success; one BAD line per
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
        "input/r7027.input.csv",
        "input/worklist-lines-r351-r7027.txt",
        "output/measure.log",
        "output/r7027.done",
        "output/r7027.third.done",
        "output/r7027.gate.fields4-8",
        "scripts/measure_r7027.sh",
        "scripts/verify_r7027_duppin.py",
        "README.md",
        "MANIFEST-sha256",
    ]
    for i in (1, 2, 3, 4):
        files.append(f"output/r7027.15000000.pp{i}.out")
        files.append(f"output/r7027.15000000.pp{i}.err")
    for p in files:
        ok(os.path.isfile(os.path.join(kit, p)), f"S0 missing {p}")

    LO = "1729945206864740352"
    HI = "128"
    LEGAL = "92"
    GATE_F48 = "92,0,15000000,1,10602098"
    THIRD_NODES = "12400367"
    THIRD_TTOW = "8206063"

    # ---- S1: dup-key identity from the pinned worklist lines ----
    wl = rdt("input/worklist-lines-r351-r7027.txt").strip().split("\n")
    ok(len(wl) == 3 and wl[0].startswith("probe_order,"), "S1 worklist header")
    rows = {}
    for line in wl[1:]:
        f = line.strip().split(",")
        rows[f[0]] = f
    ok(set(rows) == {"351", "7027"}, "S1 worklist rows {351,7027}")
    r351, r7027 = rows["351"], rows["7027"]
    ok(r351[2] == LO and r351[3] == HI and r351[4] == LEGAL, "S1 r351 key/legal")
    ok(r7027[2] == LO and r7027[3] == HI and r7027[4] == LEGAL, "S1 r7027 key/legal")
    ok(r351[2:5] == r7027[2:5], "S1 dup key lo/hi/legal identical")
    ok(r351[1] == r7027[1], "S1 same s5_index (153617)")
    ok(r351[5] == "5830" and r7027[5] == "5842", "S1 serving classes 5830/5842")
    incsv = rdt("input/r7027.input.csv")
    ok(incsv == f"target,0,5,{LO},{HI},{LEGAL},0,0,0,0,0\n", "S1 r7027 input csv bytes")

    # ---- S2: r7027 gate raws ----
    def gate_fields(path):
        txt = rdt(path)
        lines = [l for l in txt.split("\n") if l.startswith("replay,")]
        if len(lines) != 1:
            return None, None
        f = lines[0].split(",")
        return ",".join(f[3:8]), f

    g7027 = []
    for i in (1, 2, 3, 4):
        p = f"output/r7027.15000000.pp{i}.out"
        f48, f = gate_fields(p)
        ok(f48 == GATE_F48, f"S2 r7027 pp{i} fields4-8 == r351 ledger")
        ok(f is not None and f[9] == LO and f[10] == HI, f"S2 r7027 pp{i} key in replay line")
        ok("# replay_done" in rdt(p), f"S2 r7027 pp{i} replay_done marker")
        ok(rd(f"output/r7027.15000000.pp{i}.err") == b"", f"S2 r7027 pp{i} empty stderr")
        g7027.append(f48)
    ok(len(set(g7027)) == 1, "S2 r7027 gate 4/4 node-exact")

    # ---- S3: r351 ledger agreement (78th host, cross-reset verified) ----
    ok(set(g7027) == {GATE_F48}, "S3 gate node-exact agreement with r351 ledger (dup pin)")

    # ---- S4: r7027 third pair ----
    def third_fields(path):
        return rdt(path).strip().split(",")

    ta = third_fields("output/r7027.third.A.15000000")
    tb = third_fields("output/r7027.third.B.15000000")
    ok(len(ta) >= 15 and ta[0] == "third", "S4 third.A shape")
    ok(ta[1] == "7027" and tb[1] == "7027", "S4 row id 7027")
    ok(ta[2] == "5" and ta[3] == LEGAL and ta[4] == LEGAL, "S4 stones/legal fields")
    ok(ta[5] == "1", "S4 third result=1 (WIN-form, agrees with r351 ledger WIN(1))")
    ok(ta[6] == THIRD_NODES, "S4 third nodes=12400367 == r351 ledger")
    ok(ta[9] == LO and ta[10] == HI, "S4 third key fields")
    ok(ta[11] == "clean", "S4 third clean marker")
    ok(ta[12] == "quads=95670", "S4 quads field")
    ok(ta[13] == f"ttOverwrites={THIRD_TTOW}" and ta[14] == "memoPower=22",
       "S4 tt/memo fields == r351 ledger ttOverwrites")
    ok(",".join(ta[:8] + ta[9:]) == ",".join(tb[:8] + tb[9:]),
       "S4 third A/B pair node-identical (fields 1-8,10-, wallS excluded)")

    # ---- S5: markers ----
    ok(rdt("output/r7027.done") == "1 10602098 15000000\n", "S5 r7027.done marker")
    ok(rdt("output/r7027.third.done") == "1 12400367 15000000 pair-identical\n",
       "S5 r7027.third.done marker")
    ok(rdt("output/r7027.gate.fields4-8").strip() == GATE_F48, "S5 gate fields file")

    # ---- S6: measurement log hygiene ----
    log = rdt("output/measure.log")
    ok("R7027_START" in log and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 START line with pin prefixes")
    ok("r7027 15M 4/4 node-exact result=1 nodes=10602098" in log, "S6 gate log line")
    ok("r7027 third pair node-identical cap=15000000 result=1 nodes=12400367" in log,
       "S6 third log line")
    ok("R7027_DONE" in log, "S6 DONE line")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH", "PIN_FAIL"):
        ok(tok not in log, f"S6 no {tok}")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_r7027.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap")
    ok("--legal=92 --row=7027" in drv, "S7 driver row/legal args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"R7027DUPPIN_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"R7027DUPPIN_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
