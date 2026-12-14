#!/usr/bin/env python3
"""xcheck_pinhz5bank_1645z.py - independent third-party verification of the 1620z
pin-horizon forward side batch-5 durable bank (6 rows), from the knowledge mount.

Own code, zero import from the kit or driver. Re-derives every expected value from
the claim log's pinned partner ledgers (claim ece9326894) and re-reads the partner
lane raws directly from the partner lane banks.
"""
import hashlib
import os
import sys

BANK = "/home/user/knowledge/kyouen-research/_n11-pinhorizon-side-1620z-20261214-bank"
WL = "/home/user/knowledge/kyouen-research/_n11-230th-class5596-lane/input/probe-worklist.csv"
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
PARTNER_LANE = {
    "2173": "_n11-172nd-class1016-lane",
    "2198": "_n11-172nd-class1016-lane",
    "2197": "_n11-172nd-class1016-lane",
    "935": "_n11-154th-class23482-lane",
    "2245": "_n11-173rd-class6203-lane",
}
KM = "/home/user/knowledge/kyouen-research"

# row, partner, lo, hi, legal, gate_f48 (claim-pinned), third fields 2-8,9- (claim-pinned, id/wallS excluded)
PINS = [
    ("24342", "2173", "1152921504741244928", "0", "86",
     "86,0,15000000,2,2280500",
     "5,86,86,2,2577372,1541920,1152921504741244928,0,clean,quads=95670,ttOverwrites=11796,memoPower=22"),
    ("32524", "2198", "1297071877054791808", "8", "94",
     "94,0,15000000,2,2280500",
     "5,94,94,2,2577372,1541920,1297071877054791808,8,clean,quads=95670,ttOverwrites=11796,memoPower=22"),
    ("44971", "2198", "1297071877054791808", "8", "94",
     "94,0,15000000,2,2280500",
     "5,94,94,2,2577372,1541920,1297071877054791808,8,clean,quads=95670,ttOverwrites=11796,memoPower=22"),
    ("40247", "935", "1152921573594759172", "16", "91",
     "91,0,15000000,2,2297984",
     "5,91,91,2,2610112,1551887,1152921573594759172,16,clean,quads=95670,ttOverwrites=12840,memoPower=22"),
    ("13404", "2245", "1152923737989840896", "262272", "86",
     "86,0,15000000,2,2300626",
     "5,86,86,2,2597000,1536871,1152923737989840896,262272,clean,quads=95670,ttOverwrites=11404,memoPower=22"),
    ("12655", "2197", "3602914886268485632", "8", "90",
     "90,0,15000000,2,2319350",
     "5,90,90,2,2644378,1528750,3602914886268485632,8,clean,quads=95670,ttOverwrites=12759,memoPower=22"),
]
# dup groups by (lo,hi): expected member sets from the pinned worklist
DUP_EXPECT = {
    ("1152921504741244928", "0"): {"24342", "2173"},
    ("1297071877054791808", "8"): {"32524", "44971", "2198"},
    ("1152921573594759172", "16"): {"40247", "935"},
    ("1152923737989840896", "262272"): {"13404", "2245"},
    ("3602914886268485632", "8"): {"12655", "2197"},
}

checks = 0
bad = []


def ok(cond, label):
    global checks
    checks += 1
    if not cond:
        bad.append(label)


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def rdt(p):
    return rd(p).decode("utf-8")


def main():
    # S0: bank presence / completeness
    expect_files = {"measure.log"}
    for (row, *_rest) in PINS:
        for i in (1, 2, 3, 4):
            expect_files.add(f"r{row}.15000000.pp{i}.out")
            expect_files.add(f"r{row}.15000000.pp{i}.err")
        expect_files.add(f"r{row}.done")
        expect_files.add(f"r{row}.gate.fields4-8")
        expect_files.add(f"r{row}.third.A.15000000")
        expect_files.add(f"r{row}.third.B.15000000")
        expect_files.add(f"r{row}.third.done")
    actual = {os.path.relpath(os.path.join(dp, f), BANK)
              for dp, _, fs in os.walk(BANK) for f in fs}
    ok(actual == expect_files, f"S0 bank file set ({len(actual)} vs {len(expect_files)})")

    # S0b: worklist pin
    ok(hashlib.sha256(rd(WL)).hexdigest() == WL_SHA, "S0b worklist sha256 pin")

    # S0c: dup membership from the worklist itself
    wl_rows = {}
    for line in rdt(WL).strip().split("\n")[1:]:
        f = line.split(",")
        wl_rows[f[0]] = f
    for (lo, hi), members in DUP_EXPECT.items():
        got = {r for r, f in wl_rows.items() if f[2] == lo and f[3] == hi}
        ok(got == members, f"S0c dup group {lo}:{hi} members {sorted(got)} vs {sorted(members)}")

    log = rdt(os.path.join(BANK, "measure.log"))
    ok(log.count("PINHZ5_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 PINHZ5_START line with pins")
    ok(log.startswith("2026-12-14 16:38:53 PINHZ5_START"), "S6 start timestamp 16:38:53 (claim 16:36:52 precedes)")
    ok("PINHZ5_DONE (6 rows)" in log, "S6 PINHZ5_DONE 6 rows")
    ok(log.count("PINHZ5_DONE") == 2, "S6 PINHZ5_DONE appears twice (SKIP re-scan pattern)")
    for tok in ("PINHZ5_CONFLICT", "HARD_ERROR", "FINDING", "NOT_NODE_EXACT",
                "PAIR_MISMATCH", "DEADLINE_STOP"):
        ok(tok not in log, f"S6 no {tok}")
    ok(log.count("SKIP (done)") == 6, "S6 six SKIP (done) re-scan lines")

    for (row, partner, lo, hi, legal, gate_f48, third_pin) in PINS:
        # S1: gate 4/4 node-exact
        outs = []
        for i in (1, 2, 3, 4):
            p = os.path.join(BANK, f"r{row}.15000000.pp{i}.out")
            txt = rdt(p)
            lines = [l for l in txt.split("\n") if l.startswith("replay,")]
            ok(len(lines) == 1, f"S1 r{row} pp{i} exactly one replay line")
            f = lines[0].split(",")
            outs.append(f)
            ok(f[9] == lo and f[10] == hi, f"S1 r{row} pp{i} key fields in replay line")
            ok(f[3] == legal, f"S1 r{row} pp{i} legal in replay line")
            ok("# replay_done" in txt, f"S1 r{row} pp{i} replay_done marker")
            ok(rd(os.path.join(BANK, f"r{row}.15000000.pp{i}.err")) == b"",
               f"S1 r{row} pp{i} empty stderr")
        # node-exact = all fields identical across passes except wall_s (index 8)
        ok(len({",".join(o[:8] + o[9:]) for o in outs}) == 1,
           f"S1 r{row} gate 4/4 node-exact (wall_s excluded)")
        # fields 4-8 of the replay line == claim-pinned partner gate ledger
        ok(",".join(outs[0][3:8]) == gate_f48,
           f"S1 r{row} gate fields4-8 == claim-pinned partner ledger ({gate_f48})")
        ok(rdt(os.path.join(BANK, f"r{row}.gate.fields4-8")).strip() == gate_f48,
           f"S1 r{row} gate.fields4-8 file == claim pin")

        # S2: third A/B pair identity + claim-pinned partner ledger agreement
        ta = rdt(os.path.join(BANK, f"r{row}.third.A.15000000")).strip().split(",")
        tb = rdt(os.path.join(BANK, f"r{row}.third.B.15000000")).strip().split(",")
        ok(ta[0] == "third" and ta[1] == row, f"S2 r{row} third.A shape/id")
        # fields 2-8 (stones,legal,legal,result,nodes,secondary,wallS) minus wallS -> compare 2-7, then 9-
        ok(ta[2:8] == tb[2:8] and ta[9:] == tb[9:],
           f"S2 r{row} third A/B pair node-identical (fields 2-8,10-)")
        # claim pin: stones,legal,legal,result,nodes,secondary + key_lo,key_hi,clean,quads,tt,memo
        pin_fields = third_pin.split(",")
        ok(ta[2:8] == pin_fields[0:6],
           f"S2 r{row} third fields 2-8 == claim pin ({third_pin[:40]}...)")
        ok(ta[9:11] == pin_fields[6:8], f"S2 r{row} third key fields == claim pin")
        ok(",".join(ta[11:]) == ",".join(pin_fields[8:]),
           f"S2 r{row} third clean/quads/tt/memo == claim pin")
        # S3: partner lane raw re-read: node-exact (all fields modulo id[1] and wallS[8])
        praw = rdt(os.path.join(KM, PARTNER_LANE[partner], "output",
                                f"r{partner}.third.A.15000000")).strip().split(",")
        ok(ta[2:8] == praw[2:8] and ta[9:] == praw[9:],
           f"S3 r{row} third node-exact vs partner lane raw r{partner} (fields 2-8,10-)")
        ok(praw[1] == partner, f"S3 partner raw id is r{partner}")

        # S4: markers
        res, nodes, cap = gate_f48.split(",")[3], gate_f48.split(",")[4], "15000000"
        ok(rdt(os.path.join(BANK, f"r{row}.done")).strip() == f"{res} {nodes} {cap}",
           f"S4 r{row} done marker")
        tnodes = ta[6]
        ok(rdt(os.path.join(BANK, f"r{row}.third.done")).strip()
           == f"{ta[5]} {tnodes} {cap} pair-identical", f"S4 r{row} third.done marker")

        # S5: measure.log per-row lines
        ok(f"START r{row} key={lo}:{hi} legal={legal}" in log, f"S5 r{row} START line")
        ok(f"r{row} 15M 4/4 node-exact result={res} nodes={nodes}" in log,
           f"S5 r{row} gate log line")
        ok(f"r{row} GATE_PARTNER_MATCH [{gate_f48}]" in log,
           f"S5 r{row} in-driver GATE_PARTNER_MATCH confirmation")
        ok(f"r{row} third pair node-identical cap=15000000 result={ta[5]} nodes={tnodes}" in log,
           f"S5 r{row} third log line")
        ok(f"r{row} THIRD_PARTNER_MATCH" in log,
           f"S5 r{row} in-driver THIRD_PARTNER_MATCH confirmation")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"XCHECKPINHZ5BANK_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"XCHECKPINHZ5BANK_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
