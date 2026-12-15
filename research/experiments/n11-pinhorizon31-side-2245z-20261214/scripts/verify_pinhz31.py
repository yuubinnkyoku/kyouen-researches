#!/usr/bin/env python3
"""verify_pinhz31.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 31 measurement (2245z claim, 2345z
reclaim kit, 6 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations across five groups
(four exactly-2-member, one exactly-3-member) selected by the
primary-source re-derivation protocol (batch 29 claim 593d2bd6,
continued by the 2245z batch-31 claim
research/log/2026-12-14-n11-pinhorizon31-side-claim-2245z.md,
commit published 23:43:24Z, strictly before PINHZ31_START
23:44:22Z; claim-before-measure holds):
  r39372 == r1735  (row class 4227, UNSTAGED; partner class 6040,
      measured by the 173rd-class6040 lane; WIN-form expected)
  r47880 == r1519  (row class 12545, UNSTAGED; partner class 14743,
      measured by the 169th-class14743 lane; LOSS-form expected)
  r28963 == r2244  (row class 5291, UNSTAGED; partner class 6203,
      measured by the 173rd-class6203 lane; LOSS-form expected)
  r39868 == r2244  (row class 5258, UNSTAGED; same partner r2244;
      the r2244 group is EXACTLY-3-MEMBER and both far members are
      discharged in this one batch, b15/b19/b29 precedent)
  r23550 == r1452  (row class 6062, UNSTAGED; partner class 11490,
      measured by the 168th-class11490 lane; WIN-form expected)
  r7249  == r1347  (row class 12184, UNSTAGED; partner class 34912,
      measured by the 166th-class34912 lane; WIN-form expected)
Group sizes are enforced per the disclosure (verified against the
pinned worklist lines shipped in input/, exact string comparison
per the 1731z awk-precision erratum 83cf1608 -- integer keys
beyond 2^53 are compared as strings only). Direction note: the
PARTNER carries the completed-lane ledger and the side-measured
rows belong to unstaged/far-future lanes; this kit discharges the
pin obligations early. When those lanes are eventually staged and
run, their own measurements must reproduce these values.

RECLAIM PROVENANCE (disclosed): the 2245z session's container died
mid-batch on 2026-12-14 (log ends "23:54:50 START r23550"; the
four gate passes of r23550 completed on disk but no aggregation,
no third side, r7249 never started, no PINHZ31_DONE). The 2345z
session (2026-12-15) reclaimed the batch per the orphan-reclaim
precedent (reclaim claim
research/log/2026-12-15-n11-pinhorizon31-reclaim-claim-2345z.md,
commit 9885d92b, published 23:49Z 2026-12-15, before the resume
measurement 23:50:16Z). The published driver
scripts/measure_pinhz31.sh is a disclosed reclaim-side
reconstruction from the published batch-30 driver (b25/b26
reclaim precedent); the ORIGINAL 2245z driver script was lost with
its container. Division of labor, machine-checked by S6 log shape:
rows r39372/r47880/r28963/r39868 (all four gate passes + third
pairs) and r23550's four gate passes were produced by the original
2245z driver under the same pinned protocol; the reclaim driver
executed r23550's gate aggregation + third pair, r7249 in full
(4 gate passes + third pair), and the final all-SKIP resume re-run.
All raws in output/ are byte-copies of the append-only bank
originals (cmp-verified at staging).

LOG SHAPE (disclosed, enforced by S6): exactly one PINHZ31_START
banner (2026-12-14 23:44:22Z, original session). Original-session
sequential resume invocations give r39372 and r28963 two START
lines each and r47880/r39868 one each, with mid-run SKIP (done)
lines for r39372/r47880 at 23:51:05Z (after a container kill, the
resume SKIPped the completed rows). The original session's last
line is "23:54:50 START r23550" (second START for r23550; the
container died after the gate passes finished on disk). The
reclaim session (2026-12-15, time-only lines 23:50:16-23:54:38Z,
so wall-clock order crosses the day boundary) SKIPs the four done
rows, aggregates r23550's existing gate passes (no re-run),
runs r23550's third pair, measures r7249 fully, and logs the first
PINHZ31_DONE (23:53:20Z); a final resume re-run SKIPs all six rows
and appends the second PINHZ31_DONE (23:54:38Z). No log line was
edited or removed.

Prints PINHZ31_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("39372", "1735", "worklist-lines-for-r39372.txt",
     "r1735.third.A.15000000.witness", ("1735", "39372"),
     "1153484454560276480", "544", "83", "157682", "4227", "6040",
     "83,0,15000000,1,8206532", "1", "9609723", "5301433", "5415421"),
    ("47880", "1519", "worklist-lines-for-r47880.txt",
     "r1519.third.A.15000000.witness", ("1519", "47880"),
     "1152921508910202880", "33554434", "87", "427031", "12545", "14743",
     "87,0,15000000,2,8305922", "2", "9733406", "5194318", "5539102"),
    ("28963", "2244", "worklist-lines-for-r28963.txt",
     "r2244.third.A.15000000.witness", ("2244", "28963", "39868"),
     "1152923737989840896", "131200", "83", "197383", "5291", "6203",
     "83,0,15000000,2,8386423", "2", "9664757", "5484973", "5470453"),
    ("39868", "2244", "worklist-lines-for-r39868.txt",
     "r2244.third.A.15000000.witness", ("2244", "28963", "39868"),
     "1152923737989840896", "131200", "83", "197383", "5258", "6203",
     "83,0,15000000,2,8386423", "2", "9664757", "5484973", "5470453"),
    ("23550", "1452", "worklist-lines-for-r23550.txt",
     "r1452.third.A.15000000.witness", ("1452", "23550"),
     "3531103582835245056", "0", "81", "210875", "6062", "11490",
     "81,0,15000000,1,8522015", "1", "9934975", "5651004", "5740673"),
    ("7249", "1347", "worklist-lines-for-r7249.txt",
     "r1347.third.A.15000000.witness", ("1347", "7249"),
     "1152921504607899648", "68719476737", "96", "414090", "12184", "34912",
     "96,0,15000000,1,8879574", "1", "10491093", "5457258", "6296789"),
]

# disclosed group sizes per the claim (1731z erratum: string keys only)
GROUP_SIZE = {"39372": 2, "47880": 2, "28963": 3, "39868": 3,
              "23550": 2, "7249": 2}

# disclosed START-line counts per row (S6): original session 2245z
# (r39372/r28963 two, r47880/r39868 one, r23550 one) + reclaim
# session 2345z (r23550 one, r7249 one)
START_COUNTS = {"39372": 2, "47880": 1, "28963": 2, "39868": 1,
                "23550": 2, "7249": 1}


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
    files = ["output/measure.log", "scripts/measure_pinhz31.sh",
             "scripts/verify_pinhz31.py", "README.md", "MANIFEST-sha256"]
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

    # ---- S6: measurement log hygiene (disclosed two-session resume shape) ----
    log = rdt("output/measure.log")
    ok(log.count("PINHZ31_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ31_START with pin prefixes")
    ok(log.startswith("2026-12-14 23:44:22 PINHZ31_START"),
       "S6 original-session START banner date")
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
        ok(log.count(f"START r{row} ") == START_COUNTS[row],
           f"S6 r{row} has exactly {START_COUNTS[row]} START lines (disclosed two-session shape)")
        last_skip = log.rfind(f"r{row} SKIP (done)")
        last_match = log.rfind(f"r{row} THIRD_PARTNER_MATCH")
        ok(last_skip > last_match >= 0,
           f"S6 r{row} last SKIP (done) after its THIRD_PARTNER_MATCH")
        ok(1 <= log.count(f"r{row} SKIP (done)") <= 3,
           f"S6 r{row} SKIP count 1-3 (mid-run + reclaim + tail)")
    # reclaim-session shape: the 4 done rows are SKIPped before r23550's
    # gate aggregation line (the reclaim resumed at r23550)
    pos_4skip = log.find("r39868 SKIP (done)\n23:50:16 START r23550")
    ok(pos_4skip > 0, "S6 reclaim 4-SKIP block immediately precedes the r23550 resume START")
    pos_r23550_gate = log.find("r23550 15M 4/4 node-exact")
    pos_r23550_start2 = log.find("START r23550", log.find("START r23550") + 1)
    ok(pos_r23550_start2 >= 0 and pos_r23550_gate > pos_r23550_start2,
       "S6 r23550 gate aggregation after its second (reclaim) START")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ31_CONFLICT", "DEADLINE_STOP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log, f"S6 no {tok} anywhere in the log")
    ok(1 <= log.count("PINHZ31_DONE (6 rows)") <= 3, "S6 PINHZ31_DONE count 1-3")
    ok(log.count("PINHZ31_DONE (6 rows)") == 2,
       "S6 exactly two PINHZ31_DONE (reclaim completion + final all-SKIP re-run)")
    first_done = log.index("PINHZ31_DONE (6 rows)")
    tail = log[first_done + len("PINHZ31_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all((("SKIP (done)" in l) or l.endswith("PINHZ31_DONE (6 rows)"))
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz31.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 39372 1153484454560276480 544 83" in drv, "S7 driver r39372 args")
    ok("measure_row 47880 1152921508910202880 33554434 87" in drv, "S7 driver r47880 args")
    ok("measure_row 28963 1152923737989840896 131200 83" in drv, "S7 driver r28963 args")
    ok("measure_row 39868 1152923737989840896 131200 83" in drv, "S7 driver r39868 args")
    ok("measure_row 23550 3531103582835245056 0 81" in drv, "S7 driver r23550 args")
    ok("measure_row 7249 1152921504607899648 68719476737 96" in drv, "S7 driver r7249 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon31-side-claim-2245z.md" in drv,
       "S7 driver cites the original claim log")
    ok("2026-12-15-n11-pinhorizon31-reclaim-claim-2345z.md" in drv,
       "S7 driver cites the reclaim claim log")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ31_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ31_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
