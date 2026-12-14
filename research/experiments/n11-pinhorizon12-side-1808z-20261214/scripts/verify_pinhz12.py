#!/usr/bin/env python3
"""verify_pinhz12.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 12 measurement (1808z kit, 6 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations selected from the
1515z dup-audit pin-horizon decomposition (kit 454bcc55 / addendum
49d56e5a) and claimed in
research/log/2026-12-14-n11-pinhorizon12-side-claim-1808z.md
(commit 5b95f633, published 18:54Z, strictly before PINHZ12_START
18:55:17Z; claim-before-measure holds). The obligation set was re-derived
this session from the pinned worklist dup groups crossed against a full
lane/bank ledger index (see the claim for the disclosed selection basis):
  r28821 == r2199  (row class 1044, UNSTAGED; partner class 1016,
      measured by the 172nd-class1016 lane)
  r21098 == r1623  (row class 32518, UNSTAGED; partner class 16008,
      measured by the 171st-class16008 lane)
  r11633 == r977   (row class 15909, UNSTAGED; partner class 25835,
      measured by the 156th-class25835 lane)
  r54112 == r2070  (row class 21387, UNSTAGED; partner class 23960,
      measured by the 212th-class23960 lane)
  r17434 == r2207  (row class 9463, UNSTAGED; partner class 1016,
      measured by the 172nd-class1016 lane)
  r54518 == r937   (row class 22095, UNSTAGED; partner class 23482,
      measured by the 154th-class23482 lane)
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
PINHZ12_CONFLICT). The resume-safe tail check requires the post-done
tail to consist only of SKIP/DONE lines (one resume re-run
appended, all six SKIP lines present, no append loss).

Prints PINHZ12_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("28821", "2199", "worklist-lines-for-r28821.txt",
     "r2199.third.A.15000000.witness", ("2199", "28821"),
     "1153062242229583872", "0", "86", "49195", "1044", "1016",
     "86,0,15000000,2,3007948", "2", "3417997", "2005944", "107829"),
    ("21098", "1623", "worklist-lines-for-r21098.txt",
     "r1623.third.A.15000000.witness", ("1623", "21098"),
     "1153202979583819777", "16384", "82", "494418", "32518", "16008",
     "82,0,15000000,2,3087508", "2", "3527188", "2033797", "137052"),
    ("11633", "977", "worklist-lines-for-r11633.txt",
     "r977.third.A.15000000.witness", ("977", "11633"),
     "1153202979583692800", "8", "82", "527836", "15909", "25835",
     "82,0,15000000,1,3157804", "1", "3668297", "1944342", "172250"),
    ("54112", "2070", "worklist-lines-for-r54112.txt",
     "r2070.third.A.15000000.witness", ("2070", "54112"),
     "1152921504673955842", "66560", "108", "687686", "21387", "23960",
     "108,0,15000000,2,3195178", "2", "3662200", "2088259", "165570"),
    ("17434", "2207", "worklist-lines-for-r17434.txt",
     "r2207.third.A.15000000.witness", ("2207", "17434"),
     "5908757895482179584", "8", "96", "49203", "9463", "1016",
     "96,0,15000000,2,3262380", "2", "3732428", "2105305", "191353"),
    ("54518", "937", "worklist-lines-for-r54518.txt",
     "r937.third.A.15000000.witness", ("937", "54518"),
     "1152921573596856320", "16", "101", "713721", "22095", "23482",
     "101,0,15000000,2,3312058", "2", "3825570", "2098702", "217565"),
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
    files = ["output/measure.log", "scripts/measure_pinhz12.sh",
             "scripts/verify_pinhz12.py", "README.md", "MANIFEST-sha256"]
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
    ok(log.count("PINHZ12_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ12_START with pin prefixes")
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
    ok(log.count("PINHZ12_DONE (6 rows)") >= 1, "S6 PINHZ12_DONE line")
    first_done = log.index("PINHZ12_DONE (6 rows)")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ12_CONFLICT", "DEADLINE_STOP", "SKIP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log[:first_done], f"S6 no {tok} before first PINHZ12_DONE")
    tail = log[first_done + len("PINHZ12_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all(("SKIP (done)" in l) or l.endswith("PINHZ12_DONE (6 rows)")
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    ok(tail.count("PINHZ12_DONE (6 rows)") <= 2,
       "S6 at most two resume re-runs appended")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz12.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 28821 1153062242229583872 0 86" in drv, "S7 driver r28821 args")
    ok("measure_row 21098 1153202979583819777 16384 82" in drv, "S7 driver r21098 args")
    ok("measure_row 11633 1153202979583692800 8 82" in drv, "S7 driver r11633 args")
    ok("measure_row 54112 1152921504673955842 66560 108" in drv, "S7 driver r54112 args")
    ok("measure_row 17434 5908757895482179584 8 96" in drv, "S7 driver r17434 args")
    ok("measure_row 54518 1152921573596856320 16 101" in drv, "S7 driver r54518 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon12-side-claim-1808z.md" in drv,
       "S7 driver cites the claim log (worklist pin pinned there)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ12_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ12_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
