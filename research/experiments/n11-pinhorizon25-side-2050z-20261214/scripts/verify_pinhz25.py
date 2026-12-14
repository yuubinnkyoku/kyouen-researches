#!/usr/bin/env python3
"""verify_pinhz25.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 25 measurement (2050z claim, 2225z
ORPHAN-RECLAIM publication, 6 rows).

The batch was claimed by the 2050z session (commit a37e670f95,
research/log/2026-12-14-n11-pinhorizon25-side-claim-2050z.md,
published 21:26:58Z, strictly before PINHZ25_START 21:27:23Z;
claim-before-measure holds) and measured to completion
(PINHZ25_DONE 21:36:29Z), but the 2050z container died before kit
assembly. This kit is the 2225z orphan-reclaim publication (claim
909bfc2582e, research/log/2026-12-14-n11-pinhorizon25-26-orphan-
reclaim-claim-2225z.md, b13/b17 reclaim precedent): every row was
re-verified against the claim from the bank raws and the partner
lane originals BEFORE publication, the input files were regenerated
from the pinned worklist, and the driver is a disclosed reclaim-side
reconstruction from the published batch-27 driver template. The
measure log and raws are the original 2050z bank files, append-only,
unedited. The six future pin obligations:
  r40487 == r2148  (row class 23034, UNSTAGED; partner class 23966,
      measured by the 215th-class23966 lane)
  r20826 == r751   (row class 31893, UNSTAGED; partner class 31600,
      measured by the 150th-class31600 lane)
  r3627  == r2468  (row class 9211, UNSTAGED; partner class 6239,
      measured by the 221st-class6239 lane)
  r31795 == r821   (row class 15180, UNSTAGED; partner class 16901,
      measured by the 153rd-class16901 lane)
  r3646  == r2580  (row class 9211, UNSTAGED; partner class 8247,
      measured by the 222nd-class8247 lane)
  r21015 == r754   (row class 31894, UNSTAGED; partner class 31600,
      measured by the 150th-class31600 lane)
All six dup groups are exactly-2-member (verified against the
pinned worklist lines shipped in input/, exact string comparison
per the 1731z awk-precision erratum 83cf1608 -- integer keys
beyond 2^53 are compared as strings only). Direction note: the
PARTNER carries the completed-lane ledger and the side-measured
rows belong to unstaged/far-future lanes; this kit discharges the
pin obligations early. When those lanes are eventually staged and
run, their own measurements must reproduce these values.
NOTE (disclosed in the claim): r3627 and r3646 share row class 9211
(different dup groups and partner lanes), and r21015 shares row
class 31894 with batch 23's r20991.
Checks per pin: dup-key identity from the pinned worklist lines
(exactly-2-member enforced), gate 4-pass node-exactness at 15M
against the partner ledger, third A/B pair identity at 15M,
cross-row third ledger agreement with the partner witness (all
fields modulo row id, wallS excluded), done markers, and log
hygiene (including the in-driver GATE_PARTNER_MATCH /
THIRD_PARTNER_MATCH confirmations and the absence of
PINHZ25_CONFLICT). The b25 log has NO resume tail (the measuring
container died after DONE; no SKIP re-run was performed) -- S6
enforces exactly one START, one DONE, an empty post-done tail and
zero bad tokens log-wide.
Prints PINHZ25_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("40487", "2148", "worklist-lines-for-r40487.txt",
     "r2148.third.A.15000000.witness", ("2148", "40487"),
     "1157425104234221568", "270532608", "103", "743685", "23034", "23966",
     "103,0,15000000,2,5629378", "2", "6521465", "3564300", "2333546"),
    ("20826", "751", "worklist-lines-for-r20826.txt",
     "r751.third.A.15000000.witness", ("751", "20826"),
     "1152921505714143232", "69206016", "80", "924791", "31893", "31600",
     "80,0,15000000,1,5668075", "1", "6490792", "3785377", "2303253"),
    ("3627", "2468", "worklist-lines-for-r3627.txt",
     "r2468.third.A.15000000.witness", ("2468", "3627"),
     "8070450600967405568", "65536", "88", "199188", "9211", "6239",
     "88,0,15000000,1,5718584", "1", "6631506", "3768225", "2443033"),
    ("31795", "821", "worklist-lines-for-r31795.txt",
     "r821.third.A.15000000.witness", ("821", "31795"),
     "1152921642045800448", "580", "79", "511156", "15180", "16901",
     "79,0,15000000,2,5727256", "2", "6588498", "3796922", "2402130"),
    ("3646", "2580", "worklist-lines-for-r3646.txt",
     "r2580.third.A.15000000.witness", ("2580", "3646"),
     "6052837967905423360", "65536", "82", "297342", "9211", "8247",
     "82,0,15000000,2,5747889", "2", "6672304", "3708937", "2483372"),
    ("21015", "754", "worklist-lines-for-r21015.txt",
     "r754.third.A.15000000.witness", ("754", "21015"),
     "1152921538966586368", "2214592512", "88", "924794", "31894", "31600",
     "88,0,15000000,1,5822601", "1", "6809167", "3618816", "2618059"),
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
    files = ["output/measure.log", "scripts/measure_pinhz25.sh",
             "scripts/verify_pinhz25.py", "README.md", "MANIFEST-sha256"]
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

    # ---- S6: measurement log hygiene (no-resume orphan shape) ----
    log = rdt("output/measure.log")
    ok(log.count("PINHZ25_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ25_START with pin prefixes")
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
    ok(log.count("PINHZ25_DONE (6 rows)") == 1, "S6 exactly one PINHZ25_DONE line")
    first_done = log.index("PINHZ25_DONE (6 rows)")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ25_CONFLICT", "DEADLINE_STOP", "SKIP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log, f"S6 no {tok} anywhere in the log (clean single-pass run)")
    tail = log[first_done + len("PINHZ25_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(tail_lines == [],
       "S6 post-done tail is empty (no resume re-run; container died after DONE, disclosed)")
    ok(log.count("START r") == 6, "S6 exactly six row START lines (no duplicates)")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz25.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 40487 1157425104234221568 270532608 103" in drv, "S7 driver r40487 args")
    ok("measure_row 20826 1152921505714143232 69206016 80" in drv, "S7 driver r20826 args")
    ok("measure_row 3627 8070450600967405568 65536 88" in drv, "S7 driver r3627 args")
    ok("measure_row 31795 1152921642045800448 580 79" in drv, "S7 driver r31795 args")
    ok("measure_row 3646 6052837967905423360 65536 82" in drv, "S7 driver r3646 args")
    ok("measure_row 21015 1152921538966586368 2214592512 88" in drv, "S7 driver r21015 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon25-side-claim-2050z.md" in drv,
       "S7 driver cites the original claim log (worklist pin pinned there)")
    ok("2026-12-14-n11-pinhorizon25-26-orphan-reclaim-claim-2225z.md" in drv
       or "ORPHAN-RECLAIM" in drv,
       "S7 driver discloses the orphan-reclaim reconstruction")
    ok("_n11-pinhorizon25-side-2050z-20261214-bank" in drv,
       "S7 driver BANK constant points at the b25 bank (batch-10 wrong-bank lesson)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ25_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ25_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
