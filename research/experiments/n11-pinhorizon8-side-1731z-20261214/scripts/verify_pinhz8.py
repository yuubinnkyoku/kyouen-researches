#!/usr/bin/env python3
"""verify_pinhz8.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 8 measurement (1731z kit, 6 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations selected from the
1515z dup-audit pin-horizon decomposition (kit 454bcc55 / addendum
49d56e5a) and claimed in
research/log/2026-12-14-n11-pinhorizon8-side-claim-1731z.md
(commit d7019977, published before measurement start; group-structure
erratum 83cf1608):
  r52541 == r964   (row class 23961, UNSTAGED; partner class 23482,
      measured by the 154th-class23482 lane)
  r44406 == r939   (row class 22239, UNSTAGED; partner class 23482,
      measured by the 154th-class23482 lane)
  r40470 == r2092  (row class 23034, UNSTAGED; partner class 23960,
      measured by the 212th-class23960 lane)
  r31277 == r893   (row class 19723, UNSTAGED; partner class 19749,
      measured by the 153rd-class19749 lane)
  r40447 == r2035  (row class 23034, UNSTAGED; partner class 22637,
      measured by the 210th-class22637 lane)
  r54221 == r962   (row class 23965, UNSTAGED; partner class 23482,
      measured by the 154th-class23482 lane)
All six dup groups are exactly-2-member (string-grep verified; the
claim's initial 4-member reading for r54221 was an awk
double-precision artifact corrected by erratum 83cf1608 -- r66/r960
carry the different key 1157425104234217473:269484032). Direction
note: the PARTNER carries the completed-lane ledger and the
side-measured rows belong to unstaged/far-future lanes; this kit
discharges the pin obligations early. When those lanes are
eventually staged and run, their own measurements must reproduce
these values.
Checks per pin: dup-key identity from the pinned worklist lines
(exactly-2-member enforced), gate 4-pass node-exactness at 15M
against the partner ledger, third A/B pair identity at 15M,
cross-row third ledger agreement with the partner witness (all
fields modulo row id, wallS excluded), done markers, and log
hygiene (including the in-driver GATE_PARTNER_MATCH /
THIRD_PARTNER_MATCH confirmations and the absence of
PINHZ_CONFLICT). The resume-safe tail check allows SKIP re-run lines
after the first PINHZ8_DONE (at most two appended DONE markers).

Prints PINHZ8_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("52541", "964", "worklist-lines-r964-r52541.txt",
     "r964.third.A.15000000.witness", ("964", "52541"),
     "1152922604185583616", "16778240", "101", "754619", "23961", "23482",
     "101,0,15000000,2,2702095", "2", "3071934", "1790477", "45888"),
    ("44406", "939", "worklist-lines-r939-r44406.txt",
     "r939.third.A.15000000.witness", ("939", "44406"),
     "1152921573595283456", "16", "96", "718579", "22239", "23482",
     "96,0,15000000,2,2731538", "2", "3080874", "1846606", "43770"),
    ("40470", "2092", "worklist-lines-r2092-r40470.txt",
     "r2092.third.A.15000000.witness", ("2092", "40470"),
     "1152921505210826752", "66560", "101", "743667", "23034", "23960",
     "101,0,15000000,2,2744489", "2", "3101253", "1858283", "49252"),
    ("31277", "893", "worklist-lines-r893-r31277.txt",
     "r893.third.A.15000000.witness", ("893", "31277"),
     "1152922123115692032", "32", "83", "642333", "19723", "19749",
     "83,0,15000000,2,2772419", "2", "3128318", "1872800", "56672"),
    ("40447", "2035", "worklist-lines-r2035-r40447.txt",
     "r2035.third.A.15000000.witness", ("2035", "40447"),
     "1152921504908840960", "16", "98", "731313", "23034", "22637",
     "98,0,15000000,2,2779714", "2", "3141323", "1846409", "53829"),
    ("54221", "962", "worklist-lines-r962-r54221.txt",
     "r962.third.A.15000000.witness", ("962", "54221"),
     "1157425104234217474", "269484032", "101", "754617", "23965", "23482",
     "101,0,15000000,2,2796857", "2", "3222232", "1781333", "65621"),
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
    files = ["output/measure.log", "scripts/measure_pinhz8.sh",
             "scripts/verify_pinhz8.py", "README.md", "MANIFEST-sha256"]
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
           f"S1 {row} group is exactly-2-member (erratum 83cf1608: r66/r960 are a different key)")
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
    ok(log.count("PINHZ8_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ8_START with pin prefixes")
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
    ok(log.count("PINHZ8_DONE (6 rows)") >= 1, "S6 PINHZ8_DONE line")
    first_done = log.index("PINHZ8_DONE (6 rows)")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ_CONFLICT", "DEADLINE_STOP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log[:first_done], f"S6 no {tok} before first PINHZ8_DONE")
    tail = log[first_done + len("PINHZ8_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all(("SKIP (done)" in l) or l.endswith("PINHZ8_DONE (6 rows)")
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    ok(tail.count("PINHZ8_DONE (6 rows)") <= 2,
       "S6 at most two resume re-runs appended (README-disclosed if present)")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail or tail.count("PINHZ8_DONE (6 rows)") == 0,
           f"S6 r{row} SKIP appears in the resume tail (if a re-run was appended)")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz8.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 52541 1152922604185583616 16778240 101" in drv, "S7 driver r52541 args")
    ok("measure_row 44406 1152921573595283456 16 96" in drv, "S7 driver r44406 args")
    ok("measure_row 40470 1152921505210826752 66560 101" in drv, "S7 driver r40470 args")
    ok("measure_row 31277 1152922123115692032 32 83" in drv, "S7 driver r31277 args")
    ok("measure_row 40447 1152921504908840960 16 98" in drv, "S7 driver r40447 args")
    ok("measure_row 54221 1157425104234217474 269484032 101" in drv, "S7 driver r54221 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon8-side-claim-1731z.md" in drv,
       "S7 driver cites the claim log (worklist pin pinned there)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ8_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ8_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
