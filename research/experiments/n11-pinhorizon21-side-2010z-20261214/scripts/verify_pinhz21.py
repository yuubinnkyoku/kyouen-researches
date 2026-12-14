#!/usr/bin/env python3
"""verify_pinhz21.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 21 measurement (2010z kit, 6 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations across six groups
selected by the primary-source re-derivation protocol (batch 12 claim
5b95f633, continued through batch 20 claim 0dc4b63a9, batch 19 claim 18eff961), claimed in
research/log/2026-12-14-n11-pinhorizon21-side-claim-2010z.md
(commit 57ec7316, published 20:47Z, strictly before PINHZ21_START
20:48:06Z; claim-before-measure holds). The obligation set was re-derived
this session from the pinned worklist dup groups crossed against a
full whole-mount done-marker index (see the claim for the disclosed
selection basis):
  r56685 == r2186  (row class 1026, UNSTAGED; partner class 1016,
      measured by the 172nd-class1016 lane)
  r11440 == r1834  (row class 13880, UNSTAGED; partner class 11641,
      measured by the 174th-class11641 lane; WIN-form expected)
  r54020 == r2155  (row class 23737, UNSTAGED; partner class 23966,
      measured by the 215th-class23966 lane; NOTE: row class 23737
      is the same unstaged class as batch 19's r53988, different
      dup group and partner lane -- disclosed in the claim)
  r5603  == r1480  (row class 11123, UNSTAGED; partner class 11490,
      measured by the 168th-class11490 lane; WIN-form expected)
  r11366 == r1807  (row class 11247, UNSTAGED; partner class 11641,
      measured by the 174th-class11641 lane; WIN-form expected)
  r13027 == r2191  (row class 7486, UNSTAGED; partner class 1016,
      measured by the 172nd-class1016 lane)
Group sizes are enforced per the disclosure: all six groups
exactly-2-member (verified against the pinned worklist
lines shipped in input/, exact string comparison per the 1731z
awk-precision erratum 83cf1608 -- integer keys beyond 2^53 are
compared as strings only). Direction note: the PARTNER carries the
completed-lane ledger and the side-measured rows belong to
unstaged/far-future lanes; this kit discharges the pin obligations
early. When those lanes are eventually staged and run, their own
measurements must reproduce these values.
Checks per pin: dup-key identity from the pinned worklist lines
(group size enforced per disclosure), gate 4-pass node-exactness at
15M against the partner ledger, third A/B pair identity at 15M,
cross-row third ledger agreement with the partner witness (all
fields modulo row id, wallS excluded), done markers, and log
hygiene (including the in-driver GATE_PARTNER_MATCH /
THIRD_PARTNER_MATCH confirmations and the absence of
PINHZ21_CONFLICT). Log-hygiene note (incident disclosure, see
README): during the 20:49:00-20:53:39Z window a PID-namespace
misdiagnosis caused up to three driver processes to run concurrently;
duplicate START/gate/third lines exist for r56685 (2 drivers) and r11440 (3 drivers), four
dummy SKIP lines exist before the first PINHZ21_DONE, and the log
contains four PINHZ21_DONE lines (three from the incident window,
one from the single continuation driver, plus one final resume
pass). No log line was ever edited or removed. S6 therefore
enforces: exactly one PINHZ21_START banner, all per-row required
lines present, zero bad tokens anywhere in the whole log, each
row's last SKIP (done) line strictly after its last
THIRD_PARTNER_MATCH line, and the final seven log lines being the
six SKIP lines in driver order followed by PINHZ21_DONE (the final
resume pass that observed all six done markers).

Prints PINHZ21_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("56685", "2186", "worklist-lines-for-r56685.txt",
     "r2186.third.A.15000000.witness", ("2186", "56685"),
     "1152921513331163136", "0", "101", "49182", "1026", "1016",
     "101,0,15000000,2,4558224", "2", "5343906", "2909431", "1218547"),
    ("11440", "1834", "worklist-lines-for-r11440.txt",
     "r1834.third.A.15000000.witness", ("1834", "11440"),
     "1170953495302373408", "1099511627776", "82", "405126", "13880", "11641",
     "82,0,15000000,1,4562567", "1", "5255205", "2937499", "1144340"),
    ("54020", "2155", "worklist-lines-for-r54020.txt",
     "r2155.third.A.15000000.witness", ("2155", "54020"),
     "1157425104234352640", "268435456", "104", "759427", "23737", "23966",
     "104,0,15000000,2,4584153", "2", "5322297", "2904693", "1196643"),
    ("5603", "1480", "worklist-lines-for-r5603.txt",
     "r1480.third.A.15000000.witness", ("1480", "5603"),
     "1225260642341027840", "0", "82", "391144", "11123", "11490",
     "82,0,15000000,1,4658327", "1", "5356769", "3058514", "1235717"),
    ("11366", "1807", "worklist-lines-for-r11366.txt",
     "r1807.third.A.15000000.witness", ("1807", "11366"),
     "1170953495302438912", "1099511627776", "82", "395193", "11247", "11641",
     "82,0,15000000,1,4661922", "1", "5423291", "2928881", "1290011"),
    ("13027", "2191", "worklist-lines-for-r13027.txt",
     "r2191.third.A.15000000.witness", ("2191", "13027"),
     "1152921779619135488", "0", "86", "49187", "7486", "1016",
     "86,0,15000000,2,4707540", "2", "5474818", "3027582", "1338204"),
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
    files = ["output/measure.log", "scripts/measure_pinhz21.sh",
             "scripts/verify_pinhz21.py", "README.md", "MANIFEST-sha256"]
    seen = set()
    for (row, partner, wlf, wit, members, *_rest) in PINS:
        for p in (f"input/r{row}.input.csv", f"input/{wlf}",
                  f"input/{wit}", f"output/r{row}.done",
                  f"output/r{row}.third.done",
                  f"output/r{row}.gate.fields4-8",
                  f"output/r{row}.third.A.15000000",
                  f"output/r{row}.third.B.15000000"):
            if p not in seen:
                files.append(p)
                seen.add(p)
        for i in (1, 2, 3, 4):
            for p in (f"output/r{row}.15000000.pp{i}.out",
                      f"output/r{row}.15000000.pp{i}.err"):
                if p not in seen:
                    files.append(p)
                    seen.add(p)
    for p in files:
        ok(os.path.isfile(os.path.join(kit, p)), f"S0 missing {p}")

    for (row, partner, wlf, wit, members, lo, hi, legal, s5, rcls,
         pcls, gate_f48, tres, tnodes, tsec, ttow) in PINS:
        # ---- S1: dup-key identity from the pinned worklist lines ----
        wl = rdt(f"input/{wlf}").strip().split("\n")
        ok(len(wl) == 1 + len(members)
           and wl[0].startswith("probe_order,"),
           f"S1 {row} worklist header/line count ({len(members)} members)")
        rows = {}
        for line in wl[1:]:
            f = line.strip().split(",")
            rows[f[0]] = f
        ok(set(rows) == set(members),
           f"S1 {row} worklist rows {set(members)}")
        ok(len(members) == 2,
           f"S1 {row} group size matches the claim disclosure (exactly-2-member)")
        rp, rr = rows[partner], rows[row]
        ok(rp[2] == lo and rp[3] == hi and rp[4] == legal,
           f"S1 {partner} key/legal")
        ok(rr[2] == lo and rr[3] == hi and rr[4] == legal,
           f"S1 {row} key/legal")
        ok(rp[2:5] == rr[2:5], f"S1 {row} dup key lo/hi/legal identical")
        ok(rp[1] == rr[1], f"S1 {row} same s5_index ({s5})")
        ok(rp[1] == s5, f"S1 {row} s5_index value {s5}")
        ok(rp[5] == pcls and rr[5] == rcls,
           f"S1 {row} serving classes {pcls}/{rcls}")
        for m in members:
            ok(rows[m][2:5] == [lo, hi, legal],
               f"S1 {row} member {m} key/legal in group file")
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

        # ---- S3: partner ledger agreement ----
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
    ok(log.count("PINHZ21_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ21_START with pin prefixes")
    for (row, partner, _wlf, _wit, _m, _lo, _hi, _legal, _s5, _rcls, _pcls,
         gate_f48, tres, tnodes, _tsec, _ttow) in PINS:
        ok(f"r{row} 15M 4/4 node-exact result={tres} nodes={gate_f48.split(',')[4]}"
           in log, f"S6 r{row} gate log line")
        ok(f"r{row} third pair node-identical cap=15000000 result={tres} nodes={tnodes}"
           in log, f"S6 r{row} third log line")
        ok(f"r{row} GATE_PARTNER_MATCH [{gate_f48}]" in log,
           f"S6 r{row} in-driver GATE_PARTNER_MATCH confirmation")
        ok(f"r{row} THIRD_PARTNER_MATCH" in log,
           f"S6 r{row} in-driver THIRD_PARTNER_MATCH confirmation")
    ok(log.count("PINHZ21_DONE (6 rows)") >= 1, "S6 PINHZ21_DONE line")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ21_CONFLICT", "DEADLINE_STOP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log, f"S6 no {tok} anywhere in the log")
    for (row, partner, _wlf, _wit, _m, _lo, _hi, _legal, _s5, _rcls, _pcls,
         gate_f48, tres, tnodes, _tsec, _ttow) in PINS:
        ok(1 <= log.count(f"START r{row} ") <= 3,
           f"S6 r{row} has 1-3 START lines (2-3 = disclosed duplicates)")
        last_skip = log.rfind(f"r{row} SKIP (done)")
        last_match = log.rfind(f"r{row} THIRD_PARTNER_MATCH")
        ok(last_skip > last_match >= 0,
           f"S6 r{row} last SKIP (done) after its THIRD_PARTNER_MATCH")
    log_lines = [l for l in log.rstrip("\n").split("\n") if l.strip()]
    ok(len(log_lines) >= 7, "S6 log has at least 7 final lines")
    final7 = log_lines[-7:]
    ok(final7[-1].endswith("PINHZ21_DONE (6 rows)"),
       "S6 final line is PINHZ21_DONE")
    for (row, *_rest) in PINS:
        ok(sum(f"r{row} SKIP (done)" in l for l in final7[:-1]) == 1,
           f"S6 final resume pass SKIPs r{row} exactly once")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz21.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 56685 1152921513331163136 0 101" in drv, "S7 driver r56685 args")
    ok("measure_row 11440 1170953495302373408 1099511627776 82" in drv, "S7 driver r11440 args")
    ok("measure_row 54020 1157425104234352640 268435456 104" in drv, "S7 driver r54020 args")
    ok("measure_row 5603 1225260642341027840 0 82" in drv, "S7 driver r5603 args")
    ok("measure_row 11366 1170953495302438912 1099511627776 82" in drv, "S7 driver r11366 args")
    ok("measure_row 13027 1152921779619135488 0 86" in drv, "S7 driver r13027 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon21-side-claim-2010z.md" in drv,
       "S7 driver cites the claim log (worklist pin pinned there)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ21_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ21_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
