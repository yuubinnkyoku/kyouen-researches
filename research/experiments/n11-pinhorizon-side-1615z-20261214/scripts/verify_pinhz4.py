#!/usr/bin/env python3
"""verify_pinhz4.py <kit-dir> -- self-contained verification of the
pin-horizon forward side measurement batch 4 (1615z kit, 5 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the five future pin obligations selected from the 1515z
dup-audit pin-horizon decomposition (kit 454bcc55 / addendum 49d56e5a):
  r9629  == r759  (row class 5011, UNSTAGED; partner class 10968,
      measured by the 153rd-class10968 lane)
  r15030 == r1615 (row class 16609, UNSTAGED; partner class 15453,
      measured by the 170th-class15453 lane)
  r8024  == r1341 (row class 13995, UNSTAGED; partner class 8956,
      measured by the 165th-class8956 lane)
  r16683 == r1062 (row class 30445, UNSTAGED; partner class 30565,
      measured by the 160th-class30565 lane)
  r54091 == r929  (row class 21387, UNSTAGED; partner class 23482,
      measured by the 154th-class23482 lane)
Direction note: the PARTNER carries the completed-lane ledger and the
side-measured rows belong to unstaged/far-future lanes; this kit
discharges the pin obligations early. When those lanes are eventually
staged and run, their own measurements must reproduce these values.

PROVENANCE NOTE (orphan-reclaim publication): the measurement was
executed by the 1615z session (claim 1f1f256578, published 15:51:31Z,
before PINHZ4_START 15:56:52Z) and completed 16:03:14Z (PINHZ4_DONE,
5 rows, all in-driver GATE_PARTNER_MATCH + THIRD_PARTNER_MATCH). The
session's container died at ~16:03Z before the kit could be staged;
the driver script (measure_pinhz4.sh) was held only in the wiped kwork
and is NOT recoverable, so this kit publishes the durable bank raws
(byte-exact copies) without the driver. The verifier below therefore
checks the measurement record (raws + log) and the pinned partner
ledgers from the claim log, not the driver text. The raws are the
primary evidence; every ledger value is re-derived from them.

Checks per pin: dup-key identity from the pinned worklist lines,
gate 4-pass node-exactness at 15M against the claim-pinned partner
ledger, third A/B pair identity at 15M, cross-row third ledger
agreement with the partner witness (all fields modulo row id, wallS
excluded), done markers, and log hygiene (including the in-driver
GATE_PARTNER_MATCH / THIRD_PARTNER_MATCH confirmations and the
absence of PINHZ4_CONFLICT).

Claim log: research/log/2026-12-14-n11-pinhorizon4-side-claim-1615z.md
(commit 1f1f2565, published before measurement start).

Prints PINHZ4_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

PINS = [
    # row, partner, wl_file, witness, lo, hi, legal, s5, row_class,
    # partner_class, gate_f48, third_res, third_nodes, third_sec, ttow
    ("9629", "759", "worklist-lines-r759-r9629.txt",
     "r759.third.A.15000000.witness", "1153488869786714112",
     "0", "86", "167235", "5011", "10968",
     "86,0,15000000,2,2046486", "2", "2331121", "1362264", "5273"),
    ("15030", "1615", "worklist-lines-r1615-r15030.txt",
     "r1615.third.A.15000000.witness", "1153202979583557888",
     "16777472", "80", "521381", "16609", "15453",
     "80,0,15000000,1,2080248", "1", "2398693", "1298218", "5181"),
    ("8024", "1341", "worklist-lines-r1341-r8024.txt",
     "r1341.third.A.15000000.witness", "1157495472978395168",
     "262144", "78", "316470", "13995", "8956",
     "78,0,15000000,2,2117730", "2", "2392238", "1477250", "6134"),
    ("16683", "1062", "worklist-lines-r1062-r16683.txt",
     "r1062.third.A.15000000.witness", "1152921573863194624",
     "1081344", "78", "902085", "30445", "30565",
     "78,0,15000000,1,2155355", "1", "2455709", "1389280", "7119"),
    ("54091", "929", "worklist-lines-r929-r54091.txt",
     "r929.third.A.15000000.witness", "1152921573594759680",
     "16", "97", "686823", "21387", "23482",
     "97,0,15000000,2,2186973", "2", "2485909", "1453966", "7634"),
]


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
    files = ["output/measure.log", "scripts/verify_pinhz4.py",
             "README.md", "MANIFEST-sha256"]
    for (row, partner, wlf, wit, *_rest) in PINS:
        files.append(f"input/r{row}.input.csv")
        files.append(f"input/{wlf}")
        files.append(f"input/{wit}")
        files.append(f"output/r{row}.done")
        files.append(f"output/r{row}.third.done")
        files.append(f"output/r{row}.gate.fields4-8")
        files.append(f"output/r{row}.third.A.15000000")
        files.append(f"output/r{row}.third.B.15000000")
        for i in (1, 2, 3, 4):
            files.append(f"output/r{row}.15000000.pp{i}.out")
            files.append(f"output/r{row}.15000000.pp{i}.err")
    for p in files:
        ok(os.path.isfile(os.path.join(kit, p)), f"S0 missing {p}")

    for (row, partner, wlf, wit, lo, hi, legal, s5, rcls, pcls,
         gate_f48, tres, tnodes, tsec, ttow) in PINS:
        # ---- S1: dup-key identity from the pinned worklist lines ----
        wl = rdt(f"input/{wlf}").strip().split("\n")
        ok(len(wl) == 3 and wl[0].startswith("probe_order,"),
           f"S1 {row} worklist header")
        rows = {}
        for line in wl[1:]:
            f = line.strip().split(",")
            rows[f[0]] = f
        ok(set(rows) == {partner, row}, f"S1 {row} worklist rows {{{partner},{row}}}")
        rp, rr = rows[partner], rows[row]
        ok(rp[2] == lo and rp[3] == hi and rp[4] == legal, f"S1 {partner} key/legal")
        ok(rr[2] == lo and rr[3] == hi and rr[4] == legal, f"S1 {row} key/legal")
        ok(rp[2:5] == rr[2:5], f"S1 {row} dup key lo/hi/legal identical")
        ok(rp[1] == rr[1], f"S1 {row} same s5_index ({s5})")
        ok(rp[1] == s5, f"S1 {row} s5_index value {s5}")
        ok(rp[5] == pcls and rr[5] == rcls, f"S1 {row} serving classes {pcls}/{rcls}")
        incsv = rdt(f"input/r{row}.input.csv")
        ok(incsv == f"target,0,5,{lo},{hi},{legal},0,0,0,0,0\n",
           f"S1 {row} input csv bytes")

        # ---- S2: gate raws ----
        def gate_fields(path):
            txt = rdt(path)
            lines = [l for l in txt.split("\n") if l.startswith("replay,")]
            if len(lines) != 1:
                return None, None
            f = lines[0].split(",")
            return ",".join(f[3:8]), f

        g = []
        for i in (1, 2, 3, 4):
            p = f"output/r{row}.15000000.pp{i}.out"
            f48, f = gate_fields(p)
            ok(f48 == gate_f48, f"S2 {row} pp{i} fields4-8 == {partner} ledger")
            ok(f is not None and f[9] == lo and f[10] == hi,
               f"S2 {row} pp{i} key in replay line")
            ok("# replay_done" in rdt(p), f"S2 {row} pp{i} replay_done marker")
            ok(rd(f"output/r{row}.15000000.pp{i}.err") == b"",
               f"S2 {row} pp{i} empty stderr")
            g.append(f48)
        ok(len(set(g)) == 1, f"S2 {row} gate 4/4 node-exact")

        # ---- S3: claim-pinned partner ledger agreement ----
        ok(set(g) == {gate_f48},
           f"S3 {row} gate node-exact agreement with {partner} ledger (dup pin)")

        # ---- S4: third pair ----
        def third_fields(path):
            return rdt(path).strip().split(",")

        ta = third_fields(f"output/r{row}.third.A.15000000")
        tb = third_fields(f"output/r{row}.third.B.15000000")
        ok(len(ta) >= 15 and ta[0] == "third", f"S4 {row} third.A shape")
        ok(ta[1] == row and tb[1] == row, f"S4 {row} row id")
        ok(ta[2] == "5" and ta[3] == legal and ta[4] == legal,
           f"S4 {row} stones/legal fields")
        ok(ta[5] == tres, f"S4 {row} third result={tres}")
        ok(ta[6] == tnodes, f"S4 {row} third nodes={tnodes} == {partner} ledger")
        ok(ta[7] == tsec, f"S4 {row} third secondary={tsec} == {partner} ledger")
        ok(ta[9] == lo and ta[10] == hi, f"S4 {row} third key fields")
        ok(ta[11] == "clean", f"S4 {row} third clean marker")
        ok(ta[12] == "quads=95670", f"S4 {row} quads field")
        ok(ta[13] == f"ttOverwrites={ttow}" and ta[14] == "memoPower=22",
           f"S4 {row} tt/memo fields == {partner} ledger ttOverwrites")
        ok(",".join(ta[:8] + ta[9:]) == ",".join(tb[:8] + tb[9:]),
           f"S4 {row} third A/B pair node-identical (fields 1-8,10-, wallS excluded)")

        # ---- S4b: cross-row third ledger agreement (partner witness) ----
        w = third_fields(f"input/{wit}")
        ok(w[0] == "third" and w[1] == partner, f"S4b {row} witness row id {partner}")
        ok(w[2:8] + w[9:] == ta[2:8] + ta[9:],
           f"S4b {row} cross-row third ledger: all fields identical modulo row id (wallS excluded)")

        # ---- S5: markers ----
        resn = gate_f48.split(",")[3]
        ok(rdt(f"output/r{row}.done") == f"{resn} {gate_f48.split(',')[4]} 15000000\n",
           f"S5 {row} done marker")
        ok(rdt(f"output/r{row}.third.done") ==
           f"{tres} {tnodes} 15000000 pair-identical\n", f"S5 {row} third.done marker")
        ok(rdt(f"output/r{row}.gate.fields4-8").strip() == gate_f48,
           f"S5 {row} gate fields file")

    # ---- S6: measurement log hygiene ----
    log = rdt("output/measure.log")
    ok(log.count("PINHZ4_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 PINHZ4_START line with pin prefixes")
    ok(log.startswith("2026-12-14 15:56:52"), "S6 PINHZ4_START timestamp 15:56:52 (claim 15:51:31 precedes)")
    for (row, partner, _wlf, _wit, _lo, _hi, _legal, _s5, _rcls, _pcls,
         gate_f48, tres, tnodes, _tsec, _ttow) in PINS:
        ok(f"r{row} 15M 4/4 node-exact result={tres} nodes={gate_f48.split(',')[4]}"
           in log, f"S6 r{row} gate log line")
        ok(f"r{row} third pair node-identical cap=15000000 result={tres} nodes={tnodes}"
           in log, f"S6 r{row} third log line")
        ok(f"r{row} GATE_PARTNER_MATCH [{gate_f48}]" in log,
           f"S6 r{row} in-driver GATE_PARTNER_MATCH confirmation")
        ok(f"r{row} THIRD_PARTNER_MATCH" in log,
           f"S6 r{row} in-driver THIRD_PARTNER_MATCH confirmation")
    ok("PINHZ4_DONE (5 rows)" in log, "S6 PINHZ4_DONE line")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ4_CONFLICT", "DEADLINE_STOP", "SKIP"):
        ok(tok not in log, f"S6 no {tok}")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ4_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ4_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
