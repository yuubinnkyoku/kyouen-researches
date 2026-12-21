#!/usr/bin/env python3
"""verify_30m.py <kit-dir> -- self-contained verification of the
pin-horizon 30M-side batch measurement (0132z session, 2026-12-16,
8 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the eight future pin obligations across seven
duplicate-key groups (six exactly-2-member, one exactly-3-member)
selected by the primary-source re-derivation protocol of this
session (X5-style, post-batch-33 point-in-time; claim:
research/log/2026-12-16-n11-pinhorizon-30m-side-claim-0132z.md,
commit 696fdf1d061d27d7ae5a183f9944a60c18b318b9, published 01:38:44Z
2026-12-16, strictly before the first measurement invocation was
launched (claim-before-measure holds; the START banner records the
driver's first log write time):
  r41097 == r1654  (row class 15973, UNSTAGED; partner class 16008,
      measured by the 171st-class16008 lane; LOSS-form expected)
  r57155 == r1654  (row class 16004, UNSTAGED; same exactly-3-member
      group as r41097; LOSS-form expected)
  r48689 == r824   (row class 15446, UNSTAGED; partner class 16901,
      measured by the 153rd-class16901 lane; WIN-form expected)
  r57244 == r992   (row class 25840, UNSTAGED; partner class 25835,
      measured by the 156th-class25835 lane; WIN-form expected)
  r31481 == r2067  (row class 20175, UNSTAGED; partner class 23960,
      measured by the 212th-class23960 lane; LOSS-form expected)
  r37333 == r732   (row class 31583, UNSTAGED; partner class 31600,
      measured by the 150th-class31600 lane; WIN-form expected)
  r44392 == r2025  (row class 22239, UNSTAGED; partner class 22637,
      measured by the 210th-class22637 lane; WIN-form expected)
  r59388 == r1008  (row class 25850, UNSTAGED; partner class 25835,
      measured by the 156th-class25835 lane; WIN-form expected)
Group sizes are enforced per the disclosure (verified against the
pinned worklist lines shipped in input/, exact string comparison
per the 1731z awk-precision erratum 83cf1608 -- integer keys
beyond 2^53 are compared as strings only). Direction note: the
PARTNER carries the completed-lane ledger and the side-measured
rows belong to unstaged/far-future lanes; this kit discharges the
pin obligations early. When those lanes are eventually staged and
run, their own measurements must reproduce these values.

EXECUTION SHAPE (disclosed, enforced by S6): single session, one
PINHZ30M_START banner (2026-12-16 01:39:56Z). The measurement ran
as sequential foreground invocations capped at ~300 seconds each
by the execution environment (kills mid gate of r57155, mid gate
of r48689, mid gate of r57244, mid gate of r31481, mid gate of
r37333, mid third of r44392, and one disclosed DEADLINE_STOP for
r59388 at 02:15:10Z when the invocation deadline expired before
the row started; a kill also landed mid third of r59388), with the
driver's resume-safety skipping completed rows/passes/sides and
re-aggregating completed gate passes. Rows r57155 through r59388
therefore have two START lines each (r41097 one), r59388 has two
gate aggregation lines (its first gate completed before the mid-
third kill, so the resume re-aggregated), the other rows one each;
no log line was edited or removed. A final resume re-run SKIPs all
eight rows and appends the second PINHZ30M_DONE (02:21:52Z, rc=0).
All raws in output/ are byte-copies of the append-only bank
originals (cmp-verified at staging).

Prints PINHZ30M_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("41097", "1654", "worklist-lines-for-r41097.txt",
     "r1654.third.A.30000000.witness", ("1654", "41097", "57155"),
     "1162210178838560768", "16384", "90", "539915", "15973", "16008",
     "90,0,30000000,2,16292851", "2", "19555785", "10372204", "15361481"),
    ("57155", "1654", "worklist-lines-for-r57155.txt",
     "r1654.third.A.30000000.witness", ("1654", "41097", "57155"),
     "1162210178838560768", "16384", "90", "539915", "16004", "16008",
     "90,0,30000000,2,16292851", "2", "19555785", "10372204", "15361481"),
    ("48689", "824", "worklist-lines-for-r48689.txt",
     "r824.third.A.30000000.witness", ("824", "48689"),
     "1152922058657628160", "288", "88", "520559", "15446", "16901",
     "88,0,30000000,1,16470187", "1", "19541644", "10459933", "15347340"),
    ("57244", "992", "worklist-lines-for-r57244.txt",
     "r992.third.A.30000000.witness", ("992", "57244"),
     "1152921504609079296", "8", "83", "797258", "25840", "25835",
     "83,0,30000000,1,16698884", "1", "19900010", "10413480", "15705706"),
    ("31481", "2067", "worklist-lines-for-r31481.txt",
     "r2067.third.A.30000000.witness", ("2067", "31481"),
     "1152921504673955840", "66592", "89", "654626", "20175", "23960",
     "89,0,30000000,2,17754847", "2", "20636567", "11325319", "16442263"),
    ("37333", "732", "worklist-lines-for-r37333.txt",
     "r732.third.A.30000000.witness", ("732", "37333"),
     "1152921505160495108", "32768", "83", "911713", "31583", "31600",
     "83,0,30000000,1,20070635", "1", "23783743", "12724625", "19589439"),
    ("44392", "2025", "worklist-lines-for-r44392.txt",
     "r2025.third.A.30000000.witness", ("2025", "44392"),
     "1152921504875810816", "16", "95", "717567", "22239", "22637",
     "95,0,30000000,1,22643388", "1", "26893379", "13787985", "22699075"),
    ("59388", "1008", "worklist-lines-for-r59388.txt",
     "r1008.third.A.30000000.witness", ("1008", "59388"),
     "1170935903116464128", "8", "90", "810109", "25850", "25835",
     "90,0,30000000,1,24702947", "1", "29417344", "15188583", "25223040"),
]

# disclosed group sizes per the claim (1731z erratum: string keys only)
GROUP_SIZE = {"41097": 3, "57155": 3, "48689": 2, "57244": 2,
              "31481": 2, "37333": 2, "44392": 2, "59388": 2}

# disclosed START-line counts per row (S6): single session, ~300s-cap
# kills -> second START for r57155..r59388 (r41097 completed within the
# first invocation)
START_COUNTS = {"41097": 1, "57155": 2, "48689": 2, "57244": 2,
               "31481": 2, "37333": 2, "44392": 2, "59388": 2}

# disclosed gate-aggregation line counts per row (S6): the resume
# re-aggregates completed gate passes for rows killed between gate
# completion and third completion (only r59388: its first gate
# completed at 02:18:39Z before the mid-third kill); every other
# resumed row was killed mid gate, so its gate completed exactly once
GATE_LINE_COUNTS = {"41097": 1, "57155": 1, "48689": 1, "57244": 1,
                   "31481": 1, "37333": 1, "44392": 1, "59388": 2}

# disclosed SKIP (done) counts per row (S6): mid-run resume SKIPs
# of already-done rows + the final all-SKIP re-run
SKIP_COUNTS = {"41097": 9, "57155": 8, "48689": 7, "57244": 6,
               "31481": 5, "37333": 4, "44392": 3, "59388": 1}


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
    files = ["output/measure.log", "scripts/measure_30m.sh",
             "scripts/verify_30m.py", "scripts/x5_rederive_postb33.py",
             "output/x5-run1.log", "output/x5-run2.log",
             "README.md", "MANIFEST-sha256"]
    seen = set()
    for (row, partner, wlf, wit, members, *_rest) in PINS:
        for p in (f"input/r{row}.input.csv", f"input/{wlf}",
                  f"input/{wit}", f"output/r{row}.done",
                  f"output/r{row}.third.done",
                  f"output/r{row}.gate.fields4-8",
                  f"output/r{row}.third.A.30000000",
                  f"output/r{row}.third.B.30000000"):
            if p not in seen:
                files.append(p)
                seen.add(p)
        for i in (1, 2, 3, 4):
            for p in (f"output/r{row}.30000000.pp{i}.out",
                      f"output/r{row}.30000000.pp{i}.err"):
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
        ok(len(members) == GROUP_SIZE[row],
           f"S1 {row} group exactly-{GROUP_SIZE[row]}-member per the claim disclosure")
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
            p = f"output/r{row}.30000000.pp{i}.out"
            f48, f = gate_fields(p)
            ok(f48 == gate_f48, f"S2 {row} pp{i} fields4-8 == {partner} ledger")
            ok(f is not None and f[9] == lo and f[10] == hi,
               f"S2 {row} pp{i} key in replay line")
            ok("# replay_done" in rdt(p), f"S2 {row} pp{i} replay_done marker")
            ok(rd(f"output/r{row}.30000000.pp{i}.err") == b"",
               f"S2 {row} pp{i} empty stderr")
            g.append(f48)
        ok(len(set(g)) == 1, f"S2 {row} gate 4/4 node-exact")

        # ---- S3: partner ledger agreement ----
        ok(set(g) == {gate_f48},
           f"S3 {row} gate node-exact agreement with {partner} ledger (dup pin)")

        # ---- S4: third pair ----
        def third_fields(path):
            return rdt(path).strip().split(",")

        ta = third_fields(f"output/r{row}.third.A.30000000")
        tb = third_fields(f"output/r{row}.third.B.30000000")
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
        ok(rdt(f"output/r{row}.done") == f"{resn} {gate_f48.split(',')[4]} 30000000\n",
           f"S5 {row} done marker")
        ok(rdt(f"output/r{row}.third.done") ==
           f"{tres} {tnodes} 30000000 pair-identical\n", f"S5 {row} third.done marker")
        ok(rdt(f"output/r{row}.gate.fields4-8").strip() == gate_f48,
           f"S5 {row} gate fields file")

    # ---- S6: measurement log hygiene (disclosed single-session
    # multi-invocation resume shape) ----
    log = rdt("output/measure.log")
    ok(log.count("PINHZ30M_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ30M_START with pin prefixes")
    ok(log.startswith("2026-12-16 01:39:56 PINHZ30M_START"),
       "S6 single-session START banner date")
    for (row, partner, _wlf, _wit, _m, _lo, _hi, _legal, _s5, _rcls, _pcls,
         gate_f48, tres, tnodes, _tsec, _ttow) in PINS:
        gnodes = gate_f48.split(",")[4]
        ok(log.count(f"r{row} 30M 4/4 node-exact result={tres} nodes={gnodes}")
           == GATE_LINE_COUNTS[row],
           f"S6 r{row} gate log line count {GATE_LINE_COUNTS[row]} (disclosed resume shape)")
        ok(log.count(f"r{row} third pair node-identical cap=30000000 result={tres} nodes={tnodes}")
           == 1, f"S6 r{row} third log line exactly once")
        ok(log.count(f"r{row} GATE_PARTNER_MATCH [{gate_f48}]")
           == GATE_LINE_COUNTS[row],
           f"S6 r{row} in-driver GATE_PARTNER_MATCH count {GATE_LINE_COUNTS[row]}")
        ok(log.count(f"r{row} THIRD_PARTNER_MATCH") == 1,
           f"S6 r{row} in-driver THIRD_PARTNER_MATCH exactly once")
        ok(log.count(f"START r{row} ") == START_COUNTS[row],
           f"S6 r{row} has exactly {START_COUNTS[row]} START lines (disclosed resume shape)")
        ok(log.count(f"r{row} SKIP (done)") == SKIP_COUNTS[row],
           f"S6 r{row} SKIP count {SKIP_COUNTS[row]} (mid-run resumes + tail)")
        last_skip = log.rfind(f"r{row} SKIP (done)")
        last_match = log.rfind(f"r{row} THIRD_PARTNER_MATCH")
        ok(last_skip > last_match >= 0,
           f"S6 r{row} last SKIP (done) after its THIRD_PARTNER_MATCH")
    # measurement order: ascending partner gate node count, each row's
    # first START precedes the next row's first START
    firsts = [log.find(f"START r{row} ") for (row, *_r) in PINS]
    ok(all(x >= 0 for x in firsts) and firsts == sorted(firsts),
       "S6 rows measured in the claimed cheapest-first order")
    # every re-START (resume) follows a SKIP block of the rows
    # already done at that point (no orphan re-START)
    for (row, *_r) in PINS:
        if START_COUNTS[row] == 2:
            second = log.find(f"START r{row} ", log.find(f"START r{row} ") + 1)
            ok(log.rfind("SKIP (done)", 0, second) > log.find(f"START r{row} "),
               f"S6 r{row} second START follows a mid-run SKIP block (resume)")
    # disclosed DEADLINE_STOP: exactly one, for r59388 at 02:15:10Z
    ok(log.count("DEADLINE_STOP") == 1
       and "02:15:10 r59388 DEADLINE_STOP" in log,
       "S6 exactly one disclosed DEADLINE_STOP (r59388 deadline boundary)")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ30M_CONFLICT",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log, f"S6 no {tok} anywhere in the log")
    ok(log.count("PINHZ30M_DONE (8 rows)") == 2,
       "S6 exactly two PINHZ30M_DONE (completion + final all-SKIP re-run)")
    first_done = log.index("PINHZ30M_DONE (8 rows)")
    tail = log[first_done + len("PINHZ30M_DONE (8 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all(((( "SKIP (done)" in l) or l.endswith("PINHZ30M_DONE (8 rows)")))
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail")

    # ---- S6b: X5 re-derivation evidence (selection basis) ----
    x1 = rdt("output/x5-run1.log")
    x2 = rdt("output/x5-run2.log")
    ok(x1 == x2, "S6b x5 re-derivation runs byte-identical")
    ok("X5POSTB33_OK checks=51 BAD=0" in x1,
       "S6b x5 re-derivation green (51 checks)")
    ok("X5: top-6 cheapest 15M rows == b34 selection" in x1
       and "PASS" in x1.split("X5: top-6 cheapest 15M rows == b34 selection")[0].split("\n")[-1],
       "S6b x5 cross-checks the b34 claim selection")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_30m.sh")
    ok("--exact-replay-budget=30000000" in drv, "S7 driver 30M gate budget")
    ok("--cap=30000000" in drv, "S7 driver 30M third cap (matches partner caps)")
    ok("measure_row 41097 1162210178838560768 16384 90" in drv, "S7 driver r41097 args")
    ok("measure_row 57155 1162210178838560768 16384 90" in drv, "S7 driver r57155 args")
    ok("measure_row 48689 1152922058657628160 288 88" in drv, "S7 driver r48689 args")
    ok("measure_row 57244 1152921504609079296 8 83" in drv, "S7 driver r57244 args")
    ok("measure_row 31481 1152921504673955840 66592 89" in drv, "S7 driver r31481 args")
    ok("measure_row 37333 1152921505160495108 32768 83" in drv, "S7 driver r37333 args")
    ok("measure_row 44392 1152921504875810816 16 95" in drv, "S7 driver r44392 args")
    ok("measure_row 59388 1170935903116464128 8 90" in drv, "S7 driver r59388 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-16-n11-pinhorizon-30m-side-claim-0132z.md" in drv,
       "S7 driver cites the 30M-side claim log")
    ok("PINHZ30M_START" in drv and "PINHZ30M_DONE" in drv,
       "S7 driver PINHZ30M log tags")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ30M_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ30M_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
