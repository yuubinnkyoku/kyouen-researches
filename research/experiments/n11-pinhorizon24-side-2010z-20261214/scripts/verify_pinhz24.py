#!/usr/bin/env python3
"""verify_pinhz24.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 24 measurement (2010z kit, 6 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations across six groups
selected by the primary-source re-derivation protocol (batch 12
claim 5b95f633, continued through batch 23 claim f6d5f42550),
claimed in research/log/2026-12-14-n11-pinhorizon24-side-claim-2010z.md
(commit 83b21a1d, published 21:12Z, strictly before PINHZ24_START
21:12:27Z; claim-before-measure holds):
  r22674 == r1578  (row class 34812, UNSTAGED; partner class 15453,
      measured by the 170th-class15453 lane)
  r54435 == r2149  (row class 23283, UNSTAGED; partner class 23966,
      measured by the 215th-class23966 lane; NOTE: row class 23283
      is the same unstaged class as batch 23's r54408, different
      dup group and partner lane -- disclosed in the claim)
  r46456 == r743   (row class 31603, UNSTAGED; partner class 31600,
      measured by the 150th-class31600 lane; WIN-form expected)
  r8558  == r1669  (row class 30583, UNSTAGED; partner class 16008,
      measured by the 171st-class16008 lane; WIN-form expected)
  r54504 == r2022  (row class 22095, UNSTAGED; partner class 22637,
      measured by the 210th-class22637 lane)
  r9793  == r760   (row class 6166, UNSTAGED; partner class 10968,
      measured by the 153rd-class10968 lane)
Group sizes are enforced per the disclosure: all six groups
exactly-2-member (verified against the pinned worklist lines
shipped in input/, exact string comparison per the 1731z
awk-precision erratum 83cf1608 -- integer keys beyond 2^53 are
compared as strings only). Direction note: the PARTNER carries the
completed-lane ledger and the side-measured rows belong to
unstaged/far-future lanes; this kit discharges the pin obligations
early. When those lanes are eventually staged and run, their own
measurements must reproduce these values.

LOG SHAPE (disclosed): the driver was killed by an environment
reset after r54435's gate completed (21:14:36Z) and resumed at
21:19:48Z. Consequently the log contains a mid-run SKIP line
(r22674 at 21:19:48) BEFORE the first PINHZ24_DONE, a duplicate
START and gate line for r54435 (its completed gate passes were
skipped on disk and the gate line re-logged by the resume pass),
and two PINHZ24_DONE lines (measurement + final resume pass). No
log line was edited or removed. S6 therefore enforces: exactly one
PINHZ24_START banner, all per-row required lines present, zero bad
tokens anywhere in the whole log, each row's last SKIP (done) line
strictly after its THIRD_PARTNER_MATCH line, at most three
PINHZ24_DONE lines, and the post-done tail consisting only of
SKIP/DONE lines with every row's SKIP present.

Prints PINHZ24_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("22674", "1578", "worklist-lines-for-r22674.txt",
     "r1578.third.A.15000000.witness", ("1578", "22674"),
     "1153202979583561984", "16777216", "82", "518724", "34812", "15453",
     "82,0,15000000,2,5342188", "2", "6210000", "3424881", "2027737"),
    ("54435", "2149", "worklist-lines-for-r54435.txt",
     "r2149.third.A.15000000.witness", ("2149", "54435"),
     "1157425104234221696", "268435456", "110", "749592", "23283", "23966",
     "110,0,15000000,2,5374574", "2", "6281385", "3366776", "2098640"),
    ("46456", "743", "worklist-lines-for-r46456.txt",
     "r743.third.A.15000000.witness", ("743", "46456"),
     "1152921507307978752", "32768", "80", "922913", "31603", "31600",
     "80,0,15000000,1,5380894", "1", "6224979", "3464085", "2042544"),
    ("8558", "1669", "worklist-lines-for-r8558.txt",
     "r1669.third.A.15000000.witness", ("1669", "8558"),
     "1153202979583819776", "1064960", "86", "540560", "30583", "16008",
     "86,0,15000000,1,5508262", "1", "6392886", "3617515", "2209325"),
    ("54504", "2022", "worklist-lines-for-r54504.txt",
     "r2022.third.A.15000000.witness", ("2022", "54504"),
     "1152921504877383680", "16", "103", "712715", "22095", "22637",
     "103,0,15000000,2,5551392", "2", "6459131", "3461084", "2271350"),
    ("9793", "760", "worklist-lines-for-r9793.txt",
     "r760.third.A.15000000.witness", ("760", "9793"),
     "1152925919833292800", "128", "86", "219586", "6166", "10968",
     "86,0,15000000,2,5593896", "2", "6440694", "3632245", "2256892"),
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
    files = ["output/measure.log", "scripts/measure_pinhz24.sh",
             "scripts/verify_pinhz24.py", "README.md", "MANIFEST-sha256"]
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
           f"S1 {row} group exactly-2-member per the claim disclosure")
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

    # ---- S6: measurement log hygiene (disclosed resume shape) ----
    log = rdt("output/measure.log")
    ok(log.count("PINHZ24_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ24_START with pin prefixes")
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
        ok(1 <= log.count(f"START r{row} ") <= 2,
           f"S6 r{row} has 1-2 START lines (2 = disclosed mid-run resume)")
        last_skip = log.rfind(f"r{row} SKIP (done)")
        last_match = log.rfind(f"r{row} THIRD_PARTNER_MATCH")
        ok(last_skip > last_match >= 0,
           f"S6 r{row} last SKIP (done) after its THIRD_PARTNER_MATCH")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ24_CONFLICT", "DEADLINE_STOP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log, f"S6 no {tok} anywhere in the log")
    ok(1 <= log.count("PINHZ24_DONE (6 rows)") <= 3, "S6 PINHZ24_DONE count 1-3")
    first_done = log.index("PINHZ24_DONE (6 rows)")
    tail = log[first_done + len("PINHZ24_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all((("SKIP (done)" in l) or l.endswith("PINHZ24_DONE (6 rows)"))
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz24.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 22674 1153202979583561984 16777216 82" in drv, "S7 driver r22674 args")
    ok("measure_row 54435 1157425104234221696 268435456 110" in drv, "S7 driver r54435 args")
    ok("measure_row 46456 1152921507307978752 32768 80" in drv, "S7 driver r46456 args")
    ok("measure_row 8558 1153202979583819776 1064960 86" in drv, "S7 driver r8558 args")
    ok("measure_row 54504 1152921504877383680 16 103" in drv, "S7 driver r54504 args")
    ok("measure_row 9793 1152925919833292800 128 86" in drv, "S7 driver r9793 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon24-side-claim-2010z.md" in drv,
       "S7 driver cites the claim log (worklist pin pinned there)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ24_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ24_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
