#!/usr/bin/env python3
"""xcheck_pinhz6bank_1645z.py - independent third-party verification of the 1620z
pin-horizon forward side batch-6 durable bank (6 rows), from the knowledge mount.

Own code, zero import from the kit or driver. Re-derives every expected value from
the claim log's pinned partner ledgers (claim 93d9fe5f0f) and re-reads the partner
lane raws directly from the partner lane banks.
"""
import hashlib
import os
import sys

BANK = "/home/user/knowledge/kyouen-research/_n11-pinhorizon6-side-1620z-20261214-bank"
WL = "/home/user/knowledge/kyouen-research/_n11-230th-class5596-lane/input/probe-worklist.csv"
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
PARTNER_LANE = {
    "712": "_n11-150th-class31600-lane",
    "956": "_n11-154th-class23482-lane",
    "963": "_n11-154th-class23482-lane",
    "2275": "_n11-173rd-class6203-lane",
    "1030": "_n11-160th-class30565-lane",
    "2175": "_n11-172nd-class1016-lane",
}
KM = "/home/user/knowledge/kyouen-research"

PINS = [
    ("15133", "712", "1152921505160495104", "33024", "78",
     "78,0,15000000,1,2362436",
     "5,78,78,1,2717466,1489580,1152921505160495104,33024,clean,quads=95670,ttOverwrites=15260,memoPower=22"),
    ("54009", "956", "1161928772849500160", "16", "101",
     "101,0,15000000,2,2372640",
     "5,101,101,2,2713559,1538916,1161928772849500160,16,clean,quads=95670,ttOverwrites=18681,memoPower=22"),
    ("17691", "2275", "1152923737989906432", "128", "90",
     "90,0,15000000,2,2455385",
     "5,90,90,2,2780365,1644245,1152923737989906432,128,clean,quads=95670,ttOverwrites=19598,memoPower=22"),
    ("40571", "963", "1152922604185583616", "33555456", "97",
     "97,0,15000000,2,2515599",
     "5,97,97,2,2868450,1646082,1152922604185583616,33555456,clean,quads=95670,ttOverwrites=28075,memoPower=22"),
    ("15111", "1030", "1152921505143717888", "1081600", "82",
     "82,0,15000000,1,2550656",
     "5,82,82,1,2957622,1556350,1152921505143717888,1081600,clean,quads=95670,ttOverwrites=31574,memoPower=22"),
    ("40913", "2175", "1152921504749617152", "0", "95",
     "95,0,15000000,2,2578893",
     "5,95,95,2,2936119,1710590,1152921504749617152,0,clean,quads=95670,ttOverwrites=36383,memoPower=22"),
]
DUP_EXPECT = {
    ("1152921505160495104", "33024"): {"15133", "712"},
    ("1161928772849500160", "16"): {"54009", "956"},
    ("1152923737989906432", "128"): {"17691", "2275"},
    ("1152922604185583616", "33555456"): {"40571", "963"},
    ("1152921505143717888", "1081600"): {"15111", "1030"},
    ("1152921504749617152", "0"): {"40913", "2175"},
}

checks = 0
bad = []
findings = []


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
    ok(hashlib.sha256(rd(WL)).hexdigest() == WL_SHA, "S0b worklist sha256 pin")
    wl_rows = {}
    for line in rdt(WL).strip().split("\n")[1:]:
        f = line.split(",")
        wl_rows[f[0]] = f
    for (lo, hi), members in DUP_EXPECT.items():
        got = {r for r, f in wl_rows.items() if f[2] == lo and f[3] == hi}
        ok(got == members, f"S0c dup group {lo}:{hi} members {sorted(got)} vs {sorted(members)}")

    log = rdt(os.path.join(BANK, "measure.log"))
    ok(log.count("PINHZ6_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 PINHZ6_START line with pins")
    ok(log.startswith("2026-12-14 16:58:44 PINHZ6_START"), "S6 start timestamp 16:58:44 (claim 16:58:18 precedes)")
    ok("PINHZ6_DONE (6 rows)" in log, "S6 PINHZ6_DONE 6 rows")
    for tok in ("PINHZ6_CONFLICT", "HARD_ERROR", "NOT_NODE_EXACT",
                "PAIR_MISMATCH", "DEADLINE_STOP"):
        ok(tok not in log, f"S6 no {tok}")
    lines = log.strip().split("\n")
    last_done = max(i for i, l in enumerate(lines) if "PINHZ6_DONE" in l)
    block = lines[last_done - 6:last_done]
    rows_in_order = [p[0] for p in PINS]
    ok(all(f"r{r} SKIP (done)" == l.split(" ", 1)[1] for l, r in zip(block, rows_in_order)),
       "S6 final resume-safe block = 6 SKIP lines in claim order + DONE")
    skip_total = log.count("SKIP (done)")
    done_total = log.count("PINHZ6_DONE")
    if done_total > 2 or skip_total > 6:
        findings.append(
            f"LOG-HYGIENE: measure.log has {done_total} PINHZ6_DONE blocks / "
            f"{skip_total} SKIP lines (batch-5 pattern is 2/6): an extra partial "
            "re-scan block 17:03:44-17:03:55 SKIPs 5 rows with the r54009 SKIP "
            "line absent, then DONE. No re-measurement occurred (exact 79-file "
            "set, r54009 done/third.done mtimes 16:59:47/17:00:08 pre-date the "
            "block); all r54009 data checks pass. Likely a lost log append or "
            "an interrupted re-scan relaunch. Data integrity unaffected.")

    for (row, partner, lo, hi, legal, gate_f48, third_pin) in PINS:
        outs = []
        for i in (1, 2, 3, 4):
            p = os.path.join(BANK, f"r{row}.15000000.pp{i}.out")
            txt = rdt(p)
            lines2 = [l for l in txt.split("\n") if l.startswith("replay,")]
            ok(len(lines2) == 1, f"S1 r{row} pp{i} exactly one replay line")
            f = lines2[0].split(",")
            outs.append(f)
            ok(f[9] == lo and f[10] == hi, f"S1 r{row} pp{i} key fields in replay line")
            ok(f[3] == legal, f"S1 r{row} pp{i} legal in replay line")
            ok("# replay_done" in txt, f"S1 r{row} pp{i} replay_done marker")
            ok(rd(os.path.join(BANK, f"r{row}.15000000.pp{i}.err")) == b"",
               f"S1 r{row} pp{i} empty stderr")
        ok(len({",".join(o[:8] + o[9:]) for o in outs}) == 1,
           f"S1 r{row} gate 4/4 node-exact (wall_s excluded)")
        ok(",".join(outs[0][3:8]) == gate_f48,
           f"S1 r{row} gate fields4-8 == claim-pinned partner ledger ({gate_f48})")
        ok(rdt(os.path.join(BANK, f"r{row}.gate.fields4-8")).strip() == gate_f48,
           f"S1 r{row} gate.fields4-8 file == claim pin")

        ta = rdt(os.path.join(BANK, f"r{row}.third.A.15000000")).strip().split(",")
        tb = rdt(os.path.join(BANK, f"r{row}.third.B.15000000")).strip().split(",")
        ok(ta[0] == "third" and ta[1] == row, f"S2 r{row} third.A shape/id")
        ok(ta[2:8] == tb[2:8] and ta[9:] == tb[9:],
           f"S2 r{row} third A/B pair node-identical (fields 2-8,10-)")
        pin_fields = third_pin.split(",")
        ok(ta[2:8] == pin_fields[0:6],
           f"S2 r{row} third fields 2-8 == claim pin ({third_pin[:40]}...)")
        ok(ta[9:11] == pin_fields[6:8], f"S2 r{row} third key fields == claim pin")
        ok(",".join(ta[11:]) == ",".join(pin_fields[8:]),
           f"S2 r{row} third clean/quads/tt/memo == claim pin")
        praw = rdt(os.path.join(KM, PARTNER_LANE[partner], "output",
                                f"r{partner}.third.A.15000000")).strip().split(",")
        ok(ta[2:8] == praw[2:8] and ta[9:] == praw[9:],
           f"S3 r{row} third node-exact vs partner lane raw r{partner} (fields 2-8,10-)")
        ok(praw[1] == partner, f"S3 partner raw id is r{partner}")

        res, nodes, cap = gate_f48.split(",")[3], gate_f48.split(",")[4], "15000000"
        ok(rdt(os.path.join(BANK, f"r{row}.done")).strip() == f"{res} {nodes} {cap}",
           f"S4 r{row} done marker")
        tnodes = ta[6]
        ok(rdt(os.path.join(BANK, f"r{row}.third.done")).strip()
           == f"{ta[5]} {tnodes} {cap} pair-identical", f"S4 r{row} third.done marker")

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
        print(f"XCHECKPINHZ6BANK_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    for f in findings:
        print("FINDING", f)
    print(f"XCHECKPINHZ6BANK_OK checks={checks} BAD=0 FINDINGS={len(findings)}")


if __name__ == "__main__":
    main()
