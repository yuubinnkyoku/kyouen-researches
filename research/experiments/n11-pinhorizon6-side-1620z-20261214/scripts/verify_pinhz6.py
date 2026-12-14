#!/usr/bin/env python3
"""verify_pinhz6.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 6 measurement (1620z kit, 6 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations selected from the
1515z dup-audit pin-horizon decomposition (kit 454bcc55 / addendum
49d56e5a) and claimed in
research/log/2026-12-14-n11-pinhorizon6-side-claim-1620z.md
(commit 93d9fe5f, published before measurement start):
  r15133 == r712   (row class 16795, UNSTAGED; partner class 31600,
      measured by the 150th-class31600 lane)
  r54009 == r956   (row class 23737, UNSTAGED; partner class 23482,
      measured by the 154th-class23482 lane)
  r17691 == r2275  (row class 11038, UNSTAGED; partner class 6203,
      measured by the 173rd-class6203 lane)
  r40571 == r963   (row class 23962, UNSTAGED; partner class 23482,
      measured by the 154th-class23482 lane)
  r15111 == r1030  (row class 16795, UNSTAGED; partner class 30565,
      measured by the 160th-class30565 lane)
  r40913 == r2175  (row class 1018, UNSTAGED; partner class 1016,
      measured by the 172nd-class1016 lane)
All six dup groups are exactly-2-member (no 3-member group in this
batch; verified against the pinned worklist lines shipped in
input/). Direction note: the PARTNER carries the completed-lane
ledger and the side-measured rows belong to unstaged/far-future
lanes; this kit discharges the pin obligations early. When those
lanes are eventually staged and run, their own measurements must
reproduce these values.
Checks per pin: dup-key identity from the pinned worklist lines
(exactly-2-member enforced), gate 4-pass node-exactness at 15M
against the partner ledger, third A/B pair identity at 15M,
cross-row third ledger agreement with the partner witness (all
fields modulo row id, wallS excluded), done markers, and log
hygiene (including the in-driver GATE_PARTNER_MATCH /
THIRD_PARTNER_MATCH confirmations and the absence of
PINHZ_CONFLICT). The resume-safe tail check is adapted to this
batch's observed reality (disclosed in README): two SKIP re-runs
were appended; in the first re-run the r54009 SKIP line was not
persisted by the knowledge mount (10 s stall, no file touched, no
re-measurement -- every bank file mtime predates the re-run); the
second re-run shows all six SKIP lines. S6 therefore requires the
post-done tail to consist only of SKIP/DONE lines, allows at most
two appended DONE markers, and requires every row to appear as
SKIP at least once in the tail.

Prints PINHZ6_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("15133", "712", "worklist-lines-r712-r15133.txt",
     "r712.third.A.15000000.witness", ("712", "15133"),
     "1152921505160495104", "33024", "78", "559167", "16795", "31600",
     "78,0,15000000,1,2362436", "1", "2717466", "1489580", "15260"),
    ("54009", "956", "worklist-lines-r956-r54009.txt",
     "r956.third.A.15000000.witness", ("956", "54009"),
     "1161928772849500160", "16", "101", "754152", "23737", "23482",
     "101,0,15000000,2,2372640", "2", "2713559", "1538916", "18681"),
    ("17691", "2275", "worklist-lines-r2275-r17691.txt",
     "r2275.third.A.15000000.witness", ("2275", "17691"),
     "1152923737989906432", "128", "90", "220216", "11038", "6203",
     "90,0,15000000,2,2455385", "2", "2780365", "1644245", "19598"),
    ("40571", "963", "worklist-lines-r963-r40571.txt",
     "r963.third.A.15000000.witness", ("963", "40571"),
     "1152922604185583616", "33555456", "97", "754618", "23962", "23482",
     "97,0,15000000,2,2515599", "2", "2868450", "1646082", "28075"),
    ("15111", "1030", "worklist-lines-r1030-r15111.txt",
     "r1030.third.A.15000000.witness", ("1030", "15111"),
     "1152921505143717888", "1081600", "82", "556154", "16795", "30565",
     "82,0,15000000,1,2550656", "1", "2957622", "1556350", "31574"),
    ("40913", "2175", "worklist-lines-r2175-r40913.txt",
     "r2175.third.A.15000000.witness", ("2175", "40913"),
     "1152921504749617152", "0", "95", "49171", "1018", "1016",
     "95,0,15000000,2,2578893", "2", "2936119", "1710590", "36383"),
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
    files = ["output/measure.log", "scripts/measure_pinhz6.sh",
             "scripts/verify_pinhz6.py", "README.md", "MANIFEST-sha256"]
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
    ok(log.count("PINHZ6_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ6_START with pin prefixes")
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
    ok(log.count("PINHZ6_DONE (6 rows)") >= 1, "S6 PINHZ6_DONE line")
    first_done = log.index("PINHZ6_DONE (6 rows)")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ_CONFLICT", "DEADLINE_STOP", "SKIP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log[:first_done], f"S6 no {tok} before first PINHZ6_DONE")
    tail = log[first_done + len("PINHZ6_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all(("SKIP (done)" in l) or l.endswith("PINHZ6_DONE (6 rows)")
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    ok(tail.count("PINHZ6_DONE (6 rows)") <= 2,
       "S6 at most two resume re-runs appended (README-disclosed)")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail (r54009 only in the 2nd re-run; append-loss disclosed in README)")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz6.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 15133 1152921505160495104 33024 78" in drv, "S7 driver r15133 args")
    ok("measure_row 54009 1161928772849500160 16 101" in drv, "S7 driver r54009 args")
    ok("measure_row 17691 1152923737989906432 128 90" in drv, "S7 driver r17691 args")
    ok("measure_row 40571 1152922604185583616 33555456 97" in drv, "S7 driver r40571 args")
    ok("measure_row 15111 1152921505143717888 1081600 82" in drv, "S7 driver r15111 args")
    ok("measure_row 40913 1152921504749617152 0 95" in drv, "S7 driver r40913 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon6-side-claim-1620z.md" in drv,
       "S7 driver cites the claim log (worklist pin pinned there)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ6_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ6_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
