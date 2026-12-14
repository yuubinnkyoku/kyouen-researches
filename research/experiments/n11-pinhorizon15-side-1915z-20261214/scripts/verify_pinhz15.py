#!/usr/bin/env python3
"""verify_pinhz15.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 15 measurement (1915z kit, 6 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations selected by the
primary-source re-derivation introduced in batch 12 (claim 5b95f633)
and continued here, claimed in
research/log/2026-12-14-n11-pinhorizon15-side-claim-1915z.md
(commit 5eded3952, published 19:42Z, strictly before PINHZ15_START
19:43:38Z; claim-before-measure holds). The obligation set was re-derived
this session from the pinned worklist dup groups crossed against a full
lane/bank ledger index (see the claim for the disclosed selection basis):
  r29658 == r718   (row class 22925, UNSTAGED; partner class 31600,
      measured by the 150th-class31600 lane; 3-MEMBER group whose
      other unmeasured member r53767 is ALSO discharged in this
      batch, closing the group completely -- disclosed in the claim)
  r53767 == r718   (row class 23102, UNSTAGED; same 3-member group)
  r7852  == r1844  (row class 11735, UNSTAGED; partner class 14295,
      measured by the 199th-class14295 lane)
  r28318 == r1229  (row class 34906, UNSTAGED; partner class 34948,
      measured by the 163rd-class34948 lane)
  r54536 == r2078  (row class 22095, UNSTAGED; partner class 23960,
      measured by the 212th-class23960 lane)
  r41116 == r2188  (row class 1030, UNSTAGED; partner class 1016,
      measured by the 172nd-class1016 lane)
Group sizes are enforced per the disclosure: the r718 group is
exactly-3-member (both unmeasured members discharged here), the
other four exactly-2-member (verified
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
PINHZ15_CONFLICT). The resume-safe tail check requires the post-done
tail to consist only of SKIP/DONE lines (one resume re-run
appended, all six SKIP lines present, no append loss).

Prints PINHZ15_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("29658", "718", "worklist-lines-for-r29658.txt",
     "r718.third.A.15000000.witness", ("718", "29658", "53767"),
     "1152921505428930560", "32768", "84", "740458", "22925", "31600",
     "84,0,15000000,2,3700113", "2", "4241120", "2408033", "403949"),
    ("53767", "718", "worklist-lines-for-r29658.txt",
     "r718.third.A.15000000.witness", ("718", "29658", "53767"),
     "1152921505428930560", "32768", "84", "740458", "23102", "31600",
     "84,0,15000000,2,3700113", "2", "4241120", "2408033", "403949"),
    ("7852", "1844", "worklist-lines-for-r7852.txt",
     "r1844.third.A.15000000.witness", ("1844", "7852"),
     "1152921504606912544", "1040", "90", "349968", "11735", "14295",
     "90,0,15000000,2,3703170", "2", "4266101", "2358889", "435723"),
    ("28318", "1229", "worklist-lines-for-r28318.txt",
     "r1229.third.A.15000000.witness", ("1229", "28318"),
     "1152921504606848001", "87960930222080", "82", "962469", "34906", "34948",
     "82,0,15000000,2,3714495", "2", "4246152", "2466623", "394139"),
    ("54536", "2078", "worklist-lines-for-r54536.txt",
     "r2078.third.A.15000000.witness", ("2078", "54536"),
     "1152921504673957888", "66560", "108", "714461", "22095", "23960",
     "108,0,15000000,2,3714548", "2", "4257094", "2387174", "411444"),
    ("41116", "2188", "worklist-lines-for-r41116.txt",
     "r2188.third.A.15000000.witness", ("2188", "41116"),
     "1152921539100966912", "0", "93", "49184", "1030", "1016",
     "93,0,15000000,2,3719976", "2", "4242849", "2436491", "410497"),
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
    files = ["output/measure.log", "scripts/measure_pinhz15.sh",
             "scripts/verify_pinhz15.py", "README.md", "MANIFEST-sha256"]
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
        ok(len(members) == (3 if row in ("29658", "53767") else 2),
           f"S1 {row} group size matches the claim disclosure "
           f"({'3-member' if row in ('29658', '53767') else 'exactly-2-member'})")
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
    ok(log.count("PINHZ15_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ15_START with pin prefixes")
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
    ok(log.count("PINHZ15_DONE (6 rows)") >= 1, "S6 PINHZ15_DONE line")
    first_done = log.index("PINHZ15_DONE (6 rows)")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ15_CONFLICT", "DEADLINE_STOP", "SKIP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log[:first_done], f"S6 no {tok} before first PINHZ15_DONE")
    tail = log[first_done + len("PINHZ15_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all(("SKIP (done)" in l) or l.endswith("PINHZ15_DONE (6 rows)")
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    ok(tail.count("PINHZ15_DONE (6 rows)") <= 2,
       "S6 at most two resume re-runs appended")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz15.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 29658 1152921505428930560 32768 84" in drv, "S7 driver r29658 args")
    ok("measure_row 53767 1152921505428930560 32768 84" in drv, "S7 driver r53767 args")
    ok("measure_row 7852 1152921504606912544 1040 90" in drv, "S7 driver r7852 args")
    ok("measure_row 28318 1152921504606848001 87960930222080 82" in drv, "S7 driver r28318 args")
    ok("measure_row 54536 1152921504673957888 66560 108" in drv, "S7 driver r54536 args")
    ok("measure_row 41116 1152921539100966912 0 93" in drv, "S7 driver r41116 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon15-side-claim-1915z.md" in drv,
       "S7 driver cites the claim log (worklist pin pinned there)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ15_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ15_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
