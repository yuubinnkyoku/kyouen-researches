#!/usr/bin/env python3
"""verify_pinhz33.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 33 measurement (2345z session,
2026-12-16, 6 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations across six
exactly-2-member groups selected by the primary-source re-derivation
protocol (batch 29 claim 593d2bd6, continued by the batch-32 session
log 9ebce8ad snapshot 22/23, re-derived and claimed by this session:
research/log/2026-12-16-n11-pinhorizon33-side-claim-2345z.md, commit
6ad0648721dac88ae779ae39baede501d8782668, published 00:50Z
2026-12-16, strictly before the first measurement invocation was
launched (claim-before-measure holds; the START banner records the
driver's first log write time):
  r15727 == r991   (row class 25359, UNSTAGED; partner class 25835,
      measured by the 156th-class25835 lane; WIN-form expected)
  r22737 == r1611  (row class 34848, UNSTAGED; partner class 15453,
      measured by the 170th-class15453 lane; LOSS-form expected)
  r40233 == r2020  (row class 21857, UNSTAGED; partner class 22637,
      measured by the 210th-class22637 lane; LOSS-form expected)
  r20217 == r1614  (row class 30541, UNSTAGED; partner class 15453,
      measured by the 170th-class15453 lane; LOSS-form expected)
  r60914 == r1066  (row class 30564, UNSTAGED; partner class 30565,
      measured by the 160th-class30565 lane; WIN-form expected)
  r20697 == r734   (row class 31065, UNSTAGED; partner class 31600,
      measured by the 150th-class31600 lane; LOSS-form expected)
Group sizes are enforced per the disclosure (verified against the
pinned worklist lines shipped in input/, exact string comparison
per the 1731z awk-precision erratum 83cf1608 -- integer keys
beyond 2^53 are compared as strings only). Direction note: the
PARTNER carries the completed-lane ledger and the side-measured
rows belong to unstaged/far-future lanes; this kit discharges the
pin obligations early. When those lanes are eventually staged and
run, their own measurements must reproduce these values.

EXECUTION SHAPE (disclosed, enforced by S6): single session, one
PINHZ33_START banner (2026-12-16 00:51:33Z). The measurement ran as
sequential foreground invocations capped at 300 seconds each by
the execution environment (kills without log lines mid third of
r22737, right after the first START of r20217, and mid third of
r60914), with the driver's resume-safety skipping completed
rows/passes/sides and re-aggregating completed gate passes. Rows
r22737 and r60914 therefore have two START lines and two gate
aggregation lines each, r20217 two START lines and one gate
aggregation line, the other rows one each; no log line was edited
or removed. A final resume re-run SKIPs all six rows and appends
the second PINHZ33_DONE (01:09:30Z, rc=0). All raws in output/ are
byte-copies of the append-only bank originals (cmp-verified at
staging).

Prints PINHZ33_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("15727", "991", "worklist-lines-for-r15727.txt",
     "r991.third.A.15000000.witness", ("991", "15727"),
     "1152921504606982145", "8", "88", "795081", "25359", "25835",
     "88,0,15000000,1,10493380", "1", "12677765", "6461258", "8483461"),
    ("22737", "1611", "worklist-lines-for-r22737.txt",
     "r1611.third.A.15000000.witness", ("1611", "22737"),
     "1154047404513689604", "85899345920", "86", "521085", "34848", "15453",
     "86,0,15000000,2,10603748", "2", "12458404", "6766758", "8264100"),
    ("40233", "2020", "worklist-lines-for-r40233.txt",
     "r2020.third.A.15000000.witness", ("2020", "40233"),
     "1152921504875286532", "16", "96", "704585", "21857", "22637",
     "96,0,15000000,2,10645635", "2", "12634108", "6678877", "8439804"),
    ("20217", "1614", "worklist-lines-for-r20217.txt",
     "r1614.third.A.15000000.witness", ("1614", "20217"),
     "1153202979583557888", "17825792", "78", "521270", "30541", "15453",
     "78,0,15000000,2,10679198", "2", "12636200", "7209186", "8441896"),
    ("60914", "1066", "worklist-lines-for-r60914.txt",
     "r1066.third.A.15000000.witness", ("1066", "60914"),
     "1152921505143980032", "1081344", "85", "903065", "30564", "30565",
     "85,0,15000000,1,10738527", "1", "12628072", "6909762", "8433768"),
    ("20697", "734", "worklist-lines-for-r20697.txt",
     "r734.third.A.15000000.witness", ("734", "20697"),
     "1152921505160495105", "32768", "88", "914090", "31065", "31600",
     "88,0,15000000,2,10890331", "2", "12230220", "6508297", "8035916"),
]

# disclosed group sizes per the claim (1731z erratum: string keys only)
GROUP_SIZE = {"15727": 2, "22737": 2, "40233": 2, "20217": 2,
              "60914": 2, "20697": 2}

# disclosed START-line counts per row (S6): single session, three
# 300s-cap kills -> second START for r22737, r20217, r60914
START_COUNTS = {"15727": 1, "22737": 2, "40233": 1, "20217": 2,
                "60914": 2, "20697": 1}

# disclosed gate-aggregation line counts per row (S6): the resume
# re-aggregates completed gate passes for rows killed between gate
# completion and third completion (r22737, r60914); r20217's first
# START was killed before any pass completed so it has one
GATE_LINE_COUNTS = {"15727": 1, "22737": 2, "40233": 1, "20217": 1,
                    "60914": 2, "20697": 1}

# disclosed SKIP (done) counts per row (S6): mid-run resume SKIPs
# of already-done rows + the final all-SKIP re-run
SKIP_COUNTS = {"15727": 4, "22737": 3, "40233": 3, "20217": 2,
               "60914": 1, "20697": 1}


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
    files = ["output/measure.log", "scripts/measure_pinhz33.sh",
             "scripts/verify_pinhz33.py", "README.md", "MANIFEST-sha256"]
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

    # ---- S6: measurement log hygiene (disclosed single-session
    # multi-invocation resume shape) ----
    log = rdt("output/measure.log")
    ok(log.count("PINHZ33_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ33_START with pin prefixes")
    ok(log.startswith("2026-12-16 00:51:33 PINHZ33_START"),
       "S6 single-session START banner date")
    for (row, partner, _wlf, _wit, _m, _lo, _hi, _legal, _s5, _rcls, _pcls,
         gate_f48, tres, tnodes, _tsec, _ttow) in PINS:
        gnodes = gate_f48.split(",")[4]
        ok(log.count(f"r{row} 15M 4/4 node-exact result={tres} nodes={gnodes}")
           == GATE_LINE_COUNTS[row],
           f"S6 r{row} gate log line count {GATE_LINE_COUNTS[row]} (disclosed resume shape)")
        ok(log.count(f"r{row} third pair node-identical cap=15000000 result={tres} nodes={tnodes}")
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
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ33_CONFLICT", "DEADLINE_STOP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log, f"S6 no {tok} anywhere in the log")
    ok(log.count("PINHZ33_DONE (6 rows)") == 2,
       "S6 exactly two PINHZ33_DONE (completion + final all-SKIP re-run)")
    first_done = log.index("PINHZ33_DONE (6 rows)")
    tail = log[first_done + len("PINHZ33_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all(((("SKIP (done)" in l) or l.endswith("PINHZ33_DONE (6 rows)")))
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz33.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 15727 1152921504606982145 8 88" in drv, "S7 driver r15727 args")
    ok("measure_row 22737 1154047404513689604 85899345920 86" in drv, "S7 driver r22737 args")
    ok("measure_row 40233 1152921504875286532 16 96" in drv, "S7 driver r40233 args")
    ok("measure_row 20217 1153202979583557888 17825792 78" in drv, "S7 driver r20217 args")
    ok("measure_row 60914 1152921505143980032 1081344 85" in drv, "S7 driver r60914 args")
    ok("measure_row 20697 1152921505160495105 32768 88" in drv, "S7 driver r20697 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-16-n11-pinhorizon33-side-claim-2345z.md" in drv,
       "S7 driver cites the batch-33 claim log")
    ok("PINHZ33_START" in drv and "PINHZ33_DONE" in drv,
       "S7 driver PINHZ33 log tags")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ33_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ33_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
