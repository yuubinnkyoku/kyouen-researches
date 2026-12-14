#!/usr/bin/env python3
"""verify_pinhz13.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 13 measurement (orphan-reclaim kit,
6 rows, originally measured by the 1808z session).

ORPHAN-RECLAIM DISCLOSURE: the 1808z session claimed batch 13
(commit a02af213e, published 19:04Z, strictly before PINHZ13_START
19:04:56Z; claim-before-measure holds) and completed the measurement
(PINHZ13_DONE 19:10:59Z in the bank measure.log), but died before
publishing the kit. The 1915z session reclaimed the finished bank
(more than 45 minutes after DONE with no kit publication) and
publishes this kit: the raws are the 1808z bank files untouched,
independently re-verified against BOTH the claim-pinned ledgers AND
the partner lane outputs on the knowledge mount before publication
(139-check pre-publication audit, BAD=0). The driver in scripts/ is
a reconstruction (the 1808z original was not persisted); it was
re-run once against the finished bank and only appended SKIP lines
(resume-safe, nothing re-measured; the resume tail is checked in S6).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations selected by the
primary-source re-derivation introduced in batch 12 (claim 5b95f633)
and continued here, claimed in
research/log/2026-12-14-n11-pinhorizon13-side-claim-1808z.md:
  r40548 == r2052  (row class 23962, UNSTAGED; partner class 22637,
      measured by the 210th-class22637 lane)
  r21289 == r1666  (row class 33071, UNSTAGED; partner class 16008,
      measured by the 171st-class16008 lane; WIN-form, result=1)
  r40264 == r2130  (row class 21857, UNSTAGED; partner class 23966,
      measured by the 215th-class23966 lane)
  r32205 == r1850  (row class 12692, UNSTAGED; partner class 14295,
      measured by the 199th-class14295 lane; 3-MEMBER group whose
      other unmeasured member r44101 was left as an open obligation
      and discharged later by batch 14 -- disclosed in the claim)
  r18382 == r2228  (row class 14497, UNSTAGED; partner class 6203,
      measured by the 173rd-class6203 lane)
  r7845  == r1304  (row class 11735, UNSTAGED; partner class 8956,
      measured by the 165th-class8956 lane)
Group sizes are enforced per the disclosure: the r1850 group is
exactly-3-member (only r32205 discharged here; r44101 remained open
for batch 14), the other five exactly-2-member (verified
against the pinned worklist lines shipped in input/, exact string
comparison per the 1731z awk-precision erratum 83cf1608 -- integer
keys beyond 2^53 are compared as strings only). Direction note: the
PARTNER carries the completed-lane ledger and the side-measured rows
belong to unstaged/far-future lanes; this kit discharges the pin
obligations early. When those lanes are eventually staged and run,
their own measurements must reproduce these values.
Checks per pin: dup-key identity from the pinned worklist lines
(group size enforced per disclosure), gate 4-pass node-exactness at
15M against the partner ledger, third A/B pair identity at 15M,
cross-row third ledger agreement with the partner witness (all
fields modulo row id, wallS excluded), done markers, and log
hygiene (including the in-driver GATE_PARTNER_MATCH /
THIRD_PARTNER_MATCH confirmations and the absence of
PINHZ13_CONFLICT). The resume-safe tail check requires the post-done
tail to consist only of SKIP/DONE lines (the reclaim re-run
appended, all six SKIP lines present, no append loss).

Prints PINHZ13_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("40548", "2052", "worklist-lines-for-r40548.txt",
     "r2052.third.A.15000000.witness", ("2052", "40548"),
     "1152921504675004416", "33555456", "103", "732425", "23962", "22637",
     "103,0,15000000,2,3398871", "2", "3895067", "2157619", "246964"),
    ("21289", "1666", "worklist-lines-for-r21289.txt",
     "r1666.third.A.15000000.witness", ("1666", "21289"),
     "1154047404513705984", "68723671040", "86", "540388", "33071", "16008",
     "86,0,15000000,1,3463676", "1", "4014609", "2137290", "296547"),
    ("40264", "2130", "worklist-lines-for-r40264.txt",
     "r2130.third.A.15000000.witness", ("2130", "40264"),
     "1152991873352073216", "1090519040", "104", "706323", "21857", "23966",
     "104,0,15000000,2,3478306", "2", "3971342", "2283532", "276837"),
    ("32205", "1850", "worklist-lines-for-r32205.txt",
     "r1850.third.A.15000000.witness", ("1850", "32205", "44101"),
     "1152921504606847024", "1040", "83", "435049", "12692", "14295",
     "83,0,15000000,2,3489732", "2", "3968630", "2299380", "278015"),
    ("18382", "2228", "worklist-lines-for-r18382.txt",
     "r2228.third.A.15000000.witness", ("2228", "18382"),
     "1153484454560268320", "2129920", "98", "144958", "14497", "6203",
     "98,0,15000000,2,3499677", "2", "3997186", "2324991", "281977"),
    ("7845", "1304", "worklist-lines-for-r7845.txt",
     "r1304.third.A.15000000.witness", ("1304", "7845"),
     "1152921779484819456", "1040", "90", "274117", "11735", "8956",
     "90,0,15000000,2,3532407", "2", "4054790", "2276813", "319965"),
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
    files = ["output/measure.log", "scripts/measure_pinhz13.sh",
             "scripts/verify_pinhz13.py", "README.md", "MANIFEST-sha256"]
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
        ok(len(members) == (3 if row == "32205" else 2),
           f"S1 {row} group size matches the claim disclosure "
           f"({'3-member' if row == '32205' else 'exactly-2-member'})")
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
    ok(log.count("PINHZ13_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ13_START with pin prefixes")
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
    ok(log.count("PINHZ13_DONE (6 rows)") >= 1, "S6 PINHZ13_DONE line")
    first_done = log.index("PINHZ13_DONE (6 rows)")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ13_CONFLICT", "DEADLINE_STOP", "SKIP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log[:first_done], f"S6 no {tok} before first PINHZ13_DONE")
    tail = log[first_done + len("PINHZ13_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all(("SKIP (done)" in l) or l.endswith("PINHZ13_DONE (6 rows)")
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    ok(tail.count("PINHZ13_DONE (6 rows)") <= 2,
       "S6 at most two resume re-runs appended")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz13.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 40548 1152921504675004416 33555456 103" in drv, "S7 driver r40548 args")
    ok("measure_row 21289 1154047404513705984 68723671040 86" in drv, "S7 driver r21289 args")
    ok("measure_row 40264 1152991873352073216 1090519040 104" in drv, "S7 driver r40264 args")
    ok("measure_row 32205 1152921504606847024 1040 83" in drv, "S7 driver r32205 args")
    ok("measure_row 18382 1153484454560268320 2129920 98" in drv, "S7 driver r18382 args")
    ok("measure_row 7845 1152921779484819456 1040 90" in drv, "S7 driver r7845 args")
    ok("RECONSTRUCTION DISCLOSURE" in drv, "S7 driver carries the reclaim reconstruction disclosure")
    ok("batch 13 (1808z session" in drv, "S7 driver banner is batch 13 (1808z)")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon13-side-claim-1808z.md" in drv,
       "S7 driver cites the claim log (worklist pin pinned there)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ13_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ13_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
