#!/usr/bin/env python3
"""verify_pinhz19.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 19 measurement (2010z kit, 7 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the seven future pin obligations across six groups
selected by the primary-source re-derivation protocol (batch 12 claim
5b95f633, continued through batch 18 claim 34f05b78c), claimed in
research/log/2026-12-14-n11-pinhorizon19-side-claim-2010z.md
(commit 18eff961, published 20:33Z, strictly before PINHZ19_START
20:34:31Z; claim-before-measure holds). The obligation set was re-derived
this session from the pinned worklist dup groups crossed against a
full whole-mount done-marker index (see the claim for the disclosed
selection basis):
  r19101 == r710   (row class 16457, UNSTAGED; partner class 31600,
      measured by the 150th-class31600 lane; WIN-form expected)
  r43320 == r1647  (row class 15964, UNSTAGED; partner class 16008,
      measured by the 171st-class16008 lane)
  r52844 == r1903  (row class 12528, UNSTAGED; partner class 14338,
      measured by the 205th-class14338 lane)
  r36059 == r2150  (row class 23337, UNSTAGED; partner class 23966,
      measured by the 215th-class23966 lane)
  r53988 == r2042  (row class 23737, UNSTAGED; partner class 22637,
      measured by the 210th-class22637 lane)
  r42089 == r2260  (row class 6168, UNSTAGED; partner class 6203,
      measured by the 173rd-class6203 lane; 3-MEMBER group whose
      other unmeasured member r55470 is ALSO discharged in this
      batch, closing the group completely -- batch-15 r718
      precedent, disclosed in the claim)
  r55470 == r2260  (row class 6197, UNSTAGED; same 3-member group)
Group sizes are enforced per the disclosure: the r2260 group is
exactly-3-member (both unmeasured members discharged here), the
other five exactly-2-member (verified against the pinned worklist
lines shipped in input/, exact string comparison per the 1731z
awk-precision erratum 83cf1608 -- integer keys beyond 2^53 are
compared as strings only). Direction note: the PARTNER carries the
completed-lane ledger and the side-measured rows belong to
unstaged/far-future lanes; this kit discharges the pin obligations
early. When those lanes are eventually staged and run, their own
measurements must reproduce these values.
Checks per pin: dup-key identity from the pinned worklist lines
(group size enforced per disclosure), gate 4-pass node-exactness at
15M against the partner ledger, third A/B pair identity at 15M,
cross-row third ledger agreement with the partner witness (all
fields modulo row id, wallS excluded), done markers, and log
hygiene (including the in-driver GATE_PARTNER_MATCH /
THIRD_PARTNER_MATCH confirmations and the absence of
PINHZ19_CONFLICT). The resume-safe tail check requires the post-done
tail to consist only of SKIP/DONE lines (one resume re-run
appended, all seven SKIP lines present, no append loss).

Prints PINHZ19_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("19101", "710", "worklist-lines-for-r19101.txt",
     "r710.third.A.15000000.witness", ("710", "19101"),
     "1153202980137205760", "32768", "86", "546669", "16457", "31600",
     "86,0,15000000,1,4307987", "1", "4983248", "2720610", "908059"),
    ("43320", "1647", "worklist-lines-for-r43320.txt",
     "r1647.third.A.15000000.witness", ("1647", "43320"),
     "1153203117022773248", "16384", "80", "539493", "15964", "16008",
     "80,0,15000000,2,4333666", "2", "4970839", "2751813", "914060"),
    ("52844", "1903", "worklist-lines-for-r52844.txt",
     "r1903.third.A.15000000.witness", ("1903", "52844"),
     "1152921504606847012", "544", "95", "427100", "12528", "14338",
     "95,0,15000000,2,4343376", "2", "5062461", "2773485", "983585"),
    ("36059", "2150", "worklist-lines-for-r36059.txt",
     "r2150.third.A.15000000.witness", ("2150", "36059"),
     "1157425104234483712", "268435456", "101", "750897", "23337", "23966",
     "101,0,15000000,2,4378513", "2", "5081829", "2770756", "994248"),
    ("53988", "2042", "worklist-lines-for-r53988.txt",
     "r2042.third.A.15000000.witness", ("2042", "53988"),
     "1161928704130027520", "16", "108", "731871", "23737", "22637",
     "108,0,15000000,2,4405568", "2", "5119941", "2772463", "1027154"),
    ("42089", "2260", "worklist-lines-for-r42089.txt",
     "r2260.third.A.15000000.witness", ("2260", "42089", "55470"),
     "1152923737989842944", "128", "92", "219806", "6168", "6203",
     "92,0,15000000,2,4458041", "2", "5129617", "2898167", "1029702"),
    ("55470", "2260", "worklist-lines-for-r42089.txt",
     "r2260.third.A.15000000.witness", ("2260", "42089", "55470"),
     "1152923737989842944", "128", "92", "219806", "6197", "6203",
     "92,0,15000000,2,4458041", "2", "5129617", "2898167", "1029702"),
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
    files = ["output/measure.log", "scripts/measure_pinhz19.sh",
             "scripts/verify_pinhz19.py", "README.md", "MANIFEST-sha256"]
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
        ok(len(members) == (3 if row in ("42089", "55470") else 2),
           f"S1 {row} group size matches the claim disclosure "
           f"({'3-member' if row in ('42089', '55470') else 'exactly-2-member'})")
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
    ok(log.count("PINHZ19_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ19_START with pin prefixes")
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
    ok(log.count("PINHZ19_DONE (7 rows)") >= 1, "S6 PINHZ19_DONE line")
    first_done = log.index("PINHZ19_DONE (7 rows)")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ19_CONFLICT", "DEADLINE_STOP", "SKIP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log[:first_done], f"S6 no {tok} before first PINHZ19_DONE")
    tail = log[first_done + len("PINHZ19_DONE (7 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all((("SKIP (done)" in l) or l.endswith("PINHZ19_DONE (7 rows)"))
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    ok(tail.count("PINHZ19_DONE (7 rows)") <= 2,
       "S6 at most two resume re-runs appended")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz19.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 19101 1153202980137205760 32768 86" in drv, "S7 driver r19101 args")
    ok("measure_row 43320 1153203117022773248 16384 80" in drv, "S7 driver r43320 args")
    ok("measure_row 52844 1152921504606847012 544 95" in drv, "S7 driver r52844 args")
    ok("measure_row 36059 1157425104234483712 268435456 101" in drv, "S7 driver r36059 args")
    ok("measure_row 53988 1161928704130027520 16 108" in drv, "S7 driver r53988 args")
    ok("measure_row 42089 1152923737989842944 128 92" in drv, "S7 driver r42089 args")
    ok("measure_row 55470 1152923737989842944 128 92" in drv, "S7 driver r55470 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon19-side-claim-2010z.md" in drv,
       "S7 driver cites the claim log (worklist pin pinned there)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ19_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ19_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
