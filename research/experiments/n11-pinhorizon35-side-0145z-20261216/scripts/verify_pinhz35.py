#!/usr/bin/env python3
"""verify_pinhz35.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 35 measurement (0145z session,
2026-12-16, 3 rows: the entire remaining 15M tail).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the three future pin obligations across three
exactly-2-member groups selected by the primary-source re-derivation
protocol (X5R35 recount, 32 checks BAD=0; claim:
research/log/2026-12-16-n11-pinhorizon35-side-claim-0145z.md, commit
8294b3a28f662725d2aa034fe4d30c4e9b1c70cf, published 01:45Z
2026-12-16, strictly before the first measurement invocation was
launched (claim-before-measure holds; the START banner records the
driver's first log write time):
  r11371 == r2234  (row class 11941, UNSTAGED; partner class 6203,
      measured by the 173rd-class6203 lane; LOSS-form expected)
  r37658 == r1047  (row class 29911, UNSTAGED; partner class 30565,
      measured by the 160th-class30565 lane; WIN-form expected)
  r17382 == r1511  (row class 9435, UNSTAGED; partner class 14743,
      measured by the 169th-class14743 lane; LOSS-form expected)
These are exactly the three rows the 0132z 30M-side claim (commit
696fdf1d) explicitly left for the sibling series. Group sizes are
enforced per the disclosure (verified against the pinned worklist
lines shipped in input/, exact string comparison per the 1731z
awk-precision erratum 83cf1608 -- integer keys beyond 2^53 are
compared as strings only). Direction note: the PARTNER carries the
completed-lane ledger and the side-measured rows belong to
unstaged/far-future lanes; this kit discharges the pin obligations
early. When those lanes are eventually staged and run, their own
measurements must reproduce these values. With batch 34's six rows
(claim d9f110ea, in flight by the 2345z continuation at claim time)
these three rows cover all nine 15M qualifying rows of the
post-batch-33 open obligation set.

EXECUTION SHAPE (disclosed, enforced by S6): single session, one
PINHZ35_START banner (2026-12-16 01:47:58Z). The measurement ran as
sequential foreground invocations capped at ~290 seconds each by
the execution environment (kill 1 mid gate of r37658, kill 2 mid
third of r17382), with the driver's resume-safety skipping
completed rows/passes/sides and re-aggregating completed gate
passes. Rows r37658 and r17382 therefore have two START lines
each; r17382 has two gate aggregation lines (its first session
completed the gate before the kill), r37658 one (its first session
was killed mid gate); no log line was edited or removed. A final
resume re-run SKIPs all three rows and appends the second
PINHZ35_DONE (02:00:40Z, rc=0). All raws in output/ are byte-copies
of the append-only bank originals (cmp-verified at staging).

Prints PINHZ35_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("11371", "2234", "worklist-lines-for-r11371.txt",
     "r2234.third.A.15000000.witness", ("2234", "11371"),
     "1153484454560333824", "2129920", "96", "168401", "11941", "6203",
     "96,0,15000000,2,11920289", "2", "14060856", "7647842", "9866552"),
    ("37658", "1047", "worklist-lines-for-r37658.txt",
     "r1047.third.A.15000000.witness", ("1047", "37658"),
     "1152921504640401408", "2170880", "81", "891783", "29911", "30565",
     "81,0,15000000,1,12465228", "1", "14549285", "8069870", "10354981"),
    ("17382", "1511", "worklist-lines-for-r17382.txt",
     "r1511.third.A.15000000.witness", ("1511", "17382"),
     "5764607523042623488", "33554434", "96", "251935", "9435", "14743",
     "96,0,15000000,2,12486325", "2", "14655879", "7841987", "10461575"),
]

# disclosed group sizes per the claim (1731z erratum: string keys only)
GROUP_SIZE = {"11371": 2, "37658": 2, "17382": 2}

# disclosed START-line counts per row (S6): single session, two
# ~290s-cap kills -> second START for r37658 (killed mid gate) and
# r17382 (killed mid third)
START_COUNTS = {"11371": 1, "37658": 2, "17382": 2}

# disclosed gate-aggregation line counts per row (S6): the resume
# re-aggregates completed gate passes for rows killed between gate
# completion and third completion (r17382); r37658's first session
# was killed mid gate so it has one
GATE_LINE_COUNTS = {"11371": 1, "37658": 1, "17382": 2}

# disclosed SKIP (done) counts per row (S6): mid-run resume SKIPs
# of already-done rows + the final all-SKIP re-run
SKIP_COUNTS = {"11371": 3, "37658": 2, "17382": 1}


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
    files = ["output/measure.log", "scripts/measure_pinhz35.sh",
             "scripts/verify_pinhz35.py", "README.md", "MANIFEST-sha256"]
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
    ok(log.count("PINHZ35_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ35_START with pin prefixes")
    ok(log.startswith("2026-12-16 01:47:58 PINHZ35_START"),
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
                "PIN_FAIL", "PINHZ35_CONFLICT", "DEADLINE_STOP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log, f"S6 no {tok} anywhere in the log")
    ok(log.count("PINHZ35_DONE (3 rows)") == 2,
       "S6 exactly two PINHZ35_DONE (completion + final all-SKIP re-run)")
    first_done = log.index("PINHZ35_DONE (3 rows)")
    tail = log[first_done + len("PINHZ35_DONE (3 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all(((( "SKIP (done)" in l) or l.endswith("PINHZ35_DONE (3 rows)")))
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz35.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 11371 1153484454560333824 2129920 96" in drv, "S7 driver r11371 args")
    ok("measure_row 37658 1152921504640401408 2170880 81" in drv, "S7 driver r37658 args")
    ok("measure_row 17382 5764607523042623488 33554434 96" in drv, "S7 driver r17382 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-16-n11-pinhorizon35-side-claim-0145z.md" in drv,
       "S7 driver cites the batch-35 claim log")
    ok("PINHZ35_START" in drv and "PINHZ35_DONE" in drv,
       "S7 driver PINHZ35 log tags")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ35_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ35_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
