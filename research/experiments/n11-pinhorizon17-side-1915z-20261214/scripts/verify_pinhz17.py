#!/usr/bin/env python3
"""verify_pinhz17.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 17 measurement (1915z claim, 2010z
orphan-reclaim kit, 6 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations across six groups
selected by the primary-source re-derivation protocol (batch 12
claim 5b95f633, continued through batch 16 claim 7ad8320c0),
claimed in
research/log/2026-12-14-n11-pinhorizon17-side-claim-1915z.md
(commit 912e540db, published 20:17:47Z, strictly before
PINHZ17_START 20:18:05Z; claim-before-measure holds):
  r16510 == r1646  (row class 30255, UNSTAGED; partner class 16008,
      measured by the 171st-class16008 lane; WIN-form expected)
  r5721  == r1491  (row class 11598, UNSTAGED; partner class 11490,
      measured by the 168th-class11490 lane)
  r16820 == r1641  (row class 32892, UNSTAGED; partner class 16008,
      measured by the 171st-class16008 lane)
  r23954 == r959   (row class 23777, UNSTAGED; partner class 23482,
      measured by the 154th-class23482 lane, which is also the
      source lane of the pinned worklist itself -- disclosed in
      the claim)
  r48476 == r2068  (row class 20080, UNSTAGED; partner class 23960,
      measured by the 212th-class23960 lane)
  r18695 == r2183  (row class 14767, UNSTAGED; partner class 1016,
      measured by the 172nd-class1016 lane)
Group sizes are enforced per the disclosure: all six groups
exactly-2-member (verified against the pinned worklist lines
shipped in input/, exact string comparison per the 1731z
awk-precision erratum 83cf1608 -- integer keys beyond 2^53 are
compared as strings only). Direction note: the PARTNER carries the
completed-lane ledger and the side-measured rows belong to
unstaged/far-future lanes; this kit discharges the pin obligations
early. When those lanes are eventually staged and run, their own
measurements must reproduce these values.

KIT PROVENANCE (orphan-reclaim, disclosed): the measurement was
executed by the 1915z session (claim 912e540db); its kit
publication was still pending ~70 minutes after PINHZ17_DONE
20:26:02Z, past the 45-minute orphan threshold, so the 2010z
session reclaimed publication per the batch-13 orphan-reclaim
precedent (kit 31c54de6 + 1ee1bc095). The bank and driver on the
knowledge mount were copied byte-exact; this session re-verified
every value against the claim before publishing.

LOG SHAPE (disclosed): the 1915z driver was interrupted and
resumed twice mid-run (environment mortality; the same
resume-safe design as the whole series). Consequently the log
contains two mid-run SKIP lines (r16510 at 20:20:42 and the
20:25:23 block) BEFORE the first PINHZ17_DONE, a duplicate START
line for r5721 and r18695, and a duplicate gate line for r18695
(re-logged by the resume pass after its completed passes were
skipped). No log line was edited or removed. S6 therefore
enforces: exactly one PINHZ17_START banner, all per-row required
lines present, zero bad tokens anywhere in the whole log, the
post-done tail consisting only of SKIP/DONE lines, at most three
PINHZ17_DONE lines, and each row's last SKIP (done) line strictly
after its THIRD_PARTNER_MATCH line.

Prints PINHZ17_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("16510", "1646", "worklist-lines-for-r16510.txt",
     "r1646.third.A.15000000.witness", ("1646", "16510"),
     "1153203048303296512", "16384", "80", "539445", "30255", "16008",
     "80,0,15000000,1,3933301", "1", "4498009", "2541053", "570658"),
    ("5721", "1491", "worklist-lines-for-r5721.txt",
     "r1491.third.A.15000000.witness", ("1491", "5721"),
     "1154047404513755136", "65", "88", "401824", "11598", "11490",
     "88,0,15000000,2,3952442", "2", "4482609", "2555599", "562404"),
    ("16820", "1641", "worklist-lines-for-r16820.txt",
     "r1641.third.A.15000000.witness", ("1641", "16820"),
     "1153202979600596992", "16384", "84", "539060", "32892", "16008",
     "84,0,15000000,2,3972992", "2", "4596850", "2548016", "639287"),
    ("23954", "959", "worklist-lines-for-r23954.txt",
     "r959.third.A.15000000.witness", ("959", "23954"),
     "1152921573594759168", "1040", "87", "754614", "23777", "23482",
     "87,0,15000000,2,3994293", "2", "4533755", "2698688", "585549"),
    ("48476", "2068", "worklist-lines-for-r48476.txt",
     "r2068.third.A.15000000.witness", ("2068", "48476"),
     "1153062242162311168", "66560", "93", "656735", "20080", "23960",
     "93,0,15000000,2,4027981", "2", "4583828", "2647468", "620372"),
    ("18695", "2183", "worklist-lines-for-r18695.txt",
     "r2183.third.A.15000000.witness", ("2183", "18695"),
     "1297071877054791680", "10", "98", "49179", "14767", "1016",
     "98,0,15000000,2,4032800", "2", "4627637", "2610752", "649760"),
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
    files = ["output/measure.log", "scripts/measure_pinhz17.sh",
             "scripts/verify_pinhz17.py", "README.md", "MANIFEST-sha256"]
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
    ok(log.count("PINHZ17_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ17_START with pin prefixes")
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
                "PIN_FAIL", "PINHZ17_CONFLICT", "DEADLINE_STOP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log, f"S6 no {tok} anywhere in the log")
    ok(1 <= log.count("PINHZ17_DONE (6 rows)") <= 3, "S6 PINHZ17_DONE count 1-3")
    first_done = log.index("PINHZ17_DONE (6 rows)")
    tail = log[first_done + len("PINHZ17_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all((("SKIP (done)" in l) or l.endswith("PINHZ17_DONE (6 rows)"))
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz17.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 16510 1153203048303296512 16384 80" in drv, "S7 driver r16510 args")
    ok("measure_row 5721 1154047404513755136 65 88" in drv, "S7 driver r5721 args")
    ok("measure_row 16820 1153202979600596992 16384 84" in drv, "S7 driver r16820 args")
    ok("measure_row 23954 1152921573594759168 1040 87" in drv, "S7 driver r23954 args")
    ok("measure_row 48476 1153062242162311168 66560 93" in drv, "S7 driver r48476 args")
    ok("measure_row 18695 1297071877054791680 10 98" in drv, "S7 driver r18695 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon17-side-claim-1915z.md" in drv,
       "S7 driver cites the claim log (worklist pin pinned there)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ17_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ17_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
