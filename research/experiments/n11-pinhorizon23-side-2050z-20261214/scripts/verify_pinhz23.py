#!/usr/bin/env python3
"""verify_pinhz23.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 23 measurement (2050z kit, 6 rows).

Twenty-third batch of the 1530z pin-horizon series, claimed and
measured by the 2050z session (claim f6d5f4255, research/log/
2026-12-14-n11-pinhorizon23-side-claim-2050z.md, published strictly
before PINHZ23_START 21:07:17Z; claim-before-measure holds). Rows
selected by this session's fresh primary-source re-derivation
(mount ledger walk 20:33-20:41Z, 3,100 measured rows, 3,597 dup
groups, 100 qualifying groups / 107 open rows after excluding the
batch 17/18/19/20/21/22 claimed rows), from the pinned probe
worklist sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
exact string comparison per the 1731z awk-precision erratum
83cf1608:
  r63269 == r1796  (row class 10297, UNSTAGED; partner class 11641,
      measured by the 174th-class11641 lane)
  r20991 == r1044  (row class 31894, UNSTAGED; partner class 30565,
      measured by the 160th-class30565 lane; WIN-form, result=1)
  r31036 == r850   (row class 16872, UNSTAGED; partner class 16901,
      measured by the 153rd-class16901 lane)
  r9383  == r1186  (row class 9478, UNSTAGED; partner class 34948,
      measured by the 163rd-class34948 lane)
  r56398 == r2021  (row class 21934, UNSTAGED; partner class 22637,
      measured by the 210th-class22637 lane)
  r54408 == r2036  (row class 23283, UNSTAGED; partner class 22637,
      measured by the 210th-class22637 lane)
All six dup groups are exactly-2-member (verified against the
pinned worklist lines shipped in input/). All six row classes are
UNSTAGED (no lane directory exists for any of classes
10297/31894/16872/9478/21934/23283), so these rows are genuine
far-future lane obligations; this kit discharges the pin obligations
early. When those lanes are eventually staged and run, their own
measurements must reproduce these values.
Checks per pin: dup-key identity from the pinned worklist lines
(exactly-2-member enforced), gate 4-pass node-exactness at 15M
against the partner ledger, third A/B pair identity at 15M,
cross-row third ledger agreement with the partner witness (all
fields modulo row id, wallS excluded), done markers, and log
hygiene (including the in-driver GATE_PARTNER_MATCH /
THIRD_PARTNER_MATCH confirmations and the absence of
PINHZ23_CONFLICT). The resume-safe tail check requires the post-done
tail to consist only of SKIP/DONE lines (at most one resume re-run
appended). Prints PINHZ23_OK checks=<n> BAD=0 on success; one BAD
line per failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("63269", "1796", "worklist-lines-for-r63269.txt",
     "r1796.third.A.15000000.witness", ("1796", "63269"),
     "1152921504606920704", "4100", "93", "360638", "10297", "11641",
     "93,0,15000000,2,5004061", "2", "5821437", "3154415", "1656289"),
    ("20991", "1044", "worklist-lines-for-r20991.txt",
     "r1044.third.A.15000000.witness", ("1044", "20991"),
     "1152923772349579265", "134217728", "90", "887233", "31894", "30565",
     "90,0,15000000,1,5052378", "1", "5877013", "3224038", "1709402"),
    ("31036", "850", "worklist-lines-for-r31036.txt",
     "r850.third.A.15000000.witness", ("850", "31036"),
     "1152922054362791936", "288", "83", "560444", "16872", "16901",
     "83,0,15000000,2,5193883", "2", "5982489", "3416901", "1814163"),
    ("9383", "1186", "worklist-lines-for-r9383.txt",
     "r1186.third.A.15000000.witness", ("1186", "9383"),
     "5764607523034235905", "70368744177664", "94", "228198", "9478", "34948",
     "94,0,15000000,2,5194528", "2", "6066267", "3330676", "1889855"),
    ("56398", "2021", "worklist-lines-for-r56398.txt",
     "r2021.third.A.15000000.witness", ("2021", "56398"),
     "1152921504875286530", "16", "105", "707420", "21934", "22637",
     "105,0,15000000,2,5263762", "2", "6096851", "3297559", "1918907"),
    ("54408", "2036", "worklist-lines-for-r54408.txt",
     "r2036.third.A.15000000.witness", ("2036", "54408"),
     "1152930300968308736", "16", "108", "731381", "23283", "22637",
     "108,0,15000000,2,5310572", "2", "6295899", "3299737", "2112377"),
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
    files = ["output/measure.log", "scripts/measure_pinhz23.sh",
             "scripts/verify_pinhz23.py", "README.md", "MANIFEST-sha256"]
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
           f"S1 {row} group is exactly-2-member (no third member)")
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
    ok(log.count("PINHZ23_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ23_START with pin prefixes")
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
    ok(log.count("PINHZ23_DONE (6 rows)") >= 1, "S6 PINHZ23_DONE line")
    first_done = log.index("PINHZ23_DONE (6 rows)")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ23_CONFLICT", "DEADLINE_STOP", "SKIP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log[:first_done], f"S6 no {tok} before first PINHZ23_DONE")
    tail = log[first_done + len("PINHZ23_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all(("SKIP (done)" in l) or l.endswith("PINHZ23_DONE (6 rows)")
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    ok(tail.count("PINHZ23_DONE (6 rows)") <= 1,
       "S6 at most one resume re-run appended")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz23.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 63269 1152921504606920704 4100 93" in drv, "S7 driver r63269 args")
    ok("measure_row 20991 1152923772349579265 134217728 90" in drv, "S7 driver r20991 args")
    ok("measure_row 31036 1152922054362791936 288 83" in drv, "S7 driver r31036 args")
    ok("measure_row 9383 5764607523034235905 70368744177664 94" in drv, "S7 driver r9383 args")
    ok("measure_row 56398 1152921504875286530 16 105" in drv, "S7 driver r56398 args")
    ok("measure_row 54408 1152930300968308736 16 108" in drv, "S7 driver r54408 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon23-side-claim-2050z.md" in drv,
       "S7 driver cites the claim log (worklist pin pinned there)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ23_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ23_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
