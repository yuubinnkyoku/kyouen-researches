#!/usr/bin/env python3
"""verify_pinhz26.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 26 measurement (2010z claim, 2225z
ORPHAN-RECLAIM publication, 6 rows).

The batch was claimed by the 2010z session (commit 80c9468793,
research/log/2026-12-14-n11-pinhorizon26-side-claim-2010z.md,
published 21:33:38Z, strictly before PINHZ26_START 21:33:56Z;
claim-before-measure holds) and measured to completion
(PINHZ26_DONE 21:43:25Z), but the 2010z container died before kit
assembly. This kit is the 2225z orphan-reclaim publication (claim
909bfc2582e, research/log/2026-12-14-n11-pinhorizon25-26-orphan-
reclaim-claim-2225z.md, b13/b17 reclaim precedent): every row was
re-verified against the claim from the bank raws and the partner
lane originals BEFORE publication, the input files were regenerated
from the pinned worklist, and the driver is a disclosed reclaim-side
reconstruction from the published batch-27 driver template. The
measure log and raws are the original 2010z bank files, append-only,
unedited. The six future pin obligations:
  r17006 == r1584  (row class 34138, UNSTAGED; partner class 15453,
      measured by the 170th-class15453 lane)
  r13336 == r1788  (row class 8394, UNSTAGED; partner class 11641,
      measured by the 174th-class11641 lane)
  r19965 == r1591  (row class 30026, UNSTAGED; partner class 15453,
      measured by the 170th-class15453 lane)
  r20741 == r1074  (row class 31388, UNSTAGED; partner class 30565,
      measured by the 160th-class30565 lane)
  r49025 == r1536  (row class 13952, UNSTAGED; partner class 14743,
      measured by the 169th-class14743 lane)
  r54104 == r2124  (row class 21387, UNSTAGED; partner class 23966,
      measured by the 215th-class23966 lane)
All six dup groups are exactly-2-member (verified against the
pinned worklist lines shipped in input/, exact string comparison
per the 1731z awk-precision erratum 83cf1608 -- integer keys
beyond 2^53 are compared as strings only). Direction note: the
PARTNER carries the completed-lane ledger and the side-measured
rows belong to unstaged/far-future lanes; this kit discharges the
pin obligations early. When those lanes are eventually staged and
run, their own measurements must reproduce these values.
NOTE (disclosed in the claim): r54104's row class 21387 is the same
unstaged class as batch 22's r54074, but a different dup group and
partner lane (r2124, 215th-class23966 vs r2015, 205th-class14338).
Checks per pin: dup-key identity from the pinned worklist lines
(exactly-2-member enforced), gate 4-pass node-exactness at 15M
against the partner ledger, third A/B pair identity at 15M,
cross-row third ledger agreement with the partner witness (all
fields modulo row id, wallS excluded), done markers, and log
hygiene (including the in-driver GATE_PARTNER_MATCH /
THIRD_PARTNER_MATCH confirmations and the absence of
PINHZ26_CONFLICT). The b25 log has NO resume tail (the measuring
container died after DONE; no SKIP re-run was performed) -- S6
enforces exactly one START, one DONE, an empty post-done tail and
zero bad tokens log-wide.
Prints PINHZ26_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("17006", "1584", "worklist-lines-for-r17006.txt",
     "r1584.third.A.15000000.witness", ("1584", "17006"),
     "1153202979600335104", "16777216", "84", "519328", "34138", "15453",
     "84,0,15000000,2,5833289", "2", "6815027", "3762448", "2624453"),
    ("13336", "1788", "worklist-lines-for-r13336.txt",
     "r1788.third.A.15000000.witness", ("1788", "13336"),
     "1152921504606912512", "266244", "86", "302175", "8394", "11641",
     "86,0,15000000,1,5835808", "1", "6831329", "3639893", "2640736"),
    ("19965", "1591", "worklist-lines-for-r19965.txt",
     "r1591.third.A.15000000.witness", ("1591", "19965"),
     "1153203048303034624", "16777216", "86", "519938", "30026", "15453",
     "86,0,15000000,1,5954043", "1", "6941782", "3710611", "2750047"),
    ("20741", "1074", "worklist-lines-for-r20741.txt",
     "r1074.third.A.15000000.witness", ("1074", "20741"),
     "1152921505143721984", "1081344", "80", "903169", "31388", "30565",
     "80,0,15000000,1,5990996", "1", "6841006", "3928131", "2650565"),
    ("49025", "1536", "worklist-lines-for-r49025.txt",
     "r1536.third.A.15000000.witness", ("1536", "49025"),
     "1152921504615366656", "33554434", "90", "479105", "13952", "14743",
     "90,0,15000000,2,6014969", "2", "6965302", "3793243", "2773527"),
    ("54104", "2124", "worklist-lines-for-r54104.txt",
     "r2124.third.A.15000000.witness", ("2124", "54104"),
     "1157425104236318720", "268435456", "105", "687388", "21387", "23966",
     "105,0,15000000,2,6122922", "2", "7154219", "3844355", "2961334"),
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
    files = ["output/measure.log", "scripts/measure_pinhz26.sh",
             "scripts/verify_pinhz26.py", "README.md", "MANIFEST-sha256"]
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
    ok(log.count("PINHZ26_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ26_START with pin prefixes")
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
    ok(log.count("PINHZ26_DONE (6 rows)") == 1, "S6 exactly one PINHZ26_DONE line")
    first_done = log.index("PINHZ26_DONE (6 rows)")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ26_CONFLICT", "DEADLINE_STOP", "SKIP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log, f"S6 no {tok} anywhere in the log (clean single-pass run)")
    tail = log[first_done + len("PINHZ26_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(tail_lines == [],
       "S6 post-done tail is empty (no resume re-run; container died after DONE, disclosed)")
    ok(log.count("START r") == 6, "S6 exactly six row START lines (no duplicates)")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz26.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 17006 1153202979600335104 16777216 84" in drv, "S7 driver r17006 args")
    ok("measure_row 13336 1152921504606912512 266244 86" in drv, "S7 driver r13336 args")
    ok("measure_row 19965 1153203048303034624 16777216 86" in drv, "S7 driver r19965 args")
    ok("measure_row 20741 1152921505143721984 1081344 80" in drv, "S7 driver r20741 args")
    ok("measure_row 49025 1152921504615366656 33554434 90" in drv, "S7 driver r49025 args")
    ok("measure_row 54104 1157425104236318720 268435456 105" in drv, "S7 driver r54104 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon26-side-claim-2010z.md" in drv,
       "S7 driver cites the original claim log (worklist pin pinned there)")
    ok("2026-12-14-n11-pinhorizon25-26-orphan-reclaim-claim-2225z.md" in drv
       or "ORPHAN-RECLAIM" in drv,
       "S7 driver discloses the orphan-reclaim reconstruction")
    ok("_n11-pinhorizon26-side-2010z-20261214-bank" in drv,
       "S7 driver BANK constant points at the b26 bank (batch-10 wrong-bank lesson)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ26_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ26_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
