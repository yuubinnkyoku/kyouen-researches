#!/usr/bin/env python3
"""verify_pinhz22.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 22 measurement (2050z kit, 6 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations selected by the fresh
primary-source re-derivation of the 2050z session (mount ledger
re-dumped 20:33-20:41Z, 3,100 measured rows; worklist dup groups
crossed against the full lane/bank ledger index; batch 17/18/19/20
rows excluded by their claim commits; batch 21 rows excluded by the
2010z claim 57ec7316d -- this session's independent re-derivation
converged on the identical batch-21 selection, disclosed in the
claim) and claimed in
research/log/2026-12-14-n11-pinhorizon22-side-claim-2050z.md
(commit 879798eba, published 20:53:30Z, strictly before PINHZ22_START
20:53:57Z; claim-before-measure holds):
  r31459 == r2120  (row class 20175, UNSTAGED; partner class 23966,
      measured by the 215th-class23966 lane)
  r30783 == r2016  (row class 21470, UNSTAGED; partner class 22637,
      measured by the 210th-class22637 lane)
  r49556 == r1797  (row class 10355, UNSTAGED; partner class 11641,
      measured by the 174th-class11641 lane)
  r9319  == r1184  (row class 6518, UNSTAGED; partner class 34948,
      measured by the 163rd-class34948 lane)
  r54074 == r2015  (row class 21387, UNSTAGED; partner class 22637,
      measured by the 210th-class22637 lane)
  r28794 == r1917  (row class 13708, UNSTAGED; partner class 14338,
      measured by the 205th-class14338 lane)
All six dup groups are exactly-2-member (verified against the
pinned worklist lines shipped in input/, exact string comparison
per the 1731z awk-precision erratum 83cf1608 -- integer keys
beyond 2^53 are compared as strings only). Direction note: the
PARTNER carries the completed-lane ledger and the side-measured
rows belong to unstaged/far-future lanes; this kit discharges the
pin obligations early. When those lanes are eventually staged and
run, their own measurements must reproduce these values.
Checks per pin: dup-key identity from the pinned worklist lines
(exactly-2-member enforced), gate 4-pass node-exactness at 15M
against the partner ledger, third A/B pair identity at 15M,
cross-row third ledger agreement with the partner witness (all
fields modulo row id, wallS excluded), done markers, and log
hygiene (including the in-driver GATE_PARTNER_MATCH /
THIRD_PARTNER_MATCH confirmations and the absence of
PINHZ22_CONFLICT). The resume-safe tail check requires the post-done
tail to consist only of SKIP/DONE lines.
Prints PINHZ22_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("31459", "2120", "worklist-lines-for-r31459.txt",
     "r2120.third.A.15000000.witness", ("2120", "31459"),
     "1157425241673175040", "268435456", "97", "605303", "20175", "23966",
     "97,0,15000000,2,4793605", "2", "5502047", "3111994", "1359771"),
    ("30783", "2016", "worklist-lines-for-r30783.txt",
     "r2016.third.A.15000000.witness", ("2016", "30783"),
     "1152921504875286784", "16", "97", "689198", "21470", "22637",
     "97,0,15000000,2,4799170", "2", "5556866", "3092834", "1407727"),
    ("49556", "1797", "worklist-lines-for-r49556.txt",
     "r1797.third.A.15000000.witness", ("1797", "49556"),
     "1152921504606928896", "4100", "91", "364048", "10355", "11641",
     "91,0,15000000,2,4812101", "2", "5587964", "3042721", "1439901"),
    ("9319", "1184", "worklist-lines-for-r9319.txt",
     "r1184.third.A.15000000.witness", ("1184", "9319"),
     "3458764513820541953", "70368744177664", "94", "119745", "6518", "34948",
     "94,0,15000000,2,4893862", "2", "5767001", "3181444", "1599262"),
    ("54074", "2015", "worklist-lines-for-r54074.txt",
     "r2015.third.A.15000000.witness", ("2015", "54074"),
     "1152921504875287040", "16", "106", "685766", "21387", "22637",
     "106,0,15000000,2,4897983", "2", "5702443", "3083402", "1540735"),
    ("28794", "1917", "worklist-lines-for-r28794.txt",
     "r1917.third.A.15000000.witness", ("1917", "28794"),
     "1152921538966585376", "544", "88", "472284", "13708", "14338",
     "88,0,15000000,2,4948713", "2", "5708334", "3157915", "1553663"),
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
    files = ["output/measure.log", "scripts/measure_pinhz22.sh",
             "scripts/verify_pinhz22.py", "README.md", "MANIFEST-sha256"]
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
    ok(log.count("PINHZ22_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ22_START with pin prefixes")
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
    ok(log.count("PINHZ22_DONE (6 rows)") >= 1, "S6 PINHZ22_DONE line")
    first_done = log.index("PINHZ22_DONE (6 rows)")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ22_CONFLICT", "DEADLINE_STOP", "SKIP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log[:first_done], f"S6 no {tok} before first PINHZ22_DONE")
    tail = log[first_done + len("PINHZ22_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all(("SKIP (done)" in l) or l.endswith("PINHZ22_DONE (6 rows)")
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    ok(tail.count("PINHZ22_DONE (6 rows)") <= 2,
       "S6 at most two resume re-runs appended")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz22.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 31459 1157425241673175040 268435456 97" in drv, "S7 driver r31459 args")
    ok("measure_row 30783 1152921504875286784 16 97" in drv, "S7 driver r30783 args")
    ok("measure_row 49556 1152921504606928896 4100 91" in drv, "S7 driver r49556 args")
    ok("measure_row 9319 3458764513820541953 70368744177664 94" in drv, "S7 driver r9319 args")
    ok("measure_row 54074 1152921504875287040 16 106" in drv, "S7 driver r54074 args")
    ok("measure_row 28794 1152921538966585376 544 88" in drv, "S7 driver r28794 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon22-side-claim-2050z.md" in drv,
       "S7 driver cites the claim log (worklist pin pinned there)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ22_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ22_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
